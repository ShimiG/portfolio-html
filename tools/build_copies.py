#!/usr/bin/env python3
"""Build the standalone copies of the portfolio page from docs/index.html.

    html/Shimi Goldshlak Projects.html  the page, with its site-relative
                                        links pointed at the live site (SITE)
                                        so it works outside the site
    md/Shimi Goldshlak Projects.md      the same content as Markdown, made
                                        from the standalone HTML copy

Run it after every change to docs/index.html, then commit all three files:

    python3 tools/build_copies.py

With --check it writes nothing and exits with status 1 if either copy is out
of date. It needs only the standard library.

The page links to its subpages with relative paths such as projects/....
In the copies each becomes the same path on the live site (SITE + path).
The build stops on a relative link whose file does not exist under docs/,
so the copies cannot point at a page the site does not have.

Markdown rules, the layout the Markdown copy has always had:
- Each block (p, h1-h3, caption, nav, footer, list, table) is one paragraph,
  separated by a blank line. Comments, <style> and <title> are dropped.
- Whitespace collapses to one space. Inline elements with no whitespace
  between them are joined directly.
- <strong> becomes **x**, <a href> becomes [x](href), <ol> becomes "1. x"
  lines and <ul> "- x" lines.
- A table is one "| a | b |" line per row, with "| --- | --- |" after the
  first row. Its caption is its own paragraph before it.
"""

import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGE = ROOT / "docs" / "index.html"
HTML_COPY = ROOT / "html" / "Shimi Goldshlak Projects.html"
MD_COPY = ROOT / "md" / "Shimi Goldshlak Projects.md"

# Where docs/ is served on the live site. GitHub Pages publishes the repository
# root, so docs/index.html is at <SITE>docs/ (the root index.html redirects there).
# The copies point each of the page's relative links at the live subpage.
SITE = "https://shimig.github.io/portfolio-html/docs/"
NEW_TAB = ' target="_blank" rel="noopener"'


def build_html_copy(page):
    """Return the page with each site-relative link replaced by its address on the live site."""
    def swap(match):
        href = match.group(1)
        if re.match(r"[a-z][a-z0-9+.-]*:|#", href, re.I):  # absolute, mailto: or an anchor
            return match.group(0)
        path = href.split("#")[0]
        if not (PAGE.parent / path).is_file():
            sys.exit(f"build_copies: the link {href!r} in {PAGE.relative_to(ROOT)} "
                     f"points at no file under docs/, so it would be broken on the site.")
        return f'<a href="{SITE}{href}"{NEW_TAB}>'

    return re.sub(r'<a href="([^"]*)">', swap, page)


SKIP = {"style", "script", "title"}
VOID = {"meta", "link", "br", "img", "hr", "input"}
PARAS = {"p", "h1", "h2", "h3", "caption", "nav", "footer"}
HEADINGS = {"h1": "# ", "h2": "## ", "h3": "### "}


class MarkdownWriter(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.blocks = []
        self.buf = None  # inline text of the current paragraph, list item or table cell
        self.prefix = ""
        self.skip = 0
        self.hrefs = []
        self.list = None  # ("ol" or "ul", items)
        self.table = None  # rows
        self.row = None

    def take_text(self):
        text = re.sub(r"\s+", " ", "".join(self.buf)).strip()
        self.buf = None
        return text

    def handle_starttag(self, tag, attrs):
        if tag in SKIP:
            self.skip += 1
            return
        if self.skip or tag in VOID:
            return
        if tag in PARAS and self.buf is None:
            self.buf, self.prefix = [], HEADINGS.get(tag, "")
        elif tag in ("ol", "ul"):
            self.list = (tag, [])
        elif tag == "li":
            self.buf, self.prefix = [], ""
        elif tag == "table":
            self.table = []
        elif tag == "tr":
            self.row = []
        elif tag in ("th", "td"):
            self.buf = []
        elif tag == "strong" and self.buf is not None:
            self.buf.append("**")
        elif tag == "a" and self.buf is not None:
            self.hrefs.append(dict(attrs).get("href", ""))
            self.buf.append("[")

    def handle_endtag(self, tag):
        if tag in SKIP:
            self.skip -= 1
            return
        if self.skip:
            return
        if tag == "caption" or (tag in PARAS and self.list is None and self.table is None):
            if self.buf is not None:
                text = self.take_text()
                if text:
                    self.blocks.append(self.prefix + text)
        elif tag == "li":
            self.list[1].append(self.take_text())
        elif tag in ("ol", "ul"):
            kind, items = self.list
            marks = [f"{i}. " if kind == "ol" else "- " for i in range(1, len(items) + 1)]
            self.blocks.append("\n".join(m + t for m, t in zip(marks, items)))
            self.list = None
        elif tag in ("th", "td"):
            self.row.append(self.take_text())
        elif tag == "tr":
            self.table.append(self.row)
            self.row = None
        elif tag == "table":
            lines = []
            for i, row in enumerate(self.table):
                lines.append("| " + " | ".join(row) + " |")
                if i == 0:
                    lines.append("| " + " | ".join("---" for _ in row) + " |")
            self.blocks.append("\n".join(lines))
            self.table = None
        elif tag == "strong" and self.buf is not None:
            self.buf.append("**")
        elif tag == "a" and self.buf is not None:
            self.buf.append(f"]({self.hrefs.pop()})")

    def handle_data(self, data):
        if not self.skip and self.buf is not None:
            self.buf.append(data)


def build_markdown(page):
    writer = MarkdownWriter()
    writer.feed(page)
    writer.close()
    return "\n\n".join(writer.blocks) + "\n"


def main():
    check = sys.argv[1:] == ["--check"]
    if sys.argv[1:] and not check:
        sys.exit("usage: python3 tools/build_copies.py [--check]")

    html_copy = build_html_copy(PAGE.read_text(encoding="utf-8"))
    outputs = {HTML_COPY: html_copy, MD_COPY: build_markdown(html_copy)}

    stale = [p for p, text in outputs.items()
             if not p.exists() or p.read_text(encoding="utf-8") != text]
    for path in stale:
        name = path.relative_to(ROOT)
        if check:
            print(f"out of date: {name}")
        else:
            path.write_text(outputs[path], encoding="utf-8", newline="\n")
            print(f"wrote {name}")
    if check and stale:
        sys.exit(1)
    if not stale:
        print("copies are up to date")


if __name__ == "__main__":
    main()
