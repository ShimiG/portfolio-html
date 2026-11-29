Music Manager is one player for every place your music lives: YouTube, SoundCloud, Audius, Deezer, your own files and your own playlists, in a single desktop and web app. The interface is a dark listening room. The surfaces stay neutral and near-black, so the colour that shows up means something: green for the app's own actions, each service's colour for its own tracks, and the playing track's cover tinting the player. Every control answers the pointer: it lights up on hover, names itself in a tooltip, and gives a little when pressed.

## Content fundamentals

- **Plain and specific.** Say what happened and what to do next: "Your YouTube session has expired. Reconnect your account." "This track is unavailable right now." Never blame the person; never use exclamation marks.
- **"You" and "your"**, never "I" or "we": "Your queue is empty.", "Your Library", "Connect your SoundCloud account to search its catalogue."
- **Keep the button's verb in its confirmation.** Like → "Added to Liked Songs."; + Queue → "Added “Midnight City” to your queue."; a playlist → "Added “Roads” to Late drives."; the play disc → "Playing Late drives."; Connect → "Connected YouTube."
- **Name the service.** Messages are written once per error code and fill in the source's label ("Connect YouTube", "Allow on SoundCloud", "Audius rate limit reached. Try again later.").
- **Casing.** Sentence case for everything ("Create playlist", "Play all", "Load more"), except view names ("Search Results", "Your Library", "Recently Played").
- **Typography in copy.** Real ellipses ("Searching…", "Signing in…"), curly quotes ("No results for “lofi”."), the middle dot as a separator ("YouTube · 24 songs", "Midnight City · M83"), ↗ on links that leave the app. British spelling ("colours", "catalogue", "favourites").
- **Tooltips name, they don't explain**: a verb phrase for a control ("Add to playlist", "Turn shuffle off", "Repeat this track"), "{title} · {artist}" for a track, one short sentence for a badge ("Deezer plays a 30-second preview of this track.").
- **Emoji and glyphs** belong to navigation only: the sidebar (🎵 🔍 📚 🕒 ⚙️) and the service glyphs (▶ YouTube, ☁ SoundCloud, ♫ Audius, ◉ Deezer, 💽 Local Files, 📁 Custom Playlists). Never in messages or tooltips.
- **Help text explains why**, in one or two sentences, in `text-muted` or `text-subtle`: "The password cannot be recovered, so choose one you will remember."

## Visual foundations

### Colour

- **One theme, dark.** Build every screen on `bg-base`; the sidebar is `bg-black`; raised things step up `surface-100` → `surface-200` → `surface-300`, and hover lifts a surface one step (cards `surface-100` → `surface-300`; neutral pills `surface-400` → `surface-500`). The content area runs a gradient from `surface-200` to `bg-base`.
- **Text** steps down `text-primary` (titles, hovered and current items) → `text-strong` (track titles at rest, toasts, tooltips) → `text-body` → `text-secondary` (inactive nav and chips, icons, times) → `text-muted` (artists, sublines, detail) → `text-subtle` (notes, empty states) → `text-faint-aa` (attribution footers, greyed chips). Every one passes 4.5:1 on the surfaces it is used on.
- **`accent` is the app's own colour**, for the app's own actions only: primary pills, the liked heart, + Queue and "✓ Queued", the create tile, the seek fill for sources without a colour. Text on it is `on-accent` (black), never white (2.6:1).
- **Each service has three colours, each with one job:**
  - `service-<name>`: the seek-bar fill while its track plays, and the liked card's edge and gradient. Never under text.
  - `service-<name>-fill`: behind a label — the selected source chip, the account disc, Connect pills. The label is white, except Custom Playlists, which takes `service-custom-on-fill` (black). 4.5:1 or more.
  - `service-<name>-text`: coloured text and glyphs — the chip glyph (always, selected or not), the "{glyph} {Service}" label on rows, cards and the player, the current track's title, the equaliser bars, attribution badges and links. 4.5:1 or more on `bg-base` and `surface-100`.

  Use a service's colours only for that service's own tracks; a source the app does not know yet takes `service-unknown*`.
- **Dynamic theme.** `theme-bg`, `theme-surface` and `theme-accent` are the stock values of variables the app replaces with colours from the playing track's cover (Settings → Appearance), adjusted for legibility and cross-faded over .8s. Use them for the player bar, the Now Playing gradient, the selected tab marker, the volume fill, and shuffle and repeat when on; everything else stays on plain `accent`.
- **States**: `danger` (Logout, error panels, remove from queue), `danger-soft` (destructive links), `warning` (Preview badge), `status-ok` / `status-warn` (account pills), `notice` (the sign-in alert).
- **Washes** are white at low alpha over whatever is beneath: `overlay-row` on hovered or focused track rows, `overlay-hover` on round icon buttons, `overlay-chip-hover` on source chips, `overlay-lyric` on the current lyric. `cover-scrim` darkens a row's cover under its ▶.
- **Rails** stay `rail` (2.1:1 on the bar) on purpose: the fill against them is 3.3:1, and a lighter rail would weaken that.

### Type

- One family: `sans` (Inter, falling back to the system UI face; Inter is not bundled, so most machines show the system font). `mono` for codes, logs and paths.
- Hierarchy comes from **bold weight more than size**: titles, nav, tabs, chips, service labels and button labels are bold; detail, artists and captions are regular in a muted colour.
- Sizes in use: `display` 36, `page-title` 32, `now-playing-title` 26, `section-title` 24, `lyric` 20, `card-heading` 18, `body` / `body-strong` 16 (track titles in rows), `card-title` 14, `label` / `detail` 13, `caption` 12 (service lines, times, tooltips), `badge` 11.
- Times and durations use **tabular numbers**, so they don't jitter as they count.
- Titles, artists and service lines are one line with an ellipsis everywhere except Now Playing; the tooltip carries the whole "{title} · {artist}".

### Space, layout and shape

- Steps come from the code as written: 2 · 4 · 6 · 8 · 10 · 12 · 14 · **15** · 16 · 18 · **20** · 24 · **30** · 32 · 48. Track rows are 8×10 with 2px between them; cards pad 15; grids and sections gap 20.
- **Layout**: a 240px sidebar, a scrolling content column, and the player bar fixed across the bottom (the content keeps `--player-height` plus 20px clear). Cards sit in a `minmax(200px, 1fr)` grid. Now Playing is a full-height drawer that slides up behind the bar.
- **Below 760px** (`narrow-breakpoint`): the sidebar becomes a wrapping bar above the content (no heading); Search and Recently Played lose the Up Next column; rows drop badges and durations and show "+" for "+ Queue"; the player keeps the track, like and transport only. Everything must stay usable at 390px.
- **Shape**: covers `radius-4`; rows, cards, sidebar items, toasts and menus `radius-8`; settings cards `radius-10`; buttons and chips are pills (`radius-16`–`radius-24`), the search field a full pill; icon buttons, transport, play discs and account discs are round.
- **Borders over shadows.** Rows have no rules; lists, cards and settings use 1px `border-100` / `border-200`; control edges are `border-400-aa` (3:1). Shadows only where something floats: `shadow-menu` (menus, tooltips, the play disc), `shadow-toast`, and `shadow-art` under the Now Playing cover.

### Interaction

- **Hover** changes something visible on every clickable thing: a wash or a lifted surface, text to `text-primary`, a border to `text-primary`. Track rows reveal their actions; cards reveal their play disc, which slides up 8px.
- **Press**: every button scales to .95 (`.pressable`, .12s).
- **Tooltips** come after 0.6s of hover and at once on keyboard focus, from `data-tip` (see Tooltip). Every icon-only control has one, matching its `aria-label`.
- **Focus**: a 2px `text-primary` outline at a 2px offset (inset −2px on tabs and lyric lines); a focused card title outlines the whole card; a focused rail gets `shadow-focus-ring`.
- **Small moments**: the heart pops (scale to 1.35, .32s) as it becomes liked; "+ Queue" reads "✓ Queued" for 1.2s; toasts rise 10px as they arrive; the current track's cover shows three equaliser bars while it plays; the player's colours cross-fade over .8s.
- **Touch** (`hover: none`): everything that hover would reveal is always shown.
- **Reduced motion**: every animation and transition is switched off; the controls work the same.
- **Disabled** is opacity .5–.6; an unplayable track is opacity .5 with a not-allowed cursor, no actions, and the tooltip "This track is unavailable right now."

### Motion values

Colour and background changes take `.15s ease` (`--ease-fast` in the app); card hover and the drawer .3s; the play disc .2s; the theme .8s; the tooltip waits `.6s` (`--tooltip-delay`). These live at `:root` in the app and in `components/bundle.css` here, since tokens have no motion family.

### Imagery

- Cover art is the only imagery: square, `object-fit: cover`, `radius-4` (`radius-12` and `shadow-art` in Now Playing). A track without a cover shows the drawn placeholder (Assets → Images).
- Liked playlists without a cover use a 135° gradient from their service colour at 40% to `bg-base`, with a white ♥.

## Iconography

- Player and transport icons are **Material-style 24px filled SVG paths** in `currentColor`: shuffle, previous, play, pause, next, repeat, speaker and muted speaker, chevron. They replaced the old text glyphs (⏮ ⏭), which some systems draw as colour emoji.
- Row and card actions are **20px stroked line icons** (1.8px stroke, round caps): add to playlist, add to queue, the check.
- The like heart is a glyph (♡ / ♥), as are the service glyphs and the ▶ on covers and play discs.
- Every icon is under Assets → Icons, saved with the resting ink `text-secondary` because the asset view shows them as images; in product, inline them with `fill="currentColor"` or `stroke="currentColor"`. There is no icon font and no icon library. `volume.svg` is the old speaker the bar no longer uses; `volume-up.svg` replaced it.

## Components

The cards are the app's real markup and its real stylesheet: `components/bundle.css` is `client/src/interactions.css` and `client/src/App.css` copied unchanged, so the class names (`.track-row`, `.fill-pill`, `.icon-btn`, `[data-tip]` …) are the ones in the code. A few `.force-*` helpers at its end exist only to show hover states in a still preview. There is no JavaScript bundle: the app's components are React views in `client/src/components/`, not a library.

## Logo

The app has no logo of its own: name it in plain type, "Music Manager", bold `sans` (36px on the sign-in screen). The sidebar uses "🎵 Music". The images in the repository's `public/` folder are another company's trademarked mark and the desktop icons are the framework's defaults; neither belongs to Music Manager, so neither is included here.

## Not synced

From ShimiG/music-manager at `main@9aeff9f` (`client/`), after the UI refresh. Tokens are the `:root` block of `client/src/index.css`, the three colours per service in `client/src/utils/services.js`, and the `@property` stock theme in `App.css`. Not carried over: the two motion values as tokens (no motion family; kept in the stylesheet); no font files (Inter is referenced by name only); the placeholder cover's ink lives only inside that image.
