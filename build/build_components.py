"""Writes project/components/<Comp>/README.md and preview.html for the SeabedAI design system.
Markup and icons follow the platform prototype pages. Edit the components here, then run build.py."""
import shutil, pathlib, sys, textwrap

ROOT = pathlib.Path(__file__).resolve().parent / "source" / "components"

def icon(body, sw="2", fill=False, cls=""):
    c = f' class="{cls}"' if cls else ""
    if fill:
        return f'<svg{c} viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{body}</svg>'
    return (f'<svg{c} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{body}</svg>')

COPY = icon('<rect width="14" height="14" x="8" y="8" rx="2" ry="2"/><path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"/>')
EYE = icon('<path d="M2.062 12.348a1 1 0 0 1 0-.696 10.75 10.75 0 0 1 19.876 0 1 1 0 0 1 0 .696 10.75 10.75 0 0 1-19.876 0"/><circle cx="12" cy="12" r="3"/>')
PLAY = icon('<path d="M8 5.5v13a1 1 0 0 0 1.5.86l11-6.5a1 1 0 0 0 0-1.72l-11-6.5A1 1 0 0 0 8 5.5Z"/>', fill=True)
SUN = icon('<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/>')
MOON = icon('<path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/>')
CHEVRON = icon('<path d="m6 9 6 6 6-6"/>', cls="chevron")
LOGOUT = icon('<path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4M16 17l5-5-5-5M21 12H9"/>')
INFO = icon('<path d="M12 16v-4M12 8h.01"/><circle cx="12" cy="12" r="10"/>')
TICK = icon('<path d="M20 6 9 17l-5-5"/>')
ALERT = icon('<circle cx="12" cy="12" r="10"/><path d="M12 8v4M12 16h.01"/>')

# The previews use the icons the way platform's pages do: sized with utilities
def sized(svg, cls): return svg.replace("<svg ", f'<svg class="{cls}" ', 1)
COPY4, EYE4, SUN4, MOON4, LOGOUT4 = (sized(x, "size-4") for x in (COPY, EYE, SUN, MOON, LOGOUT))
PLAY5 = sized(PLAY, "size-5")
ALERT4 = sized(ALERT, "size-4 shrink-0")
CHEVRON_UI = CHEVRON.replace('class="chevron"', 'class="chevron size-4 shrink-0 text-ice/50 transition-transform"')

def page(group, height, title, body, script=""):
    s = f"<script>\n{textwrap.dedent(script).strip()}\n</script>\n" if script else ""
    return (f'<!-- @dsCard group="{group}" height={height} -->\n<!doctype html>\n<html lang="en">\n'
            f'<head><meta charset="utf-8"><title>{title} — preview</title></head>\n<body>\n'
            f'{textwrap.dedent(body).strip()}\n{s}</body>\n</html>\n')

C = {}

# ── Button ──────────────────────────────────────────────────────────────────
C["Button"] = (page("Actions", 196, "Button", f"""
<div class="ds-stage ds-col">
  <div class="ds-row">
    <button type="button" class="btn btn-primary btn-lg">{PLAY5}Run detection</button>
    <button type="button" class="btn btn-primary">Approve target</button>
    <button type="button" class="btn btn-secondary">Keep survey</button>
    <button type="button" class="btn btn-ghost">Cancel</button>
    <button type="button" class="btn btn-danger">Delete survey</button>
  </div>
  <div class="ds-row">
    <button type="button" class="btn btn-secondary btn-sm">Fit</button>
    <button type="button" class="btn btn-ghost btn-sm aria-pressed:bg-ice/10 aria-pressed:text-ice" aria-pressed="true">Targets</button>
    <button type="button" class="btn btn-ghost btn-sm btn-icon" aria-label="Copy survey ID" data-tip="Copy survey ID">{COPY4}</button>
    <button type="button" class="btn btn-ghost btn-sm btn-icon" aria-label="Show API key" data-tip="Show key">{EYE4}</button>
    <button type="button" class="btn btn-primary" disabled>Export targets</button>
  </div>
</div>
"""), """# Button

Buttons start, confirm and cancel things; `.btn` plus one colour variant and, if needed, a size.

## When to use

- **`btn-primary`** (Sea Blue, white label): the one action the view is for. One per view.
- **`btn-secondary`**: the other choices beside it, and the safe choice in a confirmation ("Keep survey").
- **`btn-ghost`**: quiet actions in toolbars, panels and value boxes (Copy, Show, Cancel).
- **`btn-danger`**: actions that delete or withdraw something ("Delete survey"). Always behind a confirmation dialog.
- Sizes: default 40px (`size-control`); `btn-sm` 32px for dense toolbars; `btn-lg` 48px only for the main action of an empty state. `btn-icon` makes it square.

## Markup

```html
<button type="button" class="btn btn-primary btn-lg">
  <svg class="size-5" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">…</svg>
  Run detection
</button>
<button type="button" class="btn btn-secondary">Keep survey</button>
<button type="button" class="btn btn-danger">Delete survey</button>

<!-- Icon only: aria-label and a tooltip with the same words -->
<button type="button" class="btn btn-ghost btn-sm btn-icon" aria-label="Copy survey ID" data-tip="Copy survey ID">
  <svg class="size-4" …>…</svg>
</button>
```

## The consumer provides

A verb-first label in sentence case, an optional 16px icon (20px in `btn-lg`) before it, and `type="button"` unless it submits a form. Icon-only buttons need `aria-label` and `data-tip`. Toggle-style ghost buttons use `aria-pressed`; add `aria-pressed:bg-ice/10 aria-pressed:text-ice` for the pressed look, as AIROV and Smart GeoRisk do.

## States

Hover raises the fill one step; primary goes to `#0A78F2`, pressed `#0560C9`. Keyboard focus: 2px `color-electric` outline, 2px offset. Disabled: 50% opacity, not-allowed cursor, no tooltip.

## Don't

- Don't put two primary buttons in one view, or a primary button inside a dialog that destroys something (use `btn-danger`).
- Don't use `btn-danger` as a red "primary": it is for stop and delete only.

Contrast: the white label on `#0A78F2` (hover) is 4.22:1, just under 4.5:1. That is the source value, kept; the resting state is 4.98:1.
""")

# ── Panel ───────────────────────────────────────────────────────────────────
C["Panel"] = (page("Surfaces", 236, "Panel", """
<div class="ds-stage ds-col">
  <ol class="grid gap-3 sm:grid-cols-2" aria-label="How a survey is read">
    <li class="panel p-5">
      <span class="grid size-8 place-items-center rounded-full border border-electric/40 font-mono text-sm text-electric">1</span>
      <h2 class="mt-4 text-base font-semibold">Bring in the survey data</h2>
      <p class="mt-1 text-sm leading-relaxed text-ice/60">Add multibeam, side-scan and sub-bottom files: XTF, GSF, SEG-Y.</p>
    </li>
    <li class="panel p-5">
      <span class="grid size-8 place-items-center rounded-full border border-electric/40 font-mono text-sm text-electric">2</span>
      <h2 class="mt-4 text-base font-semibold">Run the detection models</h2>
      <p class="mt-1 text-sm leading-relaxed text-ice/60">Every candidate carries its evidence and a confidence.</p>
    </li>
  </ol>
  <dl class="grid grid-cols-2 gap-3 sm:grid-cols-4">
    <div class="panel px-4 py-3"><dt class="eyebrow-stat">Targets</dt><dd class="mt-1 font-mono text-lg text-electric light:text-signature">128</dd></div>
    <div class="panel px-4 py-3"><dt class="eyebrow-stat">To review</dt><dd class="mt-1 font-mono text-lg text-electric light:text-signature">31</dd></div>
    <div class="panel px-4 py-3"><dt class="eyebrow-stat">Approved</dt><dd class="mt-1 font-mono text-lg text-electric light:text-signature">89</dd></div>
    <div class="panel px-4 py-3"><dt class="eyebrow-stat">Survey area</dt><dd class="mt-1 font-mono text-lg text-electric light:text-signature">18.4 km²</dd></div>
  </dl>
</div>
"""), """# Panel

The basic container: a `color-trench` card with a 7% `color-ice` hairline and `radius-2xl` corners.

## When to use

Group one topic on a page: a step, a settings block, a survey's details. On the dashboard, use **Card**. Panels sit on `color-abyss`. Don't nest panels; inside a panel, separate parts with a 1px `color-ice` 7–8% rule.

## Markup

```html
<section class="panel p-5">
  <h2 class="panel-title">Run the detection models</h2>
  <p class="mt-1 text-sm leading-relaxed text-ice/60">Every candidate carries its evidence and a confidence.</p>
</section>

<!-- Stat tiles: a small label (.eyebrow-stat) over a value in the logo colours -->
<dl class="grid grid-cols-2 gap-3 sm:grid-cols-4">
  <div class="panel px-4 py-3">
    <dt class="eyebrow-stat">Targets</dt>
    <dd class="mt-1 font-mono text-lg text-electric light:text-signature">128</dd>
  </div>
</dl>
```

## The consumer provides

Padding (`p-5`, 20px, is standard; `p-4` in tight side panels), a `.panel-title` heading (16px, 600) and the content. Secondary text inside is `color-ice` at 60–65%.

## Modes

Dark: border only, no shadow. Light: a 10% border and the faint `shadow-panel`.
""")

# ── Field ───────────────────────────────────────────────────────────────────
C["Field"] = (page("Forms", 268, "Field", f"""
<div class="ds-stage grid items-start gap-6 sm:grid-cols-2">
  <div>
    <label class="field-label" for="op">Survey name</label>
    <input id="op" class="field mt-1.5" placeholder="e.g. Block 4C route survey" value="Block 4C route survey">
    <p class="mt-2 text-sm text-ice/50">Shown on reports and in the audit trail.</p>
  </div>
  <div>
    <label class="field-label" for="op2">Survey name</label>
    <input id="op2" class="field mt-1.5" aria-invalid="true" aria-describedby="op2-error" placeholder="e.g. Block 4C route survey">
    <p id="op2-error" class="mt-2 flex items-center gap-1.5 text-sm text-alert" role="alert">{ALERT4}<span>Enter a survey name to continue.</span></p>
  </div>
  <div>
    <label class="field-label" for="q">Search surveys</label>
    <input id="q" type="search" class="field mt-1.5" placeholder="Field, block or target">
  </div>
</div>
"""), """# Field

A single-line text input: `.field` with a `.field-label` above it, and a hint or an error below.

## When to use

Any typed value: names, search, survey names, notes. For a value the user only reads and copies, use **ValueBox**. For on/off, use **Toggle**.

## Markup

```html
<label class="field-label" for="surveyName">Survey name</label>
<input id="surveyName" class="field mt-1.5" autocomplete="off"
       aria-describedby="surveyName-hint surveyName-error">
<p id="surveyName-hint" class="mt-2 text-sm text-ice/50">Shown on reports and in the audit trail.</p>

<!-- On error: set aria-invalid="true" on the input and show the message -->
<p id="surveyName-error" class="mt-2 flex items-center gap-1.5 text-sm text-alert" role="alert">
  <svg class="size-4 shrink-0" …>…</svg><span>Enter a survey name to continue.</span>
</p>
```

## The consumer provides

A visible label (never a placeholder alone), an `id` that ties label, hint and error together, `aria-invalid="true"` when the value is wrong, and an error message that says how to fix it ("Enter a survey name to continue.").

## States

Hover: border to 25% (light 35%). Focus: `color-electric` border plus a 4px ring at 15%. Invalid: `color-alert` border; the ring turns `color-alert` on focus. Placeholder: `color-ice` at 35% (light 55%), for examples only.

## Notes

- The login page uses a larger field: 48px tall, 16px side padding, 16px text (`h-12 px-4 text-base`).
- The hint and the error message are plain utilities, not component classes.
""")

# ── ValueBox ────────────────────────────────────────────────────────────────
C["ValueBox"] = (page("Forms", 200, "ValueBox", f"""
<div class="ds-stage ds-col max-w-[520px]">
  <div>
    <span class="field-label" id="rtmp-label">Survey ID</span>
    <div class="value-box mt-1.5">
      <span class="min-w-0 flex-1 truncate" aria-labelledby="rtmp-label">SBA-B4C-2026-0412</span>
      <button type="button" class="btn btn-ghost btn-sm btn-icon" aria-label="Copy survey ID" data-tip="Copy survey ID">{COPY4}</button>
    </div>
  </div>
  <div>
    <span class="field-label" id="key-label">API key</span>
    <div class="value-box mt-1.5">
      <span class="min-w-0 flex-1 break-all" aria-labelledby="key-label">••••••••••••••••••••••••</span>
      <button type="button" class="btn btn-ghost btn-sm btn-icon" aria-pressed="false" aria-label="Show API key" data-tip="Show key">{EYE4}</button>
      <button type="button" class="btn btn-ghost btn-sm btn-icon" aria-label="Copy API key" data-tip="Copy API key">{COPY4}</button>
    </div>
  </div>
</div>
"""), """# ValueBox

A read-only machine value in mono type, with ghost icon buttons to copy or reveal it.

## When to use

Survey and line IDs, API keys, file names, coordinates: anything the user copies into another tool, such as a GIS or a processing package. Never for editable input (use **Field**).

## Markup

```html
<span class="field-label" id="key-label">API key</span>
<div class="value-box mt-1.5">
  <span class="min-w-0 flex-1 break-all" aria-labelledby="key-label">…</span>
  <button type="button" class="btn btn-ghost btn-sm btn-icon" aria-pressed="false"
          aria-label="Show API key" data-tip="Show key">…eye icon…</button>
  <button type="button" class="btn btn-ghost btn-sm btn-icon"
          aria-label="Copy API key" data-tip="Copy API key">…copy icon…</button>
</div>
```

## The consumer provides

A label, the value, and the buttons. Secrets (API keys) are hidden by default with a Show button (`aria-pressed`). Long keys wrap with `break-all`; addresses truncate. After a copy, the icon turns into a `color-ok` tick for 1.6s and the label and tooltip say "Copied".
""")

# ── Tooltip ─────────────────────────────────────────────────────────────────
C["Tooltip"] = (page("Surfaces", 132, "Tooltip", f"""
<div class="ds-stage ds-row" style="padding-bottom:56px;justify-content:space-around">
  <button type="button" class="btn btn-ghost btn-sm btn-icon ds-tip-open" aria-label="Copy survey ID" data-tip="Copy survey ID">{COPY4}</button>
  <button type="button" class="btn btn-secondary btn-sm ds-tip-open" data-tip="Fit the mosaic to the survey area" data-tip-center>Fit</button>
</div>
"""), """# Tooltip

A short label that appears under an icon-only control on hover and keyboard focus, written in `data-tip`.

## When to use

Every icon-only button gets one, with the same words as its `aria-label`. Also for a one-line explanation of a compact control ("Auto-detect: run the models on each new line"). Never for information the user must read to finish a task.

## Markup

```html
<button type="button" class="btn btn-ghost btn-sm btn-icon"
        aria-label="Copy survey ID" data-tip="Copy survey ID">…</button>

<!-- Centred under a wide control -->
<button … data-tip="Fit the mosaic to the survey area" data-tip-center>Fit</button>
<!-- Opens upwards, for controls near the bottom edge -->
<button … data-tip="Clear log" data-tip-up>…</button>
```

## Look

`color-abyss` text on `color-ice` (light on dark, dark on light), 12px medium, `radius-md`, `shadow-tip`. It opens below the control, aligned to its right edge, 6px away. A disabled control shows no tooltip, and a tap on a touch screen doesn't open one, so it never stays hanging.
""")

# ── Pill ────────────────────────────────────────────────────────────────────
C["Pill"] = (page("Status", 196, "Pill", """
<div class="ds-stage ds-col">
  <div class="ds-row">
    <span class="pill pill-live"><span class="live-dot"></span>Running</span>
    <span class="pill pill-idle">Not run yet</span>
    <span class="pill pill-warn">Awaiting review</span>
    <span class="pill pill-info">In review</span>
    <span class="pill pill-alert">Ingest failed</span>
  </div>
  <div class="ds-row">
    <span class="pill pill-live"><span class="live-dot"></span>2 running</span>
    <span class="pill pill-idle">No runs in progress</span>
    <span class="pill pill-live h-6 px-2.5 text-xs">Within limits</span>
    <span class="pill pill-warn h-6 px-2.5 text-xs">Near limit</span>
    <span class="pill pill-alert h-6 px-2.5 text-xs">Over limit</span>
  </div>
</div>
"""), """# Pill

A status label: one or two words on a 10% tint of the status colour, with a 30% border. `.live-dot` adds a pulsing dot.

## When to use

- **`pill-live`** (`color-ok`): done, approved, healthy, running. Add a `.live-dot` while something is running.
- **`pill-info`** (`color-info`): information or in review ("In review").
- **`pill-idle`**: nothing happening yet ("Not run yet").
- **`pill-warn`** (`color-warn`): needs attention or waiting ("Awaiting review").
- **`pill-alert`** (`color-alert`): blocked, missing or failed ("Ingest failed").
- Status pills use only the system colours (`color-ok`, `color-warn`, `color-alert`, `color-info`), never a brand colour.

## In the product

- **Released** beside a layer in the dashboard's **Layers** card (`pill-live pill-sm`). The project's own status is not a pill: it is the line under its name (see **Project menu**).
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
""")

# ── NavLink ─────────────────────────────────────────────────────────────────
C["NavLink"] = (page("Navigation", 104, "NavLink", f"""
<header class="flex h-16 items-center gap-3 border-b border-ice/[0.07] bg-abyss/85 px-4 backdrop-blur-md sm:gap-6 lg:px-6">
  <nav aria-label="Main" class="flex gap-1 self-stretch">
    <a href="#" class="nav-link">Surveys</a>
    <a href="#" class="nav-link" aria-current="page">Targets</a>
    <a href="#" class="nav-link">Models</a>
  </nav>
</header>
"""), """# NavLink

The main navigation in the app header: full-height links, the current page in full-strength text with a 2px underline on the header's bottom edge.

## When to use

SeabedAI is one screen, the dashboard, and has no navigation, so nothing uses this yet. It is here for the day there are more pages, and it is the same as AIROV's and Smart GeoRisk's: only for the top-level product areas, with short labels at every width. For switching views inside a page, use **Tab**.

## Markup

```html
<header class="sticky top-0 z-40 flex h-16 items-center gap-3 border-b border-ice/[0.07] bg-abyss/85 px-4 backdrop-blur-md sm:gap-6 lg:px-6">
  <!-- logo -->
  <nav aria-label="Main" class="flex gap-1 self-stretch">
    <a href="/surveys" class="nav-link">Surveys</a>
    <a href="/targets" class="nav-link" aria-current="page">Targets</a>
    <a href="/models" class="nav-link">Models</a>
  </nav>
</header>
```

## The consumer provides

The header (64px, `size-header`), and `aria-current="page"` on the current link. Most routers can set it for you: React Router `NavLink` and Vue Router `RouterLink` add it on their own, and Angular's `routerLinkActive` does with `ariaCurrentWhenActive="page"`. In SvelteKit, Astro or plain HTML, set it from the current URL.

## Look

16px medium, `color-ice` at 60% (light 72%). Hover: full text and a 20% underline. Current: full text, underline `color-electric` (dark) or `color-sea` (light). Focus outline sits inside the link.
""")

# ── Tab ─────────────────────────────────────────────────────────────────────
C["Tab"] = (page("Navigation", 92, "Tab", """
<div class="ds-stage">
  <div role="tablist" aria-label="Target" class="flex gap-5 border-b border-ice/[0.07] px-4">
    <button type="button" role="tab" class="tab" aria-selected="false">Sonar <span class="rounded-full bg-ice/10 px-1.5 font-mono text-[0.6875rem]">3</span></button>
    <button type="button" role="tab" class="tab" aria-selected="false">Mosaic</button>
    <button type="button" role="tab" class="tab" aria-selected="true">Audit trail <span class="rounded-full bg-ice/10 px-1.5 font-mono text-[0.6875rem]">14</span></button>
  </div>
</div>
""", script="""
document.querySelectorAll('[role=tab]').forEach(function (t) {
  t.addEventListener('click', function () {
    document.querySelectorAll('[role=tab]').forEach(function (o) { o.setAttribute('aria-selected', String(o === t)); });
  });
});
"""), """# Tab

Switches between views of one panel: a row of text tabs on a hairline, the selected tab underlined.

## When to use

Views of the same thing: a target's Sonar, Mosaic and Audit trail. Not for page navigation (use **NavLink**).

## Markup

```html
<div role="tablist" aria-label="Target" class="flex gap-5 border-b border-ice/[0.07] px-4">
  <button type="button" role="tab" class="tab" aria-selected="false" aria-controls="target-sonar">Sonar</button>
  <button type="button" role="tab" class="tab" aria-selected="true" aria-controls="target-audit">
    Audit trail <span class="rounded-full bg-ice/10 px-1.5 font-mono text-[0.6875rem]">14</span>
  </button>
</div>
<div id="target-audit" role="tabpanel">…</div>
```

## The consumer provides

`role="tablist"` with an `aria-label`, `aria-selected` on each tab, the panels, and arrow-key movement between tabs. A count goes in a mono 11px chip after the label.

## Look

14px medium, `color-ice` at 55% (light 68%); hover and selected at full strength. The selected underline is 2px, `color-electric` in dark mode and `color-sea` in light, sitting on the list's bottom hairline.
""")

# ── Toggle ──────────────────────────────────────────────────────────────────
C["Toggle"] = (page("Actions", 92, "Toggle", """
<div class="ds-stage ds-row" style="gap:24px">
  <button type="button" role="switch" aria-checked="false" aria-label="AI suggestions" class="toggle"><span aria-hidden="true" class="toggle-knob"></span><span class="toggle-off" aria-hidden="true">Off</span><span class="toggle-on" aria-hidden="true">On</span></button>
  <button type="button" role="switch" aria-checked="true" aria-label="AI suggestions" class="toggle"><span aria-hidden="true" class="toggle-knob"></span><span class="toggle-off" aria-hidden="true">Off</span><span class="toggle-on" aria-hidden="true">On</span></button>
  <button type="button" role="switch" aria-checked="true" aria-label="Auto-detect" class="toggle" data-tip="Auto-detect: run the models on each new line" data-tip-center><span aria-hidden="true" class="toggle-knob"></span>Auto</button>
</div>
""", script="""
document.querySelectorAll('.toggle').forEach(function (t) {
  t.addEventListener('click', function () { t.setAttribute('aria-checked', String(t.getAttribute('aria-checked') !== 'true')); });
});
"""), """# Toggle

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
""")

# ── ModeSwitch ──────────────────────────────────────────────────────────────
C["ModeSwitch"] = (page("Actions", 88, "ModeSwitch", f"""
<div class="ds-stage ds-row">
  <div class="mode-switch" role="group" aria-label="Colour mode">
    <button type="button" data-set-mode="light" aria-pressed="false" aria-label="Light mode">{SUN4}</button>
    <button type="button" data-set-mode="dark" aria-pressed="true" aria-label="Dark mode">{MOON4}</button>
  </div>
</div>
""", script="""
var b = document.querySelectorAll('[data-set-mode]');
b.forEach(function (x) {
  x.addEventListener('click', function () { b.forEach(function (o) { o.setAttribute('aria-pressed', String(o === x)); }); });
});
"""), """# ModeSwitch

The light/dark switch: two round icon buttons in a pill, the current mode pressed.

## When to use

In the app header (and at the top of the login panel). One per screen area; any number of switches stay in step.

## Markup

```html
<div class="mode-switch mode-switch-compact" role="group" aria-label="Colour mode">
  <button type="button" data-set-mode="light" aria-pressed="false" aria-label="Light mode" data-tip="Light mode">…sun…</button>
  <button type="button" data-set-mode="dark" aria-pressed="true" aria-label="Dark mode" data-tip="Dark mode">…moon…</button>
</div>
```

## The consumer provides

Nothing else: `js/color-mode.js` runs every switch on the page. It sets `data-color-mode` on `<html>`, saves the choice, takes it along with every link, updates `aria-pressed` on every switch and the `theme-color` meta. On a SeabedAI page (`data-own-mode` on `<html>`) the choice is SeabedAI's own, apart from the ASH website's; on the login page it holds in that tab. See **Dark and light mode**.

## Look

Dark: the pressed button gets a 10% `color-ice` fill. Light: the pressed button is `color-sea` with a white icon. `mode-switch-compact` (header on phones, under 640px) hides the pressed button, leaving one button for the other mode.
""")

# ── ProfileDropdown: the account button and the menu it opens (platform's app-user-menu) ──
C["ProfileDropdown"] = (page("Navigation", 300, "Profile dropdown", f"""
<div class="ds-stage">
  <div class="ml-auto w-64">
    <div class="flex justify-end">
      <button type="button" class="user-chip" aria-haspopup="menu" aria-expanded="true" aria-controls="pd-menu">
        <span class="grid size-7 shrink-0 place-items-center rounded-full bg-sea text-xs font-semibold text-white" aria-hidden="true">AR</span>
        <span class="person max-w-32 truncate text-sm font-medium">Aisha Rahman</span>
        {CHEVRON_UI}
      </button>
    </div>
    <div id="pd-menu" class="menu mt-2 w-64" role="menu" aria-label="Account">
      <div class="flex items-center gap-3 px-4 py-3.5">
        <span class="grid size-9 shrink-0 place-items-center rounded-full bg-sea text-[0.6875rem] font-semibold text-white" aria-hidden="true">AR</span>
        <div class="min-w-0"><p class="person truncate text-sm font-semibold">Aisha Rahman</p><p class="text-xs text-ice/55">Signed in</p></div>
      </div>
      <div class="h-px bg-ice/[0.08]" role="separator"></div>
      <div class="p-1.5">
        <button type="button" role="menuitem" class="menu-item">{LOGOUT4}Sign out</button>
      </div>
    </div>
  </div>
</div>
"""), """# ProfileDropdown

The account button at the right of the app header, and the menu it opens with who is signed in and Sign out. The button shows an initials avatar, the user's name and a chevron. The menu (`role="menu"`) sits on `color-hull` with `radius-xl` and `shadow-menu`, and fades and drops 4px into place in 150ms.

## Markup

```html
<div class="relative">
  <button type="button" class="user-chip" aria-haspopup="menu" aria-expanded="false" aria-controls="user-menu">
    <span class="grid size-7 place-items-center rounded-full bg-sea text-xs font-semibold text-white" aria-hidden="true">AR</span>
    <span class="person hidden max-w-40 truncate text-sm font-medium sm:block">Aisha Rahman</span>
    <span class="sr-only sm:hidden">Account menu</span>
    <svg class="chevron hidden size-4 text-ice/50 sm:block" …>…</svg>
  </button>
  <div id="user-menu" class="menu absolute top-full right-0 z-50 mt-2 w-64" role="menu" aria-label="Account" tabindex="-1" hidden>
    <div class="flex items-center gap-3 px-4 py-3.5">
      <span class="grid size-9 shrink-0 place-items-center rounded-full bg-sea text-[0.6875rem] font-semibold text-white" aria-hidden="true">AR</span>
      <div class="min-w-0"><p class="person truncate text-sm font-semibold">Aisha Rahman</p><p class="text-xs text-ice/55">Signed in</p></div>
    </div>
    <div class="h-px bg-ice/[0.08]" role="separator"></div>
    <div class="p-1.5">
      <button type="button" role="menuitem" class="menu-item"><svg class="size-4" …>…</svg>Sign out</button>
    </div>
  </div>
</div>
```

## The consumer provides

The user's initials and name; `aria-expanded` on the button kept in step with the menu; and keyboard behaviour: arrow keys move between items, Escape and an outside click close the menu and return focus to the button. Any headless menu does this for you: Radix or Headless UI (React), Headless UI (Vue), Angular CDK Menu, or a few lines of plain JavaScript.

## Responsive

The button is the same height as the mode switch (34px). Under 640px only the avatar shows; the name is in the menu. The chevron turns 180° while the menu is open.

## Menu items

`.menu-item`: 14px medium, `color-ice` at 80% (light 85%), a 16px icon first, 6% fill on hover, 8% on keyboard focus. Keep the menu to a handful of items.

## Other dropdowns

The same `.menu` and `.menu-item` classes make SeabedAI's other dropdowns: the **Project menu** and the **View menu**. For a choice inside one, use `role="menuitemradio"` (one of several) or `role="menuitemcheckbox"` (any number, as in *View*, with a `.tick` box that takes `is-on`) with `aria-checked`, and show one of several with a tick that is only visible when checked:

```html
<button type="button" role="menuitemradio" aria-checked="true" class="menu-item">
  <svg class="size-4 shrink-0 text-electric light:text-sea" …>…tick…</svg>
  <span class="truncate">Side-scan mosaic</span>
</button>
<button type="button" role="menuitemradio" aria-checked="false" class="menu-item">
  <svg class="invisible size-4 shrink-0 text-electric light:text-sea" …>…tick…</svg>
  <span class="truncate">Bathymetry</span>
</button>
```
""")

# ── Dialog ──────────────────────────────────────────────────────────────────
C["Dialog"] = (page("Surfaces", 300, "Dialog", """
<div class="grid min-h-[300px] place-items-center p-6 ds-backdrop">
  <div class="dialog" role="dialog" aria-labelledby="end-title">
    <form method="dialog" class="p-6">
      <h2 id="end-title" class="text-lg font-semibold">Delete this survey?</h2>
      <p class="mt-2 text-sm leading-relaxed text-ice/65">Its targets, reviews and audit trail go for everyone on the project. The data files you brought in stay in the data store.</p>
      <div class="mt-6 flex flex-col-reverse gap-3 sm:flex-row sm:justify-end">
        <button value="cancel" class="btn btn-secondary">Keep survey</button>
        <button value="end" class="btn btn-danger">Delete survey</button>
      </div>
    </form>
  </div>
</div>
"""), """# Dialog

A modal on `color-trench` (`radius-2xl`, `shadow-dialog`, up to 32rem wide) over a dimmed, blurred page.

## When to use

Confirm something that can't be undone ("Delete this survey?"), or a short focused task (Reject a target with a note). Not for messages that need no decision (use **Toast**).

## Markup

```html
<dialog class="dialog" aria-labelledby="end-title">
  <form method="dialog" class="p-6">
    <h2 id="end-title" class="text-lg font-semibold">Delete this survey?</h2>
    <p class="mt-2 text-sm leading-relaxed text-ice/65">Its targets, reviews and audit trail go for everyone on the project. The data files you brought in stay in the data store.</p>
    <div class="mt-6 flex flex-col-reverse gap-3 sm:flex-row sm:justify-end">
      <button value="cancel" class="btn btn-secondary" autofocus>Keep survey</button>
      <button value="end" class="btn btn-danger">Delete survey</button>
    </div>
  </form>
</dialog>
```

## The consumer provides

Opening it with `showModal()`, a question as the title, the consequence in the body, and two buttons: the safe choice first in the code (it gets `autofocus`, and sits on the left on wide screens, at the bottom on phones), the action last. The native `<dialog>` works in every framework; a framework dialog (Radix, Headless UI, Angular CDK) is fine too.

## Backdrop

`color-abyss` at 72% with a 4px blur; light mode navy at 32%.
""")

# ── Toast ───────────────────────────────────────────────────────────────────
C["Toast"] = (page("Status", 228, "Toast", f"""
<div class="ds-stage ds-col" style="align-items:center">
  <div class="flex max-w-md items-start gap-3 rounded-xl border border-ice/10 bg-hull/95 px-4 py-3 text-sm text-ice shadow-2xl shadow-shade/40 backdrop-blur" role="status">{sized(TICK, 'mt-px size-4 shrink-0 text-ok')}<span>Target approved</span></div>
  <div class="flex max-w-md items-start gap-3 rounded-xl border border-ice/10 bg-hull/95 px-4 py-3 text-sm text-ice shadow-2xl shadow-shade/40 backdrop-blur" role="status">{sized(INFO, 'mt-px size-4 shrink-0 text-info')}<span>Detection finished: 128 targets found on line 7.</span></div>
  <div class="flex max-w-md items-start gap-3 rounded-xl border border-ice/10 bg-hull/95 px-4 py-3 text-sm text-ice shadow-2xl shadow-shade/40 backdrop-blur" role="status">{sized(ALERT, 'mt-px size-4 shrink-0 text-alert')}<span>Can't read SSS_L07.xtf</span></div>
</div>
"""), """# Toast

A short message that confirms something happened, at the bottom centre of the screen; it leaves by itself after 3.6s.

## When to use

Results of the user's own actions ("Target approved"), and background events worth a glance. Never for errors that need a decision (use **Dialog**) or that belong to a field (use the field's error).

## Tones

`toast-info` (`color-info` icon), `toast-success` (`color-ok` tick), `toast-alert` (`color-alert` icon). The text stays `color-ice`; only the icon carries the tone.

## Markup

```html
<div class="pointer-events-none fixed inset-x-4 bottom-6 z-[100] flex flex-col items-center gap-2" role="status" aria-live="polite">
  <div class="flex max-w-md items-start gap-3 rounded-xl border border-ice/10 bg-hull/95 px-4 py-3 text-sm text-ice shadow-2xl shadow-shade/40 backdrop-blur">
    <svg class="mt-px size-4 shrink-0 text-ok" …>…</svg><span>Target approved</span>
  </div>
</div>
```

## The consumer provides

One outlet per page (`role="status"`, `aria-live="polite"`) and a `toast(message, { tone, duration })` call: a small toast helper or service in whatever framework you use. Toasts rise 8px and fade in over 300ms.

Toasts are built from utilities only; there is no component class.
""")

# ── Switch (compact on/off for lists of settings, e.g. Map layers) ──
C["Switch"] = (page("Actions", 330, "Switch", """
<div class="ds-stage" style="max-width:340px">
  <div class="rounded-2xl border border-ice/10 bg-abyss/85 px-2 pt-1 pb-2">
    <p class="group-label px-2 pt-2 pb-1">Seabed</p>
    <div class="flex cursor-pointer items-center gap-3 rounded-lg px-2 py-2 hover:bg-ice/[0.04]" data-row data-key="key-wind">
      <button type="button" role="switch" aria-checked="true" class="switch" aria-labelledby="sw-wind" aria-describedby="sw-wind-hint"></button>
      <span class="min-w-0 flex-1 leading-tight"><span id="sw-wind" class="block truncate text-sm font-medium">Bathymetry</span><span id="sw-wind-hint" class="mt-0.5 block truncate text-xs text-ice/50">MBES grid, 1 m · 2026</span></span>
    </div>
    <div id="key-wind" class="mb-2 ml-[1.375rem] border-l border-ice/10 py-1 pr-2 pl-3" aria-label="Depth key">
      <span class="block h-1.5 rounded-full" style="background:linear-gradient(90deg, rgba(0,204,255,1), rgba(2,107,227,1), rgba(0,51,143,1))"></span>
      <span class="mt-1 flex justify-between font-mono text-[0.6875rem] text-ice/55"><span>−68 m</span><span>−85 m</span><span>−103 m</span></span>
    </div>
    <p class="group-label px-2 pt-2 pb-1">Targets</p>
    <div class="flex cursor-pointer items-center gap-3 rounded-lg px-2 py-2 hover:bg-ice/[0.04]" data-row>
      <button type="button" role="switch" aria-checked="true" class="switch" aria-labelledby="sw-ais" aria-describedby="sw-ais-hint"></button>
      <span class="min-w-0 flex-1 leading-tight"><span id="sw-ais" class="block truncate text-sm font-medium">AI detections</span><span id="sw-ais-hint" class="mt-0.5 block truncate text-xs text-ice/50">By AI · per survey</span></span>
      <span class="shrink-0 font-mono text-xs text-ice/55">128</span>
    </div>
    <div class="flex cursor-pointer items-center gap-3 rounded-lg px-2 py-2 hover:bg-ice/[0.04]" data-row>
      <button type="button" role="switch" aria-checked="false" class="switch" aria-labelledby="sw-cables" aria-describedby="sw-cables-hint"></button>
      <span class="min-w-0 flex-1 leading-tight"><span id="sw-cables" class="block truncate text-sm font-medium">Pipelines &amp; cables</span><span id="sw-cables-hint" class="mt-0.5 block truncate text-xs text-ice/50">Existing assets · client GIS</span></span>
      <span class="shrink-0 font-mono text-xs text-ice/55">13</span>
    </div>
  </div>
</div>
""", script="""
document.querySelectorAll('[data-row]').forEach(function (row) {
  row.addEventListener('click', function () {
    var s = row.querySelector('.switch');
    var on = s.getAttribute('aria-checked') !== 'true';
    s.setAttribute('aria-checked', String(on));
    if (row.dataset.key) document.getElementById(row.dataset.key).hidden = !on;
  });
});
"""), """# Switch

A compact on/off control for a list of settings: a 32 × 18 track whose knob slides right and turns the track `color-sea` when on. The row's own text names it.

## When to use

Many settings in one list, each taking effect at once. (The dashboard's **Layers** card shows and hides its layers with an eye button on each row instead: `.layer`.) For a single live process with its state written inside (AI suggestions On/Off, Auto-detect), use **Toggle**, which turns green (`color-ok`). For a choice that waits for Save, use a checkbox in a form.

## Markup

```html
<div class="flex cursor-pointer items-center gap-3 rounded-lg px-2 py-2 hover:bg-ice/[0.04]">
  <button type="button" role="switch" aria-checked="true" class="switch"
          aria-labelledby="layer-targets" aria-describedby="layer-targets-hint"></button>
  <span class="min-w-0 flex-1 leading-tight">
    <span id="layer-targets" class="block truncate text-sm font-medium">AI detections</span>
    <span id="layer-targets-hint" class="mt-0.5 block truncate text-xs text-ice/50">By AI · per survey</span>
  </span>
  <span class="shrink-0 font-mono text-xs text-ice/55">128</span>
</div>
```

Group rows under a `.group-label` (11px, uppercase, 0.12em tracking, `color-ice` at 45%). A list of layers would group them, for example *Seabed*, *Targets*, *Assets* and *Survey lines*.

The hint says what the layer shows, then where its data comes from and how often it updates, after a middle dot: *MBES grid, 1 m · 2026*. The count on the right is how many items the layer draws; leave it out for layers that are a field or a display aid (Bathymetry, Grid).

## A key under the row

A layer whose colours carry meaning shows a key under its row while it is on, indented to the row's text with a left rule (`ml-[1.375rem] border-l border-ice/10 pl-3`), and hidden while it is off:

- **A ramp** for a continuous scale: a 6px rounded bar with the scale's colours, and its stops below in 11px mono (*−68 m · −85 m · −103 m*).
- **Swatches** for bands: a 10px square per band, each with its words (for example the sediment classes under a seabed classification layer).

```html
<div class="ml-[1.375rem] border-l border-ice/10 py-1 pr-2 pl-3" aria-label="Depth key">
  <span class="block h-1.5 rounded-full" style="background:linear-gradient(90deg, #00CCFF, #026BE3, #00338F)"></span>
  <span class="mt-1 flex justify-between font-mono text-[0.6875rem] text-ice/55"><span>−68 m</span><span>−85 m</span><span>−103 m</span></span>
</div>
```

The key's colours are the ones the layer draws with in the current colour mode, so redraw it when the mode changes.

## The consumer provides

`role="switch"`, `aria-checked` kept in step, the name through `aria-labelledby` (and a hint through `aria-describedby`), and the click handler. Let the whole row toggle the switch, not only the track. Remember the choices if they should outlast the visit, and offer a way back to the defaults (a **Reset** in the panel's footer, beside a line naming the data sources).

## Look

Off: a 10% `color-ice` track with a 15% border and an 80% `color-ice` knob. On: `color-sea` track and border with a white knob; hover lightens the blue. The knob slides in 150ms (none with reduced motion). Focus shows the 2px Electric Cyan outline.
""")

# ── Progress (data ingest, detection runs) ────────────────────────────────────
C["Progress"] = (page("Status", 170, "Progress", """
<div class="ds-stage ds-col" style="max-width:420px">
  <div><div class="flex justify-between text-[0.8125rem]"><span>SSS mosaics</span><span class="font-mono text-ice/60">64%</span></div>
    <div class="progress mt-2" role="progressbar" aria-label="SSS mosaics" aria-valuemin="0" aria-valuemax="100" aria-valuenow="64"><span style="width:64%"></span></div></div>
  <div><div class="flex justify-between text-[0.8125rem]"><span>Sub-bottom profiles</span><span class="font-mono text-ice/60">Up to date</span></div>
    <div class="progress mt-2" data-tone="done" role="progressbar" aria-label="Sub-bottom profiles" aria-valuemin="0" aria-valuemax="100" aria-valuenow="100"><span style="width:100%"></span></div></div>
  <div><div class="flex justify-between text-[0.8125rem]"><span>MBES grids</span><span class="font-mono text-ice/60">Paused · 37%</span></div>
    <div class="progress mt-2" data-tone="warn" role="progressbar" aria-label="MBES grids" aria-valuemin="0" aria-valuemax="100" aria-valuenow="37"><span style="width:37%"></span></div></div>
</div>
"""), """# Progress

A 6px bar that fills to show how far something has got: survey data coming in, a detection run, a report exporting.

## Markup

```html
<div class="progress" role="progressbar" aria-label="SSS mosaics"
     aria-valuemin="0" aria-valuemax="100" aria-valuenow="64">
  <span style="width: 64%"></span>
</div>

<!-- Finished, paused or failed -->
<div class="progress" data-tone="done">…</div>
<div class="progress" data-tone="warn">…</div>
<div class="progress" data-tone="alert">…</div>
```

## Tones

| Tone | Fill | Means |
| --- | --- | --- |
| (none) | `color-electric` (dark), `color-sea` (light) | In progress |
| `done` | `color-ok-mark` | Complete, up to date |
| `warn` | `color-warn` | Paused or waiting |
| `alert` | `color-alert` | Failed |

## The consumer provides

The width of the inner `span` (0–100%), `aria-valuenow` kept in step, and an accessible name. Put the number or state in text beside the bar too, such as *Ingesting · 64%*: the bar alone isn't enough. The fill eases to its new width over 700ms (none with reduced motion).

## On the dashboard

In the **Processing progress** card the bars sit in a `.bars` list, 4px tall. The one that is running takes `is-busy`: 6px, in `color-info`, with its name in semibold. Finished ones step back.
""")

# ── Range (layer opacity, thresholds) ────────────────────────────
C["Range"] = (page("Forms", 96, "Range", """
<div class="ds-stage" style="max-width:340px">
  <label class="flex items-center gap-3 text-xs text-ice/60">
    <span class="shrink-0">Opacity</span>
    <input type="range" class="range" min="10" max="100" step="5" value="70" style="--value:66.7%" aria-label="Detections layer opacity" data-range />
    <span class="w-9 shrink-0 text-right font-mono text-ice/70" data-range-value>70%</span>
  </label>
</div>
""", script="""
var r = document.querySelector('[data-range]'), out = document.querySelector('[data-range-value]');
r.addEventListener('input', function () {
  r.style.setProperty('--value', ((r.value - r.min) / (r.max - r.min)) * 100 + '%');
  out.textContent = r.value + '%';
});
"""), """# Range

A slider for a value on a scale, such as the opacity of the layers on the dashboard's maps. To filter by how sure AI is, use **AI confidence**. A 6px track filled in `color-sea` up to the thumb, and a 16px Sea Blue thumb with a white ring.

## Markup

```html
<label class="flex items-center gap-3 text-xs text-ice/60">
  <span class="shrink-0">Opacity</span>
  <input type="range" class="range" min="10" max="100" step="5" value="70"
         style="--value: 66.7%" aria-label="Detections layer opacity" />
  <span class="w-9 shrink-0 text-right font-mono text-ice/70">70%</span>
</label>
```

## The consumer provides

`--value`, the filled share of the track, kept in step on `input`: `(value − min) / (max − min) × 100%`. Show the current value as text beside the slider, in mono. The native input gives keyboard support (arrow keys, Home, End). On a touch screen 28px of the track takes the finger; it looks as thin as before.
""")

# ══ The dashboard's components (platform's home.html, board.js and home.js) ══
MAGNET = icon('<path d="m12 15 4 4"/><path d="M2.352 10.648a1.205 1.205 0 0 0 0 1.704l2.296 2.296a1.205 1.205 0 0 0 1.704 0l6.029-6.029a1 1 0 1 1 3 3l-6.029 6.029a1.205 1.205 0 0 0 0 1.704l2.296 2.296a1.205 1.205 0 0 0 1.704 0l6.365-6.367A1 1 0 0 0 8.716 4.282z"/><path d="m5 8 4 4"/>', cls="size-4")
CHART = icon('<path d="M3 3v16a2 2 0 0 0 2 2h16"/><path d="M18 17V9"/><path d="M13 17V5"/><path d="M8 17v-3"/>', cls="size-4")
WORKFLOW = icon('<rect width="8" height="8" x="3" y="3" rx="2"/><path d="M7 11v4a2 2 0 0 0 2 2h4"/><rect width="8" height="8" x="13" y="13" rx="2"/>', cls="size-4")
SCANSEARCH = icon('<path d="M3 7V5a2 2 0 0 1 2-2h2"/><path d="M17 3h2a2 2 0 0 1 2 2v2"/><path d="M21 17v2a2 2 0 0 1-2 2h-2"/><path d="M7 21H5a2 2 0 0 1-2-2v-2"/><circle cx="12" cy="12" r="3"/><path d="m16 16-1.9-1.9"/>', cls="size-4")
EXPAND = icon('<path d="M15 3h6v6"/><path d="m21 3-7 7"/><path d="m3 21 7-7"/><path d="M9 21H3v-6"/>', cls="size-4")
CLOSE = icon('<path d="M18 6 6 18"/><path d="m6 6 12 12"/>', cls="size-4")
PIN = '<path d="M18 8c0 3.613-3.869 7.429-5.393 8.795a1 1 0 0 1-1.214 0C9.87 15.429 6 11.613 6 8a6 6 0 0 1 12 0"/><path d="M4.474 15h-.197a1 1 0 0 0-.969.753l-1.097 4.35a1.5 1.5 0 0 0 1.444 1.898L20.344 22a1.5 1.5 0 0 0 1.446-1.897l-1.098-4.35a1 1 0 0 0-.969-.753h-.197"/><circle cx="12" cy="8" r="2"/>'
PINPLUS = '<path d="M19.914 11.105A7 7 0 0 0 20 10a8 8 0 0 0-16 0c0 4.993 5.539 10.193 7.399 11.799a1 1 0 0 0 1.202 0 32 32 0 0 0 .824-.738"/><circle cx="12" cy="10" r="3"/><path d="M16 18h6"/><path d="M19 15v6"/>'
PLAYLINE = '<path d="M5 5a2 2 0 0 1 3.008-1.728l11.997 6.998a2 2 0 0 1 .003 3.458l-12 7A2 2 0 0 1 5 19z"/>'
WARN35 = icon('<path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3"/><path d="M12 9v4"/><path d="M12 17h.01"/>', cls="size-3.5")
SPARK35 = icon('<path d="M11.017 2.814a1 1 0 0 1 1.966 0l1.051 5.558a2 2 0 0 0 1.594 1.594l5.558 1.051a1 1 0 0 1 0 1.966l-5.558 1.051a2 2 0 0 0-1.594 1.594l-1.051 5.558a1 1 0 0 1-1.966 0l-1.051-5.558a2 2 0 0 0-1.594-1.594l-5.558-1.051a1 1 0 0 1 0-1.966l5.558-1.051a2 2 0 0 0 1.594-1.594z"/><path d="M20 2v4"/><path d="M22 4h-4"/><circle cx="4" cy="20" r="2"/>', cls="size-3.5")
MAPPIN3 = icon('<path d="M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/>', cls="size-3")
TICK25 = icon('<path d="M20 6 9 17l-5-5"/>', sw="3.5", cls="size-2.5")
def card_head(ico, title, tag="", count=""):
    acts = "".join(f'<button type="button" class="card-act" aria-label="{a} {title}" data-tip="{a}">{i}</button>' for a, i in (("Expand", EXPAND), ("Hide", CLOSE)))
    return (f'<header class="card-head"><span class="card-icon">{ico}</span><h2 class="card-title">{title}</h2>'
            + (f'<span class="card-tag">{tag}</span>' if tag else "") + (f'<span class="count">{count}</span>' if count else "")
            + f'<span class="card-acts">{acts}</span></header>')

# ── Card ────────────────────────────────────────────────────────────────────
C["Card"] = (page("Dashboard", 380, "Card", f"""
<div class="ds-stage grid gap-3 sm:grid-cols-2">
  <section class="card relative h-80" data-card="prog" aria-label="Processing progress">
    {card_head(CHART, "Processing progress")}
    <div class="card-body"><div class="card-fill">
      <div><p class="big-figure"><span>95</span><span class="big-unit">%</span></p><p class="big-note">About 25 s left</p></div>
      <ul class="bars">
        <li><p><span>Side-scan</span><span class="bar-value">7 of 7 lines</span></p><div class="progress" data-tone="done"><span style="width:100%"></span></div></li>
        <li class="is-busy"><p><span>Sub-bottom</span><span class="bar-value">9 of 12 lines</span></p><div class="progress"><span style="width:81%"></span></div></li>
        <li><p><span>Magnetometer</span><span class="bar-value">6 of 6 lines</span></p><div class="progress" data-tone="done"><span style="width:100%"></span></div></li>
      </ul>
    </div></div>
  </section>
  <section class="card relative h-80 is-empty" aria-label="Processes">
    {card_head(WORKFLOW, "Processes")}
    <div class="card-body"></div>
    <div class="card-empty is-lead"><div class="card-empty-in">
      <span class="empty-icon">{icon(PINPLUS, cls="size-5")}</span>
      <p class="card-empty-title">Start with a project</p>
      <p class="card-empty-text">Create one, then run a process on its survey files.</p>
      <button type="button" class="btn btn-primary btn-sm mt-4">New project</button>
    </div></div>
  </section>
</div>
"""), """# Card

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
""")

# ── Segmented ───────────────────────────────────────────────────────────────
C["Segmented"] = (page("Actions", 92, "Segmented", """
<div class="ds-stage ds-row" style="gap:24px">
  <div role="menu" aria-label="View"><div class="segmented is-quiet" role="group" aria-label="Mosaic layers">
    <button type="button" role="menuitemradio" aria-checked="true">This project</button>
    <button type="button" role="menuitemradio" aria-checked="false">All released</button>
  </div></div>
  <div class="segmented is-floating" role="group" aria-label="View">
    <button type="button" aria-pressed="true">Profile</button>
    <button type="button" aria-pressed="false">Map</button>
  </div>
</div>
""", script="""
document.querySelectorAll('.segmented > button').forEach(function (b) {
  b.addEventListener('click', function () { b.parentElement.querySelectorAll('button').forEach(function (o) { o.setAttribute(o.hasAttribute('aria-checked') ? 'aria-checked' : 'aria-pressed', String(o === b)); }); });
});
"""), """# Segmented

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
""")

# ── Confidence ──────────────────────────────────────────────────────────────
C["Confidence"] = (page("Dashboard", 200, "Confidence", f"""
<div class="ds-stage" style="max-width:460px">
  <section class="card relative h-36" aria-label="Side-scan mosaic">
    {card_head(SCANSEARCH, "Side-scan mosaic", "XTF")}
    <div class="card-foot">
      <div class="foot-row"><p class="foot-name">Subsea survey</p><p class="foot-meta">7 lines<span class="foot-extra"> · 2.58 m/px · 15.4% covered</span></p></div>
      <label class="conf"><span>Contacts from <b data-conf-value>60%</b></span><span class="conf-count"><b>1,202</b> in the survey</span>
        <input type="range" class="conf-range" min="30" max="85" step="5" value="60" style="--value:54.5%" aria-label="Show contacts from this AI confidence" data-conf></label>
    </div>
  </section>
</div>
""", script="""
var r = document.querySelector('[data-conf]'), out = document.querySelector('[data-conf-value]');
r.addEventListener('input', function () {
  r.style.setProperty('--value', ((r.value - r.min) / (r.max - r.min)) * 100 + '%');
  out.textContent = r.value + '%';
});
"""), """# Confidence

How sure AI is, as one scale of blue from faint to bright. The scale is also the filter: slide it to keep only what AI is surer of.

## When to use

Under a map or a mosaic that shows what AI found. The dots on the map take their colour from the same scale, so the slider is their key too. For any other value on a scale, use **Range**.

## Markup

```html
<label class="conf">
  <span>Contacts from <b>60%</b></span>
  <span class="conf-count"><b>557</b> of 1,202</span>
  <input type="range" class="conf-range" min="30" max="85" step="5" value="60"
         style="--value: 54.5%" aria-label="Show contacts from this AI confidence">
</label>
```

## The consumer provides

`--value`, the share of the track to dim, kept in step on `input`: `(value − min) / (max − min) × 100%`; the percentage and the count in words; and `aria-valuetext` with both (*60 percent, 557 contacts*).

## The scale

| Value | Dark | Light | Means |
| --- | --- | --- | --- |
| `--map-conf-lo` | `#3E87A8` | `#6FAFD0` | The least sure |
| `--map-conf-mid` | `#16B4E0` | `#026BE3` | In between |
| `--map-conf-hi` | `#C4F3FF` | `#00246B` | The surest |

## Rules

- One hue only. Yellow to red reads as a warning, and a contact AI is unsure of is not an error.
- The number is always there too: in the label (*Boulder 92%*), the tooltip or the log. Colour is never the only signal.
- Under 75%, a contact is dashed and says *Possible* (*Possible debris 68%*); so does a traced horizon (*Possible H2 68%*).
""")

# ── ProjectMenu ─────────────────────────────────────────────────────────────
RING = '<path d="M20 1.5h10A8.5 8.5 0 0 1 38.5 10v20A8.5 8.5 0 0 1 30 38.5H10A8.5 8.5 0 0 1 1.5 30V10A8.5 8.5 0 0 1 10 1.5Z"/><path d="M20 1.5h10A8.5 8.5 0 0 1 38.5 10v20A8.5 8.5 0 0 1 30 38.5H10A8.5 8.5 0 0 1 1.5 30V10A8.5 8.5 0 0 1 10 1.5Z" pathLength="100" stroke-linecap="round"/>'
C["ProjectMenu"] = (page("Navigation", 330, "Project menu", f"""
<div class="ds-stage">
  <button type="button" class="project-chip" aria-haspopup="menu" aria-expanded="true" aria-controls="pm-menu">
    <span class="project-ring is-running" data-tone="ok" style="--done:77"><svg viewBox="0 0 40 40" fill="none" stroke-width="3" aria-hidden="true">{RING}</svg><span>{icon(PIN, cls="size-3.5")}</span></span>
    <span class="min-w-0"><span class="project-name"><span class="sr-only">Project:</span><span class="truncate">Sandakan Harbour</span>{CHEVRON_UI.replace("text-ice/50", "text-mist")}</span><span class="project-status"><b data-tone="ok">Processing sub-bottom</b> 9 of 12 lines</span></span>
  </button>
  <div id="pm-menu" class="menu mt-2 w-80" role="menu" aria-label="Project">
    <div class="p-1.5"><p class="px-2.5 pt-1.5 pb-1 text-xs font-medium text-ice/55">Projects</p>
      <div class="menu-row" role="none">
        <button type="button" role="menuitemradio" aria-checked="true" class="menu-item">{icon(PIN, cls="size-4 shrink-0 text-ice/50")}<span class="min-w-0 flex-1"><span class="block truncate text-ice">Sandakan Harbour</span><span class="block text-xs font-normal text-ice/60">Sample survey · 3 of 4 processed</span></span>{icon('<path d="M20 6 9 17l-5-5"/>', cls="menu-tick size-4 shrink-0 text-electric light:text-sea")}</button>
        <button type="button" role="menuitem" class="menu-act" aria-label="Close Sandakan Harbour" data-tip="Close project" data-tip-up>{icon('<path d="M18 6 6 18"/><path d="m6 6 12 12"/>', sw="2.5", cls="size-3")}</button>
      </div>
      <button type="button" role="menuitemradio" aria-checked="false" class="menu-item">{icon(PIN, cls="size-4 shrink-0 text-ice/50")}<span class="min-w-0 flex-1"><span class="block truncate text-ice">Harbour crossing</span><span class="block text-xs font-normal text-ice/60">0 of 4 processed</span></span></button>
    </div>
    <div class="h-px bg-ice/[0.08]" role="separator"></div>
    <div class="p-1.5"><button type="button" role="menuitem" class="menu-item">{icon(PINPLUS, cls="size-4 shrink-0 text-ice/50")}New project</button></div>
  </div>
</div>
"""), """# ProjectMenu

The project you are in is the title of the dashboard: its name, and under it what is running and how far it is. It opens the list of projects.

## When to use

Once, at the left of the dashboard's bar, where the family's other products have their navigation.

## Markup

```html
<button type="button" class="project-chip" aria-haspopup="menu" aria-expanded="false" aria-controls="projects">
  <span class="project-ring is-running" data-tone="ok" style="--done: 77">
    <svg viewBox="0 0 40 40" fill="none" stroke-width="3" aria-hidden="true">…the outline of the tile, twice: the track, and the part that is done (pathLength="100")…</svg>
    <span><svg class="size-3.5" …>…pin…</svg></span>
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
""")

# ── ViewMenu: what the board shows, with fit, reset and lock beside it ──────
SLIDERS = '<path d="M20 7h-9"/><path d="M14 17H5"/><circle cx="17" cy="17" r="3"/><circle cx="7" cy="7" r="3"/>'
FIT, RESET, LOCK = ('<path d="M8 3H5a2 2 0 0 0-2 2v3"/><path d="M21 8V5a2 2 0 0 0-2-2h-3"/><path d="M3 16v3a2 2 0 0 0 2 2h3"/><path d="M16 21h3a2 2 0 0 0 2-2v-3"/>', '<path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5"/>', '<rect width="18" height="11" x="3" y="11" rx="2" ry="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>')
SHIP = icon('<path d="M12 2v2"/><path d="M12 9.189V13"/><path d="M19 12V6a2 2 0 0 0-2-2H7a2 2 0 0 0-2 2v6"/><path d="M19.38 19A11.6 11.6 0 0 0 21 13l-8.188-3.639a2 2 0 0 0-1.624 0L3 13.001a11.6 11.6 0 0 0 2.81 7.76"/><path d="M2 20c.6.5 1.2 1 2.5 1 2.5 0 2.5-2 5-2 1.3 0 1.9.5 2.5 1s1.2 1 2.5 1c2.5 0 2.5-2 5-2 1.3 0 1.9.5 2.5 1"/>', cls="size-4")
LAYERS3 = icon('<path d="M12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83z"/><path d="M2 12a1 1 0 0 0 .58.91l8.6 3.91a2 2 0 0 0 1.65 0l8.58-3.9A1 1 0 0 0 22 12"/><path d="M2 17a1 1 0 0 0 .58.91l8.6 3.91a2 2 0 0 0 1.65 0l8.58-3.9A1 1 0 0 0 22 17"/>', cls="size-4")
DASH3 = icon('<path d="M5 12h14"/>', sw="3", cls="size-3")
TICK3 = icon('<path d="M20 6 9 17l-5-5"/>', sw="3", cls="size-3")
def view_row(ico, title, on=True):
    return f'<button type="button" role="menuitemcheckbox" aria-checked="{str(on).lower()}" class="menu-item"><span class="shrink-0 text-electric light:text-sea">{ico}</span><span class="min-w-0 flex-1 truncate">{title}</span><span class="tick{" is-on" if on else ""}">{TICK3}</span></button>'
C["ViewMenu"] = (page("Navigation", 360, "View menu", f"""
<div class="ds-stage" style="max-width:480px">
  <div class="flex items-center gap-3">
    <button type="button" class="view-button" aria-haspopup="menu" aria-expanded="true" aria-controls="vm-menu">{icon(SLIDERS, cls="size-4 text-foam")}View{CHEVRON_UI}</button>
    <div class="board-tools" role="group" aria-label="Layout">
      <button type="button" aria-label="Fit to screen" data-tip="Fit to screen" data-tip-center>{icon(FIT, cls="size-4")}</button>
      <button type="button" aria-label="Reset layout" data-tip="Reset layout" data-tip-center>{icon(RESET, cls="size-4")}</button>
      <button type="button" class="is-on" aria-label="Unlock layout" data-tip="Unlock layout" data-tip-center data-vm-lock>{icon(LOCK, cls="size-4")}</button>
    </div>
  </div>
  <div id="vm-menu" class="menu mt-2" role="menu" aria-label="View">
    <div class="flex flex-wrap items-center justify-between gap-3 py-2.5 pr-2.5 pl-4"><p class="text-sm font-semibold" id="vm-layers">Mosaic layers</p>
      <div class="segmented is-quiet" role="group" aria-labelledby="vm-layers"><button type="button" role="menuitemradio" aria-checked="true">This project</button><button type="button" role="menuitemradio" aria-checked="false">All released</button></div></div>
    <div class="h-px bg-ice/[0.08]" role="separator"></div>
    <div class="p-1.5" role="group" aria-labelledby="vm-cards">
      <div class="flex items-center justify-between"><p class="flex items-baseline gap-2 pl-2.5 text-sm font-semibold"><span id="vm-cards">Cards</span><span class="text-[0.8125rem] font-normal text-mist tabular-nums" data-vm-count>3 of 4</span></p>
        <button type="button" role="menuitemcheckbox" aria-checked="mixed" class="menu-item w-auto" data-vm-all>Select all<span class="tick is-on">{DASH3}</span></button></div>
      <div class="grid gap-x-4 sm:grid-cols-2" data-vm-list>{view_row(SHIP, "Vessel position")}{view_row(SCANSEARCH, "Side-scan mosaic")}{view_row(MAGNET, "Magnetometer")}{view_row(LAYERS3, "Layers", False)}</div>
    </div>
  </div>
</div>
""", script="""
(function () {
  var list = document.querySelector('[data-vm-list]'), rows = [].slice.call(list.children), all = document.querySelector('[data-vm-all]'), lock = document.querySelector('[data-vm-lock]');
  var dash = all.querySelector('.tick').innerHTML, tick = rows[0].querySelector('.tick').innerHTML;
  function set(row, on) { row.setAttribute('aria-checked', String(on)); row.querySelector('.tick').classList.toggle('is-on', on); }
  function sum() {
    var n = rows.filter(function (r) { return r.getAttribute('aria-checked') === 'true'; }).length, box = all.querySelector('.tick');
    document.querySelector('[data-vm-count]').textContent = n + ' of ' + rows.length;
    all.setAttribute('aria-checked', n === rows.length ? 'true' : n ? 'mixed' : 'false'); box.classList.toggle('is-on', n > 0); box.innerHTML = n === rows.length ? tick : dash;
  }
  rows.forEach(function (r) { r.addEventListener('click', function () { set(r, r.getAttribute('aria-checked') !== 'true'); sum(); }); });
  all.addEventListener('click', function () { var on = all.getAttribute('aria-checked') !== 'true'; rows.forEach(function (r) { set(r, on); }); sum(); });
  lock.addEventListener('click', function () { var on = lock.classList.toggle('is-on'), t = on ? 'Unlock layout' : 'Lock layout'; lock.setAttribute('aria-label', t); lock.dataset.tip = t; });
})();
"""), """# ViewMenu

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
""")

# ── Process ─────────────────────────────────────────────────────────────────
DONE_MARK = f'<span class="proc-state text-ok"><span class="state-mark state-done">{TICK25}</span>Done</span>'
C["Process"] = (page("Dashboard", 260, "Process row", f"""
<div class="ds-stage" style="max-width:400px">
  <ul class="overflow-hidden rounded-2xl border border-ice/10 bg-trench">
    <li class="proc"><button type="button" class="proc-main"><span class="proc-name">Side-scan mosaic</span><span class="proc-sub">7 XTF lines</span></button>{DONE_MARK}</li>
    <li class="proc is-busy"><button type="button" class="proc-main"><span class="proc-name">Sub-bottom horizons</span><span class="proc-sub">12 Coda lines</span></button><span class="proc-state is-busy"><span class="live-dot"></span><span>81%</span></span></li>
    <li class="proc"><button type="button" class="proc-main" disabled><span class="proc-name">Magnetometer residuals</span><span class="proc-sub">6 Maggy lines</span></button><span class="proc-state text-ice/60">Waiting</span></li>
    <li class="proc"><button type="button" class="proc-main" disabled><span class="proc-name">Positioning QC</span><span class="proc-sub">GNSS and INS logs</span></button><button type="button" class="btn btn-secondary btn-sm" aria-label="Run Positioning QC">{icon(PLAYLINE, cls="size-3")}Run</button></li>
  </ul>
</div>
"""), """# Process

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
""")

# ── LogEntry ────────────────────────────────────────────────────────────────
PLACE = f'<button type="button" class="link tap entry-place" aria-label="Show on map">{MAPPIN3}Map</button>'
C["LogEntry"] = (page("Dashboard", 300, "Log entry", f"""
<div class="ds-stage" style="max-width:400px">
  <ol class="overflow-hidden rounded-2xl border border-ice/10 bg-trench">
    <li class="entry" data-type="alert"><span class="entry-mark">{WARN35}</span><div class="min-w-0"><p class="entry-text"><span class="sr-only">Alert: </span>Gas hides H2 on part of L09. Check the trace there.</p><p class="entry-meta"><time>16:37</time><span>Sub-bottom</span>{PLACE}</p></div></li>
    <li class="entry" data-type="result"><span class="entry-mark">{SPARK35}</span><div class="min-w-0"><p class="entry-text">Buried channel below H1, about 8 m deep.</p><p class="entry-meta"><time>16:34</time><span>Sub-bottom</span>{PLACE}</p></div></li>
    <li class="entry" data-type="info"><span class="entry-mark"></span><div class="min-w-0"><p class="entry-text">Swell and tide removed.</p><p class="entry-meta"><time>16:27</time><span>Sub-bottom</span></p></div></li>
  </ol>
</div>
"""), """# LogEntry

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
""")

# ── MapTools ────────────────────────────────────────────────────────────────
def map_tool(label, body, extra=""): return f'<button type="button" class="map-tool" aria-label="{label}" data-tip="{label}" data-tip-left{extra}>{icon(body, cls="size-4")}</button>'
C["MapTools"] = (page("Dashboard", 220, "Map tools", f"""
<div class="ds-stage">
  <div class="chart h-44 overflow-hidden rounded-2xl">
    <div class="map-tools" role="group" aria-label="Map tools">
      {map_tool("Zoom in", '<path d="M5 12h14"/><path d="M12 5v14"/>')}
      {map_tool("Zoom out", '<path d="M5 12h14"/>')}
      {map_tool("Zoom to survey", '<path d="M3 7V5a2 2 0 0 1 2-2h2"/><path d="M17 3h2a2 2 0 0 1 2 2v2"/><path d="M21 17v2a2 2 0 0 1-2 2h-2"/><path d="M7 21H5a2 2 0 0 1-2-2v-2"/>')}
      {map_tool("Follow vessel", '<line x1="2" x2="5" y1="12" y2="12"/><line x1="19" x2="22" y1="12" y2="12"/><line x1="12" x2="12" y1="2" y2="5"/><line x1="12" x2="12" y1="19" y2="22"/><circle cx="12" cy="12" r="7"/><circle cx="12" cy="12" r="3"/>', ' aria-pressed="true"')}
    </div>
    <div class="scale-bar" aria-hidden="true"><span>1 km</span><i style="width:62px"></i></div>
  </div>
</div>
"""), """# MapTools

The few controls every map has, top right, and its scale, bottom left.

## When to use

On every chart on the dashboard (`.chart`), in the same corner and the same order: zoom in, zoom out, zoom to the survey, then follow the vessel where there is one. Anything else about the data goes in the strip under the map.

## Markup

```html
<div class="chart">
  <canvas class="chart-canvas" tabindex="0" role="application"
          aria-label="Vessel position map. Arrow keys pan, plus and minus zoom."></canvas>
  <div class="map-tools" role="group" aria-label="Map tools">
    <button type="button" class="map-tool" aria-label="Zoom in" data-tip="Zoom in" data-tip-left>…</button>
    <button type="button" class="map-tool" aria-label="Follow vessel" data-tip="Follow vessel" data-tip-left aria-pressed="true">…</button>
  </div>
  <div class="scale-bar" aria-hidden="true"><span>1 km</span><i style="width: 62px"></i></div>
</div>
```

## The consumer provides

The map itself, drawn in the `--map-*` colours (see **Colour**), with the keyboard doing what the buttons do; the scale's width for the current zoom; and `aria-pressed` on a tool that stays on.

## Look

28px buttons on `--map-ground`, so they read on any data. A tool that is on is `color-electric` on a 15% tint (light: `color-sea`). In a low card the tools lie in a row. `.scale-bar` is mono, 10.5px.

## Touch

Where the page scrolls under a map (`.board.is-long`), the canvas has `touch-action: pan-y`: one finger up or down scrolls the page, sideways it moves the map, and two fingers move and zoom it. Everywhere else, and in an expanded card, the map takes every touch.
""")

# ── Readings ────────────────────────────────────────────────────────────────
C["Readings"] = (page("Dashboard", 330, "Readings", f"""
<div class="ds-stage grid items-start gap-6 sm:grid-cols-2">
  <dl class="readings rounded-2xl border border-ice/10 bg-trench p-4">
    <div><dt>Latitude</dt><dd>5°47.162′N</dd></div><div><dt>Longitude</dt><dd>118°01.756′E</dd></div><div><dt>Speed</dt><dd>4.1 <i>kn</i></dd></div>
    <div><dt>Course</dt><dd>117.1°</dd></div><div><dt>Heading</dt><dd>117.9°</dd></div><div><dt>Depth</dt><dd>16.3 <i>m</i></dd></div>
  </dl>
  <div class="flex flex-col gap-4 rounded-2xl border border-ice/10 bg-trench p-4" data-tone="ok">
    <div class="gauge"><svg viewBox="0 0 200 112" aria-hidden="true"><path data-seg="0" d="M18.05 97.13A82 82 0 0 1 40.02 44.08"/><path data-seg="1" d="M44.08 40.02A82 82 0 0 1 97.13 18.05"/><path data-seg="2" d="M102.87 18.05A82 82 0 0 1 155.92 40.02"/><path data-seg="3" d="M159.98 44.08A82 82 0 0 1 181.95 97.13" class="is-on"/><g data-needle style="transform:rotate(161deg)"><path d="M100 100L42 100" class="needle"/><circle cx="100" cy="100" r="6" class="hub"/></g></svg>
      <p class="gauge-word">Excellent</p><p class="gauge-sub">HDOP 0.68 · 19 sats</p></div>
    <dl class="tiles"><div><dt>Fix</dt><dd>RTK</dd></div><div><dt>Accuracy</dt><dd>0.04 <i>m</i></dd></div><div><dt>Age</dt><dd>1 <i>s</i></dd></div></dl>
  </div>
</div>
"""), """# Readings

Live figures from the survey: a strip of label and value (`.readings`), a few tiles (`.tiles`), and a gauge for one overall quality (`.gauge`).

## When to use

- **`.readings`**: the facts under a map, up to six, as in **Vessel position**. As a card's strip it is also `card-foot`.
- **`.tiles`**: two or three figures that explain the big one above them.
- **`.gauge`**: one quality with a word for it, as in **Positioning quality**. Never for progress (use **Progress**).

## Markup

```html
<dl class="card-foot readings">
  <div><dt>Speed</dt><dd>4.1 <i>kn</i></dd></div>
  <div><dt>Depth</dt><dd>16.3 <i>m</i></dd></div>
</dl>

<div data-tone="ok">
  <div class="gauge">
    <svg viewBox="0 0 200 112" aria-hidden="true">…four arcs, a needle…</svg>
    <p class="gauge-word">Excellent</p>
    <p class="gauge-sub">HDOP 0.68 · 19 sats</p>
  </div>
  <dl class="tiles">
    <div><dt>Accuracy</dt><dd>0.04 <i>m</i></dd></div>
  </dl>
</div>
```

## The consumer provides

The value and its unit, the unit in `<i>` (smaller, `color-mist`). Figures are mono and tabular, so they don't jump as they change. For the gauge: `data-tone` (`ok`, `warn`, `alert`, or `off` with no signal) around it, `is-on` on the arc the needle is in, and the needle's `rotate()`.

## No signal

`is-off` on `.readings` takes the weight out of the values; the gauge gets `data-tone="off"` and says *No signal*. Show a dash (–) for a missing value, never a zero.

## Rules

The gauge's word says the quality; its colour only repeats it. The drawing is hidden from screen readers, so the word and the figures must be complete on their own.
""")

# Components that were merged into others: their old folders go
RETIRED = ["UserChip", "Menu"]   # now ProfileDropdown
for name in RETIRED:
    old = ROOT / name
    if old.is_dir():
        try: shutil.rmtree(old); print(f"components: removed {name}/ (now part of another component)")
        except OSError: print(f"NOTE  source/components/{name}/ is no longer used: delete it")
for name, (preview, readme) in C.items():
    d = ROOT / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "preview.html").write_text(preview)
    (d / "README.md").write_text(readme)
print(len(C), "components")
