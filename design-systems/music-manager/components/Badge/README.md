# Badge

Small outlined labels: track badges after a row's text, status pills in Settings. Never filled.

- **Track badges** (`.badge`): 11px, 1px border in the text colour, `radius-4`, 1×6 padding. Attribution link (`.is-link`, bold, the service `-text` colour, "SoundCloud ↗", underlined on hover; required by the service's terms). **Preview** (`.is-preview`, `warning`; focusable, tooltip "{Service} plays a 30-second preview of this track."). **Not streamable** (`.is-blocked`, `text-faint-aa` on `border-400-aa`). Hidden below 760px.
- **Status pills** (`.accounts-status`): 12px bold, 3×10, `radius-12`, border in the text colour: `status-ok` (Connected, In sync), `text-secondary` (Not connected, Works without an account), `status-warn` (Not set up, Sign in again). Each has a tooltip saying what it means.
