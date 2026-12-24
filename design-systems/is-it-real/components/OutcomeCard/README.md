# OutcomeCard

One checked item (the page's text, a picture, a video or a site's label) and what was found.

The title is the item's name, a colon and the outcome in words ("Picture 2: Made with AI"), after a Badge. Then a one-line body, **Why** with at most three reasons plus the evidence (who signed it, the tool named, the site's label), an optional `note` in `muted`, and a thumbnail (up to `thumb-max`) when there is one. The tool never says "real" or "human": there are four outcomes.

- **Made with AI** (`.outcome-verified_ai`): `ai` edge and title on `ai-bg`.
- **Likely made with AI** (`.outcome-likely_ai`): the same colours with a **dashed** border, so "likely" differs from "made" by more than one word.
- **No clear signs** (`.outcome-no_clear_signs`) and **Not checked** (`.outcome-not_assessed`): the plain `card` look.

Findings come first. Pictures with exactly the same quiet result share one card ("3 pictures: No clear signs") with their thumbnails behind **Show these pictures**. A video with no file to read offers **Check this video while it plays**. Static rendition of `apps/extension/src/sidepanel/render.ts` @ 99108f6.
