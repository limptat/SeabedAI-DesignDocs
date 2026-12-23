# Pill

A status label: one or two words on a 10% tint of the status colour, with a 30% border. `.live-dot` adds a pulsing dot.

## When to use

- **`pill-live`** (`color-ok`): done, approved, healthy, running. Add a `.live-dot` while something is running.
- **`pill-info`** (`color-info`): information or in review ("In review").
- **`pill-idle`**: nothing happening yet ("Not run yet").
- **`pill-warn`** (`color-warn`): needs attention or waiting ("Awaiting review").
- **`pill-alert`** (`color-alert`): blocked, missing or failed ("Ingest failed").
- Status pills use only the system colours (`color-ok`, `color-warn`, `color-alert`, `color-info`), never a brand colour.

## In the product

- **The project's status** in the dashboard's bar, beside its name: `pill-info` with a live dot while a process runs (*Processing*), `pill-live` with a live dot while the vessel is surveying (*Survey live*), or `pill-idle` (*Idle*).
- **Targets** in a target list (proposed): the review state beside the target's name (*Boulder B-0412* · Awaiting review), compact (`h-6 gap-1.5 px-2 text-xs`).
- **Survey limits** on a survey line, compact (`h-6 px-2.5 text-xs`): *Within limits* (`pill-live`), *Near limit* (`pill-warn`) or *Over limit* (`pill-alert`) against the towfish's limits. Its `title` lists the limits.

## Markup

```html
<span class="pill pill-live"><span class="live-dot"></span>Running</span>
<span class="pill pill-warn">Awaiting review</span>

<!-- Compact, on a card -->
<span class="pill pill-warn h-6 gap-1.5 px-2 text-xs">Awaiting review</span>
<span class="pill pill-alert h-6 px-2.5 text-xs" title="Survey limits: altitude 8–15 m, speed 4–5 kn, heading change 5°">Over limit</span>
```

## Rules

- A pill always has words; colour is never the only signal.
- The live dot pulses a beacon ring every 2.4s; with reduced motion it stays still.
- In light mode the dot inside `pill-live` is `color-ok-mark` (`#16A34A`), brighter than the text (it is a mark, not text).

Contrast: in light mode `pill-live` and `pill-warn` text on their own tint over white are 4.39:1 and 4.38:1, just under 4.5:1. Those are the source values, kept and flagged; the other pills pass in both modes.
