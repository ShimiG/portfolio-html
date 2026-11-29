# Progress

Run progress and busy states: a thin progress bar in the status line, and a spinner with a label.

`.progress` is a 140 × 4px `low-bg` pill track with a rounded `accent` fill whose width eases as scores arrive.
`.working` pairs a `.spin` ring (`low-bg` with an `accent` top, 0.8s, still under reduced motion) with an `accent`
label. Static rendition from `src/review/page.ts` @ 75ddccd.
