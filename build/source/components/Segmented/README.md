# Segmented

Two or three choices side by side in a pill, one of them always on, in `color-sea`.

## When to use

A choice that changes what is on screen at once: **Project** or **All layers** on the maps, **Profile** or **Map** on the sub-bottom card. For views of one panel with a lot in each, use **Tab**; for a single on or off, use **Toggle**. With more than three choices, use a menu.

## Markup

```html
<div class="segmented" role="group" aria-label="Layers on the maps">
  <button type="button" aria-pressed="true">Project</button>
  <button type="button" aria-pressed="false">All layers</button>
</div>

<!-- Over a map or a profile: a ground of its own, so it reads on any data -->
<div class="segmented is-floating" role="group" aria-label="View">…</div>
```

## The consumer provides

A name for the group (`aria-label`), one or two words for each choice, and `aria-pressed="true"` on one button at a time. A choice that makes no sense yet is `disabled`, not hidden.

## Look

32px (`size-control-sm`), `radius-full`, a 10% border. The chosen side is `color-sea` with a white semibold label (4.98:1); the others are `color-foam`.
