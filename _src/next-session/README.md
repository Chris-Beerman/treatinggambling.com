# Next-session guides: sources

These files build the pages at treatinggambling.com/next-session/. GitHub Pages does not serve this folder.

- `guides.py`: guide 1 (chasing losses), written as HTML strings.
- `guides_more.py`: guides 2 to 5, written as plain text. Straight quotes become curly, `[[text|url]]` becomes a link and `**text**` becomes bold.
- `build_guides.py`: writes `next-session/index.html` and one page per guide, adds the guide styles to `style.css` and the pages to `sitemap.xml`. It takes the page head, menu and footer from `what-works.html`.
- `apply_site_links.py`: keeps What works, the guides and Session tools in the header's "Library" menu on every page, and adds the links to the guides from the home, What works and Session tools pages.

## Rebuild

```
python3 apply_site_links.py ../..
python3 build_guides.py ../..
```

Both are safe to run more than once. Add `--preview SOME_FOLDER` to `build_guides.py` for self-contained draft copies that open from a file.

## Rules for the content

- Every step is tagged "Evidence" or "My practice", with a basis line that says what the tag rests on.
- "My practice" steps come from Chris's own notes. Do not add clinical claims he has not made.
- The cases are fictional and each one says so.
- When a guide changes, update `REVIEWED` in `build_guides.py`.
