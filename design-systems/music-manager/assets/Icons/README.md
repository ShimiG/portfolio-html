# Icons

The app's own SVG icons, copied from `PlayerFooter.jsx`, `SharedUI.jsx` and `AddToPlaylist.jsx`. Ink here is `text-secondary` (#b3b3b3); in product they are inline SVG in `currentColor`, so they follow the button's colour (`text-primary` on hover, `theme-accent` when on).

- **Filled, 24px viewBox** (drawn at 20px; previous and next at 24px, play and pause at 22px): shuffle, previous, play, pause, next, repeat, volume-up, volume-off, chevron-up (rotated 180° when Now Playing is open).
- **Stroked, 20px** (1.8px, round caps): add-to-playlist, add-to-queue, check (2px, shown for 1.2s after adding to the queue).
- `volume.svg` is the old speaker without waves; the bar now uses `volume-up.svg` and `volume-off.svg`.
