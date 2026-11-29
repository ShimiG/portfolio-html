# IconButton

Round glyph buttons; colour carries state. Every one has an `aria-label` and a tooltip (see Tooltip), and presses to .95.

- **Icon button** (`.icon-btn`): 36px, `radius-round`, `text-secondary` glyph at 20px; hover `overlay-hover` and `text-primary`. Like: ♡ in `text-secondary`, ♥ in `accent` once liked, with a .32s pop (scale to 1.35) as it becomes liked; label and tooltip "Save to Liked Songs" / "Remove from Liked Songs"; `aria-pressed`. Add to playlist: the 20px stroked list-plus icon (1.8px, round caps).
- **Transport** (`.transport-btn`): 40px; `.is-on` (shuffle, repeat) in `theme-accent` with `aria-pressed`; `.is-play` is the white disc with a black glyph.
- **Card action** (`.card-action`): 28px square, `radius-6`, `card-action-bg` with a `card-action-border` edge; on a cover's top right.
- **Play disc** (`.play-disc`): 48px white disc, black ▶, `shadow-menu`; at a card cover's bottom right, revealed on hover or focus.
- **Close** (`.now-playing-close`): 44px disc on `scrim`, top left of Now Playing.
- **Remove from queue** (`.queue-remove`): 28px, ✕ in `danger`, hover `danger-tint`.
