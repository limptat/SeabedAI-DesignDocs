# Imagery

The login page's seabed floor (sand ripples in perspective at the bottom of the sea, with light from the surface drifting across them and the sand now and then lifting over something hidden beneath it) is drawn on two canvases by `platform/assets/js/login.js`. Its colours are the `--floor-*` values in the stylesheet, so it follows the colour mode on its own.

- `cover-dark.jpg`, `cover-light.jpg`: the floor, still, with one shape risen, in each mode (1600 × 760). The cover of these docs' Overview page. They are pictures of the brand moment for documents and slides, not app backgrounds: the app draws the floor live. Made from the login page with reduced motion (the floor drawn once, with one shape risen), in dark mode, then light.

When the platform gets background images, list them in `IMAGERY` in `build_docs.py` and describe each one here: what it shows, which grounds it is for and where the product uses it.
