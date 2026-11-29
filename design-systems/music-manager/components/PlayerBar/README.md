# PlayerBar

The bar across the bottom of every screen: the playing track, transport and seek, volume.

- **Bar**: fixed to the bottom (`z-player`) on `theme-surface`, which follows the cover art and cross-fades over .8s; 1px `surface-300` top edge; 12×20 padding. It publishes its height as `--player-height` for the Now Playing drawer.
- **Track** (30%): a button that opens Now Playing — 56px cover, bold title, "{glyph} {Service}" in `service-*-text` then the artist in `text-muted`, a chevron that turns 180° when open. Tooltip "{title} · {artist}". A like toggle follows where the source can like and is connected.
- **Transport**: shuffle, previous, play/pause, next, repeat — 40px round icon buttons with the hover wash and press scale, 12px apart. Play/pause is the white disc. Shuffle and repeat turn `theme-accent` when on and set `aria-pressed`. Tooltips: "Shuffle" / "Turn shuffle off", "Previous", "Play" / "Pause", "Next", "Repeat this track" / "Turn repeat off". Previous restarts the track once more than 3 seconds have played.
- **Seek**: a 16px hit area drawing a 4px rail (`rail`) that grows to 6px on hover or focus, when the 12px white thumb shows. The fill is the playing track's service colour (`service-*`). Arrow keys seek ±5s. Label "Seek, {pos} of {duration}"; times 12px `text-secondary` in tabular numbers.
- **Volume** (30%): mute button (speaker / muted icons, tooltip "Mute" / "Unmute") and a 96px rail filled with `theme-accent`; arrow keys ±5%.
- **Below 760px**: track, like and transport only.
