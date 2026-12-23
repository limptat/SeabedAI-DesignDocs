# Readings

Live figures from the survey: a strip of label and value (`.readings`), a few tiles (`.tiles`), and a gauge for one overall quality (`.gauge`).

## When to use

- **`.readings`**: the facts under a map, up to six, as in **Vessel position**. As a card's strip it is also `card-foot`.
- **`.tiles`**: two or three figures that explain the big one above them.
- **`.gauge`**: one quality with a word for it, as in **Positioning quality**. Never for progress (use **Progress**).

## Markup

```html
<dl class="card-foot readings">
  <div><dt>Speed</dt><dd>4.1 <i>kn</i></dd></div>
  <div><dt>Depth</dt><dd>16.3 <i>m</i></dd></div>
</dl>

<div data-tone="ok">
  <div class="gauge">
    <svg viewBox="0 0 200 112" aria-hidden="true">…four arcs, a needle…</svg>
    <p class="gauge-word">Excellent</p>
    <p class="gauge-sub">HDOP 0.68 · 19 sats</p>
  </div>
  <dl class="tiles">
    <div><dt>Accuracy</dt><dd>0.04 <i>m</i></dd></div>
  </dl>
</div>
```

## The consumer provides

The value and its unit, the unit in `<i>` (smaller, `color-mist`). Figures are mono and tabular, so they don't jump as they change. For the gauge: `data-tone` (`ok`, `warn`, `alert`, or `off` with no signal) around it, `is-on` on the arc the needle is in, and the needle's `rotate()`.

## No signal

`is-off` on `.readings` takes the weight out of the values; the gauge gets `data-tone="off"` and says *No signal*. Show a dash (–) for a missing value, never a zero.

## Rules

The gauge's word says the quality; its colour only repeats it. The drawing is hidden from screen readers, so the word and the figures must be complete on their own.
