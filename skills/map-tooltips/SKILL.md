---
name: map-tooltips
description: "Map tooltip and hover-card behavior: pointer speed, delays, placement, touch, keyboard. MapLibre, Mapbox, Leaflet, deck.gl"
---

# Map tooltips

A map is wall-to-wall hover targets, so button-tooltip rules do not carry over. Moving the pointer is
both travel and reading. The tooltip has to tell them apart.

Tags: [S#] = source in `references/sources.md`. [M] = measure on the target map. [J] = judgment, so tune it.

## Decide first

- **What is it for?** Reading values off the map (choropleth, grid, heatmap): show at once, no cold delay [J].
  Explaining an icon or marker: wait about 300 ms at rest [S1, S5].
- **Is it the only way to get the value?** It must not be. Hover does not exist on touch, and vital information
  does not belong in a tooltip [S2]. Click, tap and keyboard need a card that stays open.

## Pointer speed: go quiet while the pointer races

A racing pointer is going somewhere. Numbers that change many times a second cannot be read, hide the map and
can start a data request for every place crossed.

| Signal | Start value | Why |
|---|---|---|
| Speed that starts quiet | over 1.2 px/ms | Well above a reading pace [J, M] |
| Speed that ends quiet | under 0.5 px/ms | A gap between the two stops flicker at the edge [J] |
| Places crossed too fast | 2 in a row, each under 50 ms | Follows zoom: small cells trip it at a lower speed. One short crossing is a corner clipped on a diagonal, so ignore it [J] |
| Settle before it returns | 120 ms with no racing | Close to the 100 ms check in hoverIntent [S3]; short enough to feel instant [J] |

- Average speed over about 40 ms. Single events are noisy [J].
- Use a timer for the return. A pointer that stops sends no more events, so an event-only check never reopens the tooltip.
- While already quiet, any new place restarts the settle timer. Without this it blinks at a steady medium pace [M].
- Do not reuse the menu numbers. hoverIntent waits for under 6 px in 100 ms [S3] and Floating UI treats under 0.1 px/ms as
  slow [S4]. Those suit one target; on a map they hide the tooltip during normal reading [J].

While quiet: keep the feature outline following the pointer (feedback within 100 ms [S1]), fade the card with opacity over
about 100 ms, start no requests, and drop any linked marker on the legend.

Use a scripted sweep to compare content changes and measure how long the card takes to return after the pointer stops.

`references/pointer-gate.js` is a drop-in version with no dependencies.

## Content

- Never show the last place's number on the new place. Give each place a request id, drop late answers, and hide the card
  if the value takes over about 150 ms [J].
- Order: place, value with unit, one comparison, then detail. Fill slow parts in later without moving the value [J].
- Say why when there is no value ("too few people"), not a blank or a zero [J].
- Match the tooltip number to what the color shows: same measure, same rounding [J].

## Placement

- Offset about 20 px from the pointer; flip sides at the window edge; clamp to the window [J].
- Keep it off the legend and off the feature it describes. Blocking related content makes people repeat steps [S2].
- Set `pointer-events: none`, or the card steals the hover and flickers [J].
- Move with `transform`, at most once per animation frame [J].

## Map events

- Listen to `mousemove`, not `mouseenter`, for touching or overlapping features [S6]. Compare ids to detect a new one.
- Hide on `movestart` (pan, zoom, tilt). After `moveend`, settle before reopening: a wheel zoom can end several times on
  its way [J]. TomTom waits 800 ms after a map move and 300 ms on a still map for a long hover [S5].
- Highlight with feature state where features have ids [S6]. Tiled polygons arrive in pieces, so highlight every piece.
- On click, cancel the settle timer. Otherwise it reopens the tooltip before the detail card is up [M].
- Hide when leaving the canvas and when the layer or measure changes.

## Access

- Escape hides it without moving the pointer [S7]; it can return on the next place [J].
- WCAG 1.4.13 also asks that hover content can itself be hovered [S7]. A card that follows the pointer cannot meet that.
  Offer the same content in the click or keyboard card, and do not claim the tooltip passes on its own.
- Turn hover off unless `(hover: hover) and (pointer: fine)`. Tap opens the card.
- A pointer-following card repeats too much for a screen reader: hide it with `aria-hidden` and announce the picked place [J].

## Check it

Drive a real browser with real mouse moves at set speeds, count per run, and compare with the old version:

1. Slow scan (0.06 px/ms): shown all the time, no blinking.
2. Steady scan (0.2 px/ms), straight and diagonal: count show/hide flips, keep them to about 2 or fewer.
3. Sweep (2.5 px/ms): content changes near 0, no requests started.
4. Stop dead after the sweep: the tooltip returns on the right place in about 200 ms or less.
5. Escape, a click right after a fast move, a wheel zoom with a still pointer, the pointer leaving the map.
6. Touch: no hover card, tap works.
