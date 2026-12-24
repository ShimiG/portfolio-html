# SidePanel

The whole side panel, top to bottom: what the app is, the one button, the result, and the tools.

It opens beside the page in Chrome's side panel, about 360–420px wide, on `page` with 1rem padding. From the top: the app name (`app-name`), the tagline and the disclaimer in `muted`, the full-width **Check this page** button (it reads **Check again** after a check), a live status line, then the result. The result always puts the **Scam check** first, because for most people the scam is the harm, not the AI, and then **Made with AI?**, with findings before items where nothing was found. The reminder that "No clear signs" proves nothing closes the result. The footer, under a 2px `line` rule, holds the tools (see FooterTools) and the version. The picture-check setup card (see SetupCard) sits under the result until the picture check is set up. Static rendition of `apps/extension/src/sidepanel/render.ts` @ 99108f6.
