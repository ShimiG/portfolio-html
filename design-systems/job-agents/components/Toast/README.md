# Toast

A short message at the top of the page that confirms a result or reports a failure, then hides after 7 seconds.

`.toast` inverts the theme: `text` fill with `bg` text, `radius-tile`, `shadow-float`, 14px, `role="status"`. It names
the result with the same verb as the button that caused it ("Dismissed 2.", "Recorded #412 as applied."); failures
begin "Failed: ". On the page it is fixed at the top centre; this preview shows it in place. Static rendition from `src/review/page.ts` @ 75ddccd.
