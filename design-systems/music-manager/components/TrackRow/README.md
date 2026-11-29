# TrackRow

One track in a list (search results, playlists): the cover, title and service line are one button that plays it; actions appear on hover or focus.

- **Row**: 8×10 padding, `radius-8`, no border; rows sit 2px apart (the gap is padding on the row's slot, so the virtual list measures it). Hover or focus-within: `overlay-row`.
- **Play button**: an `aria-label` of "Play {title}" or "Pause {title}" (the current track pauses). Its wrapper carries the tooltip "{title} · {artist}", aligned to the start, which also shows titles cut by the ellipsis.
- **Cover** (50px, 60px in search, `radius-4`): on hover a `cover-scrim` layer with ▶; on the current track the layer stays, with three equaliser bars in the service's `-text` colour while it plays.
- **Title**: 16px bold, one line, `text-strong` (`text-primary` on hover); the current track's title takes its service `-text` colour.
- **Second line**: "{glyph} {Service}" bold 12px in `service-*-text`, then " · {artist}" in `text-muted`.
- **Badges** after the text: attribution link, Preview, Not streamable (see Badge).
- **Actions** (`.hover-reveal`, .15s fade; always shown on touch screens): like toggle (36px), add to playlist (36px), "+ Queue". The duration sits last, 12px `text-secondary`, tabular numbers.
- **Unavailable**: opacity .5, not-allowed cursor, no actions, tooltip "This track is unavailable right now."
- **Below 760px**: no badges or duration; "+ Queue" shows "+" only (its accessible name stays "Add to queue").

The consumer supplies the track (`title`, `artist`, `source`, `durationSec`, `playable`, `preview`), what play, queue, like and unlike do, and whether add-to-playlist applies.
