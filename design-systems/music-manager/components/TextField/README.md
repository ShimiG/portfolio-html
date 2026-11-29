# TextField

Single-line inputs: the search pill, the sign-in fields, settings fields.

- **Search** (`.search-input`): a white pill (`text-primary` ground, `radius-pill`), no border, 10×20, 15px `ink-on-light` text, placeholder "Songs or artists" in `text-subtle`; focus ring 2px `accent`. Results follow the typing: sent after a 350ms pause from two characters; Enter sends at once; clearing the field clears the results. Full width below 760px.
- **Sign-in**: `surface-300`, 1px `border-200`, `radius-6`, 12px padding; placeholder plus `aria-label`.
- **Settings** (`.accounts-field`): 13px bold `text-body` label above, 4px gap; the input is `bg-black` with a 1px `border-300`, `radius-6`, 9×10, 14px; focus 2px `text-primary` outline at 1px.

Help under a field is 12–13px `text-subtle` / `text-muted`, one or two sentences that say what to enter and why.
