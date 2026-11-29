# StatTile

A panel of stat tiles: big numbers with a short label, tinted by meaning.

`.panel` is a `card` surface at `radius-card` with `shadow` and 18 × 20px padding, holding an `h2` (type style
`panel-title`) and a `.stats` grid of six (or `.four`, `.three`). A `.stat` is a `low-bg` tile at `radius-tile` with the
`stat-value` number and a `caption` label. `.good`, `.warn` and `.bad` tint the tile and colour both number and label.
Static rendition from `src/review/page.ts` @ 75ddccd.
