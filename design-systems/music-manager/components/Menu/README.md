# Menu

The add-to-playlist menu: a short list of the user's playlists and a field to create one and add in the same step.

Hangs 6px below its button's right edge (or from the left edge when a card in the first column has no room), `z-menu`. `surface-300`, 1px `border-300`, `radius-8`, `shadow-menu`, 6px padding, 220–300px wide, at most 260px tall and scrolling. Items: 13px `text-strong`, 8×10, `radius-4`, one line; hover or focus `menu-hover`. Notes ("Loading…", "No playlists yet") in `text-subtle`. The new-playlist row sits under a `border-300` rule: a small `surface-100` field and an `accent` "Add" with a black label. Escape or a click outside closes it; while it is open the row's actions stay visible and the button's tooltip is off.
