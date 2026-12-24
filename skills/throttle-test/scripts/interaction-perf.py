"""Throttled interaction timing for a local single-page app: how long each click takes to paint.

Slows the CPU (default 4x, a mid-range phone) through Chrome DevTools, serves the app folder on
127.0.0.1, clicks every element matching --selector, and reports click-to-next-paint time plus the
long tasks (>50 ms) each click caused. External network is blocked so the numbers are the app's own.

  python interaction-perf.py --root public --page index.html --selector "button.tab"
  python interaction-perf.py ... --rate 6 --rounds 3 --json out.json
"""
import argparse, functools, http.server, json, os, socketserver, statistics, threading
from pathlib import Path

CLICK_TO_PAINT = """async (i) => {
  const controls = document.querySelectorAll(window.__perfSel);
  const el = controls[i];
  if (controls.length !== window.__perfControls.length || el !== window.__perfControls[i])
    throw new Error("Controls changed. Select stable, in-place controls.");
  window.__lt = [];
  const t0 = performance.now();
  el.click();
  await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
  const ms = performance.now() - t0;
  await new Promise(r => setTimeout(r, 300));   // let trailing long tasks land
  const lt = window.__lt.filter(e => e.startTime >= t0);
  return { ms,
           longTasks: lt.length, longMs: lt.reduce((s, e) => s + e.duration, 0) };
}"""


def serve(root: Path) -> tuple[socketserver.TCPServer, int]:
    class QuietHandler(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *args):
            pass

    handler = functools.partial(QuietHandler, directory=str(root))
    srv = socketserver.ThreadingTCPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, srv.server_address[1]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True)
    ap.add_argument("--page", required=True)
    ap.add_argument("--selector", required=True)
    ap.add_argument("--rate", type=float, default=4)
    ap.add_argument("--rounds", type=int, default=2)
    ap.add_argument("--json")
    ap.add_argument("--widths", default="1280", help="comma list, e.g. 375,768,1280; widths under 600 also get touch + mobile")
    ap.add_argument("--net", choices=["none", "3g"], default="none", help="3g = DevTools Slow 3G (400 ms RTT, 400 kbps down)")
    ap.add_argument("--shots", help="folder for one screenshot per width and click")
    a = ap.parse_args()
    from playwright.sync_api import sync_playwright
    root = Path(a.root).resolve()
    if not root.is_dir() or not (root / a.page).resolve().is_relative_to(root) or not (root / a.page).is_file():
        ap.error("Choose a static web root and a page inside it.")
    if a.rounds < 1 or a.rate < 1:
        ap.error("Use at least one round and a rate of 1 or higher.")
    srv, port = serve(root)
    rows = {}
    try:
        with sync_playwright() as pw:
            allowed = {"PATH", "HOME", "USERPROFILE", "SYSTEMROOT", "WINDIR", "TEMP", "TMP",
                       "TMPDIR", "LANG", "LC_ALL", "DISPLAY", "XAUTHORITY", "XDG_RUNTIME_DIR",
                       "LOCALAPPDATA", "APPDATA", "PROGRAMFILES", "PROGRAMDATA"}
            env = {key: value for key, value in os.environ.items() if key.upper() in allowed}
            browser = pw.chromium.launch(chromium_sandbox=True, env=env)
            shots = Path(a.shots) if a.shots else None
            if shots:
                shots.mkdir(parents=True, exist_ok=True)
            for width in [int(w) for w in a.widths.split(",")]:
                mobile = width < 600
                ctx = browser.new_context(viewport={"width": width, "height": 844 if mobile else 900},
                                          has_touch=mobile, is_mobile=mobile, device_scale_factor=2 if mobile else 1,
                                          service_workers="block")  # a SW reload mid-test kills the page context
                ctx.route("**/*", lambda r: r.continue_() if r.request.url.startswith(f"http://127.0.0.1:{port}") else r.abort())
                page = ctx.new_page()
                cdp = ctx.new_cdp_session(page)
                cdp.send("Emulation.setCPUThrottlingRate", {"rate": a.rate})
                if a.net == "3g":
                    cdp.send("Network.enable")
                    cdp.send("Network.emulateNetworkConditions", {"offline": False, "latency": 400,
                             "downloadThroughput": 400 * 1024 / 8, "uploadThroughput": 400 * 1024 / 8})
                page.add_init_script("window.__lt=[];new PerformanceObserver(l=>window.__lt.push(...l.getEntries())).observe({type:'longtask',buffered:true});")
                page.goto(f"http://127.0.0.1:{port}/{a.page}", wait_until="load", timeout=300000)
                load = page.evaluate("() => { const n = performance.getEntriesByType('navigation')[0]; return { fcp: (performance.getEntriesByName('first-contentful-paint')[0] || {}).startTime, load: n && n.loadEventEnd }; }")
                over = page.evaluate("() => document.documentElement.scrollWidth - window.innerWidth")
                print(f"[{width}px{' touch' if mobile else ''}] first paint {round(load['fcp'] or 0)} ms, load {round(load['load'] or 0)} ms, sideways overflow {over} px")
                page.wait_for_timeout(1500)
                labels = page.evaluate("""s => {
                    window.__perfSel = s;
                    window.__perfControls = Array.from(document.querySelectorAll(s));
                    return window.__perfControls.map(el =>
                        (el.dataset.tab || el.dataset.view || el.textContent || '').trim().slice(0, 40));
                }""", a.selector)
                if not labels:
                    raise SystemExit(f"No controls matched {a.selector!r} at {width}px")
                for rnd in range(a.rounds):
                    for i, label in enumerate(labels):
                        r = page.evaluate(CLICK_TO_PAINT, i)
                        r["over"] = page.evaluate("() => document.documentElement.scrollWidth - window.innerWidth")
                        rows.setdefault(f"{width}px #{i} {label}", []).append(r)
                        if shots and rnd == 0:
                            page.screenshot(path=str(shots / f"{width}-{i:02d}.png"))
                ctx.close()
            browser.close()
    finally:
        srv.shutdown()
        srv.server_close()
    out = sorted(({"label": k, "ms": round(statistics.median(x["ms"] for x in v)),
                   "longTasks": max(x["longTasks"] for x in v), "longMs": round(max(x["longMs"] for x in v)),
                   "over": max(x.get("over", 0) for x in v)}
                  for k, v in rows.items()), key=lambda r: -r["ms"])
    print(f"CPU {a.rate}x slower, median of {a.rounds} clicks, click-to-paint (good < 200 ms):")
    for r in out:
        print(f"  {r['ms']:>6} ms  {'SLOW' if r['ms'] >= 200 else 'ok  '}  {r['label']}  (long tasks: {r['longTasks']}, {r['longMs']} ms{', overflows ' + str(r['over']) + ' px' if r.get('over', 0) > 2 else ''})")
    if a.json:
        Path(a.json).write_text(json.dumps(out, indent=2), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
