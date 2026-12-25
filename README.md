# gkdesignweb.github.io

Personal portfolio site for Gerrard Kok — supply chain, operations and digital commerce.

Served by GitHub Pages from the root of the default branch at
<https://gkdesignweb.github.io/>.

## The page is generated — do not hand-edit it

`index.html`, `assets/site.css` and `assets/app.js` are **build output**. The
design source is the artboard in `src/project/`, the same one held in the
Claude Design artifact this site was built from.

Hand edits to the generated files work until the next build, then vanish
without warning. Edit the source and rebuild instead.

```bash
python3 src/lint.py     # check the artboards first
python3 src/build.py    # regenerate the site
```

`lint.py` catches unresolved `{{holes}}` and unbalanced tags, which otherwise
produce a broken page that the build itself will not notice. Run it first.

The build needs `python3` and `node` — node evaluates the projects array out of
the artboard's own script block, so there is one source of truth for the case
studies rather than a copy.

## What's here

| Path | Purpose |
| --- | --- |
| `src/project/Main.dc.html` | **Design source.** Desktop artboard: markup, CSS and the case-study data. |
| `src/project/Mobile.dc.html` | Mobile artboard. Kept in step by hand; not consumed by the build. |
| `src/build.py` | Artboard → static site. Expands the discipline list, turns the drawer into a JS mount point, rewrites in-page buttons as real anchors. |
| `src/app_template.js` | Source for `assets/app.js`. `/*__PROJECTS__*/` is replaced with the projects JSON at build time. |
| `src/lint.py` | Artboard checker. Run before building. |
| `index.html` | Generated. Case-study copy is inlined, so crawlers read it without running JavaScript. |
| `assets/site.css` | Generated. Scroll reveals use CSS scroll-driven animations, guarded by `@supports`. |
| `assets/app.js` | Generated. Case-study drawer (open, prev/next, Esc, swipe) and the copy-email button. |
| `assets/*.jpg,*.png` | **Not generated.** Referenced by the `BLOB` map in `build.py`, which asserts each one exists. |
| `sitemap.xml`, `robots.txt` | Generated. `lastmod` is stamped at build time. |
| `google*.html` | Generated. Google Search Console verification — it must keep being served, or the property un-verifies. |
| `.nojekyll` | Tells Pages to serve the files as-is rather than running Jekyll. |

## Adding or replacing a photo

1. Put the file in `assets/`.
2. Add its artboard blob id to the `BLOB` map in `src/build.py`.
3. Rebuild. The build fails loudly on an unmapped blob or a missing file, so a
   half-finished swap cannot reach the live site.

## Deploying

Commit and push to `main`. Pages redeploys within a minute or two. Check the
result at the live URL rather than locally — a browser will serve a cached
stylesheet long after the server has the new one.
