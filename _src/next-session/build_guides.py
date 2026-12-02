"""Build the "next session" guide pages into the site folder.

Usage:  python3 build_guides.py SITE_DIR [--preview OUT_DIR]
Writes next-session/index.html and next-session/<slug>.html for each guide, adds the guide styles to
style.css and adds the pages to sitemap.xml. With --preview, also writes a self-contained copy of each
page that opens from a file. Safe to run more than once.

Content lives in guides.py (guide 1) and guides_more.py (guides 2 to 5).
The page shell (head, menu, footer) is taken from what-works.html, so the menu must already hold the
"Library" group; apply_site_links.py adds it.
"""
import pathlib
import re
import sys

from guides import GUIDES as FIRST
from guides_more import MORE

GUIDES = FIRST + MORE
SITE = pathlib.Path(sys.argv[1]).resolve()
PREVIEW = pathlib.Path(sys.argv[sys.argv.index("--preview") + 1]).resolve() if "--preview" in sys.argv else None
OUT = SITE / "next-session"
OUT.mkdir(exist_ok=True)
BASE = "https://treatinggambling.com"
REVIEWED = "December 2026"
BYLINE = "Chris Beerman, MSW, LCSW, CADC, PCGC"

TAGS = {"ev": ("tag tag-ev", "Evidence"), "me": ("tag tag-me", "My practice")}

CSS = """
/* Next-session guides */
.crumb { margin: 0 0 16px; font-size: .8rem; font-weight: 800; letter-spacing: .08em; text-transform: uppercase; color: var(--sky); }
.crumb a { color: var(--amber); text-decoration: none; }
.crumb a:hover { color: #fff; text-decoration: underline; }
.guide-hero h1 { max-width: 20ch; font-size: clamp(2rem, 4.6vw, 3.5rem); }
.guide-hero .hero-by { max-width: 60ch; }
.case { margin: 0 0 2.2em; padding: 22px 26px 20px; background: #fff; border: 1px solid var(--line); border-left: 5px solid var(--amber); border-radius: 0 10px 10px 0; }
.case-label { margin: 0 0 .7em; font-size: .78rem; font-weight: 800; letter-spacing: .07em; text-transform: uppercase; color: var(--muted); }
.case p:last-child { margin-bottom: 0; }
.case-note { font-size: .88rem; color: var(--muted); }
.tag { display: inline-block; font-size: .7rem; font-weight: 800; letter-spacing: .07em; text-transform: uppercase; line-height: 1; padding: 5px 8px 4px; border-radius: 4px; white-space: nowrap; }
.tag-ev { background: var(--deep); color: #fff; }
.tag-me { background: var(--amber); color: var(--deep); }
.order-note { font-size: 1.08rem; }
.evbox { margin: 1.4em 0; padding: 18px 22px 16px; background: #fff; border: 1px solid var(--line); border-top: 4px solid var(--deep); border-radius: 0 0 10px 10px; font-size: .97rem; }
.evbox h3 { margin: 0 0 .6em; font-size: .8rem; font-weight: 800; letter-spacing: .07em; text-transform: uppercase; color: var(--muted); }
.evbox p:last-child { margin-bottom: 0; }
.prose .ns-steps { list-style: none; counter-reset: step; padding: 0; margin: 1.6em 0 2.4em; border-top: 2px solid var(--ink); }
.ns-steps > li { counter-increment: step; display: grid; grid-template-columns: 46px minmax(0, 1fr); column-gap: 14px; padding: 26px 0 24px; margin: 0; border-bottom: 1px solid var(--line); }
.ns-steps > li::before { content: counter(step); grid-row: 1 / span 12; font-variation-settings: var(--narrow); font-weight: 800; font-size: 2.3rem; line-height: .95; color: var(--amber-deep); }
.ns-steps > li > * { grid-column: 2; }
.step-head { display: flex; flex-wrap: wrap; align-items: center; gap: 8px 12px; margin: 0 0 .6em; }
.step-head h3 { margin: 0; font-size: 1.22rem; font-weight: 750; }
.ns-steps ul { margin: 0 0 1em; }
.basis { margin: .2em 0 0; padding-top: 10px; border-top: 1px dashed var(--line); font-size: .9rem; line-height: 1.5; color: var(--muted); }
.basis b { color: var(--ink); font-weight: 750; }
.rule { margin: 0 0 1em; padding: 16px 20px; background: var(--deep); color: #fff; border-radius: 10px; }
.rule p { margin: 0 0 .7em; }
.rule p:last-child { margin: 0; }
.rule strong { color: var(--amber); }
.sec-tag { display: flex; flex-wrap: wrap; align-items: center; gap: 8px 14px; margin: 2.2em 0 .8em; }
.prose .sec-tag h2 { margin: 0; }
.mistake { padding: 18px 22px; background: #fff; border: 1px solid var(--line); border-radius: 10px; font-size: 1.12rem; font-weight: 600; line-height: 1.45; }
.prose .say { list-style: none; padding: 0; margin: 0 0 1.6em; }
.say li { margin: 0; padding: 12px 0 12px 18px; border-left: 3px solid var(--amber); font-size: 1.08rem; font-weight: 600; line-height: 1.4; }
.say li + li { margin-top: 10px; }
.tag-key { list-style: none; padding: 0; margin: 0 0 4px; }
.tag-key li { margin: 0 0 12px; }
.tag-key .tag { margin-bottom: 6px; }
.tool-links { list-style: none; padding: 0; margin: 0 0 8px; }
.tool-links li { margin: 0 0 8px; }
.tool-links span { color: var(--muted); }
.prose .more-guides { list-style: none; padding: 0; margin: 0 0 1.6em; border-top: 1px solid var(--line); }
.more-guides li { margin: 0; border-bottom: 1px solid var(--line); }
.more-guides a { display: grid; grid-template-columns: 34px minmax(0, 1fr); gap: 10px; align-items: baseline; padding: 12px 0; text-decoration: none; color: var(--ink); font-weight: 650; }
.more-guides a:hover { color: var(--lake); }
.more-guides b { font-variation-settings: var(--narrow); font-weight: 800; font-size: 1.4rem; line-height: 1; color: var(--amber-deep); }
.guide-fine { font-size: .9rem; color: var(--muted); margin-top: 2.4em; padding-top: 18px; border-top: 1px solid var(--line); }
.guide-list { margin-top: 8px; border-top: 2px solid var(--ink); }
.guide-row { display: grid; grid-template-columns: 76px minmax(0, 1fr) auto; gap: 8px 28px; align-items: center; padding: 30px 0; border-bottom: 1px solid var(--line); text-decoration: none; color: var(--ink); }
.guide-row .guide-n { font-variation-settings: var(--narrow); font-weight: 800; font-size: 3.4rem; line-height: .9; color: var(--amber-deep); }
.guide-row h2 { margin: 0 0 .3em; font-size: clamp(1.3rem, 2.4vw, 1.7rem); font-variation-settings: var(--wide); font-weight: 800; letter-spacing: -0.02em; }
.guide-row p { margin: 0; color: var(--muted); max-width: 62ch; }
.guide-row .guide-go { font-weight: 700; color: var(--lake); white-space: nowrap; }
.guide-row:hover h2 { color: var(--lake); }
@media (max-width: 900px) {
  .guide .two-col { grid-template-columns: 1fr; }
  .guide .side { position: static; }
  .guide-row { grid-template-columns: 52px minmax(0, 1fr); padding: 24px 0; }
  .guide-row .guide-n { font-size: 2.6rem; }
  .guide-row .guide-go { grid-column: 2; }
}
@media (max-width: 520px) {
  .ns-steps > li { grid-template-columns: 1fr; }
  .ns-steps > li::before { grid-row: auto; margin-bottom: 6px; }
  .ns-steps > li > * { grid-column: 1; }
}
"""


def tag(kind):
    cls, label = TAGS[kind]
    return f'<span class="{cls}">{label}</span>'


def paras(items):
    return "\n".join(p if p.lstrip().startswith(("<ul", "<div", "<ol")) else f"<p>{p}</p>" for p in items)


def step_html(s):
    return (f'<li><div class="step-head"><h3>{s["title"]}</h3>{tag(s["tag"])}</div>\n{paras(s["body"])}\n'
            f'<p class="basis"><b>Basis:</b> {s["basis"]}</p></li>')


TAG_KEY = f"""<ul class="tag-key">
          <li>{tag('ev')}<br>Research or a national guideline supports the step. The basis line says which, and how strong it is.</li>
          <li>{tag('me')}<br>My own clinical adaptation. It makes sense to me and I use it, but it hasn&rsquo;t been tested well.</li>
        </ul>"""


def main_html(g):
    extra = ""
    for title, kind, body, basis in g.get("extra", []):
        extra += f'<div class="sec-tag"><h2>{title}</h2>{tag(kind) if kind else ""}</div>\n{paras(body)}\n'
        if basis:
            extra += f'<p class="basis"><b>Basis:</b> {basis}</p>\n'
    tools = "".join(f'<li><a href="{u}">{n}</a> <span>{why}</span></li>' for n, u, why in g["tools"])
    others = "".join(f'<li><a href="/next-session/{o["slug"]}"><b>{o["n"]}</b><span>{o["title"]}</span></a></li>'
                     for o in GUIDES if o["slug"] != g["slug"])
    return f"""<main id="main" class="guide">
<section class="inner-hero guide-hero">
  <div class="wrap">
    <p class="crumb"><a href="/next-session/">Next session guides</a> &middot; {g['n']} of {len(GUIDES)}</p>
    <h1>{g['title']}</h1>
    <p class="lede">{g['lede']}</p>
    <p class="hero-by">Last reviewed {REVIEWED} by {BYLINE}.</p>
  </div>
</section>
<section class="content">
  <div class="wrap two-col">
    <div class="prose">
      <aside class="case" aria-label="Fictional case">
        <p class="case-label">The case</p>
        {paras(g['case'])}
        <p class="case-note">{g['case_note']}</p>
      </aside>
      <h2>What&rsquo;s going on</h2>
      {paras(g['going_on'])}
      <h2>In the next session</h2>
      <p class="order-note">{g['order_note']}</p>
      <ol class="ns-steps">
{chr(10).join(step_html(s) for s in g['steps'])}
      </ol>
      {extra}
      <h2>The common mistake</h2>
      <p class="mistake">{g['mistake']}</p>
      <h2>Words I use</h2>
      <ul class="say">{''.join(f'<li>&ldquo;{w}&rdquo;</li>' for w in g['words'])}</ul>
      <h2>Sources</h2>
      <ul class="ev-src">{''.join(f'<li>{s}</li>' for s in g['sources'])}</ul>
      <h2>The other guides</h2>
      <ul class="more-guides">{others}</ul>
      <p class="guide-fine">This guide is education for professionals. It isn&rsquo;t medical advice, and it doesn&rsquo;t replace clinical judgment or supervision. If you are looking for help for yourself or someone you love, call or text <a href="tel:18006973738">1-800-MY-RESET</a>. In a crisis, call or text <a href="tel:988">988</a>.</p>
    </div>
    <aside class="side">
      <div class="fine">
        <h3>How to read the tags</h3>
        {TAG_KEY}
        <h3>Worksheets for this session</h3>
        <ul class="tool-links">{tools}</ul>
        <h3>Stuck on a case like this?</h3>
        <p>Bring it to a consultation. You stay the treating clinician.</p>
        <a class="btn btn-amber btn-block" href="/consultation">Book a consultation</a>
      </div>
    </aside>
  </div>
</section>
<section class="closer">
  <div class="wrap closer-row">
    <h2>Want your team trained on situations like this one?</h2>
    <a class="btn btn-amber" href="/training">Plan a training</a>
  </div>
</section>
</main>"""


INDEX_TITLE = "What to Do in the Next Session: Guides for Gambling Treatment | Treating Gambling"
INDEX_DESC = ("Five guides for hard moments in gambling treatment: chasing losses, refusing self-exclusion, hidden debt, "
              "a return to recreational gambling and compulsive trading. Each step is marked as evidence or clinical practice.")


def index_html():
    rows = "".join(
        f'<a class="guide-row" href="/next-session/{g["slug"]}"><span class="guide-n">{g["n"]}</span>'
        f'<span><h2>{g["title"]}</h2><p>{g["lede"].split(" Here is ")[0]}</p></span>'
        f'<span class="guide-go">Read the guide &rarr;</span></a>' for g in GUIDES)
    return f"""<main id="main" class="guide">
<section class="inner-hero guide-hero">
  <div class="wrap">
    <h1>What to do in the next session</h1>
    <p class="lede">Five hard moments in gambling treatment, and how I handle the session that follows. Each step is marked as evidence or as my own practice.</p>
    <p class="hero-by">Last reviewed {REVIEWED} by {BYLINE}.</p>
  </div>
</section>
<section class="content">
  <div class="wrap">
    <div class="guide-list">{rows}</div>
  </div>
</section>
<section class="content alt">
  <div class="wrap two-col">
    <div class="prose">
      <h2>How these guides are built</h2>
      <p>Each guide opens with a short fictional case and my read of what is going on. Then it walks through the next session, step by step, with the words I use and the mistake I see most.</p>
      <p>Every step carries a tag and a basis line, so you can see what rests on research and what is my own practice. Where a step applies a treatment that has been studied, the basis line links to my <a href="/what-works">What works</a> summary of that research.</p>
      <p>The cases are fictional. None of them is a real client.</p>
    </div>
    <aside class="side">
      <div class="fine">
        <h3>How to read the tags</h3>
        {TAG_KEY}
        <h3>Worksheets</h3>
        <p>The guides point to the free <a href="/tools/">session tools</a>: urge log, trigger map, money-access plan and family money agreement.</p>
      </div>
    </aside>
  </div>
</section>
<section class="closer">
  <div class="wrap closer-row">
    <h2>Have a case that isn&rsquo;t on this list?</h2>
    <a class="btn btn-amber" href="/consultation">Book a consultation</a>
  </div>
</section>
</main>"""


# ---- page shell from an existing page, so head, menu and footer stay identical
tpl = (SITE / "what-works.html").read_text()
head, rest = tpl.split('<main id="main">', 1)
_, tail = rest.split("</main>", 1)
old_title = re.search(r"<title>(.*?)</title>", head).group(1)
old_desc = re.search(r'<meta name="description" content="(.*?)">', head).group(1)
head = head.replace(" aria-current=page", "")
head = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', "", head, flags=re.S)

# ---- stylesheet
css_path = SITE / "style.css"
css = css_path.read_text()
block = re.compile(r"/\* Next-session guides \*/.*?(?=/\* Footer \*/)", re.S)
if block.search(css):
    css = block.sub(lambda m: CSS.strip() + "\n\n", css)
else:
    assert "/* Footer */" in css
    css = css.replace("/* Footer */", CSS.strip() + "\n\n/* Footer */")
css_path.write_text(css)


def write(rel, title, desc, url, main, current=False):
    h = head.replace(old_title, title).replace(old_desc, desc).replace(f"{BASE}/what-works", url)
    if current:   # mark the guides link in both menus on the index page
        h = h.replace('<a href="/next-session/">Next-session guides</a>', '<a href="/next-session/" aria-current=page>Next-session guides</a>')
    page = h + main + tail
    (SITE / rel).write_text(page)
    print("wrote", rel, f"({len(page):,} bytes)")
    if PREVIEW:
        PREVIEW.mkdir(parents=True, exist_ok=True)
        p = re.sub(r'<link rel="stylesheet" href="/style\.css[^"]*">', lambda m: f"<style>{css}</style>", page)
        p = re.sub(r"<!-- Google tag.*?</script>\s*<script>.*?</script>", "", p, flags=re.S)   # no analytics in a preview
        p = re.sub(r'<script src="/site\.js[^"]*"[^>]*></script>', "", p)
        # links between the draft pages stay inside the preview set; everything else points at the live site
        p = re.sub(r'href="/next-session/([a-z-]+)"', r'href="next-session-\1-draft.html"', p)
        p = p.replace('href="/next-session/"', 'href="next-session-index-draft.html"')
        p = re.sub(r'(href|src)="/(?!/)', lambda m: f'{m.group(1)}="{BASE}/', p)
        p = re.sub(r"(<body[^>]*>)", lambda m: m.group(1) + '\n<div style="background:#F2B33D;color:#12303E;font-weight:700;padding:10px 20px;text-align:center">Draft for your review. Not published.</div>', p, count=1)
        name = "next-session-" + (pathlib.Path(rel).stem if not rel.endswith("index.html") else "index") + "-draft.html"
        (PREVIEW / name).write_text(p)


write("next-session/index.html", INDEX_TITLE, INDEX_DESC, f"{BASE}/next-session/", index_html(), current=True)
for g in GUIDES:
    write(f"next-session/{g['slug']}.html", g["page_title"], g["desc"], f"{BASE}/next-session/{g['slug']}", main_html(g))

# ---- sitemap
sm = SITE / "sitemap.xml"
x = sm.read_text()
for u in [f"{BASE}/next-session/"] + [f"{BASE}/next-session/{g['slug']}" for g in GUIDES]:
    if f"<loc>{u}</loc>" not in x:
        x = x.replace("</urlset>", f"<url><loc>{u}</loc></url></urlset>")
sm.write_text(x)
