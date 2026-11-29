# Sidebar

The left column: the name, four views and Logout.

240px wide, `bg-black`, 20px padding, a 1px `border-200` right edge. Items are full-width buttons with 10px padding and `radius-8`, 16px bold, 2px apart, each led by its emoji (🔍 📚 🕒 ⚙️): `text-secondary` at rest; hover and the current view (`aria-current="page"`) are `text-primary` on `surface-100`. Logout sits at the bottom in `danger`, shrink-wrapped to its label, with a `danger-tint` hover.

Below 760px the sidebar becomes a wrapping bar above the content, without the "🎵 Music" heading. While the player bar is showing, the column keeps 100px clear at the bottom.
