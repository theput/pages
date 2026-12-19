# pages/

The public site, served by GitHub Pages from the `theput/pages` repo at https://theput.github.io/pages/ (Jekyll, Cayman theme; `baseurl: /pages`).

## Layout

- `index.md` — the landing page: Projects, Experiments and learning, Tools, Reference. The project and tool lists are generated from the hubs.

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

The site is the bench record. Claude (Anthropic's AI model) writes it from Bill's bench notes, measurements and photos; Bill checks the facts (Bill, 2026-12-19). It is written in plain third person. Bill's own writing is kept separately and is not part of the record, so first person does not appear on record pages.

Every page carries a byline, set with `by:` in its front matter and rendered by `_includes/byline.html` (notebook pages get it from the layout; plain pages put `{% include byline.html %}` under their first heading).

- `claude` — Drafted by Claude from Bill's bench notes and measurements; reviewed by Bill. The byline for record pages.

- `generated` — Generated from `source:` (data pages).

- `bill-edited` — Drafted by Claude from Bill's notes; edited by Bill. Pages from before 2026-12-14, most of them in the first person.

- `bill` — By Bill Putnam, AJ6YV. Not used in the record.

Bill reviews every page before he pushes, so there is no "unreviewed" byline.

Project hubs also set `hub: true`, which keeps them out of the lab-notes list; `_includes/hub-notes.html` lists a hub's lab pages (matched on `project:`).

## Hubs and the landing page

Every project and tool has one hub. A hub's front matter also carries:

```yaml
section: projects        # projects | tools (learning and ai to come)
status: on the air       # idea | defined | building | built | on the air | in use | parked | done
status_date: 2026-12-06
```

The landing page lists each section with `{% include section-list.html section="projects" %}`, newest status first, so a hub appears there as soon as it is published and nothing is listed by hand.

A hub has the same parts in the same order, and a part with nothing in it is left off: what it is, **Status**, **Key numbers** (measured values with their dates), **Timeline** (dated one-line entries, oldest first), the generated list of its pages, and sources. `lab/tr-20-keyer/` is the worked example.

## Stubs

A page with `published: false` in its front matter is not built into the site. Stubs carry that line and `stub: true`. To publish one: write the page, then delete both lines.

## Rules

- **URLs don't move.** Printed board labels carry QR codes to pages such as `lab/rockmite-40m/rockmite-10`; renaming or moving one breaks a label.

- Copyrighted sources (QST articles, SSDRA pages) are cited, not hosted.

- Pages show what exists; what's still to do lives in the vault (`radio/bench-record/`), not here.

- Anything pushed here is public. Internal notes (`CLAUDE.md`, `AGENTS.md`) are gitignored.

## Publishing

`./push.sh "message"` renders the figures, commits everything, pulls with rebase and pushes. Live in a minute or two. Bill pushes.
