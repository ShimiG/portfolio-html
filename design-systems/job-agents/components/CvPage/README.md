# CvPage

The tailored CV as Tailor renders it to an A4 PDF: name, headline, contact line, then ruled sections.

It uses only the `cv-*` colours, which do not change with the theme, and the `cv` font stack. The one colour is the navy `cv-heading` on
uppercase section titles over a `cv-rule` line. Entries put a bold title and dates on one line, with bullets underneath.
Ligatures are off so the PDF text parses cleanly. Bullets follow the rules in `src/tailor/style.ts`: an active verb,
digits, no pronouns, about two lines at most. The consumer supplies the CV content; right-to-left (Hebrew) sets `dir="rtl"`.
A scoped static rendition of `BASE_CSS` from `src/tailor/render.ts`.
