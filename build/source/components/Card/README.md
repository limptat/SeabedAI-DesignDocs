# Card

One view of the survey on the dashboard, always built the same way: a header, what it shows, and a strip with the facts about it.

## When to use

Every view on the dashboard is a card: a map, a profile, a gauge, a list. Nothing covers the data that can sit beside it, so facts go in the strip under a map, not over it. For a settings block or a step on an ordinary page, use **Panel**.

## Markup

```html
<section class="card" aria-labelledby="card-mag">
  <header class="card-head">
    <span class="card-icon"><svg class="size-4" …>…</svg></span>
    <h2 class="card-title" id="card-mag">Magnetometer</h2>
    <span class="card-tag">Maggy</span>
    <span class="card-acts">
      <button type="button" class="card-act" aria-label="Expand Magnetometer" data-tip="Expand">…</button>
      <button type="button" class="card-act" aria-label="Hide Magnetometer" data-tip="Hide">…</button>
    </span>
  </header>
  <div class="card-body">
    <!-- what it shows: a .chart (map or profile), or .card-fill (add .card-list to scroll) -->
    <div class="card-foot">
      <div class="foot-row"><p class="foot-name">Residual field</p><p class="foot-meta">6 lines · up to 135 nT</p></div>
    </div>
  </div>
</section>

<!-- Empty: what will be here, and the one thing to do about it -->
<div class="card-empty is-lead">
  <div class="card-empty-in">
    <span class="empty-icon"><svg class="size-5" …>…</svg></span>
    <p class="card-empty-title">Start with a project</p>
    <p class="card-empty-text">Create one, then run a process on its survey files.</p>
    <button type="button" class="btn btn-primary btn-sm mt-4">New project</button>
  </div>
</div>
```

## The consumer provides

A size and a place. `.card` is positioned absolutely, because the board places it (see **Dashboard**); outside a board, give it `relative` and a height. It is a size container named `card`, so its parts adapt to the card and not to the window: a low card drops its icon, its spark line or its tiles before it drops a fact.

## Header

44px: a 16px icon in the brand colour (`color-electric`, by day `color-sea`), the title (15px, 650), the file type in mono if there is one (*XTF*, *Coda*, *Maggy*) and a `.count`. **Expand** and **Hide** appear when the card is pointed at or reached with the keyboard, and always on touch screens. In a card under 200px wide the icon goes, and on a touch screen the two buttons too, so the title is never cut.

## Expanded

`is-open` puts the card over the whole board (`.board.has-open`): nothing scrolls behind it, the other cards are `inert`, and Escape or the same button takes it back.

## Empty

An empty card says what will be there and gives the one thing to do about it, over a faint sketch of what is coming (`.sketch`). Only the card that holds the next step gets `is-lead`: a coloured icon, a large title and the only primary button on the board. The others wait quietly behind it.

## Moving and resizing

On a board that can move (`.board.is-movable`), a card is dragged by its header and resized by its corner (`.card-grip`). With the keyboard, Tab to its **Move** button (`.card-move`, seen only on focus): the arrows swap it with the card beside it, Shift and the arrows resize it.
