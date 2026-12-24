# Sources (all read 2026-12-24)

- S1. Nielsen Norman Group, timing guidelines for hidden content: https://www.nngroup.com/articles/timing-exposing-content/
  Visual feedback within 0.1 s; expose after the cursor stops for 0.3 to 0.5 s.
- S2. Nielsen Norman Group, tooltip guidelines: https://www.nngroup.com/articles/tooltip-guidelines/
  Nothing vital in tooltips; not normally available on touchscreens; do not block related content.
- S3. hoverIntent source: https://github.com/briancherne/jquery-hoverIntent (defaults: interval 100 ms, sensitivity 6 px)
- S4. Floating UI source, `safePolygon.ts`: https://github.com/floating-ui/floating-ui
  A cursor speed threshold of 0.1 px/ms, used while the pointer travels toward a floating element.
- S5. TomTom Maps SDK, MapEventsConfig: https://docs.tomtom.com/maps-sdk-js/api-reference/types/map.MapEventsConfig.html
  Long hover defaults: 800 ms after a map move, 300 ms on a still map.
- S6. MapLibre GL JS examples, "Create a hover effect" and "Display a popup on hover": https://maplibre.org/maplibre-gl-js/docs/examples/
  Feature state for the highlight; `mousemove` instead of `mouseenter` for overlapping markers.
- S7. W3C, Understanding SC 1.4.13 Content on Hover or Focus: https://www.w3.org/WAI/WCAG22/Understanding/content-on-hover-or-focus.html
  Dismissible, hoverable, persistent.

Measure on the target map. Treat speed thresholds as starting points.
