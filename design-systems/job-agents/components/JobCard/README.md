# JobCard

One job in the list: pick box, score ring, title, meta, tags, the model's summary and the job's actions.

Jobs are rows in one sheet, not separate boxes: the list (`#list`) becomes a `card` surface at `radius-card` with
`shadow` as soon as it holds a `.card`, and rows are split by a `line` hairline. A row is a three-column grid (24px
checkbox, `score-column` ring, body) with 18 × 20px padding. A picked row (`.selected`) fills with `sel`. The body holds
`.title` (a link to the posting), `.meta` (company · place · date · #id), `.tags`, `.summary` (at most 68 characters a
line), a `details` disclosure with a turning chevron, and `.card-actions`: every button on one line, Remove at the far
right; a link field or note opened there takes the full width. The consumer supplies the job's data. Under 640px the
columns narrow to 20 / 40px. Static rendition from `src/review/page.ts` @ 75ddccd.
