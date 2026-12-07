# Brand kits

A kit makes every template, footage overlay and end card look like the client — without editing HTML.

```
brands/<name>/
├── theme.css    colours + font as CSS variables (required)
├── logo.svg     full logo for light-on-dark use (required; PNG works if you change the <img> src)
├── mark.svg     optional icon-only mark
└── brand.json   NAME, CITY, HANDLE, SITE, TAGLINE (fills {{…}} in templates)
```

## Make one

```bash
cp -R $SKILL/brands/neutral $SKILL/brands/acme
# edit brands/acme/theme.css, replace logo.svg, fill brand.json
bash $SKILL/scripts/new-project.sh ~/videos/acme-test story acme && cd ~/videos/acme-test && npm run check
```

`theme.css` variables (all used by templates and `build_edit.py`):

| Variable | Role |
|---|---|
| `--font` | font stack (Vazirmatn default; add the client's font files to `assets/fonts/` and an `@font-face`) |
| `--bg`, `--bg-mid`, `--bg-hi` | background, panels, raised panels (dark → lighter) |
| `--text`, `--muted` | main and secondary text |
| `--light` + `--light-rgb` | light brand tint (highlights, glow) — `rgb` triplet for `rgba(var(--light-rgb), .3)` |
| `--accent` + `--accent-rgb` | main brand colour (buttons, bars, caption highlight) |
| `--line`, `--glass` | hairlines, card fill (solid rgba — no backdrop-filter) |
| `--grad` | headline gradient |

## Getting the brand from the user

- **Logo:** ask for SVG; else the largest PNG with transparency. Dark backgrounds need a light logo version —
  make one by recolouring the SVG fills, or place the logo on a light badge.
- **Colours:** from the logo/site (sample with a colour picker or read the site's CSS). Keep text contrast ≥ 4.5:1.
- **Font:** if the brand has a Persian font licence (e.g. IRANSans, Yekan Bakh), add it; otherwise Vazirmatn.
- **brand.json:** Persian name, city, Instagram handle, site, one-line tagline. Unknown fields: leave the
  placeholder and tell the user; don't invent contact details.

Keep client kits out of a public repo if the client hasn't approved sharing their assets.
