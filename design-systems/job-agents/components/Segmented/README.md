# Segmented

A segmented control that switches a list filter between a few options.

`.seg` is a `low-bg` track at `radius-control` with 3px of padding. Each `button` uses `aria-pressed`; the pressed one
lifts out as a `card` segment at `radius-small` with `shadow-raised`. Use it in the toolbar, next to a "Select all
shown" `label.all` checkbox. Static rendition from `src/review/page.ts` @ 75ddccd.
