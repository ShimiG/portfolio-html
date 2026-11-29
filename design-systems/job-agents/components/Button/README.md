# Button

A button for every action on the review page: filled, never outlined, in four variants.

- **Default** (`.btn`): `low-bg` fill, `text` label, 14px weight 600, `radius-control`; `line` fill on hover.
- **Primary** (`.btn.primary`): `accent` fill with `accent-text`, slightly darker on hover. Only the action that moves
  work forward gets it: "Run Scout", "Send to Tailor", "Approve and send".
- **Small** (`.btn.small`): 13px at `radius-small`, used inside a job row ("Paste application link", "I applied myself").
- **Danger** (`.btn.danger`): `danger` text with no fill until hover (`danger-bg`). In a job's action row it sits at the
  far right, away from the other buttons, so it is hard to hit by mistake.
- Disabled is 45% opacity. Labels never wrap.

The consumer provides the label, written as a verb in sentence case. Use `<button type="button">`. Static rendition from `src/review/page.ts` @ 75ddccd.
