# Tag

A small pill that labels a job with a fact (source, work mode, cost) or a state.

`.tag` is a borderless `low-bg` pill in `muted` text, 12px, `radius-pill`. The variants swap the fill for a tint:
`.good` (an apply page, a strong keyword match), `.warn` (a doubt to check), `.bad` (a blocker such as "closed"), and
`.doc` (a generated CV or letter: `text` on `card` with a 1px `accent` ring). A tag can be a link (`a.tag`), which turns
`text` on hover. Tags never wrap, except `.bad`, which can carry an error message. Static rendition from `src/review/page.ts` @ 75ddccd.
