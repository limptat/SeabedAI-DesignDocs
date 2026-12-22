# Toggle

An on/off switch with its label inside: a 24px pill whose knob slides across and turns `color-ok` when on.

## When to use

A setting that takes effect at once: AI suggestions On/Off, Auto-detect. For choices that need a Save, use a checkbox in a form instead.

## Markup

```html
<!-- On / Off label -->
<button type="button" role="switch" aria-checked="false" aria-label="AI suggestions" class="toggle">
  <span aria-hidden="true" class="toggle-knob"></span>
  <span class="toggle-off" aria-hidden="true">Off</span><span class="toggle-on" aria-hidden="true">On</span>
</button>

<!-- Named setting, explained by a tooltip -->
<button type="button" role="switch" aria-checked="true" aria-label="Auto-detect" class="toggle"
        data-tip="Auto-detect: run the models on each new line">
  <span aria-hidden="true" class="toggle-knob"></span>Auto
</button>
```

## The consumer provides

`role="switch"`, `aria-checked`, an accessible name (`aria-label` when the visible label is just On/Off), and the click handler that flips `aria-checked`.

Contrast: the "On" label (`color-abyss` on `color-ok`) is 4.52:1 in light mode and 11.0:1 in dark mode (on the 80% fill, a little less).
