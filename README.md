# pages/

The public site, served by GitHub Pages from the `theput/pages` repo at https://theput.github.io/pages/ (Jekyll, Cayman theme; `baseurl: /pages`).

## Layout

- `index.md` — the landing page: Radio projects, Learning, Lab notes, Tools, Reference. Kept short; status lives on the project hubs.

- `lab/` — `lab/index.md` lists every lab page automatically, newest first.

- `lab/<project>/index.md` — a project's hub: what it is, status, a photo or figure, links to its lab pages and related projects.

- `lab/<project>/<page>.md` — lab pages (Mims notebook style), one stage, measurement or idea each.

- `learning/` — the learning path (the Milton series in order) and, later, tutorials and theory-of-operation pieces.

- `carvera-pcb/` — tool page (claudecam, the carvera-pcb skill).

- `parts/`, `eproms/`, `qrp/` — reference.

- `assets/mims/` — the Mims stylesheet, MimsHand font and figure renderer. `_layouts/notebook.html` — the lab-page layout. `_template/` — a blank plain page.

## Lab pages

Front matter:

```yaml
layout: notebook
title: PA + low pass filter
project: RockMite 40m      # pages with a project appear in the lab index
date: 2026-10-21
summary: One line for the index and the page description.
previous_note: /lab/<project>/<page>.html  # optional
next_note: /lab/<project>/<page>.html      # optional
```

Figures: a script per figure in `lab/<project>/figures/src/*.py`, writing its SVG to `figures/`. `python3 assets/mims/render-figures.py` regenerates them all; `push.sh` runs it before committing.

## Authorship

Every page carries a byline, set with `by:` in its front matter and rendered by `_includes/byline.html` (notebook pages get it from the layout; plain pages put `{% include byline.html %}` under their first heading).

- `bill` — By Bill Putnam, AJ6YV.

- `bill-edited` — Drafted by Claude from Bill's notes; edited by Bill.

- `claude` — Drafted by Claude from Bill's bench notes and measurements; reviewed by Bill.

- `generated` — Generated from `source:` (data pages).

First person is fine under any byline. Bill reviews every page before he pushes, so there is no "unreviewed" byline. Pages that existed before 2026-12-14 are marked `bill-edited`.

Project hubs also set `hub: true`, which keeps them out of the lab-notes list; `_includes/hub-notes.html` lists a hub's lab pages (matched on `project:`).

## Rules

- **URLs don't move.** Printed board labels carry QR codes to pages such as `lab/rockmite-40m/rockmite-10`; renaming or moving one breaks a label.

- Copyrighted sources (QST articles, SSDRA pages) are cited, not hosted.

- Pages show what exists; what's still to do lives in the vault (`radio/notebook/`), not here.

- Anything pushed here is public. Internal notes (`CLAUDE.md`, `AGENTS.md`) are gitignored.

## Publishing

`./push.sh "message"` renders the figures, commits everything, pulls with rebase and pushes. Live in a minute or two. Bill pushes.
