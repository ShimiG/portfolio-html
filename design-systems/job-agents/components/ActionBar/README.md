# ActionBar

The bar for the jobs you have picked: it floats over the bottom of the list and rises in when you pick one.

`.actions.show` is a `card` bar at `radius-float` with `shadow-float`, centred at `content-width` (at most the screen
minus 24px), 16px above the bottom edge. It slides up 12px and fades in over 0.22s when it appears (none under reduced
motion), and is hidden while nothing is picked. The `.inner` row holds the count in bold, a `.hint`, then the buttons,
with the primary last. This preview shows it in place. Static rendition from `src/review/page.ts` @ 75ddccd.
