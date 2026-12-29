# Shimi Goldshlak Projects

A one-page portfolio of selected projects: AI agents, automation pipelines and desktop apps. Each project gets a short description, a strip showing how it moves work from input to result, its main design choices and its tech stack.

Projects covered:

- **Is It Real?**: on-device detector for AI-generated text, images and video
- **Music Manager**: desktop music player that combines several streaming services and local files in one library
- **Job Agents**: multi-agent job search pipeline
- **LinkedIn post pipeline**: GitHub Actions workflow that drafts posts and sends them for approval
- **readme-autoupdate**: weekly workflow that proposes README updates as pull requests
- **Portfolio RAG chatbot**: chatbot that answers questions from my profile and the project documentation, with sources, also used on the page itself

Live at https://shimig.github.io/portfolio-html/. GitHub Pages publishes the contents of `docs/` as the top of the site, so `docs/` is not part of the address.

## Layout

| Path | What it is |
| --- | --- |
| `index.html` | Site entry point. It redirects to `docs/`. |
| `docs/index.html` | The portfolio page. It is a single HTML file with inline CSS. It loads fonts from Google Fonts and the "Ask about me and my projects" chat from [portfolio-rag](https://github.com/ShimiG/portfolio-rag). It also loads a script from there that counts visits with GoatCounter, without cookies; the subpages load it too. |
| `docs/404.html` | Shown for unknown addresses. It sends old links that contain `/docs/` to the right page. |
| `docs/projects/<project>/` | Design system subpages for the projects with a UI (Is It Real?, Music Manager, Job Agents), linked from each project's card. Each page shows the brand book, colours, type, spacing and every component with a live preview. Generated, so don't edit by hand. |
| `docs/projects/is-it-real/evaluation.html` | Is It Real?'s evaluation report as a subpage, linked from the project's card. Generated from `reports/is-it-real/EVAL.md`. |
| `reports/<project>/` | Snapshots of Markdown reports copied from project repositories. `sources.json` records the repository, path and commit of each. |
| `docs/projects/system.css` | Shared styles for the subpages, using the same colours and fonts as the main page. |
| `design-systems/<project>/` | Snapshots of each project's design system (README, tokens, component previews, assets). `sources.json` records where each one was downloaded from. |
| `tools/build_design_pages.py` | Builds `docs/projects/` from `design-systems/` and `reports/`. |
| `tools/build_copies.py` | Builds the standalone HTML and Markdown copies from `docs/index.html`. |
| `html/Shimi Goldshlak Projects.html` | Standalone copy of the portfolio page, with links to the subpages pointing at the live site (`https://shimig.github.io/portfolio-html/…`) so they work outside it. Generated, so don't edit by hand. |
| `md/Shimi Goldshlak Projects.md` | The same content as Markdown. Generated, so don't edit by hand. |
| `.portfolio-sources.json` | Written by the portfolio auto-update workflow. It records which README version of each project repository the page was last checked against. |

## Viewing

There is no build step. Open `docs/index.html` in a browser, or serve the repository root with any static file server. `index.html` will redirect to `docs/`.

## Updating a subpage

The subpages are committed as plain HTML, so the site still has no build step. To refresh one, replace its snapshot (the files in `design-systems/<project>/`, or the report in `reports/<project>/`, updating the commit in `reports/sources.json`), then rebuild and commit both:

```bash
pip install markdown
```

```bash
python3 tools/build_design_pages.py
```

## Updating the copies

After any change to `docs/index.html`, rebuild the standalone copies and commit them with it. The script needs only the standard library:

```bash
python3 tools/build_copies.py
```

`python3 tools/build_copies.py --check` writes nothing and exits with status 1 if a copy is out of date. The copies point the page's relative links at the same paths on the live site (`SITE` in the script), so a new subpage needs no extra step. The build stops if a relative link names a file that doesn't exist under `docs/`.
