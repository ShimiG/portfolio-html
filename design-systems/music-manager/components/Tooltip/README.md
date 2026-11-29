# Tooltip

A short label that names a control or completes a cut-off title; put `data-tip="…"` on the element, no script.

- **Look**: `surface-300`, `text-strong` 12px at 1.35, 6×10 padding, `radius-6`, `shadow-menu`, one line, at most 420px with an ellipsis. 8px from its anchor.
- **When**: after 0.6s of hover (`--tooltip-delay`); at once on keyboard focus of the element or of a control directly inside it. Fades and slides 4px over .15s; still under reduced motion.
- **Where** (`data-tip-pos`): centred above by default; `start` or `end` aligns it to that edge (rows, controls near the right edge); `below` and `below-start` for controls near the top of a scrolling area, whose top edge would cut the bubble off.
- **Clipping**: it is a pseudo-element, so an ancestor with `overflow: hidden` cuts it. Put it on a wrapper that does not clip, never on the element with the ellipsis.
- **Words**: a verb phrase for a control ("Add to playlist", "Turn shuffle off"); "{title} · {artist}" for a track; a short sentence for a badge. No native `title` attributes beside it.
