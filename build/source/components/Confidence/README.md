# Confidence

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
