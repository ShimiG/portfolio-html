# Button

Text buttons are pills: a fill for the main action, neutral or outlined for the rest; every one scales to .95 when pressed (`.pressable`).

- **Fill pill** (`.fill-pill`): 14px bold, 10×20, `radius-20`. In the `accent` with a black label (`on-accent`) for the app's own actions ("▶ Play all"); in a service `-fill` with its label colour for that service ("Connect YouTube", set with `--pill-fill` / `--pill-on-fill`). Hover darkens slightly (`brightness(.9)`), which keeps every label above 4.5:1. `.is-small`: 8×16, 13px.
- **Neutral pill** (`.btn-neutral`): `surface-400`, hover `surface-500` — Load more, ← Back, Try again.
- **Outline pill** (`.outline-pill`): transparent with a `border-400-aa` edge, hover border `text-primary`.
- **+ Queue** (`.queue-btn`): 12px bold, `accent` outline, `radius-4`; hover `accent-tint`. After a click it reads "✓ Queued" on an `accent` fill with a black label for 1.2s. Tooltip "Add to the end of your queue". Below 760px it shows "+" / "✓" only.
- **Settings button** (`.settings-button`): 13px bold outline pill, `radius-18`; `.is-primary` fills with `accent`.
- **Link** (`.settings-link`): underlined `text-body`; `.is-danger` is `danger-soft` and turns `text-primary` on hover (Disconnect, Remove).

Focus: 2px `text-primary` outline at a 2px offset. Labels are short and sentence case: "Connect YouTube", "Load more", "Play all".
