# ScamCard

The first thing in every result: whether the page shows scam warning signs, and what to do.

A `.card` (2px `line` border, 0.6rem left edge, `radius-control`) holding the **Scam check** title and a headline: a Badge and one sentence. Four risks:

- **High** (`.scam-high`): `danger` edge and headline on `danger-bg`. "Warning: this page looks like a scam."
- **Medium** (`.scam-medium`): `warn` edge and headline on `warn-bg`. "Be careful: this page has some warning signs."
- **Low** (`.scam-low`) and **none** (`.scam-none`): the plain `card` look, on purpose. One small sign on its own is not a warning, so it looks like "nothing found", with the sign named.

Under the headline, **Why** lists at most three reasons, each with the words found on the page in `muted` (`.quote`, at most 120 characters). **What should I do?** follows with the advice in bold. Reasons and advice come from the shared core, so the Claude plugin says the same thing. Static rendition of `apps/extension/src/sidepanel/render.ts` @ 99108f6.
