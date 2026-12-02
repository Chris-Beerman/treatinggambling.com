"""Add the session-tools library to the treatinggambling.com site folder.

Usage:  python3 build_site.py SITE_DIR BUILT_TOOLS_DIR
Safe to run more than once.
"""
import json
import pathlib
import re
import shutil
import sys

SITE = pathlib.Path(sys.argv[1]).resolve()
BUILT = pathlib.Path(sys.argv[2]).resolve()
HERE = pathlib.Path(__file__).resolve().parent
TOOLS = SITE / "tools"
TOOLS.mkdir(exist_ok=True)

TITLE = "Free Gambling Treatment Worksheets for Clinicians | Treating Gambling"
DESC = ("Free printable worksheets for gambling treatment: urge log, trigger map, money-access plan and "
        "family money agreement. Openly licensed for clinicians to copy and adapt.")
URL = "https://treatinggambling.com/tools/"
CC = "https://creativecommons.org/licenses/by/4.0/"

SHEETS = [
    dict(
        id="urge-log", slug="gambling-urge-log", name="Urge Log", meta="2 pages &middot; landscape", w=880, h=680,
        desc="A one-page log for catching urges as they happen, with a weekly review on the back. It shows you and the client when urges come, what starts them and what gets the client through.",
        use="From the first or second session, before much has changed. Bring it back after any lapse.",
        session="Fill in the first row together from the most recent urge. Ask about the small urges too, because clients tend to log only the ones they acted on. Read the pattern (time of day, trigger) before the content of any one row.",
        watch="A blank log usually means shame, not a quiet week. If logging on a phone would put the client back in front of the apps, keep it on paper. When an urge comes with hopelessness, ask about suicide directly.",
    ),
    dict(
        id="trigger-map", slug="gambling-trigger-map", name="Trigger Map", meta="2 pages &middot; portrait", w=680, h=880,
        desc="A checklist of common gambling triggers across money, times and places, feelings, people, phone and substances, plus a step-by-step walk through one recent episode.",
        use="Once you have a week or two of log entries. It turns the log into a functional analysis.",
        session="Do page 2 on one specific, recent episode and slow down at the thought. Look for the earliest link in the chain, which usually sits well before the bet: the notification, the paycheck, the second drink. Turn the top three triggers into changes to the environment first and coping skills second.",
        watch="&ldquo;Everything is a trigger.&rdquo; Rank by how often and how risky, then take three. Wins are triggers too. With trading and crypto clients, ask about price alerts and time spent on &ldquo;research.&rdquo;",
    ),
    dict(
        id="money-access-plan", slug="gambling-money-access-plan", name="Money-Access Plan", meta="2 pages &middot; portrait", w=680, h=880,
        desc="A plan for slowing down how fast money can reach a bet: where gambling money comes from, which barriers go up, who helps and when the plan gets reviewed.",
        use="Early, often in the first session. In gambling the money is the substance, so this is the equivalent of getting the alcohol out of the house.",
        session="Read the list of sources out loud and ask about each one. Do what you can in the room: remove saved cards, call the bank, start the credit freeze. Not every bank offers a gambling block, but asking shows you which limits they do offer. Ask the weak-spots question plainly: &ldquo;If you wanted to get around this, how would you?&rdquo;",
        watch="Money the client handles for an employer or for other people, which is where the legal risk sits. A plan a partner has imposed instead of one the client chose. Full disclosure of debt is a high-risk moment for suicide, so screen when the numbers come out. Keep account numbers and passwords off the page.",
    ),
    dict(
        id="family-money-agreement", slug="family-money-agreement", name="Family Money Agreement", meta="2 pages &middot; portrait", w=680, h=880,
        desc="A time-limited written agreement between the person who is stopping gambling and a partner or family member: what gets paid first, who handles what, how debts are dealt with, what happens after a slip and how control is handed back.",
        use="After the gambling is out in the open and both people want to keep sharing a household for now. Meet with each person alone before you put this in front of them together.",
        session="Fill it in jointly, in the room. Set the review date and write the hand-back steps on day one, so it&rsquo;s clear the arrangement ends. Give the family member&rsquo;s side of section 5 as much attention as the gambler&rsquo;s.",
        watch="Don&rsquo;t use it where there is intimate partner violence or coercive control in either direction, because control of money is easily turned into a weapon. A family member who is exhausted and being asked to become the bank needs their own support. Debts or property in both names call for a credit counselor or an attorney.",
    ),
]


def sheet_html(i, s):
    lazy = "" if i == 0 else ' loading="lazy" decoding="async"'
    pdf = f"/tools/{s['slug']}.pdf"
    return f"""      <article class="sheet" id="{s['id']}">
        <a class="sheet-shot{' wide' if s['w'] > s['h'] else ''}" href="{pdf}" aria-label="Open the {s['name']} worksheet (PDF)"><img src="/tools/{s['slug']}.webp" alt="First page of the {s['name']} worksheet" width="{s['w']}" height="{s['h']}"{lazy}></a>
        <div class="sheet-body">
          <p class="sheet-kicker">Tool {i + 1} &middot; {s['meta']}</p>
          <h2>{s['name']}</h2>
          <p class="sheet-desc">{s['desc']}</p>
          <dl class="sheet-notes">
            <div><dt>Use it when</dt><dd>{s['use']}</dd></div>
            <div><dt>In session</dt><dd>{s['session']}</dd></div>
            <div><dt>Watch for</dt><dd>{s['watch']}</dd></div>
          </dl>
          <a class="btn btn-amber" href="{pdf}">Download the {s['name']} (PDF)</a>
        </div>
      </article>"""


tiles = "".join(
    f'<a class="tile-link" href="#{s["id"]}"><span class="tile-n">{i + 1}</span><span class="tile-t">{s["name"]}</span></a>'
    for i, s in enumerate(SHEETS))

ld = {
    "@context": "https://schema.org",
    "@type": "CollectionPage",
    "name": "Session tools for gambling treatment",
    "url": URL,
    "description": DESC,
    "author": {"@type": "Person", "name": "Chris Beerman", "url": "https://treatinggambling.com/about"},
    "hasPart": [{
        "@type": "DigitalDocument",
        "name": s["name"],
        "url": f"https://treatinggambling.com/tools/{s['slug']}.pdf",
        "encodingFormat": "application/pdf",
        "license": CC,
        "isAccessibleForFree": True,
        "author": {"@type": "Person", "name": "Chris Beerman"},
    } for s in SHEETS],
}

MAIN = f"""<main id="main">
<section class="inner-hero">
  <div class="wrap">
    <h1>Session tools</h1>
    <p class="lede">Free, printable worksheets for gambling treatment. Use them in session, send them home, or adapt them for your program.</p>
    <p class="hero-actions"><a class="btn btn-amber" href="/tools/gambling-session-tools.pdf">Download all four (PDF)</a><a class="btn btn-ghost" href="#license">How the license works</a></p>
    <nav class="toolboard" aria-label="Worksheets on this page">{tiles}</nav>
  </div>
</section>
<section class="content">
  <div class="wrap">
    <p class="sec-lede tools-intro">Four worksheets for the parts of gambling treatment that go better on paper: tracking urges, mapping triggers, protecting money and getting a family on the same page. Each one prints on letter paper in black and white, and each comes with notes on using it in session.</p>
    <div class="sheets">
{chr(10).join(sheet_html(i, s) for i, s in enumerate(SHEETS))}
    </div>
  </div>
</section>
<section class="content alt" id="license">
  <div class="wrap two-col">
    <div class="prose">
      <h2>Free to use, copy and adapt</h2>
      <p>Every worksheet on this page is licensed under <a href="{CC}" rel="license noopener">Creative Commons Attribution 4.0 (CC BY 4.0)</a>. You can:</p>
      <ul>
        <li>Print and photocopy them for clients, groups and trainings.</li>
        <li>Put them in your EHR, client portal or program binder.</li>
        <li>Translate them, or change the wording to fit your setting.</li>
        <li>Use them in paid services, including treatment programs and courses.</li>
      </ul>
      <p>The one condition is credit. If you use a worksheet as it is, leave the footer on. If you change one, credit &ldquo;Chris Beerman, LCSW, treatinggambling.com,&rdquo; link to the license and say that you adapted it.</p>
      <p>The license covers these worksheets, not the rest of this site.</p>
    </div>
    <aside class="side">
      <div class="fine">
        <h3>What these are</h3>
        <p>Working tools built on standard CBT and relapse-prevention methods for gambling. They aren&rsquo;t validated instruments, they don&rsquo;t diagnose anything and they don&rsquo;t replace your clinical judgment.</p>
        <h3>See them in use</h3>
        <p>The <a href="/next-session/">next-session guides</a> show where each worksheet fits in a hard session.</p>
        <h3>Missing one?</h3>
        <p>If there&rsquo;s a worksheet you wish existed, <a href="mailto:info@treatinggambling.com?subject=Session%20tool%20request">tell me what it is</a>.</p>
        <a class="btn btn-amber btn-block" href="/tools/gambling-session-tools.pdf">Download all four (PDF)</a>
      </div>
    </aside>
  </div>
</section>
<section class="closer">
  <div class="wrap closer-row">
    <h2>Using one of these on a case that has you stuck?</h2>
    <a class="btn btn-amber" href="/consultation">Book a consultation</a>
  </div>
</section>
</main>"""

CSS = """
/* Session tools library */
.toolboard { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; margin-top: 36px; max-width: 820px; }
.tile-link {
  min-height: 96px; padding: 10px 12px 12px; border-radius: 6px; text-decoration: none;
  border: 1px solid rgba(168,203,221,.18);
  background: radial-gradient(rgba(168,203,221,.10) 1px, transparent 1.4px) 0 0 / 6px 6px, #0F2938;
  display: flex; flex-direction: column; justify-content: space-between; gap: 8px;
  transition: background-color .25s ease, border-color .25s ease, box-shadow .25s ease;
}
.tile-link .tile-n { color: var(--amber); }
.tile-link .tile-t { color: #fff; font-size: .95rem; font-weight: 700; line-height: 1.25; }
.tile-link:hover, .tile-link:focus-visible {
  background: radial-gradient(rgba(255,255,255,.22) 1px, transparent 1.4px) 0 0 / 6px 6px, var(--amber);
  border-color: var(--amber); box-shadow: 0 0 22px rgba(242,179,61,.35);
}
.tile-link:hover .tile-n, .tile-link:hover .tile-t,
.tile-link:focus-visible .tile-n, .tile-link:focus-visible .tile-t { color: var(--deep); }
.tools-intro { max-width: 68ch; font-size: 1.15rem; margin: 0; }
.sheets { margin-top: 36px; border-top: 2px solid var(--ink); }
.sheet {
  display: grid; grid-template-columns: minmax(0, 320px) minmax(0, 1fr); gap: 48px; align-items: start;
  padding: 48px 0; border-bottom: 1px solid var(--line); scroll-margin-top: 16px;
}
.sheet-shot {
  display: block; background: #fff; padding: 8px; border: 1px solid var(--line); border-radius: var(--r);
  box-shadow: 0 16px 34px rgba(18, 48, 62, .14); transition: transform .2s ease, box-shadow .2s ease;
}
.sheet-shot:hover { transform: translateY(-3px); box-shadow: 0 22px 44px rgba(18, 48, 62, .2); }
.sheet-shot img { display: block; width: 100%; height: auto; }
.sheet-kicker { font-size: .78rem; text-transform: uppercase; letter-spacing: .06em; color: var(--muted); font-weight: 700; margin: 0 0 .6em; }
.sheet h2 { font-variation-settings: var(--wide); font-weight: 800; letter-spacing: -0.02em; }
.sheet-desc { font-size: 1.1rem; max-width: 60ch; }
.sheet-notes { margin: 22px 0 26px; border-top: 1px solid var(--line); max-width: 70ch; }
.sheet-notes div { display: grid; grid-template-columns: 116px minmax(0, 1fr); gap: 20px; padding: 14px 0; border-bottom: 1px solid var(--line); }
.sheet-notes dt { font-weight: 800; font-variation-settings: "wdth" 110; font-size: .95rem; }
.sheet-notes dd { margin: 0; font-size: .98rem; }
.tools-more { margin: 20px 0 0; font-weight: 700; }
@media (max-width: 900px) {
  .toolboard { grid-template-columns: repeat(2, 1fr); }
  .sheet { grid-template-columns: 1fr; gap: 28px; padding: 40px 0; }
  .sheet-shot { max-width: 300px; }
  .sheet-shot.wide { max-width: 400px; }
}
@media (max-width: 520px) {
  .sheet-notes div { grid-template-columns: 1fr; gap: 2px; }
}
"""

# ---- tools/index.html, from an existing inner page so head, nav and footer stay identical
tpl = (SITE / "course.html").read_text()
head, rest = tpl.split('<main id="main">', 1)
_, tail = rest.split("</main>", 1)
old_title = re.search(r"<title>(.*?)</title>", head).group(1)
old_desc = re.search(r'<meta name="description" content="(.*?)">', head).group(1)
head = head.replace(old_title, TITLE).replace(old_desc, DESC)
head = head.replace("https://treatinggambling.com/course", URL)
head = head.replace(' aria-current=page', "")
head = head.replace("</head>", f'<script type="application/ld+json">{json.dumps(ld, separators=(",", ":"))}</script>\n</head>')
page = head + MAIN + tail

NAV_RE = re.compile(r'(Course</a>)(<a href="/tools/"[^>]*>Tools</a>)?(<a href="/about")')


def add_nav(html, current=False):
    # Since Dec 2026 the header keeps Session tools inside the "Library" menu, which
    # _src/next-session/apply_site_links.py maintains. Leave such pages alone.
    if "<summary>Library</summary>" in html:
        return html
    link = '<a href="/tools/" aria-current=page>Tools</a>' if current else '<a href="/tools/">Tools</a>'
    out, n = NAV_RE.subn(lambda m: m.group(1) + link + m.group(3), html)
    assert n == 2, f"expected 2 nav menus, found {n}"
    return out


(TOOLS / "index.html").write_text(add_nav(page, current=True))

for f in sorted(SITE.glob("*.html")):
    f.write_text(add_nav(f.read_text()))

# ---- home page: point the free-tools section at the library
idx = SITE / "index.html"
h = idx.read_text()
more = '    <p class="tools-more"><a href="/tools/">New: printable session worksheets for clinicians, free to copy and adapt</a></p>\n'
if "tools-more" not in h:
    anchor = '''The PGSI, scored instantly, with next steps for each result.</span></a>'''
    block_end = h.index("</div>", h.index('<div class="tool-list">')) + len("</div>\n")
    h = h[:block_end] + more + h[block_end:]
    idx.write_text(h)

# ---- about page: list the library under "Things I've built"
ab = SITE / "about.html"
a = ab.read_text()
li = '        <li><a href="/tools/">Session tools</a>: printable worksheets for clinicians (urge log, trigger map, money-access plan, family money agreement), free to copy and adapt.</li>\n'
if 'href="/tools/">Session tools' not in a:
    marker = 'a printable plan for shutting down betting access on day one.</li>\n'
    assert marker in a
    a = a.replace(marker, marker + li)
    ab.write_text(a)

# ---- stylesheet
css = SITE / "style.css"
c = css.read_text()
if "/* Session tools library */" not in c:
    marker = "/* Footer */"
    assert marker in c
    c = c.replace(marker, CSS.strip() + "\n\n" + marker)
    css.write_text(c)

# ---- sitemap
sm = SITE / "sitemap.xml"
x = sm.read_text()
if URL not in x:
    x = x.replace("</urlset>", f"<url><loc>{URL}</loc></url></urlset>")
    sm.write_text(x)

# ---- built files
for f in sorted(BUILT.iterdir()):
    if f.suffix in (".pdf", ".webp"):
        shutil.copy2(f, TOOLS / f.name)

# ---- keep the worksheet sources with the site (GitHub Pages does not serve folders that start with "_")
src = SITE / "_src" / "session-tools"
src.mkdir(parents=True, exist_ok=True)
for name in ("worksheets.py", "ws.css", "build.py", "build_site.py", "README.md"):
    if (HERE / name).exists():
        shutil.copy2(HERE / name, src / name)

print("tools/:", ", ".join(sorted(p.name for p in TOOLS.iterdir())))
