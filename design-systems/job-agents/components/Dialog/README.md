# Dialog

A modal form for a short task, such as adding a job by link.

A native `<dialog>` with no border: `card` fill, `radius-dialog`, 22 × 24px padding, `shadow-dialog` over a 40% black
backdrop, `dialog-width` (at most the viewport minus 32px). It eases up 8px as it opens (none under reduced motion). The
title uses `dialog-title`; labels are 14px at 600, with a `.hint` beside them set back to 400. Errors go in `.add-error`
with `role="alert"`; buttons go in a `.row` at the end, the primary first. Static rendition from `src/review/page.ts` @ 75ddccd.
