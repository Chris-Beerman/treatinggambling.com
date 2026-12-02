"""Put the next-session guides into the site's menu and link to them from the other pages.

Usage:  python3 apply_site_links.py SITE_DIR
Safe to run more than once.

Header: What works, the guides and Session tools move into one "Library" menu
(the same dropdown pattern as "Who I work with").
"""
import pathlib
import re
import sys

SITE = pathlib.Path(sys.argv[1]).resolve()
CUR = " aria-current=page"

WIDE = re.compile(r'(<nav class="nav-wide" aria-label="Main">)(.*?)(</nav>)', re.S)
SMALL = re.compile(r'(<nav aria-label="Main menu">)(.*?)(</nav>)', re.S)
WIDE_OLD = re.compile(r'<a href="/what-works"( aria-current=page)?>What works</a>'
                      r'<a href="/course"( aria-current=page)?>Course</a>'
                      r'<a href="/tools/"( aria-current=page)?>Tools</a>')
SMALL_OLD = re.compile(r'<a href="/what-works"( aria-current=page)?>What works</a>'
                       r'<a href="/course"( aria-current=page)?>Course</a>'
                       r'<a href="/tools/"( aria-current=page)?>Tools</a>')


def nav(html, rel):
    in_guides = rel.startswith("next-session/")
    is_index = rel == "next-session/index.html"

    def wide(m):
        def sub(k):
            c1, c2, c3 = (k.group(i) or "" for i in (1, 2, 3))
            has = " has-current" if (c1 or c3 or in_guides) else ""
            cn = CUR if is_index else ""
            return (f'<details class="nav-drop{has}"><summary>Library</summary><div class="drop">'
                    f'<a href="/what-works"{c1}>What works</a>'
                    f'<a href="/next-session/"{cn}>Next-session guides</a>'
                    f'<a href="/tools/"{c3}>Session tools</a></div></details>'
                    f'<a href="/course"{c2}>Course</a>')
        return m.group(1) + WIDE_OLD.sub(sub, m.group(2)) + m.group(3)

    def small(m):
        def sub(k):
            c1, c2, c3 = (k.group(i) or "" for i in (1, 2, 3))
            cn = CUR if is_index else ""
            return (f'<a href="/what-works"{c1}>What works</a>'
                    f'<a href="/next-session/"{cn}>Next-session guides</a>'
                    f'<a href="/tools/"{c3}>Session tools</a>'
                    f'<a href="/course"{c2}>Course</a>')
        return m.group(1) + SMALL_OLD.sub(sub, m.group(2)) + m.group(3)

    out = WIDE.sub(wide, html, count=1)
    out = SMALL.sub(small, out, count=1)
    return out


pages = sorted(SITE.glob("*.html")) + [SITE / "tools" / "index.html"] + sorted((SITE / "next-session").glob("*.html"))
for f in pages:
    rel = str(f.relative_to(SITE))
    s = f.read_text()
    t = nav(s, rel)
    ok = t.count("<summary>Library</summary>") == 1 and t.count('href="/next-session/"') >= 2
    assert ok, f"menu not updated in {rel}"
    if t != s:
        f.write_text(t)
        print("menu:", rel)


def insert_once(path, marker, addition, key, after=True):
    f = SITE / path
    s = f.read_text()
    if key in s:
        return
    assert marker in s, f"marker not found in {path}"
    s = s.replace(marker, marker + addition if after else addition + marker, 1)
    f.write_text(s)
    print("link:", path)


# home page, under the free-tools list
insert_once(
    "index.html",
    '    <p class="tools-more"><a href="/tools/">New: printable session worksheets for clinicians, free to copy and adapt</a></p>\n',
    '    <p class="tools-more"><a href="/next-session/">New: what to do in the next session, five guides for hard moments in gambling treatment</a></p>\n',
    'class="tools-more"><a href="/next-session/"',
)

# What works, in "About these summaries"
insert_once(
    "what-works.html",
    "<h2>About these summaries</h2>\n",
    '    <p>To see this research applied to hard moments in a session, read the <a href="/next-session/">next-session guides</a>.</p>\n',
    'read the <a href="/next-session/">next-session guides</a>',
)

# Session tools, in the side card
insert_once(
    "tools/index.html",
    "        <h3>Missing one?</h3>",
    '        <h3>See them in use</h3>\n        <p>The <a href="/next-session/">next-session guides</a> show where each worksheet fits in a hard session.</p>\n',
    "<h3>See them in use</h3>",
    after=False,
)
