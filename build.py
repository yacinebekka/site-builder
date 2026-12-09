#!/usr/bin/env python3
"""
build.py — a tiny static blog builder you own.

Markdown (+ LaTeX) in, retro-themed HTML out. No framework lock-in.
  - reads posts/*.md  (YAML front matter + markdown body, math in $...$ / $$...$$)
  - reads content/index.md, projects.md, contact.md  (the static pages)
  - renders math with KaTeX (client side, via CDN) — protected from markdown by arithmatex
  - auto-builds the blog listing + category filter (no manual reindexing, ever)
  - writes everything to _site/

Usage:  pip install -r requirements.txt  &&  python build.py
"""
import re, shutil, datetime, pathlib
from urllib.parse import quote
import yaml, markdown
from jinja2 import Environment, FileSystemLoader, select_autoescape

ROOT        = pathlib.Path(__file__).parent
OUT         = ROOT / "_site"
POSTS_DIR   = ROOT / "posts"
CONTENT_DIR = ROOT / "content"
STATIC_DIR  = ROOT / "static"
TPL_DIR     = ROOT / "templates"

# --- edit these to taste -------------------------------------------------
SITE = {
    "title":    "Yacine Bekka",
    "github":   "https://github.com/yacinebekka",
    "linkedin": "https://www.linkedin.com/in/yacine-bekka/",
    "youtube":  "https://www.youtube.com/channel/UCzQQNkhty1PZMvqYbUj_RVw",
    "x":        "https://x.com/y_bekka",
    "preprint": "https://zenodo.org/records/24869690",
    "code":     "https://github.com/yacinebekka/deployment-side-evals",
    "data":     "https://github.com/yacinebekka/ppi-datasets",
    "year":     datetime.date.today().year,
    "base_url": "https://yacinebekka.github.io/",
}
# Posts shown under "Featured" on the blog, in this order (post file names).
FEATURED = ["post_46", "post_7", "post_40", "post_57", "post_30"]
# ------------------------------------------------------------------------

MD_EXTENSIONS = ["pymdownx.arithmatex", "extra", "sane_lists", "smarty"]
MD_CONFIG     = {"pymdownx.arithmatex": {"generic": True}}  # math -> \(..\) / \[..\], safe from markdown

env = Environment(loader=FileSystemLoader(str(TPL_DIR)),
                  autoescape=select_autoescape(["html"]))


def normalize_display_math(text: str) -> str:
    """Pandoc/arithmatex needs `$$...$$` on its own paragraph (blank line
    above and below). Obsidian is much looser — math can start mid-sentence,
    two display blocks can be glued with `$$$$`, and prose can follow `$$`
    immediately. This walks the text and inserts blank-line padding around
    every open/close `$$`, ignoring fenced code blocks."""
    out, i, n = [], 0, len(text)
    in_math = False
    in_fence = False
    while i < n:
        at_line_start = (i == 0) or (text[i - 1] == '\n')
        if at_line_start and text[i:i + 3] == "```":
            in_fence = not in_fence
            nl = text.find("\n", i)
            if nl == -1:
                out.append(text[i:]); break
            out.append(text[i:nl + 1]); i = nl + 1; continue
        if not in_fence and text[i:i + 2] == "$$":
            out.append("\n\n$$" if not in_math else "$$\n\n")
            in_math = not in_math
            i += 2; continue
        out.append(text[i]); i += 1
    return "".join(out)


_LIST_RE   = re.compile(r"^(\s*>?\s*)([-*+]|\d+\.)\s+\S")
_BQ_PREFIX = re.compile(r"^(\s*>\s?)")
_FENCE_RE  = re.compile(r"^\s*```")


def normalize_lists(text: str) -> str:
    """Insert a blank line before list items that follow prose.
    Python-Markdown needs a blank separator to start a list; many sources
    written in Obsidian / loose markdown have prose immediately followed by
    `- item`. Handles plain context and blockquotes (`> `) alike."""
    lines = text.splitlines()
    out = []
    in_fence = False
    for line in lines:
        if _FENCE_RE.match(line):
            in_fence = not in_fence
            out.append(line); continue
        if in_fence:
            out.append(line); continue
        if _LIST_RE.match(line) and out:
            prev = out[-1]
            # Effective content after stripping any blockquote markers
            prev_content = re.sub(r"^\s*>+\s*", "", prev).strip()
            if prev_content and not _LIST_RE.match(prev):
                bq = _BQ_PREFIX.match(line)
                out.append(bq.group(1).rstrip() if bq else "")
        out.append(line)
    suffix = "\n" if text.endswith("\n") else ""
    return "\n".join(out) + suffix


def md_to_html(text: str) -> str:
    text = normalize_display_math(text)
    text = normalize_lists(text)
    return markdown.Markdown(extensions=MD_EXTENSIONS,
                             extension_configs=MD_CONFIG).convert(text)


def split_front_matter(raw: str):
    if raw.lstrip().startswith("---"):
        parts = raw.split("---", 2)
        if len(parts) == 3:
            return (yaml.safe_load(parts[1]) or {}), parts[2]
    return {}, raw


def reading_time(text: str) -> int:
    return max(1, round(len(re.findall(r"\w+", text)) / 200))


def parse_date(v):
    if isinstance(v, datetime.datetime): return v.date()
    if isinstance(v, datetime.date):     return v
    if isinstance(v, str):
        for f in ("%Y-%m-%d", "%Y/%m/%d", "%d-%m-%Y", "%m/%d/%Y", "%b %d, %Y"):
            try: return datetime.datetime.strptime(v.strip(), f).date()
            except ValueError: pass
    return datetime.date(1970, 1, 1)


def load_posts():
    posts = []
    for p in sorted(POSTS_DIR.glob("*.md")):
        meta, body = split_front_matter(p.read_text(encoding="utf-8"))
        cats = meta.get("categories") or []
        if isinstance(cats, str):
            cats = [cats]
        d = parse_date(meta.get("date"))
        posts.append({
            "slug":         p.stem,
            "title":        meta.get("title", p.stem),
            "date":         d,
            "date_str":     d.strftime("%b %d, %Y"),
            "categories":   cats,
            "section":      meta.get("section", "archive"),
            "lang":         meta.get("lang", "fr"),
            "source":       meta.get("source"),
            "source_kind":  meta.get("source_kind"),
            "external":     meta.get("external"),      # link-only entry, no page built
            "note":         md_to_html(meta.get("note", "")).removeprefix("<p>").removesuffix("</p>"),
            "reading_time": reading_time(body),
            "html":         md_to_html(body),
        })
    posts.sort(key=lambda x: x["date"], reverse=True)
    return posts


EVALS_SLOT = "<!-- writing -->"
TOP_SECTIONS = ("writing", "evals")      # "evals" kept as an alias


def evals_block(posts, lang, rel):
    """Markdown list of the long texts in the blog's Writing section, newest
    first, for the home page. Empty (so the heading is hidden) while none."""
    texts = [p for p in posts if p["section"] in TOP_SECTIONS and not p["external"]]
    if not texts:
        return ""
    head = "#### Recent writing" if lang == "en" else "#### Textes récents"
    items = [f"- [{p['title']}]({rel}blog/{p['slug']}.html) ({p['date_str']})" for p in texts]
    return head + "\n\n" + "\n".join(items) + "\n"


def page_url(out_rel: str) -> str:
    """Absolute URL of a built page (index.html -> its folder)."""
    path = out_rel[:-len("index.html")] if out_rel.endswith("index.html") else out_rel
    return SITE["base_url"] + quote(path)


FEATURED_SLOT = "<!-- featured -->"


def featured_block(posts, lang, rel):
    """HTML list of the featured archive posts, for the home page."""
    by_slug = {p["slug"]: p for p in posts}
    items = []
    for slug in FEATURED:
        p = by_slug.get(slug)
        if p:
            items.append(f'<li><a class="listing-title" href="{rel}blog/{p["slug"]}.html" hreflang="{p["lang"]}">{p["title"]}</a>'
                         f'<span class="listing-meta">{p["lang"].upper()} &middot; {p["date"].year}</span></li>')
    return '<ul class="listing compact">\n' + "\n".join(items) + "\n</ul>"


def render(tpl: str, out_rel: str, pair: str = None, **ctx):
    """pair = out_rel of the same page in the other language, or None."""
    rel = "../" * out_rel.count("/")            # relative prefix back to site root
    lang = ctx.get("lang", "fr")
    alternates = []
    if pair:
        other = "fr" if lang == "en" else "en"
        alternates = [(lang, page_url(out_rel)), (other, page_url(pair))]
        ctx.setdefault("lang_swap_href", rel + pair)
    html = env.get_template(tpl).render(site=SITE, rel=rel, canonical=page_url(out_rel),
                                        alternates=alternates, **ctx)
    dest = OUT / out_rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(html, encoding="utf-8")


def build():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    if STATIC_DIR.exists():
        shutil.copytree(STATIC_DIR, OUT, dirs_exist_ok=True)   # retro.css, profile.jpg, ...

    posts = load_posts()
    for post in posts:
        if not post["external"]:
            year = post["date"].year
            desc = (f"Post from {year} by Yacine Bekka, from the archive on data quality."
                    if post["lang"] == "en" else
                    f"Post de {year} par Yacine Bekka, dans les archives sur la qualité des données.")
            render("post.html", f"blog/{post['slug']}.html", active="blog", post=post,
                   lang=post["lang"], description=desc, og_type="article")

    writing  = [p for p in posts if p["section"] in TOP_SECTIONS]
    archive  = [p for p in posts if p["section"] not in TOP_SECTIONS]
    by_slug  = {p["slug"]: p for p in posts}
    featured = [by_slug[s] for s in FEATURED if s in by_slug]
    cat_counts = {}
    for post in archive:
        for c in post["categories"]:
            cat_counts[c] = cat_counts.get(c, 0) + 1
    render("blog.html", "blog.html", active="blog", lang="en",
           description="Blog of Yacine Bekka: writing on data science, currently on evals for LLM systems, and an archive of posts on data quality from 2022 to 2024.",
           writing=writing, featured=featured,
           posts=archive, cat_counts=dict(sorted(cat_counts.items())), total=len(archive))

    # (src, out_rel, active, body_class, lang, pair)
    # pair = out_rel of the same page in the other language; None = no toggle.
    pages = [
        ("index.md",        "index.html",                 "home",     "home", "en", "fr/index.html"),
        ("about.md",        "about.html",                 "about",    None, "en", "fr/about.html"),
        ("projects.md",     "projects.html",              "projects", None, "en", "fr/projects.html"),
        ("contact.md",      "contact.html",               "contact",  None, "en", "fr/contact.html"),
        ("tr_yahtzee.md",   "TR - Yahtzee MCTS.html",     "projects", "tr", "en", None),
        ("fr/index.md",     "fr/index.html",              "home",     "home", "fr", "index.html"),
        ("fr/about.md",     "fr/about.html",              "about",    None, "fr", "about.html"),
        ("fr/projects.md",  "fr/projects.html",           "projects", None, "fr", "projects.html"),
        ("fr/contact.md",   "fr/contact.html",            "contact",  None, "fr", "contact.html"),
    ]
    for src, out_rel, active, body_class, lang, pair in pages:
        f = CONTENT_DIR / src
        if not f.exists():
            continue
        meta, body = split_front_matter(f.read_text(encoding="utf-8"))
        body = body.replace(EVALS_SLOT, evals_block(posts, lang, rel="../" * out_rel.count("/")))
        body = body.replace(FEATURED_SLOT, featured_block(posts, lang, rel="../" * out_rel.count("/")))
        render("page.html", out_rel, pair=pair, active=active, body_class=body_class,
               lang=lang, description=meta.get("description", ""),
               page_title=meta.get("title", ""), subtitle=meta.get("subtitle", ""),
               content=md_to_html(body))

    n_pages = sum(1 for p in posts if not p["external"])
    # Old English URLs (before English became the default) forward to the root.
    # GitHub Pages has no server redirects: meta refresh + canonical + a plain link.
    for old, target in [("en/index.html", "index.html"), ("en/projects.html", "projects.html"),
                        ("en/contact.html", "contact.html")]:
        render("forward.html", old, lang="en", target=target, canonical_target=page_url(target))

    print(f"Built {n_pages} post pages + {len(pages)} pages -> {OUT}/")


if __name__ == "__main__":
    build()
