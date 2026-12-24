# Process

One process on the survey's files: what it does, what it reads, and how far it has got.

## When to use

In the **Processes** card. The row opens the process's log; the right side is its state, or **Run** when it has not been run yet.

## Markup

```html
<ul>
  <li class="proc">
    <button type="button" class="proc-main">
      <span class="proc-name">Side-scan mosaic</span><span class="proc-sub">7 XTF lines</span><span class="sr-only">Show its log</span>
    </button>
    <span class="proc-state text-ok"><span class="state-mark state-done">…tick…</span>Done</span>
  </li>
  <li class="proc is-busy">
    <button type="button" class="proc-main">…</button>
    <span class="proc-state is-busy"><span class="live-dot"></span>81%</span>
  </li>
</ul>
```

## States

| State | Class | Look |
| --- | --- | --- |
| Not run | none, `.proc-main` is `disabled` | A **Run** button (`btn-secondary btn-sm`) |
| Waiting | none | The word *Waiting* |
| Running | `is-busy` on the row and the state | `color-info`: a 7% tint, a live dot and the percentage; the name in `color-ice`, semibold |
| Done | `text-ok` on the state, with a `.state-done` mark | A small green tick and the word, in `color-ok` |
| Its log is open | `is-on` | A Sea Blue tint |

The running one leads: it alone has a tint, a semibold name and a larger figure. Finished ones keep a small green *Done*. When **Run** goes away with the click, the focus moves to the row.
