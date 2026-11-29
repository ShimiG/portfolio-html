# ScoreBadge

The match score of a job from 0 to 100, drawn as a ring that fills to the score in its tier colour.

The ring is the page's one bold element. A 44px circle (`score-column`) with a 3.5px ring: the filled arc is the tier
colour, the rest of the ring its `-bg` tint, and the number sits inside in type style `score`. Tiers follow `scoreClass()`:
`.s-good` ≥75, `.s-ok` 65–74, `.s-warn` 55–64, `.s-low` below 55. The script sets the fill with the custom property
`--p` (the score), and the centre takes `--surface`, the colour behind the ring, which a job row sets (`card`, or `sel` when picked). Outside a row, set `--surface` yourself, or the ring does not draw. A job with no score
shows "–" with an empty ring. Always print the number: the tiers are too close in lightness to tell apart by colour.
Static rendition from `src/review/page.ts` @ 75ddccd.
