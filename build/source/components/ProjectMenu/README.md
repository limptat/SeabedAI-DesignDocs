# ProjectMenu

The project you are in is the title of the dashboard. Its name opens the list of projects.

## When to use

Once, at the left of the dashboard's bar, beside the logo. The status of the project follows it as a **Pill** (*Processing*, *Survey live*, *Idle*).

## Markup

```html
<button type="button" class="project-chip" aria-haspopup="menu" aria-expanded="false" aria-controls="projects">
  <svg class="size-[18px] text-electric light:text-sea" …>…</svg>
  <span class="sr-only">Project:</span><span class="truncate">Sandakan Harbour</span>
  <svg class="chevron size-4 shrink-0 text-ice/50 transition-transform" …>…</svg>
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

## No project yet

The button says **Select a project** and takes `is-unset`: a step quieter, in `color-foam`.

## An item with an action of its own

`.menu-row` holds a menu item and one small action. Pointed at or focused, the item's tick (`.menu-tick`) turns into the action (`.menu-act`); on touch screens both are there. Closing a project deletes nothing, and its processes keep running, so it needs no confirmation.

## The consumer provides

The project's name and how far it has got (*3 of 4 processed*), and the same menu behaviour as **Profile dropdown**.
