"""Render the session-tool worksheets to PDF.

Usage:  python3 build.py OUT_DIR FONT_WOFF2
  OUT_DIR     where the PDFs and preview images go (the site's tools/ folder)
  FONT_WOFF2  Archivo variable font (npm: @fontsource-variable/archivo, files/archivo-latin-wdth-normal.woff2)

Needs: Python playwright, a Chrome/Chromium binary (CHROME env var, default /usr/bin/google-chrome), pypdf, Pillow, pdftoppm.
"""
import os
import pathlib
import subprocess
import sys

from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter

import worksheets as W

HERE = pathlib.Path(__file__).resolve().parent
OUT = pathlib.Path(sys.argv[1]).resolve()
FONT = pathlib.Path(sys.argv[2]).resolve()
CHROME = os.environ.get("CHROME", "/usr/bin/google-chrome")
WORK = HERE / "_work"
WORK.mkdir(exist_ok=True)
OUT.mkdir(parents=True, exist_ok=True)

CSS = (HERE / "ws.css").read_text()
SIZES = {"port": ("8.5in 11in", 8.5, 11), "land": ("11in 8.5in", 11, 8.5)}
SUBJECT = "Free session tool for clinicians treating gambling disorder. Licensed CC BY 4.0."


def html_for(title, orient, pages):
    css = CSS.replace("__FONT__", FONT.as_uri()).replace("__PAGE__", SIZES[orient][0])
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{title}</title>'
            f"<style>{css}</style></head><body class=\"{orient}\">{''.join(pages)}</body></html>")


def stamp(src, dst, title):
    r = PdfReader(str(src))
    w = PdfWriter()
    for p in r.pages:
        w.add_page(p)
    w.add_metadata({
        "/Title": f"{title} | Treating Gambling session tools",
        "/Author": W.AUTHOR,
        "/Subject": SUBJECT,
        "/Keywords": "gambling disorder, sports betting, worksheet, " + title.lower(),
        "/Creator": "treatinggambling.com",
    })
    w.compress_identical_objects()
    with open(dst, "wb") as f:
        w.write(f)
    return len(r.pages)


problems = []
built = []
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=CHROME)
    for slug, fn in W.WORKSHEETS.items():
        title, orient, pages = fn()
        src = WORK / f"{slug}.html"
        src.write_text(html_for(title, orient, pages))
        pg = browser.new_page()
        pg.goto(src.as_uri())
        pg.evaluate("document.fonts.ready")
        if not pg.evaluate('document.fonts.check(\'800 12px "Archivo"\')'):
            problems.append(f"{slug}: Archivo did not load")
        # Nothing may spill past its page or out of its box.
        over = pg.evaluate("""() => {
          const out = [];
          document.querySelectorAll('.page').forEach((p, i) => {
            const body = p.querySelector('.ws-body'), foot = p.querySelector('.ws-foot');
            if (body.scrollHeight > body.clientHeight + 1) out.push(`page ${i + 1}: body overflows by ${body.scrollHeight - body.clientHeight}px`);
            const pr = p.getBoundingClientRect(), fr = foot.getBoundingClientRect();
            if (fr.bottom > pr.bottom - 30) out.push(`page ${i + 1}: footer too close to the page edge`);
            p.querySelectorAll('.grid > div, .box, .step > .v, .q, .sec').forEach(el => {
              if (el.scrollHeight > el.clientHeight + 2 || el.scrollWidth > el.clientWidth + 2)
                out.push(`page ${i + 1}: content clipped in <${el.className}> "${el.textContent.trim().slice(0, 40)}"`);
            });
          });
          return out;
        }""")
        problems += [f"{slug}: {o}" for o in over]
        raw = WORK / f"{slug}.raw.pdf"
        _, w_in, h_in = SIZES[orient]
        pg.pdf(path=str(raw), width=f"{w_in}in", height=f"{h_in}in", print_background=True, prefer_css_page_size=True)
        pg.close()
        n = stamp(raw, OUT / f"{slug}.pdf", title)
        if n != len(pages):
            problems.append(f"{slug}: expected {len(pages)} pages, got {n}")
        built.append((slug, title, n))
    browser.close()

# All four in one file.
bundle = PdfWriter()
for slug, _, _ in built:
    for p in PdfReader(str(OUT / f"{slug}.pdf")).pages:
        bundle.add_page(p)
bundle.add_metadata({
    "/Title": "Gambling session tools: urge log, trigger map, money-access plan, family money agreement",
    "/Author": W.AUTHOR, "/Subject": SUBJECT, "/Creator": "treatinggambling.com",
})
bundle.compress_identical_objects()
with open(OUT / "gambling-session-tools.pdf", "wb") as f:
    bundle.write(f)

# Preview image of each first page, for the library page.
from PIL import Image
for slug, _, _ in built:
    stem = WORK / f"{slug}-p"
    subprocess.run(["pdftoppm", "-png", "-r", "110", "-f", "1", "-l", "1", "-singlefile", str(OUT / f"{slug}.pdf"), str(stem)], check=True)
    im = Image.open(f"{stem}.png").convert("RGB")
    im.thumbnail((880, 880), Image.LANCZOS)
    im.save(OUT / f"{slug}.webp", "WEBP", quality=82, method=6)

for slug, title, n in built:
    kb = (OUT / f"{slug}.pdf").stat().st_size / 1024
    print(f"{slug}.pdf  {n} pages  {kb:.0f} KB")
print(f"gambling-session-tools.pdf  {len(bundle.pages)} pages  {(OUT / 'gambling-session-tools.pdf').stat().st_size / 1024:.0f} KB")
if problems:
    print("\nPROBLEMS:")
    for p in problems:
        print(" -", p)
    sys.exit(1)
print("\nNo layout problems found.")
