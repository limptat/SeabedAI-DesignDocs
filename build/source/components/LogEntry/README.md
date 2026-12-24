# LogEntry

A line in the AI QC log: what a process did, what AI found, and what it wants a person to check.

## When to use

In the **AI QC log** card, newest first. An alert asks for a person, a result is worth reading, and the rest is a record.

## Markup

```html
<ol>
  <li class="entry" data-type="alert">
    <span class="entry-mark"><svg class="size-3.5" …>…triangle-alert…</svg></span>
    <div class="min-w-0">
      <p class="entry-text"><span class="sr-only">Alert: </span>Gas hides H2 on part of L09. Check the trace there.</p>
      <p class="entry-meta">
        <time>16:37</time><span>Sub-bottom</span>
        <button type="button" class="link tap entry-place" aria-label="Show on map">…Map</button>
      </p>
    </div>
  </li>
</ol>
```

## Types

| `data-type` | Mark | Text |
| --- | --- | --- |
| `alert` | The amber triangle, on an amber tint | `color-ice`, semibold |
| `result` | AI's spark, in `color-electric` (light `color-sea`) | `color-ice`, medium |
| `info` | A small grey dot | `color-mist`, 12.5px |

## The consumer provides

One short sentence that says what happened, with the figure in it (*about 8 m deep*), and for an alert what to do (*Check the trace there.*); the time; the process; and **Map** when the entry has a place. Add `data-fresh` to a new entry: it fades in once, and stays still with reduced motion.

Filter the list with chips above it (`.log-chips` with `.chip`): *All*, *Alerts* and *Results*, each with its `.count`. New entries never move what is being read, and never close a filter that is open.
