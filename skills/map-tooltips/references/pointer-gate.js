// Tells a reading pointer from a racing one. Call move() on every mousemove and place() with the id under the pointer.
// onCalm runs once the pointer has settled: look up what is under it again and show the tooltip.
// now is only for tests; it must share a clock with the event timeStamp.
export function pointerGate(onCalm, { fast = 1.2, slow = 0.5, brief = 50, settle = 120, now = () => performance.now() } = {}) {
  let racing = false, speed = 0, last = null, since = 0, short = 0, id = null, timer;
  const stop = () => { clearTimeout(timer); racing = false; speed = 0; };
  const race = () => { racing = true; clearTimeout(timer); timer = setTimeout(() => { stop(); onCalm(); }, settle); };
  return {
    get racing() { return racing; },
    move({ clientX: x, clientY: y, timeStamp: t }) {
      const dt = last ? t - last.t : 0;
      if (dt > 0) speed += Math.min(1, dt / 40) * (Math.hypot(x - last.x, y - last.y) / dt - speed); // averaged over about 40 ms
      if (dt > 0 || !last) last = { x, y, t };
      if (speed > (racing ? slow : fast)) race();
    },
    place(next) { // true when the tooltip may show
      if (next !== id) {
        const t = now(); short = id !== null && t - since < brief ? short + 1 : 0; since = t; id = next;
        if (racing || short > 1) race();
      }
      return !racing;
    },
    settle: race, // call on moveend
    cancel() { stop(); last = null; id = null; short = 0; }, // call on click, mouseout and movestart
  };
}
