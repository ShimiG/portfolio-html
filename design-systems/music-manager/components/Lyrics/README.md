# Lyrics

Synced lyrics beside the Now Playing cover; each line is a button that seeks to it.

Lines (`.lyrics-line`) are 20px bold at 1.35, 7×10, `radius-8`: upcoming `text-secondary`, sung (`.is-past`) `text-past`, current (`.is-current`) `text-primary` on `overlay-lyric`; hover `text-primary`. The list scrolls on its own and follows the music; colour changes fade over .2s (none with reduced motion). Unsynced lyrics are plain 17px at 1.6 in `text-lyric`. The credit line (`.lyrics-credit`) is 12px `text-dim`. Empty and error states use an 18px bold `text-primary` title, 14px `text-secondary` copy, and outline or `theme-accent` pill buttons (`.lyrics-button`).
