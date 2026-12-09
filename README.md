# yacine-site-builder

A small Python static site generator for [yacinebekka.github.io](https://yacinebekka.github.io).
Markdown (+ LaTeX) and a few Jinja templates in, retro-themed HTML out.
No Quarto, no Node, just Python + four pip packages.

## What it does

- Reads `posts/*.md` (YAML front matter + markdown body, math in `$...$` / `$$...$$`).
- Reads `content/{index,about,projects,contact}.md` (English, at the site root) + `content/fr/...` (French, under `/fr/`).
- Writes small forward pages at the old `/en/*.html` URLs.
- Reads `content/tr_yahtzee.md` (the Yahtzee MCTS technical report).
- Renders math with **KaTeX** (client-side, via CDN).
- Auto-builds the blog: Writing section, featured posts, archive with a category filter.
- Writes everything to `_site/`, with posts at `blog/<name>.html`.

## Layout

```
build.py              the builder
publish.sh            build + sync output into the yacinebekka.github.io repo
requirements.txt
templates/            Jinja2 templates (base.html, page.html, post.html, blog.html)
static/               retro.css, profile.jpg, post images, TR figures, option-pricer/
content/              index.md, about.md, projects.md, contact.md (English), tr_yahtzee.md
content/fr/           French versions of the four main pages
posts/                post_0.md … post_58.md  (50 migrated blog posts)
_site/                BUILD OUTPUT (git-ignored)
```

## Build it

```bash
pip install -r requirements.txt
python build.py
# preview locally:
python -m http.server -d _site 8000   # http://localhost:8000
```

## Add a post

Drop a file in `posts/`:

```markdown
---
title: "My title"
date: 2026-06-06
categories: [Repost Linkedin]
---

Body in **markdown**, with inline math $e^{i\pi}+1=0$ or display:

$$ \int_0^1 x^2 \, dx = \tfrac13 $$
```

Re-run `python build.py`. The listing and category counts update themselves.

Front matter fields: `lang: en|fr` (sets the page language and the FR/EN tag),
`source:` and `source_kind: linkedin|youtube` (the source link at the foot of the post).
Posts without `section` go to the archive. The featured list is `FEATURED` in `build.py`.

## Publish a long text in the Writing section

Add `section: writing` to the front matter of a new file in `posts/`, with a topic
in `categories` (for example `[Evals]`). `section: evals` also still works.

```markdown
---
title: "My long text"
date: 2026-12-15
section: writing
categories: [Evals]
lang: en
---
```

It goes on top of the blog's Writing section and in the home page list of recent writing, newest first.
For an entry that only links out (no page built), give `external: URL` and an optional
`note:` instead of a body, as `posts/evals_preprint.md` does.

## Publish

This repo holds the **source**. The live site is the built output committed
to [yacinebekka/yacinebekka.github.io](https://github.com/yacinebekka/yacinebekka.github.io).

`publish.sh` builds the site and syncs `_site/` into a sibling checkout of
that repo. By default it expects the layout:

```
<parent>/
  yacine-site-builder/        ← this repo
  yacinebekka.github.io/      ← deploy repo, cloned next to this one
```

Usage:

```bash
./publish.sh                              # default sibling layout
./publish.sh /path/to/yacinebekka.github.io
```

The script stages all changes in the deploy repo and prints the diff. You
review and run `git commit && git push` from there.
