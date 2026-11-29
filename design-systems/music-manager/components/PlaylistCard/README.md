# PlaylistCard

A playlist in the Library grid; also the Liked Songs card and the create tile.

Same card as TrackCard (`surface-100`, hover `surface-300`, the title button covering the card, the play disc on the cover) with a 16px title. Subline "{glyph} {Service}" in `service-*-text`, then " · {n} songs" in `text-muted`.

- **Liked**: `surface-liked` (hover `surface-liked-hover`), an edge of the service colour at 33%, a ♥ in the service text colour before the name; with no cover a 135° gradient from the service colour at 40% to `bg-base` with a white ♥.
- **No cover**: the service glyph, 56px, `text-faint-aa` on `surface-300`.
- **Play disc**: opens the playlist and plays it once its first page arrives; toast "Playing {playlist}.".
- **Create tile** (Custom Playlists only): 2px dashed `accent` border on `accent-tint`, a 40px "+" and "Create playlist" in `accent`, at least 200px tall; hover `accent-tint-strong`. It turns into a small form in place (name field, Create in `accent` with black text, Cancel).
