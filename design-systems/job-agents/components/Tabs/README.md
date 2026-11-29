# Tabs

The page's main navigation between pipeline stages, with a count on each tab.

`.tabs` is a row of plain words over a `line` hairline. The open tab (`aria-selected=true`) is `text` at 650 with a
3px `accent` underline, rounded on top. Counts (`.n`) are quiet `muted` numbers; `.n.hot` becomes an `accent` pill when
the stage needs you (jobs on your shortlist, applications waiting for approval). On a phone the row scrolls sideways
instead of wrapping. Use `role="tablist"` and `role="tab"`. Static rendition from `src/review/page.ts` @ 75ddccd.
