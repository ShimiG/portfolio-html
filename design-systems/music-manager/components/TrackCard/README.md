# TrackCard

A track or playlist in a grid (Recently Played, the Library): square cover, title, service line; the title button's click area covers the whole card.

- **Card**: `surface-100`, 15px padding, `radius-8`; hover or focus-within `surface-300` over .3s. A focused title button outlines the whole card (2px `text-primary`, 2px offset).
- **Play disc**: 48px white disc (`text-primary`) with a black ▶ (`on-accent`) and `shadow-menu`, 8px in from the cover's bottom right. Hidden at rest; fades in and slides up 8px over .2s on hover or focus; always shown on touch screens. Tooltip and label "Play {name}".
- **Corner actions** (track cards): add to playlist above add to queue, 28px `card-action` squares; the queue button shows a ✓ for 1.2s after adding.
- **Subline**: "{glyph} {Service}" in `service-*-text`, then " · {artist}" or " · {n} songs" in `text-muted`.
- **Liked playlist**: `surface-liked` (hover `surface-liked-hover`), an edge of its service colour at 33%, a ♥ in the service text colour before the name; with no cover, a 135° gradient from the service colour at 40% to `bg-base` with a white ♥.
- **Playlist without a cover**: the service glyph at 56px in `text-faint-aa` on `surface-300`.
- **Grid**: `repeat(auto-fill, minmax(200px, 1fr))`, 20px gap (150px and 15px in Recently Played).

The play disc on a playlist opens it and plays it once its first page of tracks arrives, with the toast "Playing {playlist}.".
