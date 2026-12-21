#!/usr/bin/env python3
"""Build the review copy of the site into docs/ (served by GitHub Pages).

The review copy:
  - shows a "Draft for review" banner on every page and asks search engines not to index it
  - shows the sections and links hidden at launch, each marked "Hidden at launch"
The launch files at the top level are left unchanged.

Run from the site folder:  python3 tools/build-review.py
"""
import re, shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs"

BANNER = ('<div class="review-banner">DRAFT FOR REVIEW: not the live site. '
          'Sections marked <span class="review-tag">Hidden at launch</span> will not appear when the site goes live.</div>')
TAG = '<span class="review-tag">Hidden at launch</span>'
NAV_TAG = '<span class="review-tag review-tag--nav">Hidden</span>'
STYLE = """<meta name="robots" content="noindex, nofollow" />
  <style>
    .review-banner{position:fixed;bottom:0;left:0;right:0;z-index:9999;background:#ffd400;color:#1a1a1a;
      font:600 0.85rem/1.4 Inter,system-ui,sans-serif;text-align:center;padding:0.55rem 1rem;box-shadow:0 -2px 8px rgba(0,0,0,.25)}
    .review-tag{display:inline-block;background:#ff3d7f;color:#fff;font:700 0.7rem/1 Inter,system-ui,sans-serif;
      letter-spacing:.04em;text-transform:uppercase;padding:0.3rem 0.5rem;border-radius:4px;vertical-align:middle}
    .review-tag--nav{font-size:0.58rem;padding:0.2rem 0.35rem;margin-left:0.2rem}
    .review-section-flag{max-width:1200px;margin:0 auto 1.5rem;text-align:left}
    footer{padding-bottom:3.5rem}
  </style>
</head>"""

def common(html):
    html = html.replace("</head>", STYLE, 1)
    html = re.sub(r"(<body[^>]*>)", r"\1\n" + BANNER, html, count=1)
    return html

def build_index(html):
    # Un-comment the blocks marked "Hidden ..." (nav links, Submit Abstract button)
    def unhide(m):
        inner = m.group(1)
        if "<li>" in inner:
            return inner.replace("</a></li>", " " + NAV_TAG + "</a></li>")
        return inner
    html = re.sub(r"<!-- Hidden[^\n]*\n(.*?)\n\s*-->", unhide, html, flags=re.S)
    # Show the Call for Posters section with a flag
    html = html.replace('style="display:none">', '>', 1)
    html = html.replace('<div class="cfp-inner">',
        '<div class="cfp-inner">\n    <div class="review-section-flag">' + TAG + '</div>', 1)
    return common(html)

def build_posters(html):
    html = html.replace('<div class="posters-hero-inner">',
        '<div class="posters-hero-inner">\n    <div style="margin-bottom:1rem">' + TAG + ' This whole page</div>', 1)
    html = re.sub(r'(<a href="index.html#cfp">[^<]*)(</a>)', r"\1 " + NAV_TAG + r"\2", html, count=1)
    html = re.sub(r'(<a href="posters.html"[^>]*>[^<]*)(</a>)', r"\1 " + NAV_TAG + r"\2", html, count=1)
    return common(html)

if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir()
for d in ("assets", "css", "js"):
    shutil.copytree(ROOT / d, OUT / d)
(OUT / "index.html").write_text(build_index((ROOT / "index.html").read_text()))
(OUT / "posters.html").write_text(build_posters((ROOT / "posters.html").read_text()))
(OUT / ".nojekyll").write_text("")
print("Review copy written to", OUT)
