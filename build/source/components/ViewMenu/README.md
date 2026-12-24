# ViewMenu

What the board shows, in one menu: the mosaics on the maps and the cards. Fit, reset and lock stand beside it.

## When to use

Once, in the dashboard's bar, to the left of the mode switch. It holds what is chosen now and then. What is used all the time stays on the card it belongs to.

## Markup

```html
<button type="button" class="view-button" aria-haspopup="menu" aria-expanded="false" aria-controls="view">
  <svg class="size-4 text-foam" …>…</svg>View<svg class="chevron size-4 text-ice/50 transition-transform" …>…</svg>
</button>

<div id="view" class="menu view-menu" role="menu" aria-label="View" hidden>
  <div class="segmented is-quiet" role="group" aria-label="Mosaic layers">…</div>
  <div class="p-1.5" role="group" aria-label="Cards">
    <!-- some cards on: a dash; pressing it selects the rest, and pressed again it clears the board -->
    <button type="button" role="menuitemcheckbox" aria-checked="mixed" class="menu-item w-auto">Select all<span class="tick is-on">…–…</span></button>
    <button type="button" role="menuitemcheckbox" aria-checked="true" class="menu-item">
      <svg class="size-4 shrink-0 text-electric light:text-sea" …>…</svg>
      <span class="min-w-0 flex-1 truncate">Vessel position</span>
      <span class="tick is-on">…✓…</span>
    </button>
  </div>
</div>

<div class="board-tools" role="group" aria-label="Layout">
  <button type="button" aria-label="Fit to screen" data-tip="Fit to screen" data-tip-center>…</button>
  <button type="button" aria-label="Reset layout" data-tip="Reset layout" data-tip-center>…</button>
  <button type="button" data-lock class="is-on" aria-label="Unlock layout" data-tip="Unlock layout" data-tip-center>…</button>
</div>
```

## The consumer provides

The menu behaviour of **Profile dropdown**, except that this one stays open while you choose; `aria-checked` and `is-on` in step; and a word for the lock that says what a click will do (*Lock layout*, *Unlock layout*).

## Look

The button and the tools are 34px pills, like the mode switch and the account, so the right of the bar is one family. The tick stands at the right end of its row, on the same line for every card. A locked board keeps its lock lit.

## Responsive

Under 640px there is no room beside **View**: fit and reset become rows at the foot of the menu, and the menu takes the width of the screen. The lock shows only where cards can be moved, from 1130px.
