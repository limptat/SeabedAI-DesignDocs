# Segmented

Two or three choices side by side in a pill, one of them always on, in `color-sea`.

## When to use

A choice that changes what is on screen at once: **Profile** or **Map** on the sub-bottom card, **This project** or **All released** for the mosaics in the **View menu**. For views of one panel with a lot in each, use **Tab**; for a single on or off, use **Toggle**. With more than three choices, use a menu.

## Markup

```html
<div class="segmented" role="group" aria-label="View">
  <button type="button" aria-pressed="true">Profile</button>
  <button type="button" aria-pressed="false">Map</button>
</div>

<!-- Over a map or a profile: a ground of its own, so it reads on any data -->
<div class="segmented is-floating" role="group" aria-label="View">…</div>

<!-- In a menu: squarer, like the rows around it. Its buttons are menu items -->
<div class="segmented is-quiet" role="group" aria-label="Mosaic layers">
  <button type="button" role="menuitemradio" aria-checked="true">This project</button>
  <button type="button" role="menuitemradio" aria-checked="false">All released</button>
</div>
```

## The consumer provides

A name for the group (`aria-label`), one or two words for each choice, and `aria-pressed="true"` (in a menu `aria-checked="true"`) on one button at a time. A choice that makes no sense yet is `disabled`, not hidden.

## Look

32px (`size-control-sm`), `radius-full`, a 10% border; in a menu 36px with 10px corners and no border. The chosen side is `color-sea` with a white semibold label (4.98:1); the others are `color-foam`.
