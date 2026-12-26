#!/usr/bin/env python3
"""Build the subpages of the portfolio: design systems and project reports.

Reads each snapshot in design-systems/<slug>/ (the files of a Design System
artifact: README.md, tokens.json, components/, assets/) and writes a static
page to docs/projects/<slug>/:

    index.html      the page: brand book, colour, type, space and shape,
                    icons, components
    tokens.css      CSS custom properties generated from tokens.json
    bundle.css      the app's component stylesheet, copied unchanged
    previews/*.html each component preview as its own small document, loaded
                    in an iframe so the app's CSS cannot touch the portfolio
    assets/*        icons and images the previews and the page use

It also turns each Markdown report in reports/<slug>/ (listed in REPORTS
below) into docs/projects/<slug>/<page>.html.

The output is plain HTML, so the site still has no build step: run this only
after refreshing a snapshot, then commit both.

    pip install markdown
    python3 tools/build_design_pages.py
"""

import html
import json
import re
import shutil
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "design-systems"
OUT = ROOT / "docs" / "projects"

# slug -> the project's id on the main page (its <article id>), used for the back link.
PROJECTS = {
    "music-manager": {"anchor": "music-manager"},
    "job-agents": {"anchor": "job-agents"},
    "is-it-real": {"anchor": "is-it-real"},
}

# Order components by the group their preview declares, most basic first.
GROUP_ORDER = ["Actions", "Inputs", "Forms", "Navigation", "Layout", "Media", "Player",
               "Data", "Status", "Feedback", "Overlays", "Documents"]

FONTS_URL = ("https://fonts.googleapis.com/css2?family=Overpass:wght@400..900"
             "&family=Overpass+Mono:wght@400;500&display=swap")

esc = html.escape


# ---------- Markdown ----------

# Counts visits without cookies; switched on and off in ShimiG/portfolio-rag (config.js, STATS).
STATS = '<script type="module" src="https://shimig.github.io/portfolio-rag/src/stats/page-stats.js"></script>'


def md_to_html(text, shift=1):
    """Render Markdown; push headings down `shift` levels so they sit under the page's own h2."""
    lines = []
    for line in text.splitlines():
        # The READMEs nest lists with 2 spaces; Python-Markdown needs 4.
        m = re.match(r"^( {1,3})(\S.*)$", line)
        lines.append(" " * (len(m.group(1)) * 2) + m.group(2) if m else line)
    out = markdown.markdown("\n".join(lines), extensions=["tables", "sane_lists"])
    if shift:
        out = re.sub(r"<(/?)h([1-6])>", lambda m: f"<{m.group(1)}h{min(6, int(m.group(2)) + shift)}>", out)
    return out


def md_inline(text):
    out = markdown.markdown(text)
    return re.sub(r"^<p>|</p>$", "", out.strip())


def split_readme(text):
    """Return (lede, rest): the first paragraph, and everything after it, minus a leading H1."""
    text = re.sub(r"\A#\s+[^\n]*\n+", "", text.strip() + "\n")
    parts = re.split(r"\n\s*\n", text, maxsplit=1)
    return parts[0].strip(), (parts[1] if len(parts) > 1 else "")


# ---------- Tokens ----------

def themed(value, themes):
    """Normalise a token value to {theme_id: value}; a plain value is the first theme's."""
    if isinstance(value, dict):
        return value
    return {themes[0]: value}


def css_value(v):
    v = str(v)
    return re.sub(r"\{([A-Za-z0-9_.-]+)\}", r"var(--\1)", v)


def token_families(tokens):
    for fam, body in tokens.items():
        if isinstance(body, dict) and isinstance(body.get("tokens"), list):
            yield fam, body["tokens"]


def build_tokens_css(tokens, title):
    themes = [t["id"] for t in tokens["color"]["themes"]]
    blocks = {t: [] for t in themes}
    for fam, items in token_families(tokens):
        for tok in items:
            vals = themed(tok["value"], themes)
            for t in themes:
                if t in vals:
                    blocks[t].append(f"  --{tok['name']}: {css_value(vals[t])};")
    for k, v in tokens["type"]["families"].items():
        blocks[themes[0]].append(f"  --font-{k}: {v};")

    out = [f"/* {title}: generated from design-systems/…/tokens.json by tools/build_design_pages.py */"]
    first = themes[0]
    out.append(":root {\n  color-scheme: %s;\n%s\n}" % (first if first in ("light", "dark") else "normal",
                                                       "\n".join(blocks[first])))
    for t in themes[1:]:
        body = "\n".join("  " + line for line in blocks[t])
        if t == "dark":
            out.append("@media (prefers-color-scheme: dark) {\n  :root {\n    color-scheme: dark;\n%s\n  }\n}" % body)
        elif t == "light":
            out.append("@media (prefers-color-scheme: light) {\n  :root {\n    color-scheme: light;\n%s\n  }\n}" % body)
    return "\n".join(out) + "\n"


def resolve(value, lookup, depth=0):
    """Follow {alias} references to a literal value, for drawing swatches."""
    m = re.fullmatch(r"\{([A-Za-z0-9_.-]+)\}", str(value))
    if m and depth < 8 and m.group(1) in lookup:
        return resolve(lookup[m.group(1)], lookup, depth + 1)
    return value


# ---------- Components ----------

def read_components(src):
    comps = []
    for d in sorted((src / "components").iterdir()):
        prev = d / "preview.html"
        if not d.is_dir() or not prev.exists():
            continue
        raw = prev.read_text()
        head = re.match(r"\s*<!--\s*@dsCard([^>]*)-->", raw)
        attrs = head.group(1) if head else ""
        group = re.search(r'group="([^"]+)"', attrs)
        height = re.search(r"height=(\d+)", attrs)
        readme = d / "README.md"
        comps.append({
            "name": d.name,
            "group": group.group(1) if group else None,
            "height": int(height.group(1)) if height else 160,
            "preview": raw[head.end():] if head else raw,
            "readme": readme.read_text() if readme.exists() else "",
        })
    return comps


def wrap_preview(doc, title, blob_map):
    """Make a preview a standalone page: load tokens.css and bundle.css, point uploads at local files."""
    for blob, path in blob_map.items():
        doc = doc.replace(f"/_blob/{blob}", f"../{path}")
    links = ('<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
             '<link rel="stylesheet" href="../tokens.css"><link rel="stylesheet" href="../bundle.css">'
             '<style>html{background:transparent}body{margin:0}</style>')
    if re.search(r"<head[^>]*>", doc, re.I):
        doc = re.sub(r"<head[^>]*>", lambda m: m.group(0) + links, doc, count=1, flags=re.I)
        doc = re.sub(r'<meta charset="utf-8">(?=.*<meta charset="utf-8">)', "", doc, count=1, flags=re.S)
    else:
        doc = re.sub(r"<body", f"<head>{links}<title>{esc(title)}</title></head><body", doc, count=1, flags=re.I)
    doc = doc.strip()
    if not doc.lower().startswith("<!doctype"):
        doc = "<!doctype html>\n" + doc
    doc = re.sub(r"<html(?![^>]*lang)", '<html lang="en"', doc, count=1)
    return doc + "\n"


# ---------- Page sections ----------

# The ground a theme's swatches sit on: the page background each system builds on.
GROUNDS = {"light": "#ffffff", "dark": "#121212"}


def section_colour(tokens):
    themes = tokens["color"]["themes"]
    ids = [t["id"] for t in themes]
    # A token missing a theme's value inherits the first theme's.
    per_theme = {t: {} for t in ids}
    for tok in tokens["color"]["tokens"]:
        vals = themed(tok["value"], ids)
        for t in ids:
            per_theme[t][tok["name"]] = vals.get(t, vals[ids[0]])
    rows = []
    for tok in tokens["color"]["tokens"]:
        chips, labels = [], []
        for t in themes:
            v = per_theme[t["id"]][tok["name"]]
            shown = resolve(v, per_theme[t["id"]])
            # Draw each value over its own theme's ground, so translucent colours look as they do in the app.
            ground = GROUNDS.get(t["id"], GROUNDS["light"])
            chips.append(f'<span style="background:linear-gradient({esc(str(shown))},{esc(str(shown))}),{ground}"></span>')
            label = esc(str(v))
            labels.append(f"{esc(t['name'])} {label}" if len(themes) > 1 else label)
        rows.append(
            f'<li class="swatch"><span class="chip" aria-hidden="true">{"".join(chips)}</span>'
            f'<span class="swatch-text"><code class="tok">{esc(tok["name"])}</code>'
            f'<span class="val">{" · ".join(labels)}</span>'
            f'<span class="use">{md_inline(tok.get("usage", ""))}</span></span></li>')
    note = ""
    if len(themes) > 1:
        note = (f'<p class="note">Each chip shows the {esc(themes[0]["name"].lower())} value on the left '
                f'and the {esc(themes[1]["name"].lower())} value on the right.</p>')
    else:
        note = f'<p class="note">One theme: {esc(themes[0]["name"])}.</p>'
    return (f'<section id="colour" class="block"><h2>Colour</h2>{note}'
            f'<ul class="swatches">{"".join(rows)}</ul></section>')


def section_type(tokens):
    fams = tokens["type"]["families"]
    out = []
    for g in tokens["type"]["groups"]:
        fam = fams.get(g.get("family", ""), "inherit")
        items = []
        for s in g["styles"]:
            style = [f"font-family:{fams.get(s.get('family', g.get('family')), fam)}"]
            for key, prop in (("fontSize", "font-size"), ("fontWeight", "font-weight"),
                              ("lineHeight", "line-height"), ("letterSpacing", "letter-spacing"),
                              ("textTransform", "text-transform")):
                if key in s:
                    style.append(f"{prop}:{s[key]}")
            spec = " · ".join(str(s[k]) for k in ("fontSize", "fontWeight") if k in s)
            if "lineHeight" in s:
                spec += f" / {s['lineHeight']}"
            items.append(
                f'<li><p class="type-sample" style="{esc(";".join(style))}">{esc(s.get("sample") or s["name"])}</p>'
                f'<p class="type-meta"><code class="tok">{esc(s["name"])}</code> <span class="val">{esc(spec)}</span></p>'
                f'<p class="use">{md_inline(s.get("usage", ""))}</p></li>')
        out.append(f'<h3>{esc(g["name"])}</h3><p class="note mono">{esc(fam)}</p><ul class="type-list">{"".join(items)}</ul>')
    return f'<section id="type" class="block"><h2>Type</h2>{"".join(out)}</section>'


FAMILY_TITLES = {"spacing": "Spacing", "radius": "Radius", "shadow": "Shadow", "size": "Sizes", "zIndex": "Layers"}


def section_shape(tokens):
    ids = [t["id"] for t in tokens["color"]["themes"]]
    parts = []
    for fam, items in token_families(tokens):
        if fam == "color":
            continue
        rows = []
        for tok in items:
            vals = themed(tok["value"], ids)
            v = vals[ids[0]]
            shown = " · ".join(f"{t} {vals[t]}" for t in ids if t in vals) if len(vals) > 1 else str(v)
            demo = ""
            if fam == "spacing":
                demo = f'<span class="demo-bar" style="width:{esc(str(v))}"></span>'
            elif fam == "radius":
                demo = f'<span class="demo-radius" style="border-radius:{esc(str(v))}"></span>'
            elif fam == "shadow":
                demo = f'<span class="demo-shadow" style="box-shadow:{esc(str(v))}"></span>'
            rows.append(f'<tr><th scope="row"><code class="tok">{esc(tok["name"])}</code></th>'
                        f'<td class="val">{esc(shown)}</td><td class="demo">{demo}</td>'
                        f'<td class="use">{md_inline(tok.get("usage", ""))}</td></tr>')
        parts.append(f'<h3>{FAMILY_TITLES.get(fam, fam.title())}</h3>'
                     f'<div class="table-scroll"><table class="tokens"><tbody>{"".join(rows)}</tbody></table></div>')
    return f'<section id="shape" class="block"><h2>Space and shape</h2>{"".join(parts)}</section>'


def section_assets(src, index, slug):
    groups = index.get("groups") or []
    if not groups:
        return "", []
    parts = []
    for g in groups:
        grp = index["assetGroups"].get(g)
        if not grp:
            continue
        readme = src / "assets" / g / "README.md"
        tiles = []
        for name in grp.get("order") or list(grp["files"]):
            tiles.append(f'<li><span class="asset-tile"><img src="assets/{esc(g)}/{esc(name)}" alt="" '
                         f'loading="lazy"></span><code class="tok">{esc(name)}</code></li>')
        intro = md_to_html(split_readme(readme.read_text())[1] or readme.read_text(), shift=2) if readme.exists() else ""
        parts.append(f'<h3>{esc(g)}</h3><div class="prose small">{intro}</div>'
                     f'<ul class="assets size-{esc(grp.get("tile", "m"))}">{"".join(tiles)}</ul>')
    return f'<section id="assets" class="block"><h2>Icons and images</h2>{"".join(parts)}</section>', groups


def section_components(comps):
    def order(c):
        g = c["group"] or "~"
        return (GROUP_ORDER.index(g) if g in GROUP_ORDER else len(GROUP_ORDER), g, c["name"])

    out, nav = [], []
    for c in sorted((c for c in comps if c["name"] != "Cover"), key=order):
        body = re.sub(r"\A#\s+[^\n]*\n+", "", c["readme"].strip())
        cid = "c-" + c["name"].lower()
        nav.append(f'<a href="#{cid}">{esc(c["name"])}</a>')
        out.append(
            f'<article class="component" id="{cid}">'
            f'<div class="component-text"><p class="label">{esc(c["group"] or "Component")}</p>'
            f'<h3>{esc(c["name"])}</h3><div class="prose small">{md_to_html(body, shift=3)}</div></div>'
            f'<div class="component-preview"><iframe src="previews/{esc(c["name"])}.html" '
            f'title="{esc(c["name"])} preview" loading="lazy" data-min="{c["height"]}" style="height:{c["height"]}px"></iframe></div>'
            f'</article>')
    return (f'<section id="components" class="block"><h2>Components</h2>'
            f'<p class="note">Each preview is the app\'s own markup, styled by its own stylesheet.</p>'
            f'<nav class="chips" aria-label="Components">{"".join(nav)}</nav>{"".join(out)}</section>')


# ---------- Build ----------

def build(slug, conf):
    src = SRC / slug
    dst = OUT / slug
    # Clear only what this build writes: the folder can hold other pages (a report).
    for generated in ("previews", "assets"):
        if (dst / generated).exists():
            shutil.rmtree(dst / generated)
    for generated in ("index.html", "tokens.css", "bundle.css"):
        (dst / generated).unlink(missing_ok=True)
    (dst / "previews").mkdir(parents=True)

    index = json.loads((src / "design-system.json").read_text())
    tokens = json.loads((src / "tokens.json").read_text())
    title = index["title"]
    meta = tokens.get("meta", {})
    repo = meta.get("repo")
    ref = meta.get("ref", "")

    # Assets: copy, and map upload ids to their local paths for the previews.
    blob_map = {}
    for g, grp in index.get("assetGroups", {}).items():
        for name, rec in grp["files"].items():
            (dst / "assets" / g).mkdir(parents=True, exist_ok=True)
            shutil.copy(src / "assets" / g / name, dst / "assets" / g / name)
            blob_map[rec["blob"]] = f"assets/{g}/{name}"

    (dst / "tokens.css").write_text(build_tokens_css(tokens, title))
    shutil.copy(src / "components" / "bundle.css", dst / "bundle.css")

    comps = read_components(src)
    for c in comps:
        (dst / "previews" / f"{c['name']}.html").write_text(wrap_preview(c["preview"], c["name"], blob_map))

    lede, rest = split_readme((src / "README.md").read_text())
    assets_html, asset_groups = section_assets(src, index, slug)
    cover = next((c for c in comps if c["name"] == "Cover"), None)

    toc = [("brand-book", "Brand book"), ("colour", "Colour"), ("type", "Type"), ("shape", "Space and shape")]
    if asset_groups:
        toc.append(("assets", "Icons and images"))
    toc.append(("components", "Components"))

    where = f"synced from {repo}" + (f" at {ref.split('@')[-1]}" if ref else "") if repo else ""
    back = f'../../index.html#{conf["anchor"]}'
    cover_html = ""
    if cover:
        cover_html = (f'<figure class="cover"><div class="cover-frame" style="aspect-ratio:960/{cover["height"]}">'
                      f'<iframe src="previews/Cover.html" title="{esc(title)} cover" width="960" '
                      f'height="{cover["height"]}" scrolling="no" tabindex="-1"></iframe></div></figure>')

    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} design system</title>
<meta name="description" content="The design system of {esc(title)}: colour, type, spacing and every component, with live previews.">
<link rel="stylesheet" href="{FONTS_URL}">
<link rel="stylesheet" href="../system.css">
</head>
<body>
<div class="wrap">
  <header class="ds-head">
    <p class="crumbs"><a href="{back}">&larr; All projects</a></p>
    <p class="label">Design system{(" · " + esc(where)) if where else ""}</p>
    <h1>{esc(title)}</h1>
    <p class="lede">{md_inline(lede)}</p>
    <p class="links">{f'<a href="https://github.com/{esc(repo)}" target="_blank" rel="noopener">Repository</a>' if repo else ""}<a href="{back}">Project summary</a></p>
  </header>
  {cover_html}
  <nav class="toc" aria-label="On this page">{"".join(f'<a href="#{i}">{t}</a>' for i, t in toc)}</nav>
  <section id="brand-book" class="block"><h2>Brand book</h2><div class="prose">{md_to_html(rest)}</div></section>
  {section_colour(tokens)}
  {section_type(tokens)}
  {section_shape(tokens)}
  {assets_html}
  {section_components(comps)}
  <footer><a href="{back}">&larr; All projects</a><span>Generated from the project's design system{(" (" + esc(meta.get("synced")) + ")") if meta.get("synced") else ""}.</span></footer>
</div>
<script>
// Scale the fixed-width cover to the column, so it fits from a phone to a wide screen.
for (const frame of document.querySelectorAll('.cover-frame')) {{
  const iframe = frame.querySelector('iframe');
  const fit = () => {{ iframe.style.transform = 'scale(' + frame.clientWidth / iframe.width + ')'; }};
  if ('ResizeObserver' in window) new ResizeObserver(fit).observe(frame);
  fit();
}}
// Grow each preview to its content: the stored heights assume a wider card than this column.
// Same-origin only; opened from disk the browser may block it, and the stored height stays.
for (const iframe of document.querySelectorAll('.component-preview iframe')) {{
  const grow = () => {{
    try {{
      const doc = iframe.contentDocument;
      const h = Math.max(doc.documentElement.scrollHeight, doc.body ? doc.body.scrollHeight : 0);
      iframe.style.height = Math.max(+iframe.dataset.min, h) + 'px';
      if (!iframe._watched && 'ResizeObserver' in window) {{
        iframe._watched = true;
        new ResizeObserver(grow).observe(doc.body);
      }}
    }} catch (e) {{}}
  }};
  iframe.addEventListener('load', grow);
  if (iframe.contentDocument && iframe.contentDocument.readyState === 'complete') grow();
}}
</script>
{STATS}
</body>
</html>
"""
    (dst / "index.html").write_text(page)
    print(f"built docs/projects/{slug}/ ({len(comps)} previews)")


# ---------- Reports ----------

# Markdown reports from a project's repository, shown as a page of their own.
# slug -> where the snapshot came from, and the project's id on the main page.
REPORTS = {
    "is-it-real": {"anchor": "is-it-real", "file": "EVAL.md", "page": "evaluation.html",
                   "title": "Is It Real?", "kind": "Evaluation report"},
}


def build_report(slug, conf):
    src = ROOT / "reports" / slug / conf["file"]
    sources = json.loads((ROOT / "reports" / "sources.json").read_text())[slug]
    repo, commit = sources["repo"], sources.get("commit", "")
    dst = OUT / slug
    dst.mkdir(parents=True, exist_ok=True)

    lede, rest = split_readme(src.read_text())
    # Relative links point into the project's repository; send them to GitHub.
    base = f"https://github.com/{repo}/blob/main/"

    def absolute(m):
        target = m.group(2)
        if re.match(r"[a-z]+:|#", target):
            return m.group(0)
        return f"[{m.group(1)}]({base}{target})"

    rest = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", absolute, rest)
    lede = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", absolute, lede)
    body = md_to_html(rest)
    body = re.sub(r'<a href="(https?://[^"]+)"', r'<a href="\1" target="_blank" rel="noopener"', body)
    lede_html = re.sub(r'<a href="(https?://[^"]+)"', r'<a href="\1" target="_blank" rel="noopener"', md_inline(lede))

    # A table of contents from the report's own sections, with ids to jump to.
    toc = []

    def anchor(m):
        text = re.sub(r"<[^>]+>", "", m.group(1))
        sid = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
        toc.append(f'<a href="#{sid}">{text}</a>')
        return f'<h2 id="{sid}">{m.group(1)}</h2>'

    body = re.sub(r"<h3>(.*?)</h3>", anchor, body)  # README ## sit one level down; lift them to section titles
    back = f'../../index.html#{conf["anchor"]}'
    source_link = f"https://github.com/{repo}/blob/main/{conf['file']}"

    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(conf["title"])} {esc(conf["kind"].lower())}</title>
<meta name="description" content="{esc(conf["kind"])} of {esc(conf["title"])}: what it catches, what it misses, and how that was measured.">
<link rel="stylesheet" href="{FONTS_URL}">
<link rel="stylesheet" href="../system.css">
</head>
<body>
<div class="wrap">
  <header class="ds-head">
    <p class="crumbs"><a href="{back}">&larr; All projects</a></p>
    <p class="label">{esc(conf["kind"])} · from {esc(repo)}{(" at " + esc(commit)) if commit else ""}</p>
    <h1>{esc(conf["title"])}</h1>
    <p class="lede">{lede_html}</p>
    <p class="links"><a href="https://github.com/{esc(repo)}" target="_blank" rel="noopener">Repository</a><a href="{source_link}" target="_blank" rel="noopener">Report on GitHub</a><a href="{back}">Project summary</a></p>
  </header>
  <nav class="toc" aria-label="On this page">{"".join(toc)}</nav>
  <div class="prose report">{body}</div>
  <footer><a href="{back}">&larr; All projects</a><span>Copied from {esc(conf["file"])} in the project's repository.</span></footer>
</div>
{STATS}
</body>
</html>
"""
    (dst / conf["page"]).write_text(page)
    print(f"built docs/projects/{slug}/{conf['page']}")


if __name__ == "__main__":
    for slug, conf in PROJECTS.items():
        build(slug, conf)
    for slug, conf in REPORTS.items():
        build_report(slug, conf)
