# ProjectMenu

The project you are in is the title of the dashboard: its name, and under it what is running and how far it is. It opens the list of projects.

## When to use

Once, at the left of the dashboard's bar, where the family's other products have their navigation.

## Markup

```html
<button type="button" class="project-chip" aria-haspopup="menu" aria-expanded="false" aria-controls="projects">
  <span class="project-ring is-running" data-tone="ok" style="--done: 77">
    <svg viewBox="0 0 40 40" fill="none" stroke-width="3" aria-hidden="true">…the outline of the tile, twice: the track, and the part that is done (pathLength="100")…</svg>
    <span><svg class="size-[14px]" …>…pin…</svg></span>
  </span>
  <span class="min-w-0">
    <span class="project-name"><span class="sr-only">Project:</span><span class="truncate">Sandakan Harbour</span>
      <svg class="chevron size-4 shrink-0 text-mist transition-transform" …>…</svg>
    </span>
    <span class="project-status"><b data-tone="ok">Processing sub-bottom</b> 9 of 12 lines</span>
  </span>
</button>

<div id="projects" class="menu mt-2 w-80" role="menu" aria-label="Project" hidden>
  <div class="p-1.5">
    <!-- The selected project: pointed at, its tick turns into × (Close project) -->
    <div class="menu-row" role="none">
      <button type="button" role="menuitemradio" aria-checked="true" class="menu-item">
        <span class="min-w-0 flex-1">Sandakan Harbour</span>
        <svg class="menu-tick size-4 shrink-0 text-electric light:text-sea" …>…</svg>
      </button>
      <button type="button" role="menuitem" class="menu-act" aria-label="Close Sandakan Harbour" data-tip="Close project" data-tip-up>…×…</button>
    </div>
    <button type="button" role="menuitemradio" aria-checked="false" class="menu-item">Harbour crossing</button>
  </div>
  <div class="h-px bg-ice/[0.08]" role="separator"></div>
  <div class="p-1.5"><button type="button" role="menuitem" class="menu-item">New project</button></div>
</div>
```

## What is running

The line under the name says it in words (*Processing sub-bottom*, *9 of 12 lines*), and the outline of the icon tile fills with the same process: `is-running` and `--done` (0 to 100) on `.project-ring`. Both take `data-tone` from the percentage: `alert` to 33, `warn` to 66, `ok` from 67. With nothing running the ring is a quiet tile and the line says *Survey live* or *Idle*, and how much is done.

## Look

It leads by weight, not by an outline: 15px at 650, the line under it 12px. Pointed at or open it is a 42px box with 10px corners (white by day); the tile is 32px with 8px corners, 5px inside it. The menu lines up with the left edge of the box. It opens when a mouse points at it, and a click keeps it open.

## No project yet

The button says **Select a project** and takes `is-unset`: a step quieter, in `color-foam`.

## An item with an action of its own

`.menu-row` holds a menu item and one small action. Pointed at or focused, the item's tick (`.menu-tick`) turns into the action (`.menu-act`); on touch screens both are always there. Closing a project deletes nothing, and its processes keep running, so it needs no confirmation.

## The consumer provides

The project's name and how far it has got (*3 of 4 processed*), and the same menu behaviour as **Profile dropdown**.
