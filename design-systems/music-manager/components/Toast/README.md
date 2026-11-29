# Toast

Short confirmations that stack bottom right and leave on their own; error panels and the connect banner for what needs action.

- **Toast** (`.toast`): `surface-200`, 1px `border-200` (hover `border-400-aa`), `radius-8`, 10×14, `text-strong`, `shadow-toast`. Rises 10px and fades in over .22s. 20px from the right, 110px from the bottom (clear of the player), 8px apart, at most four, 360px wide; a click dismisses. `role="status"`, `aria-live="polite"`.
- **Timing**: confirmations 2.8s; warnings (`toast-warning-border`) and errors (`toast-error-border`) 6s, because they say what to do next.
- **Copy**, keeping the button's verb: "Added to Liked Songs." / "Removed from Liked Songs.", "Added “{title}” to your queue.", "Added “{title}” to {playlist}.", "Playing {playlist}.", "Connected {Service}." / "Disconnected {Service}.".
- **Error panel** (`.error-panel`): `danger-tint`, 1px `danger`, `danger` text centred, `radius-8`, 20px padding; when reconnecting helps, a fill pill in the service colour.
- **Connect banner** (`.connect-banner`): `surface-100`, 1px `border-200`, `radius-12`, 15×20; `text-secondary` copy and a fill pill per service that still needs connecting.
