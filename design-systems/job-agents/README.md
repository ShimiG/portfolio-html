# Job Search Agent

A quiet working tool for one person following an AI job search: a calm review page that reads like
a queue you work down, where matches arrive, get picked, tailored and sent, and a plain A4 CV that a recruiter's parser can
read. The system is taken from the code of `ShimiG/job-search-agent-wf`.

**Source of truth: `src/design/tokens.ts`.** It holds every colour (light and dark), the shadows and
the two font stacks, under the same names as here. The review page (`src/review/page.ts`) builds its
`:root` blocks from it, the CV renderer (`src/tailor/render.ts`) its colours and font, and the
Submitter (`src/submit/form.ts`) its form outline. Change a colour there, not in a stylesheet, then
re-sync this system. `test/design-tokens.test.ts` fails if a text pair drops below 4.5:1, if the
page uses a `var(--x)` that is not a token, or if a colour is written straight into the page's CSS.
Synced at `75ddccd` (the smoother redesign) on branch `claude/busy-albattani-q1w9ay`, not yet merged
to `main`; the token file itself is on `main` since #21.

## Principles

- **The data is the decoration.** Neutral grey surfaces, one blue for action, and colour only where it
  carries meaning: a score tier, a warning, an error. No gradients, no illustrations, no icons.
- **Surfaces before lines.** The list is one sheet with hairlines between jobs, not a stack of outlined
  boxes. Tags and secondary buttons are filled, never outlined. Shadows say how far something sits
  above the page: `shadow` for the sheet, `shadow-raised` for small lifted parts, `shadow-float` for what
  floats over the page.
- **One bold element.** The score ring is the thing the page is remembered by; everything around it
  stays quiet.
- **System fonts.** The page uses the platform UI face (`sans`) so it opens instantly from a local
  server; the CV uses `cv`, a stack that every PDF renderer has, with Hebrew coverage in both.
- **Both themes, from the OS.** Light and dark follow `prefers-color-scheme`; nothing is themed by hand.
- **Plain markup, no build.** Components are CSS classes on ordinary elements (see
  `components/bundle.css`), written by a small client script.

## Content fundamentals

The voice is a direct, plain-spoken assistant that tells you what will happen and what you need to do.

- Sentence case everywhere: "Job search run", "Add a job", "Ready to send", "Below cutoff".
- Labels say what a choice does, after a colon: "Assist: fills the form, you click Submit",
  "Prepare: fills and screenshots, never submits".
- Empty states say why the list is empty and what to try next: "Nothing on your shortlist. Run Scout,
  or check Below cutoff."
- Errors name the cause: "Failed: …", "You have the maximum of 20: remove one to add another."
- The agents have names and keep them: Scout, Tailor, Submitter, Archiver.
- CV bullets (from `src/tailor/style.ts`) open with an active past-tense verb, use digits, have no
  pronouns or praise words ("innovative", "seamlessly"), and stay within about two lines (190 characters).

## Colour

| Role | Tokens | Rule |
| --- | --- | --- |
| Surfaces | `bg`, `card`, `sel` | `bg` behind everything, `card` for anything you act on, `sel` for what is picked. |
| Text | `text`, `muted` | `muted` for meta, hints, tag labels; never for something you must read to act. |
| Edges | `line` | Hairline 1px: between rows, under the tabs, around inputs. |
| Fills | `low-bg` | Tags, secondary buttons, tracks: the quiet fill that replaces outlines. |
| Action | `accent`, `accent-text` | One primary button per area; the same blue marks the open tab, progress and keyboard focus. |
| Score tiers | `good` ≥75 · `ok` 65–74 · `warn` 55–64 · `low` <55 | The ring's filled arc; its `-bg` tint is the rest of the ring. The thresholds come from `scoreClass()` in the page. |
| Problems | `danger`, `danger-bg` | Errors and destructive buttons only. |
| CV | `cv-*` | Print palette: ink greys plus `cv-heading` navy; same in both themes. |

**Contrast.** Every text colour passes 4.5:1 on its own tint and on `card`, `bg` and `sel`, in both
themes, and the test suite keeps it that way. The light theme's status colours were darkened one step
to get there (hue and saturation kept, tints unchanged; dark mode needed no change):

| Token | Was | Now | On its tint |
| --- | --- | --- | --- |
| `good` | `#1e8a4c` (3.9:1) | `#1b7b44` | 4.7:1 |
| `ok` | `#0f7f86` (4.2:1) | `#0e767d` | 4.7:1 |
| `warn` | `#a86400` (4.2:1) | `#9c5d00` | 4.7:1 |
| `low` | `#7a808a` (3.5:1) | `#656a73` | 4.8:1 |
| `danger` | `#c23a32` (4.48:1) | `#bc3831` | 4.7:1 |

Score tiers differ in hue but only a little in lightness, so the score is always printed as a number
too; never show a tier by colour alone.

## Typography

`sans` at 15px / 1.5 is the base. The scale is small and set by role (see the Typography tokens):
`page-title` 24 at 650 with -0.015em tracking, `dialog-title` 19, `panel-title` 17, `job-title` 16,
`score` 15 inside the ring, `body` 15, `meta` and `subhead` 14, `small` 13, `caption` 12. Headings are in
sentence case at weight 650; nothing is set in all caps. Numbers that line up (scores, stats, tables) use
`font-variant-numeric: tabular-nums`. A summary stays under 68 characters a line.

The CV is set in points on A4 with 15 × 17mm margins: `cv-name` 20pt, `cv-headline` 11.5pt, `cv-body`
10.3pt / 1.42, `cv-section` 10pt caps, `cv-meta` 9.3pt. Ligatures are turned off so that text extracted
from the PDF matches what was written. To fit a page count the compact layout goes to 10pt / 1.33 and
12.7 × 14mm margins, and no smaller.

## Space, shape, layout

- Spacing steps: 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 28 (`space-*`). 8 is the default gap; a job row and a
  panel are padded 18 × 20; 16 is the side gutter.
- Radii grow with the size of the thing: `radius-small` 8 for small buttons, `radius-control` 10 for
  buttons and inputs, `radius-tile` 12, `radius-float` 14 for the action bar, `radius-card` 16 for the list
  sheet and panels, `radius-dialog` 18, `radius-pill` for tags and tracks.
- One column, `content-width` 940px. The header puts the title and run buttons on one line, the status
  and Submitter mode under them. A job row is a three-column grid: checkbox 24px, score ring
  `score-column` 44px, body. Under 640px it narrows to 20 / 40px, the header stacks, and the tabs scroll
  sideways instead of wrapping.
- The bar for picked jobs floats 16px above the bottom of the screen and appears only once something is
  picked.

## Iconography

There are none. The only glyphs are text characters: "·" between meta items, "–" for a missing score,
"…" while loading, "↗" on links that open a new tab; plus two drawn in CSS: the spinner (a `low-bg` ring
with an `accent` top) and the disclosure chevron. Keep it that way: a word
is clearer than an icon in a tool that is read more than it is scanned.

## Motion

Motion only answers something you did. The action bar rises in (0.22s) when you pick a job, a dialog eases
up 8px as it opens, the disclosure chevron turns and the switch knob slides (0.15s), and button fills fade
on hover. The one motion of its own is the spinner (0.8s linear) while an agent works. All of it stops under
`prefers-reduced-motion`.

## Not synced

- **No logo, icons or font files** exist in the repository, so the system has none; the name is set in type.
- **Components** are plain CSS classes, not a component library. So `components/bundle.css` is the page's
  stylesheet as the page generates it (tokens filled in, `:root` blocks left to tokens.css), and each component's preview is a **static rendition** of its markup
  styled by it. There is no `bundle.js`.
- **CV styles** are kept as type styles and `cv-*` colours; their CSS (`BASE_CSS` in
  `src/tailor/render.ts`) is not in `bundle.css`, because its element selectors (`h1`, `h2`, `ul`, `p`) would restyle every preview.
  The CvPage preview scopes it instead.
- **Converted units:** CV sizes in pt are written in px (1pt = 1.333px); each style's note gives the pt value.
- **Tokens the code doesn't share:** spacing, radii, type sizes and the `size` widths are each used by one
  stylesheet only, so they are documented here but not in `src/design/tokens.ts`.
- **Skipped values:** `.tag` padding 2 × 9px, `.btn` 8 × 14px, `.btn.small` 5 × 11px and the 3px tab
  underline fall between spacing steps and stay in `bundle.css` only.
- **Kept but unused:** `radius-bar` (bar charts are pills now) and the `eyebrow` type style (no more all-caps
  headings) no longer appear in the code. They stay until someone decides to remove them.
