# Badge

A short symbol before a result's words, so the meaning never rests on colour alone.

`.badge`: bold, at least 2.2rem wide, centred, a 2px border in the current text colour, `radius-badge`. It takes the colour of its title, so it is `danger` or `warn` on a scam card and `ai` on an AI card. The symbols: **⚠** for a scam warning (high or medium), **•** for one small sign or none, **AI** for Made with AI, **AI?** for Likely made with AI, **•** for No clear signs and **–** for Not checked. The badge is `aria-hidden`: the words after it say the same thing to a screen reader. Static rendition of `apps/extension/src/sidepanel/render.ts` @ 99108f6.
