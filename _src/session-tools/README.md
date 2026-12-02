# Session tools: worksheet sources

These files build the worksheets at treatinggambling.com/tools/. GitHub Pages does not serve this folder.

- `worksheets.py`: the wording and layout of each worksheet. Edit this to change a worksheet.
- `ws.css`: the print stylesheet (black-and-white friendly, US Letter).
- `build.py`: renders the worksheets to PDF, checks that nothing spills off a page, and makes the preview images.
- `build_site.py`: writes `tools/index.html`, adds the Tools link to the site menu and copies the built files into `tools/`.

## Rebuild

```
npm install @fontsource-variable/archivo
pip install playwright pypdf pillow        # plus a Chrome or Chromium binary, and pdftoppm (poppler)
python3 build.py ../../tools node_modules/@fontsource-variable/archivo/files/archivo-latin-wdth-normal.woff2
python3 build_site.py ../.. ../../tools
```

`build.py` exits with an error and lists the problem if any text is clipped or a page overflows.

## License

The worksheets are © Chris Beerman and licensed CC BY 4.0. When the wording changes, update `VERSION` in `worksheets.py` so the footer shows the new version.
