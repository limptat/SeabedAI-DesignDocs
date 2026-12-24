# MapTools

The few controls every map has, top right, and its scale, bottom left.

## When to use

On every chart on the dashboard (`.chart`), in the same corner and the same order: zoom in, zoom out, zoom to the survey, then follow the vessel where there is one. Anything else about the data goes in the strip under the map.

## Markup

```html
<div class="chart">
  <canvas class="chart-canvas" tabindex="0" role="application"
          aria-label="Vessel position map. Arrow keys pan, plus and minus zoom."></canvas>
  <div class="map-tools" role="group" aria-label="Map tools">
    <button type="button" class="map-tool" aria-label="Zoom in" data-tip="Zoom in" data-tip-left>…</button>
    <button type="button" class="map-tool" aria-label="Follow vessel" data-tip="Follow vessel" data-tip-left aria-pressed="true">…</button>
  </div>
  <div class="scale-bar" aria-hidden="true"><span>1 km</span><i style="width: 62px"></i></div>
</div>
```

## The consumer provides

The map itself, drawn in the `--map-*` colours (see **Colour**), with the keyboard doing what the buttons do; the scale's width for the current zoom; and `aria-pressed` on a tool that stays on.

## Look

28px buttons on `--map-ground`, so they read on any data. A tool that is on is `color-electric` on a 15% tint (light: `color-sea`). In a low card the tools lie in a row. `.scale-bar` is mono, 10.5px.

## Touch

Where the page scrolls under a map (`.board.is-long`), the canvas has `touch-action: pan-y`: one finger up or down scrolls the page, sideways it moves the map, and two fingers move and zoom it. Everywhere else, and in an expanded card, the map takes every touch.
