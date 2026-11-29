# SourcePicker

A segmented switch between music sources; each chip wears its service's colours.

- **Track**: `surface-300`, `radius-20`, 4px padding, 2px between chips.
- **Chip**: 13px bold, 6×14 padding, `radius-16`, led by the service glyph. The glyph is always the service `-text` colour; the label is `text-secondary`. Hover: `overlay-chip-hover` and `text-primary`. Press scales to .95.
- **Selected**: the service `-fill` behind a white label and glyph (Custom Playlists: black on green, `service-custom-on-fill`).
- **Needs a connection**: label `text-faint-aa`; not set up on this computer: also at opacity .5, and a click opens Settings → Accounts.
- **Tooltip** (below the chip, so the top of the content area does not cut it off): "{n} results on {Service}" for the active source once results are in, "Search {Service}" for the others, or how to make a greyed source usable.

The consumer supplies the sources (with `fill`, `onFill`, `text`), the selected name, an `aria-label` and the tooltip rule.
