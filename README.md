# Symposium website

A static one-page symposium site (plain HTML, CSS and JavaScript, no build step), adapted from the
[2026 Yale Medical AI Symposium site](https://github.com/BIDS-Xu-Lab/yale-medical-ai-symposium-2026) (MIT license).

## Editing
- `index.html`: main page. Every placeholder is in `[square brackets]`; form links are `#REGISTRATION-FORM` and `#ABSTRACT-FORM`.
- `posters.html`: accepted posters page. Its nav link in `index.html` is commented out until posters are accepted.
- Headshots go in `assets/images/people/` as `first-last.jpg`.
- Colours are set as CSS variables at the top of `css/styles.css`.

## Preview locally
```
python3 -m http.server 3000
```
then open http://localhost:3000.

## Publishing
Push to GitHub and enable GitHub Pages (Settings → Pages → deploy from the main branch).
For a custom domain, add a `CNAME` file containing the domain.

## Review copy (for comments)
`docs/` is a review build: draft banner, not indexed by search engines, and hidden sections shown with a
"Hidden at launch" tag. It is published at https://prithamram.github.io/yale-medical-ai-2027-preview/.
After editing the top-level files, rebuild and push:
```
python3 tools/build-review.py
git add -A && git commit -m "Update review copy" && git push
```
