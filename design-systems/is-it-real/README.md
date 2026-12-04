Is It Real? checks a page for scam warning signs and AI-made content, on the person's own computer, and says what it found in plain words. Its interface is the browser extension's side panel, and it is built for older eyes first: 18px text that never gets smaller, text contrast of at least 7:1, buttons at least 54px tall, a thick focus ring, and no meaning carried by colour alone. It looks like a calm, well-printed form, not a security dashboard: white or near-black ground, grey cards, and colour only on a result that needs attention.

## Principles

- **Scam first.** The Scam check always comes before Made with AI?, because for most people the scam is the harm, not the AI (decision record 0007).
- **Words carry the meaning.** Every result is a sentence and a symbol (⚠, AI, AI?, •, –) as well as a colour, so it reads the same in greyscale, to a screen reader and aloud.
- **Never claim more than was found.** There is no "real", "human" or "safe" outcome. The four outcomes are Made with AI, Likely made with AI, No clear signs and Not checked, and the panel closes with the reminder that "No clear signs" proves nothing.
- **Quiet unless it matters.** Low scam risk and quiet outcomes keep the plain `card` look. Colour is spent only on high or medium scam risk and on AI findings.
- **Big, plain and still.** One size step up for everything, a Larger text switch for more, no animation, no icons to learn.

## Content fundamentals

The wording rules are the project's own (`packages/core/src/reasons/en.ts`, decision record 0002), and the plugin and the extension share them, so both say the same thing.

- **Plain words, no jargon, no bare percentages.** "Its digital signature (Content Credentials) says an AI tool made it." A term like C2PA appears only in brackets after the plain name.
- **Never "human", "real" or "safe", never an accusation.** "We did not find clear signs of AI. That does not prove a person made it." Never "this person used AI".
- **Say what to do.** Advice is short imperatives: "Do not pay, and do not share codes or passwords." "Call a family member or someone you trust before doing anything."
- **Name the item, then the outcome.** "Picture 2: Made with AI", "Video 1: Not checked", "3 pictures: No clear signs".
- **"We" for the tool, "you" for the person.** "We could not check this item." "You can keep using the browser."
- **Explain limits where they apply.** "It is not 100% accurate. It can miss things and it can be wrong, so treat a result as a hint, not as proof."
- **Sentence case, real ellipses and curly quotes**: "Checking the page…", “Made with Midjourney”. Every sentence the extension shows lives in `apps/extension/src/strings.ts`, so other languages can be added without touching code.

## Colour

Two themes, following the system setting (`prefers-color-scheme`). Each token has a light and a dark value.

| Role | Tokens | Rule |
| --- | --- | --- |
| Ground | `page`, `card` | `page` behind everything; `card` for every result card and the setup card. |
| Text | `text`, `muted` | `muted` for the tagline, disclaimer, notes, quotes and version, never for a result. |
| Edges | `line` | Every 2px border: cards, buttons, badges, the footer rule, thumbnails. |
| Action | `accent`, `focus` | The primary button and toggles that are on; the focus ring. A label on `accent` is `page`. |
| Scam, high | `danger`, `danger-bg` | Edge and headline of the high-risk scam card, on its tint. |
| Scam, medium | `warn`, `warn-bg` | Edge and headline of the medium-risk scam card, on its tint. |
| AI found | `ai`, `ai-bg` | Edge and title of Made with AI and Likely made with AI, on their tint. |

**Contrast, measured.** Every text colour is at least 7:1 on every ground it is used on, in both themes: `text` 14:1 or more, `muted` 8.3:1 or more, and the result colours on their own tints 7.1:1 (`danger`, light) to 9.0:1. Borders and the focus ring are 6.1:1 or more, twice the 3:1 they need. The three result colours differ in lightness as well as hue, and each also has its own symbol and words.

## Type

One family, the system UI face (`sans`), so the panel opens instantly and looks native. The root size is 18px (`base-font`), set explicitly because Chrome gives extension pages a smaller default; **Larger text** raises it to 22px (`base-font-large`) and everything scales with it, since every size is in rem. Line height is 1.5 throughout.

The scale is short and set by role: `app-name` 1.6rem, `section-title` 1.3rem, `headline` and `button-primary` 1.25rem, `card-title` 1.05rem, and `body` 1rem. Nothing is smaller than the base. Headings, titles and advice are bold; everything else is regular.

## Space, shape, layout

- One column, the width of the side panel (about 360–420px), with 1rem padding.
- Spacing is in rem, so it grows with Larger text: 0.25 under headings, 0.5 under section titles, 0.75 under paragraphs and lists, 1 between cards, 1.5 above the setup card and the footer.
- Cards: 2px `line` border, a 0.6rem left edge in the result's colour, `radius-control` (0.5rem), 0.9 × 1rem padding. A dashed border marks the "likely" outcome.
- Buttons: at least 3rem tall, 2px border, `radius-control`. The primary button is full width.

## Iconography

There is no icon set. The only symbols are text characters inside a Badge: ⚠ for a scam warning, AI and AI? for the two AI outcomes, • for nothing found and – for not checked. Each is hidden from screen readers because the words beside it say the same. Keep it that way: a word is clearer than an icon for the people this is for.

The marks (Assets → Logos) are a magnifying glass on a blue square: the extension's has a question mark, the Claude plugin's a yellow check.

## Motion

None. The panel does not animate; progress is shown in words and a plain bar. Under `prefers-reduced-motion` even smooth scrolling is switched off.

## Components

The cards are the extension's real markup and its real stylesheet: `components/bundle.css` is `apps/extension/src/sidepanel/style.css`, unchanged except that its colour variables come from the tokens. The panel builds its markup in `apps/extension/src/sidepanel/render.ts`, setting every text as text, never as HTML, so nothing from the page can run in the panel. There is no component library and no JavaScript bundle.

## Not synced

From ShimiG/is-it-real at `main@99108f6` (`apps/extension`). Not carried over: the Claude plugin's output, which is text in a chat, not an interface; the extension's toolbar badge mark, which is drawn by Chrome; and the large-text sizes as separate tokens, since every size is in rem and scales from `base-font-large`.
