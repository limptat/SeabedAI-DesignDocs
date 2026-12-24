"""Writes project/tokens.json and project/developers.md for the SeabedAI design system.

Colour values are read from platform/src/styles.css every run; usage notes, type, spacing, radius,
shadow and size come from the tables below (edit them here). Writes build/source/tokens.json and developers.md.
"""
import json, pathlib, re, sys

import datetime
HERE = pathlib.Path(__file__).resolve().parent
SOURCE = HERE / "source"
PLATFORM = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE.parent.parent / "platform"
TODAY = datetime.date.today().isoformat()

# ── Colour ── (name, dark, light, usage)  — order as in src/styles.css
COLORS = [
    ("color-signature", "#00338f", "#00338f",
     "ASH Signature Blue, shared with AIROV and Smart GeoRisk: large brand moments, the ripple lines on the login's seabed floor by day, and in light mode people's names and large mono readouts on `color-trench` (11.2:1). Never text in dark mode (1.5:1 on `color-trench`)."),
    ("color-sea", "#026be3", "#026be3",
     "Sea Blue, *AI* in the SeabedAI wordmark. Fills of primary buttons (white label, 4.98:1), the chosen side of `.segmented`, ticked boxes, avatars and the pressed mode switch in light mode; the current-page underline of `.nav-link` and `.tab` in light mode; the slider fill; the light glinting on the login's seabed floor by day. Not text in dark mode (3.5:1)."),
    ("color-electric", "#00ccff", "#0079a8",
     "Electric Cyan, *Seabed* in the wordmark. Focus outline on every control, selection, the current-page underline in dark mode, signal text, the icons of the dashboard's cards, and AI on the seabed: the light glinting on the login floor and on what rises from it, detection boxes and their labels, the traced pipeline. As text it reads on `color-trench` and `color-hull` in both modes (4.88:1 light); on `color-abyss` in light mode it is 4.40:1, so use it there only at 24px or larger."),
    ("color-aqua", "#45d6c5", "#00857a",
     "Aqua Teal, an ASH brand colour shared with AIROV and Smart GeoRisk. A brand colour only: never a status. Done, approved and healthy are `color-ok`. Text reads on `color-trench` and `color-hull` in both modes (4.53:1 light); in light mode it misses 4.5:1 on `color-abyss` (4.08), so keep it off the page ground there."),
    ("color-ice", "#e8f2f6", "#0a1a25",
     "Near-white in dark mode, deep-water navy in light: the text and icon colour on `color-abyss`, `color-trench` and `color-hull` (≥13.3:1 in both modes). At low opacity it draws every hairline (7–15%) and tint (3–10%). Secondary text is this at 55–80%."),
    ("color-foam", "#b4c8d4", "#33495a",
     "Second ink, a step under `color-ice`: names, controls and running text on the dashboard. A solid colour, so it reads the same on every ground (≥8.8:1 dark, ≥8.4:1 light). The third ink is `color-mist`."),
    ("color-abyss", "#030f18", "#eef4f7",
     "Page background: deep ocean, almost black (a pale sea mist in light mode). Also the text colour on light fills: tooltips (on `color-ice`) and the switched-on toggle."),
    ("color-trench", "#071a27", "#ffffff",
     "Panels, dialogs and the dashboard's cards (`.panel`, `.dialog`, `.card`), and the entry panel on the login page, where it sits beside the lighter deep-ocean blue of the brand panel (`color-deep`)."),
    ("color-hull", "#0f2838", "#ffffff",
     "Raised layers: menus, toasts, raised controls."),
    ("color-deep", "#03253f", "#03253f",
     "Deep ocean, the same in both modes: large brand grounds, such as the login brand panel in dark mode, where it rises to `#0B4F79` under the light from the surface (in light mode the panel stays on `color-abyss`). On it, dark-mode text reads strongly: `color-ice` 13.7:1, Electric Cyan 8.2:1, `color-mist` 5.9:1. On the lighter blue at the top, Electric Cyan is 4.6:1: fine for the logo. Sea Blue is for fills, not text (3.14:1). Not an app surface: pages, panels and controls stay on `color-abyss`, `color-trench` and `color-hull`."),
    ("color-ok", "#4ade80", "#15803d",
     "Green: done, valid, approved, live. `.pill-live`, `.callout-ok`, the switched-on `.toggle` (80% fill at night, solid by day), the success toast's tick. A system colour: never swap in a brand colour (Aqua Teal, Sea Blue, Electric Cyan) for it. Text reads on every surface in both modes (≥8.7:1 dark, ≥4.52:1 light). By day `.pill-live` takes a 6% tint, where it is 4.62:1; on a 10% tint it would be 4.38:1."),
    ("color-warn", "#fbbf24", "#b45309",
     "Amber: needs attention, waiting, caution (`.pill-warn`, `.callout-warn`, Caps Lock is on, a key figure that needs a look). Text reads on every surface in both modes (≥9.1:1 dark, ≥4.52:1 light). By day `.pill-warn` takes a 6% tint, where it is 4.64:1; on a 10% tint it would be 4.39:1."),
    ("color-alert", "#f87171", "#c8323f",
     "Red: blocked, missing, errors and destructive actions (`.btn-danger`, `.pill-alert`, `.callout-alert`, invalid fields, the wrong-password message, a key figure that blocks the work). Text reads on every surface and on its own 10% tint in both modes (≥5.4:1 dark, ≥4.53:1 light)."),
    ("color-info", "#a5b4fc", "#4f46e5",
     "Indigo: information, in review and running (`.pill-info`, `.callout-info`, the info toast's icon, the process that is running). A system colour, kept apart from the brand blues so information never reads as a brand moment or a selection. Text reads on every surface and its own tint in both modes (≥7.4:1 dark, ≥5.39:1 light)."),
    ("color-ok-mark", "#4ade80", "#16a34a",
     "Solid green mark: the `.state-done` circle, the done tone of `.progress` and live dots by day. Brighter than text-safe `color-ok` by day, because it is a shape, not text: 3.30:1 on white. Its icon is `color-on-mark`."),
    ("color-warn-mark", "#fbbf24", "#f59e0b",
     "Solid amber mark: the `.state-attention` circle. Its icon is always ink (`#030F18`, 9.0:1 by day, 11.5:1 at night), never white. By day the circle itself is 2.15:1 on white, so the icon, not the fill, carries the meaning; never use it without one."),
    ("color-alert-mark", "#f87171", "#dc2626",
     "Solid red mark: the `.state-blocked` circle. 4.83:1 on white by day. Its icon is `color-on-mark`."),
    ("color-on-mark", "#030f18", "#ffffff",
     "The icon on a solid green or red mark: ink at night (11.1:1 on `color-ok-mark`, 6.9:1 on `color-alert-mark`), white by day (3.30:1 and 4.83:1). Amber marks always take ink."),
    ("color-mist", "#8ca3b3", "#566a7a",
     "Third ink: labels, units, times and tags. Neutral metadata everywhere. Text reads on every surface in both modes (≥5.0:1)."),
    ("color-shade", "#000000", "rgba(10, 26, 37, 0.4)",
     "Drop-shadow colour, used through the `shadow-*` tokens. Light mode: deep-water navy at 40%."),
]


# ── Sync colour values with platform/src/styles.css ─────────────────────────
def _norm(v):
    v = v.strip()
    m = re.fullmatch(r"#([0-9a-fA-F]{3})", v)
    if m: v = "#" + "".join(c * 2 for c in m.group(1))
    m = re.fullmatch(r"rgba?\(\s*([\d.]+)[ ,]+([\d.]+)[ ,]+([\d.]+)\s*(?:[/,]\s*([\d.]+))?\s*\)", v)
    if m:
        r, g, b, a = m.groups()
        return f"rgba({r}, {g}, {b}, {a})" if a else f"rgb({r}, {g}, {b})"
    return v.lower()
def _vars(block):
    return {k: _norm(v) for k, v in re.findall(r"(--color-[\w-]+)\s*:\s*([^;]+);", block)}
_css = (PLATFORM / "src/styles.css").read_text()
_dark_block = re.search(r"@theme static\s*\{(.*?)\n\}", _css, re.S)
_light_block = re.search(r'\[data-color-mode="light"\]\s*\{(.*?)\}', _css, re.S)
if not _dark_block or not _light_block: sys.exit("Could not find the colour blocks in platform/src/styles.css")
_dark, _light = _vars(_dark_block.group(1)), _vars(_light_block.group(1))
_known = {n for n, *_ in COLORS}
for _n in sorted(set(k[2:] for k in _dark) - _known):
    print(f"NOTE: {_n} is in platform/src/styles.css but has no row in COLORS: add one with a usage note.")
_synced = []
for _i, (_n, _d, _l, _u) in enumerate(COLORS):
    if "--" + _n not in _dark:
        print(f"NOTE: {_n} is not in platform/src/styles.css any more; kept as it was."); continue
    _nd = _dark["--" + _n]; _nl = _light.get("--" + _n, _nd)
    if (_nd, _nl) != (_d, _l): print(f"UPDATED {_n}: dark {_d} -> {_nd}, light {_l} -> {_nl}. Check its usage note (contrast figures).")
    _synced.append((_n, _nd, _nl, _u))
COLORS = _synced

FONTS = [
    {"family": "Archivo", "file": "fonts/archivo-variable.woff2", "weight": "100 900", "style": "normal"},
    {"family": "JetBrains Mono", "file": "fonts/jetbrains-mono-variable.woff2", "weight": "100 800", "style": "normal"},
]
FAMILIES = {
    "sans": "\"Archivo\", ui-sans-serif, system-ui, sans-serif",
    "mono": "\"JetBrains Mono\", ui-monospace, SFMono-Regular, Menlo, monospace",
}

def st(name, size, lh, weight, sample, usage, ls=None, family=None):
    s = {"name": name, "fontSize": size, "lineHeight": lh, "fontWeight": weight}
    if ls: s["letterSpacing"] = ls
    if family: s["family"] = family
    s["sample"] = sample
    s["usage"] = usage
    return s

TYPE_GROUPS = [
    {"name": "Display", "family": "sans", "styles": [
        st("type-display", "4.05rem", 0.97, 600, "Know what lies below",
           "Login hero headline only, at font-stretch 125%, in two lines. Fluid in the app: clamp(2.2275rem, 4.6656vw, 4.05rem); 4.05rem is its largest size.", ls="-0.025em"),
        st("type-page-title", "2rem", 1.25, 600, "No surveys yet",
           "The one headline of a page or empty state, at font-stretch 112%.", ls="-0.01em"),
        st("type-brand-title", "1.8rem", 1.25, 600, "SeabedAI",
           "Product name at the top of the login entry panel, at font-stretch 112%.", ls="-0.01em"),
    ]},
    {"name": "Headings", "family": "sans", "styles": [
        st("type-title-xl", "20px", "28px", 600, "Survey mosaic", "Heading of a main work area."),
        st("type-title-lg", "18px", "28px", 600, "Reject this target?", "Dialog titles, state headings, target names on cards."),
        st("type-title", "16px", "24px", 600, "Run the detection models", "`.panel-title`: panel and step headings. The project's name in the dashboard's bar is the same size at 650."),
        st("type-card-title", "15px", 1.5, 650, "Side-scan mosaic", "`.card-title`: the cards on the dashboard.", ls="-0.005em"),
    ]},
    {"name": "Figures", "family": "sans", "styles": [
        st("type-figure", "48px", 1, 700, "95%", "`.big-figure`: the one large figure on a card, at font-stretch 112%. Its unit is 20px in `color-mist`.", ls="-0.025em"),
        st("type-figure-word", "22px", 1.25, 700, "Excellent", "`.gauge-word`: a quality said in one word, at font-stretch 112%.", ls="-0.01em"),
    ]},
    {"name": "Text", "family": "sans", "styles": [
        st("type-lead", "18px", 1.625, 400, "Seabed intelligence from every survey line.",
           "Intro on the login panel, 20px from 640px wide; `color-ice` at 70%."),
        st("type-body-lg", "16px", 1.625, 400, "Survey interpretation · Specialist-approved release",
           "Paragraph under a page title, `color-ice` at 65%."),
        st("type-body", "14px", "20px", 400, "Every candidate carries its evidence and a confidence.",
           "Default UI text: fields, list rows, menu items (500), toasts. Explanatory paragraphs in panels and dialogs use line height 1.625."),
        st("type-button", "14px", "20px", 600, "Run detection", "`.btn` labels; `.btn-sm` is 13px, `.btn-lg` 16px."),
        st("type-label", "13px", 1.5, 500, "Survey name", "`.field-label`, `.pill` text, `.btn-sm` labels."),
        st("type-caption", "12px", "16px", 400, "Approved by the geophysicist",
           "Stat labels (`.eyebrow-stat`), definition labels in the account menu, tooltip text (500)."),
        st("type-micro", "11px", 1.5, 500, "Auto", "Toggle labels (`.toggle`)."),
    ]},
    {"name": "Mono", "family": "mono", "styles": [
        st("type-mono", "13px", 1.5, 400, "SBA-2026-0412-L07",
           "Read-only values in `.value-box`: survey and line IDs, API keys, file names."),
        st("type-mono-data", "18px", "28px", 400, "128",
           "Large counters and readouts (targets found, approved, area surveyed): `color-electric` in dark mode, `color-signature` in light."),
        st("type-mono-overlay", "11px", 1.5, 400, "Boulder 92% · SSS line 7",
           "Detection labels and measurements on the seabed: target name and confidence, survey lines, scale bars."),
    ]},
]

SPACING = [
    ("space-0_5", "2px", "Inset of the mode switch and the account button (`p-0.5`)."),
    ("space-1", "4px", "Value-box inset; gap between nav links."),
    ("space-1_5", "6px", "Icon–label gap in `.btn-sm` and `.tab`; gap from a field label to its field; tooltip offset."),
    ("space-2", "8px", "Icon–label gap in buttons and pills; gap between header controls on phones."),
    ("space-2_5", "10px", "Menu-item padding and icon gap; toggle label padding."),
    ("space-3", "12px", "Side padding of fields, `.btn-sm` and nav links; gap between cards and between dialog buttons."),
    ("space-4", "16px", "Side padding of `.btn` and toasts; page gutter on phones; gap between form rows."),
    ("space-5", "20px", "Panel padding (`.panel p-5`)."),
    ("space-6", "24px", "Dialog padding; `.btn-lg` side padding; page gutter from 1024px; gap above dialog buttons."),
    ("space-8", "32px", "Gap between large page blocks."),
    ("space-10", "40px", "Gap between page sections."),
    ("space-12", "48px", "Gap from a page intro to its content (`mt-12`)."),
    ("space-14", "56px", "Top and bottom padding of a page section on phones (`py-14`)."),
    ("space-24", "96px", "Top and bottom padding of a page section from 1024px (`lg:py-24`)."),
]

RADIUS = [
    ("radius-sm", "4px", "Focus outline of the logo link; small inline marks."),
    ("radius-md", "6px", "`.btn-sm` and tooltips."),
    ("radius-lg", "8px", "`.btn`, `.field`, `.value-box`, `.menu-item`, `.nav-link`."),
    ("radius-xl", "12px", "`.menu` and toasts."),
    ("radius-2xl", "16px", "`.panel`, `.card` and `.dialog`."),
    ("radius-full", "9999px", "`.pill`, `.toggle`, `.segmented`, `.view-button`, `.board-tools`, `.mode-switch`, avatars, live dots."),
]

SIZE = [
    ("size-toggle", "24px", "Height of `.toggle`."),
    ("size-pill", "28px", "Height of `.pill`; avatars and mode-switch buttons."),
    ("size-control-sm", "32px", "Height of `.btn-sm` (and width of `.btn-sm.btn-icon`) and `.segmented`."),
    ("size-control", "40px", "Default height of `.btn`, `.field`, `.value-box` and `.tab`."),
    ("size-control-lg", "48px", "Height of `.btn-lg`: the one main action of an empty state."),
    ("size-header", "64px", "Height of the app header (`.app-bar` from 1024px; on phones it takes two rows)."),
]

def sh(alpha_dark, alpha_light, parts):
    d = ", ".join(p.format(c=f"rgba(0, 0, 0, {alpha_dark})") for p in parts)
    l = ", ".join(p.format(c=f"rgba(11, 30, 63, {alpha_light})") for p in parts)
    return d, l
SM = ["0 1px 3px 0 {c}", "0 1px 2px -1px {c}"]
LG = ["0 10px 15px -3px {c}", "0 4px 6px -4px {c}"]
XL = ["0 20px 25px -5px {c}", "0 8px 10px -6px {c}"]
X2 = ["0 25px 50px -12px {c}"]
tip = sh(0.3, 0.12, LG)
dlg = sh(0.5, 0.2, X2)
toast = sh(0.4, 0.16, X2)
SHADOW = [
    ("shadow-panel", "none", ", ".join(p.format(c="rgba(11, 30, 63, 0.04)") for p in SM),
     "`.panel` in light mode (Tailwind `shadow-sm shadow-shade/10`). Dark mode separates panels with a hairline only."),
    ("shadow-tip", tip[0], tip[1], "Tooltips (`shadow-lg shadow-shade/30`)."),
    ("shadow-menu", X2[0].format(c="rgba(0, 0, 0, 0.4)"), ", ".join(p.format(c="rgba(11, 30, 63, 0.1)") for p in XL),
     "`.menu` (dark `shadow-2xl shadow-shade/40`, light `shadow-xl shadow-shade/25`)."),
    ("shadow-toast", toast[0], toast[1], "Toasts (`shadow-2xl shadow-shade/40`)."),
    ("shadow-dialog", dlg[0], dlg[1], "`.dialog` (`shadow-2xl shadow-shade/50`)."),
]

tokens = {
    "name": "SeabedAI",
    "version": 1,
    "meta": {"source": "platform", "paths": {"tokens": ["platform/src/styles.css"], "fonts": ["platform/assets/fonts"], "assets": ["platform/assets/img"]}, "synced": TODAY},
    "color": {
        "note": "Dark is the default mode. Names match the Tailwind v4 theme in src/styles.css, so `--color-sea` here is `bg-sea` there. Names describe a role, so in light mode `color-ice` is the dark text colour and `color-abyss` the light page.",
        "themes": [{"id": "dark", "name": "Dark"}, {"id": "light", "name": "Light"}],
        "tokens": [{"name": n, "value": {"dark": d, "light": l}, "usage": u} for n, d, l, u in COLORS],
    },
    "type": {"fonts": FONTS, "families": FAMILIES, "groups": TYPE_GROUPS},
    "spacing": {"note": "Tailwind's 4px scale (`--spacing: 0.25rem`). A token's number is the Tailwind step, with `_` for the point: `space-1_5` is `gap-1.5`, 6px.",
                "tokens": [{"name": n, "value": v, "usage": u} for n, v, u in SPACING]},
    "radius": {"note": "Tailwind v4's radius scale, same names.", "tokens": [{"name": n, "value": v, "usage": u} for n, v, u in RADIUS]},
    "shadow": {"note": "Only floating layers cast shadows. Shadow colour is `color-shade` at the strength each note gives.",
               "tokens": [{"name": n, "value": {"dark": d, "light": l}, "usage": u} for n, d, l, u in SHADOW]},
    "size": {"note": "Fixed heights of controls and the header.", "tokens": [{"name": n, "value": v, "usage": u} for n, v, u in SIZE]},
}

proj = SOURCE
proj.mkdir(parents=True, exist_ok=True)
(proj / "tokens.json").write_text(json.dumps(tokens, indent=2, ensure_ascii=False) + "\n")

# ── developers.md: copy-ready snippets generated from the same data ──
def up(h):  # keep hex uppercase in code, as in styles.css
    return h.upper() if h.startswith("#") else h
def short(n): return n[len("color-"):]
def ts_key(n):   # quote keys that aren't plain identifiers (ok-mark, alert-mark), so the file is valid TypeScript
    k = short(n); return k if re.fullmatch(r"[A-Za-z_$][\w$]*", k) else f"'{k}'"

w = max(len(n) for n, *_ in COLORS)
ROLE = {"color-signature": "Signature Blue", "color-sea": "Sea Blue: primary actions", "color-electric": "Electric Cyan: focus, selection",
        "color-aqua": "Aqua Teal: brand, never a status", "color-ice": "text; hairlines and tints at low opacity", "color-foam": "second ink: names, controls, running text", "color-abyss": "page background",
        "color-trench": "panels, dialogs", "color-hull": "menus, toasts, raised controls",
        "color-deep": "deep ocean: brand ground", "color-ok": "done, valid, approved",
        "color-warn": "needs attention, waiting", "color-alert": "blocked, errors, destructive actions",
        "color-info": "information, in review", "color-ok-mark": "solid mark: done", "color-warn-mark": "solid mark: needs attention",
        "color-alert-mark": "solid mark: blocked", "color-on-mark": "icon on a solid mark", "color-mist": "neutral metadata", "color-shade": "shadow colour"}
dark_vars = "\n".join(f"  --{n}: {up(d)};{' ' * (w - len(n))} /* {ROLE[n]} */" for n, d, l, u in COLORS)
light_vars = "\n".join(f"  --{n}: {up(l)};" for n, d, l, u in COLORS if l != d)
dark_restore = "\n".join(f"  --{n}: {up(d)};" for n, d, l, u in COLORS if l != d)
shadow_dark = "\n".join(f"  --{n}: {d};" for n, d, l, u in SHADOW)
shadow_light = "\n".join(f"  --{n}: {l};" for n, d, l, u in SHADOW)
radius_css = "\n".join(f"  --{n}: {v};" for n, v, u in RADIUS)
space_css = "\n".join(f"  --{n}: {v};" for n, v, u in SPACING)
size_css = "\n".join(f"  --{n}: {v};" for n, v, u in SIZE)

ts_dark = ",\n".join(f"    {ts_key(n)}: '{up(d)}'" for n, d, l, u in COLORS)
ts_light = ",\n".join(f"    {ts_key(n)}: '{up(l)}'" for n, d, l, u in COLORS)

def dtcg_colors(idx):
    return {short(c[0]): {"$type": "color", "$value": up(c[idx])} for c in COLORS}
dtcg = {
    "dark": {"color": dtcg_colors(1)},
    "light": {"color": dtcg_colors(2)},
    "global": {
        "spacing": {n.replace("space-", ""): {"$type": "dimension", "$value": v} for n, v, u in SPACING},
        "radius": {n.replace("radius-", ""): {"$type": "dimension", "$value": v} for n, v, u in RADIUS},
        "size": {n.replace("size-", ""): {"$type": "dimension", "$value": v} for n, v, u in SIZE},
        "font": {
            "sans": {"$type": "fontFamily", "$value": ["Archivo", "ui-sans-serif", "system-ui", "sans-serif"]},
            "mono": {"$type": "fontFamily", "$value": ["JetBrains Mono", "ui-monospace", "SFMono-Regular", "Menlo", "monospace"]},
        },
    },
}

import re
dtcg_text = re.sub(r'\{\n\s+("\$type": [^\n]+),\n\s+("\$value": [^\n]+)\n\s+\}', r'{ \1, \2 }', json.dumps(dtcg, indent=2))
dtcg_text = re.sub(r'\[\n\s+([^\]]+?)\n\s+\]', lambda m: '[' + ' '.join(x.strip() for x in m.group(1).splitlines()) + ']', dtcg_text)
dev = f"""# For developers

Everything on this page is ready to copy. The values match `platform/src/styles.css`; rebuild with `build/build.py` when platform changes.

## What to take

| You need | Take |
| --- | --- |
| Every token as data (for scripts, Style Dictionary, a Figma plugin) | `project/tokens.json`, or the DTCG block below |
| CSS variables for a Tailwind v4 app (the SeabedAI stack) | The `@theme` block below → your `src/styles.css` |
| CSS variables without Tailwind | The plain CSS block below, or `project/tokens.css` (the page builds it; it uses `data-theme` instead of `data-color-mode`) |
| Colours in canvas, D3 or WebGL code (mosaics, maps and charts) | The TypeScript block below |
| Component styles without Tailwind | `project/components/bundle.css` (plain CSS, light mode included) |
| Fonts | `project/fonts/archivo-variable.woff2`, `project/fonts/jetbrains-mono-variable.woff2` (both SIL Open Font License) |
| Logos | The **Assets** page → Logos |

Colour mode is an attribute on `<html>`: `data-color-mode="dark"` (default) or `"light"`. Put `data-color-mode="dark"` on any element to keep it dark inside a light page (a sonar viewer that must stay dark can do this).

## Tailwind v4 (`src/styles.css`)

Paste after `@import "tailwindcss";`. This gives you `bg-sea`, `text-ice/70`, `border-electric`, `rounded-2xl` and so on. Tailwind's default spacing and radius scales already match the SeabedAI ones, so only colours and fonts are declared. Shadows stay Tailwind utilities tinted with `shade`, e.g. `shadow-2xl shadow-shade/50`.

```css
@custom-variant light (&:where([data-color-mode="light"], [data-color-mode="light"] *):not(:where([data-color-mode="dark"], [data-color-mode="dark"] *)));

@font-face {{
  font-family: "Archivo";
  src: url("/fonts/archivo-variable.woff2") format("woff2");
  font-weight: 100 900;
  font-stretch: 62% 125%;
  font-display: swap;
}}
@font-face {{
  font-family: "JetBrains Mono";
  src: url("/fonts/jetbrains-mono-variable.woff2") format("woff2");
  font-weight: 100 800;
  font-display: swap;
}}

/* Dark-mode values. "static" keeps every variable in the CSS, so scripts can read them. */
@theme static {{
{dark_vars}
}}

@theme {{
  --font-sans: {FAMILIES['sans']};
  --font-mono: {FAMILIES['mono']};
}}

@layer base {{
  html {{ color-scheme: dark; }}
  [data-color-mode="light"] {{
    color-scheme: light;
{chr(10).join('  ' + l for l in light_vars.splitlines())}
  }}
  [data-color-mode="dark"] {{
    color-scheme: dark;
{chr(10).join('  ' + l for l in dark_restore.splitlines())}
    color: var(--color-ice);
  }}
  body {{ @apply bg-abyss font-sans text-ice antialiased; }}
}}
```

## Plain CSS variables (no Tailwind)

```css
:root,
[data-color-mode="dark"] {{
{dark_vars}
{shadow_dark}
}}

[data-color-mode="light"] {{
{light_vars}
{shadow_light}
}}

:root {{
  --font-sans: {FAMILIES['sans']};
  --font-mono: {FAMILIES['mono']};
{radius_css}
{size_css}
  /* spacing: Tailwind's 4px scale; space-1_5 = gap-1.5 = 6px */
{space_css}
}}
```

## TypeScript (canvas, D3, WebGL)

Canvas drawings can't read CSS variables directly, so mosaics, maps and charts drawn on a canvas keep their own palette. Use this object and redraw when the mode changes. (The login's seabed floor and the dashboard's maps read their `--floor-*` and `--map-*` values with `getComputedStyle` instead, and re-read them when the mode changes.)

```ts
export type ColorMode = 'dark' | 'light';

export const SEABEDAI_COLORS = {{
  dark: {{
{ts_dark},
  }},
  light: {{
{ts_light},
  }},
}} as const satisfies Record<ColorMode, Record<string, string>>;

// Live dots by day use the solid mark green, brighter than text-safe ok.
export const LIVE_MARK_LIGHT = SEABEDAI_COLORS.light['ok-mark'];

export const colorsFor = (mode: ColorMode) => SEABEDAI_COLORS[mode];
```

## Design-token JSON (W3C DTCG)

For Style Dictionary, or Tokens Studio if the team ever wants the same values in Figma. `dark` and `light` are token sets; `global` holds the values shared by both.

```json
{dtcg_text}
```

## Which class uses which token

| Class | Uses |
| --- | --- |
| `.btn-primary` | `color-sea` fill, white label; hover `#0A78F2`, pressed `#0560C9` |
| `.btn-secondary` | `color-ice` at 6% fill, 10% border (light: `color-trench` fill, 15% border) |
| `.btn-ghost` | `color-ice` at 70% text (light 80%); 6% fill on hover |
| `.btn-danger` | `color-alert` text, 10% fill, 35% border |
| `.panel` | `color-trench`, `radius-2xl`, `color-ice` 7% border, `shadow-panel` |
| `.field` | `color-abyss` at 70%, `radius-lg`, `size-control`; focus `color-electric` border + 4px ring at 15% |
| `.pill-live` / `-warn` / `-alert` / `-info` | `color-ok` / `color-warn` / `color-alert` / `color-info` as text, 10% fill (`-live` and `-warn` 6% by day), 30% border |
| `.nav-link`, `.tab` | current item underline `color-electric` (dark) / `color-sea` (light) |
| `.toggle` | on: `color-ok` fill (80% at night), `color-abyss` label |
| `.state-done` / `-attention` / `-blocked` | `color-ok-mark` / `color-warn-mark` / `color-alert-mark` fill; icon `color-on-mark` (always ink on amber) |
| `.callout-ok` / `-warn` / `-info` / `-alert` | a soft fill of that status colour, no border; `.callout-alert` is warmed toward orange (`#FF9142`, `#B14C09` by day) |
| `.menu`, toast | `color-hull`, `radius-xl`, `shadow-menu` / `shadow-toast` |
| `.dialog` | `color-trench`, `radius-2xl`, `shadow-dialog` |
| `.card` | `color-trench`, `radius-2xl`, `color-ice` 8% border; title `color-ice`, names `color-foam`, facts `color-mist` |
| `.segmented` | `radius-full`, `color-ice` 3% fill; the chosen side is `color-sea` with a white label |
| `.project-chip` | no outline; pointed at or open a 42px box with 10px corners, `color-ice` 5–7% fill, `color-trench` by day. Its ring: the `-mark` colour of how far the process is |
| `.view-button`, `.board-tools` | 34px, `radius-full`, `color-ice` 3% fill, 8% border; by day `color-trench`. A locked board lights the lock: 10% fill, by day `color-sea` |
| `.proc.is-busy`, `.bars .is-busy` | `color-info`; finished: a `color-ok` tick and word |
| `.entry` | alert: `color-warn` mark on an amber tint; result: `color-electric` mark (light `color-sea`); the rest `color-mist` |
| `.conf-range`, contacts on a map | `--map-conf-lo`, `--map-conf-mid`, `--map-conf-hi` |
| `.chart`, `.map-tools`, `.scale-bar` | the `--map-*` colours |
| Focus (every control) | 2px solid `color-electric` outline, 2px offset |

## Colour mode

In any framework, keep the mode in your state or a small service that writes `data-color-mode` on `<html>` and saves the choice under `seabedai.colorMode.platform`: SeabedAI keeps a mode of its own, apart from the ASH website and these docs (which keep theirs under `ash-family.colorMode`). `js/color-mode.js` does all of it when `<html>` has `data-own-mode`, and takes the choice along with every link. The login page has `data-own-mode="dark"`: it always opens in dark. Keep this in the `<head>` of `index.html` so the first paint is already in the right mode:

```html
<script>
  (function () {{
    var m = null;
    try {{ m = localStorage.getItem('seabedai.colorMode.platform'); }} catch (e) {{}}
    document.documentElement.dataset.colorMode = m === 'light' ? 'light' : 'dark';
  }})();
</script>
```
"""
(proj / "developers.md").write_text(dev)
print("ok", len(json.dumps(tokens)), len(dev))
