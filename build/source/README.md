SeabedAI is the *Interpret* product in the ASH portfolio, between AIROV (*Acquire*) and Smart GeoRisk (*Decide*): **seabed intelligence from every survey line**. It ingests raw survey data (side-scan sonar, boomer and sub-bottom profiles, multibeam bathymetry, GNSS positioning and ROV video), runs model-assisted interpretation, and releases only what specialists approve, with evidence and confidence on every result. Six modules: Geophysics, Hydrography, Positioning, Live, DataHub and ROC. The product is a login page and one screen, the dashboard. The demo seats are one for each working module: the geophysicist, the hydrographic surveyor, the positioning surveyor and the data manager. Tagline: **Know what lies below**. The visual direction is *the seabed floor*: the solid ground at the bottom of the sea, rippled sand in fine lines fading into deep water, with light from the surface drifting slowly across it and the sand now and then lifting over something hidden beneath it. Personality: observant, precise, calm, trustworthy, technical. The product is dark by default, with a light mode for bright rooms and printed charts. Write the name as one word, with *AI* in capitals: **SeabedAI**. Never split it (*Seabed AI*) or shorten it. SeabedAI is an ASH product and shares its component classes and token roles with AIROV and Smart GeoRisk. The description comes from the ASH Product Portfolio (December 2026); the four seats are to confirm against SeabedAI's role guides.

Developers: the **For developers** section has every token as copy-ready Tailwind, CSS, TypeScript and DTCG JSON.

## Colour

- Dark mode is the default and the brand's home. Light mode swaps the same tokens under `data-color-mode="light"` on `<html>`; never write a separate light colour into a component.
- Token names describe a **role**, not a hue: `color-ice` is the text colour (near-white in dark mode, deep-water navy in light), `color-abyss` is the page (deep water in dark, a pale sea mist in light).
- Grounds, from back to front: `color-abyss` page → `color-trench` panels and dialogs → `color-hull` menus, toasts and raised controls. The dark grounds are one deep-ocean blue in steps down almost to black. `color-deep`, the lightest of them, is for large brand moments only (the login brand panel).
- **On the dashboard, text comes in three inks, not in shades of one grey.** `color-ice` is what you read first (the project, card titles, figures, and what needs you), `color-foam` is second (names, controls, results) and `color-mist` last (labels, units, times, tags). See *The dashboard*.
- Elsewhere (the login page, dialogs, menus) text is `color-ice`, and secondary text is `color-ice` at reduced opacity: 70% for supporting lines, 60–65% for paragraphs, 50–55% for metadata. In light mode, use 72% or more for anything under 24px so it stays at least 4.5:1.
- Hairlines and tints are `color-ice` at low opacity, never a grey: 7% panel borders, 8–10% control borders, 14% field borders; 3–6% fills on quiet buttons, 10% when pressed.
- One primary action per view, in `color-sea` with a white label.
- `color-electric` is for focus, selection, signal and **AI on the seabed**: detection boxes and their labels, and traced lines (a pipeline). On the login floor it is the light glinting on the ripple crests, and the light on what rises from it.
- **System colours are not brand colours.** Status uses only the four system colours: `color-ok` (green: done, valid, approved), `color-warn` (amber: needs attention, waiting), `color-alert` (red: blocked, missing, errors, destructive) and `color-info` (indigo: information, in review), plus grey for not started and a hatched fill for unknown. The brand colours (Signature Blue, Sea Blue, Electric Cyan, Aqua Teal) never show a status.
- Solid state marks (`.state-done`, `.state-attention`, `.state-blocked`) use the brighter `color-*-mark` fills with a `color-on-mark` icon; the amber mark always takes an ink icon, never white.
- **AI confidence is always written, and has one scale of its own.** A detection says its confidence as a number (*Boulder 92%*); below 75% it is dashed and says *Possible* (*Possible debris 68%*). On a map, contacts are also coloured by confidence on one blue scale, faint to bright by night and light to deep by day (`--map-conf-lo`, `--map-conf-mid`, `--map-conf-hi`). Never yellow to red, and never a status colour: that reads as a warning, and a low-confidence target is not an error.
- **A map is a chart, not a satellite picture.** Shoal water is tinted, land is flat and quiet, and only the survey is bright. The colours are the `--map-*` values in the stylesheet, with their own set for each mode. When the maps need another scale (target classes, sediment classes), it gets its own values there, kept apart from the status colours, and every colour comes with its word.
- Status pills put the status colour on a 10% tint of itself with a 30% border (`.pill-live`, `.pill-warn`, `.pill-alert`, `.pill-info`).
- `color-signature` (ASH Signature Blue) carries the brand in large moments, such as covers and slides, and draws the ripple lines on the login's seabed floor by day. It is too dark for text in dark mode.
- Live dots in light mode are `color-ok-mark` (`#16A34A`), a brighter green than text-safe `color-ok`: they are marks, not text (3.30:1 on white).
- People's names are `color-signature` by day (11.2:1 on white), wherever they appear; at night they keep the text colour.
- On the dashboard, colour is kept for meaning: blue is the brand (the card icons), selected or clickable, indigo is running, amber is *check this*, green is a small *done*.
- Tables never alternate row colours: rows are split by a hairline, and only hover and the selected row get a tint.

## Type

- Two families, the same as AIROV and Smart GeoRisk: **Archivo** (`--font-sans`) for everything, **JetBrains Mono** (`--font-mono`) for machine values: IDs, keys, file names (*SSS_L07.xtf*), survey lines (*Line 7*), detection labels (*Boulder 92%*), coordinates and measurements. Both are variable fonts in `fonts/`.
- Archivo's width axis gives headlines their presence: set `type-display` at `font-stretch: 125%`, and `type-page-title`, `type-brand-title` and the large figures (`type-figure`, `type-figure-word`) at 112%. Everything else stays at 100%.
- Weights: 400 for reading, 500 for labels and navigation, 600 for buttons and headings, 650 for card titles and the project's name, 700 for the one large figure on a card.
- Headlines tighten slightly (`-0.01em`; `-0.025em` for `type-display`) and use line height 1.25 or less.
- UI text is 14px (`type-body`); labels and pills 13px; metadata 12px. Paragraphs of explanation take line height 1.625.
- A note (information that isn't an action: who does something when it isn't you, when something becomes available, a short hint) starts with **Note:** and stays in the caption size and colour (`.note`; the word *Note:* in `.note-label`, medium weight).
- Mono values are never truncated silently: wrap keys with `break-all` or truncate with a copy button next to them.
- **Text follows the browser's text size.** Set type, and the height of what holds it, in `rem` or with Tailwind's steps, never in px: someone who sets larger text then gets a page where everything grew, not half of it. The sizes here are given in px at the normal size (16px = `1rem`). Check a new screen at 125% and 150%.

## Space, size and shape

- Everything sits on a 4px grid (the `space-*` tokens are Tailwind's steps).
- Controls share fixed heights: `size-control` 40px for buttons, fields, value boxes and tabs; `size-control-sm` 32px in dense toolbars; `size-control-lg` 48px for the one main action of a form or an empty state, and the login fields. The app header is `size-header`, 64px.
- Panels pad `space-5`; dialogs `space-6`. Pages use a `space-4` gutter on phones and `space-6` from 1024px.
- Corners grow with the size of the surface: `radius-md` small controls, tooltips and detection labels, `radius-lg` buttons and fields, `radius-xl` menus and toasts, `radius-2xl` panels and dialogs, `radius-full` pills, toggles, avatars and dots.
- The layout works from 320px wide. The dashboard is built for large screens: its board fills the window from 1130px, goes two and three cards abreast from 680px, and is one column on a phone. Those widths grow with the browser's text size too.

## Surfaces and elevation

- In dark mode, depth comes from the three grounds and hairlines, not shadows. Panels have a 7% `color-ice` border and no shadow.
- Only floating layers cast shadows: `shadow-tip`, `shadow-menu`, `shadow-toast`, `shadow-dialog`. In light mode panels get the faint `shadow-panel`.
- Labels, legends and tools on a map or a profile are floating layers: `--map-ground`, the deepest ground at 80% (white at 88% by day), with labels in the signal colour.
- Dialogs dim the page with `color-abyss` at 72% and a 4px blur (light mode: deep-water navy at 32%).
- Toasts and the sticky header are slightly translucent (`color-hull` at 95%, `color-abyss` at 85%) with a backdrop blur.

## States

- **Focus**: every interactive element shows a solid 2px `color-electric` outline with a 2px offset on keyboard focus (`:focus-visible`). Fields show focus with a `color-electric` border and a 4px ring at 15%.
- **Hover**: raise the fill or text one step (`color-ice` 6% → 10% fill; 60% → 100% text). Primary buttons go to `#0A78F2` on hover and `#0560C9` when pressed.
- **Current / selected**: full-strength text plus a 2px underline, `color-electric` in dark mode and `color-sea` in light (`.nav-link`, `.tab`). A selected card gets a `color-electric` border and a Sea Blue tint.
- **Disabled**: a primary button you can't use yet turns neutral, so the eye goes to what you can do; other controls go to 50% opacity with a not-allowed cursor. A disabled button shows no tooltip. A busy button (`aria-busy="true"`, *Signing in…*) keeps its colour and shows a spinner.
- **Invalid**: `color-alert` border and ring, with the message in words below the field. A wrong password shows one message above the form and clears the password.
- **On / off**: `.toggle` turns `color-ok` with the knob on the right. The chosen side of a `.segmented` control is `color-sea` with a white label.
- **Running**: `color-info`, a live dot and the percentage in words. What is running leads, in semibold; what is done keeps a small tick and the word *Done*, in `color-ok`. In the dashboard's bar the running process takes its colour from how far it is instead: `color-alert` to 33%, `color-warn` to 66%, `color-ok` from 67%, always with the words beside it.
- **Empty**: says what will be here and gives the one thing to do about it. Only the card with the next step has a primary button.
- **Gone with the click**: when a button goes away with what it starts (*Run*, *New project*), move the focus to the next sensible control in the same place. Never let it fall back to the top of the page.
- **Dragging**: the card lifts, with a `color-electric` border and a deep shadow; a dashed outline shows where it will land.
- **High contrast** (Windows): the person's own colours replace these, on a black or a white ground. What is chosen or on takes the highlight colour, bars and state marks keep their own with an edge round them, buttons get an outline, and the logo takes the version for that ground. The stylesheet does this for the shared classes; a drawing of your own needs `CanvasText` where it is ink on the page.
- **AI proposes, specialists approve**: a candidate AI has picked and no one has checked says so in words, in `color-electric` (*Suggested: boulder, 1.4 m*); an approved one gets a `color-ok` tick and who approved it (*Approved by the geophysicist*). Only approved results are released.

## The dashboard

- **One bar, one board.** The project is the title of the page. There is no navigation, because there is nowhere else to go. The bar is the one AIROV and Smart GeoRisk have, 64px. On the left the project, with what is running and how far it is under its name; on the right the *View* menu (which mosaics and which cards show), fit, reset and lock, the colour mode and the account.
- **Nine cards**: vessel position, side-scan mosaic, sub-bottom profiler, magnetometer, positioning quality, processing progress, processes, AI QC log and layers (hidden at first). Each is built the same way: its header, what it shows, and a strip with the facts about it. Nothing covers the data that can sit beside it.
- **The top row is what is happening on the seabed**, with the mosaic the widest. The row under it is how the survey is going. The log runs down the side.
- **Three inks, three weights.** `color-ice`, semibold: the project, card titles, figures, and what needs you (alerts, the running process). `color-foam`, medium: names, controls, results. `color-mist`, regular: labels, units, times and tags.
- **Colour is kept for meaning.** Blue is the brand (the card icons), selected or clickable, indigo is running on the cards, amber is *check this*, green is a small *done*. Only the bar's own process line and ring go red, amber, green, with the percentage. Finished work steps back, so the one still running leads.
- **The board has no gaps**: 24 columns by 12 rows that fill the window, 12px apart. Cards swap when dropped on each other, share the edge between them when resized, and close up when one is hidden. The lock keeps everything where it is. The board is kept as you left it, also when you cleared it.
- **Empty cards** say what will be there and give the one thing to do about it, over a faint sketch of what is coming. Before there is a project, **New project** is the only primary button.
- **The maps share a pointer.** Point at the profile or at any map, and the same spot is marked on the others.
- **On a touch screen the page scrolls first.** Where the board scrolls, one finger up or down over a map scrolls the page; sideways, or with two fingers, it moves the map. An expanded card fills the board, takes every touch, and nothing scrolls behind it.
- **The narrowest cards keep their words.** Under 200px wide a card drops its icon, not a letter of its title; in a strip, the least important fact goes first.
- **Nothing moves under your eyes.** New log entries come in at the top without shifting what you are reading, and an open menu or filter stays open while data arrives.
- **AI's part is marked.** Contacts under 75% are dashed and say *Possible*, horizons carry their confidence, what AI found has the spark in the log, and what it doubts has the amber triangle.
- With reduced motion the maps jump instead of flying, layers appear at once, and cards move without gliding.

## The seabed floor

- The login page's brand panel is the solid ground at the bottom of the sea, seen from just above it: sand ripples in fine lines, in perspective, following the gentle rise and fall of the ground, from the bottom of the panel up to just below the logo, where they fade into deep water. It is SeabedAI's brand moment; don't reuse it as a background inside the app.
- It is subtle, like the AIROV and Smart GeoRisk panels. Light from the surface drifts slowly over the floor as caustics, and the ripple crests glint where it crosses them; a few flakes of marine snow sink through the water.
- **What lies below.** Every few seconds, somewhere on the floor, the sand lifts over something hidden beneath it. The ripples themselves rise and drape over its shape, finer lines appear between them, softly lit, a light passes over, and it settles back flat while another rises somewhere else: a knoll, a ridge (a buried pipeline), a pair of mounds, a hull, a pockmark. It is the tagline as a picture. Nothing is laid on top of the floor: no labels, boxes, scan lines or markers. The shapes stay low and slow, and keep clear of the logo and the words.
- Nothing hurries and nothing flashes: it sits behind the headline.
- Its colours are the `--floor-*` values in the stylesheet: the ripple lines in `color-ice` at night and Signature Blue by day, both faint; the glint and the light on what rises in Electric Cyan at night and Sea Blue by day. The floor and what rises from it are the same on every visit. In dark mode the panel is deep ocean blue, `#0B4F79` under the light from the surface down to `color-deep` at the near floor, beside the darker `color-trench` of the sign-in side; in light mode it stays on `color-abyss`.
- With reduced motion it is drawn once, with one shape risen, and stays still.
- For documents and slides, use `cover-dark.jpg` or `cover-light.jpg`: the floor, still, with one shape risen.

## Logo

- Use the files on this page; never redraw or recolour them yourself. On white and light grounds use the colour logo `seabedai-logo` (the symbol and *Seabed* in Electric Cyan, the larger wave and *AI* in Sea Blue); on Signature Blue and dark grounds the reversed one, `seabedai-logo-reversed` (the larger wave and *AI* in near-white).
- Use the one-colour logos only where colour isn't possible: `seabedai-logo-black` on light grounds, `seabedai-logo-white` on dark grounds and photos.
- For app icons, profile pictures and avatars, use the `seabedai-icon` files: the symbol alone on a transparent square, in colour, reversed, black or white. Don't add a circle or rounded corners; the app store, the OS or the avatar slot applies its own shape.
- Every file comes as SVG (for screens and code) and PNG (for documents, slides and places that don't take SVG).
- The logo is a one-line wordmark, so it is wide and short: 40px tall on the login page (32px on phones). Where the full logo won't fit, show the symbol alone (`seabedai-symbol-reversed.svg` dark, `seabedai-symbol.svg` light).
- Swap logos with the mode by placing both and toggling with `.logo-for-dark` / `.logo-for-light`.
- `favicon.svg` is the colour symbol on a transparent square, for browser tabs.

## Iconography

- Line icons on a 24px grid, 2px stroke, round caps and joins, no fill, drawn inline as SVG with `stroke="currentColor"` so they take the text colour. They come from Lucide (lucide.dev, ISC License): take any new icon from Lucide, so it matches.
- Default size 16px (`size-4`) beside 13–14px text, 18–20px in large buttons. A confirmation tick uses a 2.5px stroke.
- A solid glyph only where a shape must read at a glance: the play triangle in "Run detection".
- Icon-only buttons always have an `aria-label` and a tooltip with the same words (`data-tip`). Tooltips show on hover and keyboard focus, not after a tap, so on a touch screen the icon has to speak for itself.
- On the dashboard, AI's spark (sparkles) marks what AI found and the triangle (triangle-alert) what it wants a person to check. A card's own icon, in its header and in the *View* menu, is in the brand colour: `color-electric`, by day `color-sea`.
