# 2027 Yale Medical AI Agent Innovations & Privacy Enhancing Technologies Workshop: website

A static site (plain HTML, CSS and JavaScript, no build step), adapted from the
[2026 Yale Medical AI Symposium site](https://github.com/BIDS-Xu-Lab/yale-medical-ai-symposium-2026) (MIT license).

**Review link:** https://prithamram.github.io/yale-medical-ai-2027-preview/
It updates by itself a minute or two after any change is saved to this repository.

---

## Editing in your browser (no software needed)

You need a GitHub account and an invitation to this repository (ask Pritham).

### Change text
1. Open [`index.html`](index.html) (the main page) or [`posters.html`](posters.html) (the Accepted Posters page).
2. Click the **pencil icon** (top right of the file) to edit.
3. Use **Ctrl+F / Cmd+F** to find the words you want to change, and type over them.
   - Change only the words between tags. For example, in `<p>Some text</p>`, edit "Some text" and leave `<p>` and `</p>` alone.
   - Anything still to be decided is in `[square brackets]`.
   - Lines between `<!--` and `-->` are notes for editors and never show on the page.
4. Click **Commit changes…**, write a short note (e.g. "Update workshop description"), and click **Commit changes**.
5. Wait a minute or two, then refresh the review link.

To check that the update went through, open the repository's **Actions** tab: a green check means it is published, and a red X means something went wrong (tell Pritham).

### Add or replace a headshot
1. Name the photo `first-last.jpg` (lower case, e.g. `tim-kuo.jpg`). A roughly square photo works best.
2. Open the folder [`assets/images/people`](assets/images/people), click **Add file → Upload files**, drop in the photo, and commit.
3. In `index.html`, find the person's card and change `assets/images/people/placeholder.svg` to `assets/images/people/tim-kuo.jpg`.

### Add a committee member
In `index.html`, find an existing person's card: the 8 lines starting with `<div class="person-card">` and ending with the `</div>` that lines up under it. Copy those 8 lines, paste it right after, and change the name, affiliation and photo.

### Show a hidden section
The Call for Posters & Tech Fair section and the Accepted Posters page are hidden on the live site.
The note above each hidden item in `index.html` says what to change to show it. On the review link they are
already visible and tagged **Hidden at launch**.

### Don't want to edit the code?
Open an **Issue** (Issues tab → New issue) describing the change, or email Pritham.

---

## Working on your own computer (optional)
```
git clone https://github.com/PrithamRam/yale-medical-ai-2027-preview.git
cd yale-medical-ai-2027-preview
python3 -m http.server 3000
```
Then open http://localhost:3000. To preview the review copy locally, run `python3 tools/build-review.py`
and open http://localhost:3000/docs/.

## How the pieces fit together
- `index.html`, `posters.html`, `css/`, `js/`, `assets/`: the launch version of the site.
- `tools/build-review.py`: builds the review copy into `docs/` (draft banner, hidden sections shown, not indexed by search engines).
- `.github/workflows/pages.yml`: runs that script and publishes the review copy on every change to `main`.
- Colours are set as CSS variables at the top of `css/styles.css`.

## Launching
When the site is ready to go live, the launch version (top-level files, not `docs/`) gets published to
yale-medical-ai.org. That step is not set up yet.
