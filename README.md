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
| `assets/figure.webm`, `.mov`, `figure-body.jpg` | **Not generated,** and not in the `BLOB` map — the hero loop and its still. See below before re-cutting any of them. |
| `sitemap.xml`, `robots.txt` | Generated. `lastmod` is stamped at build time. |
| `google*.html` | Generated. Google Search Console verification — it must keep being served, or the property un-verifies. |
| `.nojekyll` | Tells Pages to serve the files as-is rather than running Jekyll. |

## Adding or replacing a photo

1. Put the file in `assets/`.
2. Add its artboard blob id to the `BLOB` map in `src/build.py`.
3. Rebuild. The build fails loudly on an unmapped blob or a missing file, so a
   half-finished swap cannot reach the live site.

## Re-cutting the hero loop

Three files, all from one source clip: `figure.webm` for Chrome and Firefox,
`figure.mov` (HEVC with alpha) for Safari and iOS, and `figure-body.jpg`, the
still that shows until the video is ready.

Needs `ffmpeg` (`brew install ffmpeg`). Three things will bite you:

**Name `libvpx-vp9` before `-i`, every time.** ffmpeg's *native* vp9 decoder
silently discards the alpha channel — no warning, it just hands back the figure
on solid black. `ffprobe` reports the stream as `yuv420p` and looks fine. With
`-c:v libvpx-vp9` it decodes as `rgba`. Every command below depends on this.

**The source has a dark rim** left on the alpha edge by whatever keyed its
background out. It is invisible against the hair and the navy sweater and
obvious against the white shoes, so check there, not on the face. Two passes of
`erosion` on the alpha plane remove it.

**`alpha_quality` drives the HEVC size, not `-b:v`,** which is near enough
ignored. At `0.9` the output came out larger than the source.

```bash
DEFRINGE='[0:v]format=rgba,alphaextract,erosion,erosion[al];[0:v]format=rgba[v2];[v2][al]alphamerge[out]'

# The three assets all run the same two-stage clean-up: erosion on the alpha
# plane for the soft fringe, then src/defringe.py for the opaque black that
# erosion cannot see. See "Why defringe.py exists" below.

ERODE='[0:v]format=rgba,alphaextract,erosion,erosion[al];[0:v]format=rgba[v2];[v2][al]alphamerge[out]'
RAW='-f rawvideo -pix_fmt rgba -s 896x1344'

# Chrome and Firefox
ffmpeg -c:v libvpx-vp9 -i SOURCE.webm -filter_complex "$ERODE" -map '[out]' -f rawvideo -pix_fmt rgba - \
  | python3 -I src/defringe.py ground \
  | ffmpeg -y $RAW -r 24 -i - -an \
      -c:v libvpx-vp9 -pix_fmt yuva420p -crf 50 -b:v 0 -row-mt 1 -cpu-used 4 assets/figure.webm

# Safari and iOS. hvc1 is what makes Safari accept it, and the premultiply is
# not optional -- see the note further down.
ffmpeg -c:v libvpx-vp9 -i SOURCE.webm -filter_complex "$ERODE" -map '[out]' -f rawvideo -pix_fmt rgba - \
  | python3 -I src/defringe.py ground \
  | ffmpeg -y $RAW -r 24 -i - -vf premultiply=inplace=1 -an \
      -c:v hevc_videotoolbox -alpha_quality 0.4 -tag:v hvc1 -pix_fmt bgra -q:v 45 assets/figure.mov

# The still MUST be frame 0 of the finished clip, flattened onto the page
# ground. Any other image and you see it swap when the video fades in.
ffmpeg -c:v libvpx-vp9 -i SOURCE.webm -vframes 1 -filter_complex "$ERODE" -map '[out]' -f rawvideo -pix_fmt rgba - \
  | python3 -I src/defringe.py ground \
  | ffmpeg -y $RAW -i - -filter_complex \
      "color=c=0xF5F3F0:s=896x1344[bg];[bg][0:v]overlay=format=auto,scale=768:1152:flags=area" \
      -frames:v 1 -pix_fmt yuvj444p -q:v 2 assets/figure-body.jpg
```

Encode from the original each time, not from the copy in `assets/`, or you are
compressing twice.

The video is fetched after the load event, so it never delays first paint — the
still is the LCP element and should stay that way. `app.js` also checks that the
browser really composited the alpha, by drawing a frame to a canvas and reading
a corner pixel, and keeps the still if it did not.

**Why `flags=area` on the downscale.** This one caused a visible white line
round the whole character and took three wrong diagnoses to find. ffmpeg's
default scaler is bicubic, whose kernel has negative lobes: at a hard edge it
overshoots, and on the light side of a dark figure that overshoot is a bright
rim following the entire silhouette. Measured over the near-contour ground,
pixels more than 4 levels too bright: bicubic 3406, lanczos 3948 (worse, more
lobes), bilinear 1204, area 1232. `area` is a box average with no negative
lobes, so it cannot overshoot by construction; it also came out smaller than
bicubic. Encoding at native 896x1344 with no resample at all is *worse*
(1824 of 46009, peak +15) because nothing then averages down the source's own
anti-aliased edge.

The tell was that the video never showed the rim: it is handed to the browser
at native size and only ever resampled by the browser, which does not
overshoot. Anything that makes the still but not the clip is a clue about the
still's own pipeline.

**Why `-q:v 2` and why `0xF5F3F0` rather than the page's own `#F4F3F0`.**
JPEG rings around a hard edge, and the figure sits against a large flat field
where the eye catches any wobble as a bright outline round the character. At
`-q:v 4` there were 2868 near-contour ground pixels more than 6 levels
brighter than the ground; lossless is 1148, and `-q:v 2` is 1391 — so it buys
back nearly all of it for 49 KB, while a lossless PNG costs 565 KB and
measures no better. Separately, the lossy round trip drifts the flat colour:
flattening onto the page's real `#F4F3F0` decoded to `243,244,239`, inverting
red and green against the CSS. Flattening onto `0xF5F3F0` decodes to
`244,243,239`, which matches on red and green and is one level low on blue —
the nearest the chroma quantiser can land. Re-measure if you change the
quality; do not just copy a number.

Some bright edge is real and not worth chasing: the shoes, the pot and the
table are near-white, so their anti-aliased pixels genuinely blend bright
against the ground. That is the 1148.

**Premultiply the MOV, and only the MOV.** Without it Safari draws a white
outline round the figure while Chrome looks perfect, which is a confusing
thing to debug because the still and the WebM are both fine.

VideoToolbox's HEVC-with-alpha assumes premultiplied alpha. ffmpeg writes no
`apma` atom to say otherwise -- check with a byte search, it is simply absent
-- so there is nothing in the file to correct the assumption. Hand it
straight RGBA and AVFoundation un-premultiplies on decode, dividing colour by
alpha, which saturates every soft edge pixel to 255. Decoding the straight
build through macOS returns things like `rgb=255,249,238 a=120`: pure white
at 47% opacity. Composite that over the page and it is a white rim.

Measured by rendering each build through AVFoundation and counting edge
pixels blown to white: straight 11400, premultiplied 1672.

The WebM must NOT be premultiplied. Chrome composites VP9 alpha straight, so
premultiplying that one would darken the edges instead.

## Deploying

Commit and push to `main`. Pages redeploys within a minute or two. Check the
result at the live URL rather than locally — a browser will serve a cached
stylesheet long after the server has the new one.

## Why defringe.py exists

The supplied clip's background removal left two things behind, both of them
the original pure-black backdrop (99.5% of its transparent pixels are 0,0,0):

- a ring of near-black **opaque** pixels hugging the silhouette, and
- narrow gaps that were never cut out at all. The channel between the shoe and
  the chair leg is opaque for its whole length and still holds that black,
  which is what read as a black line on the feet and the chair.

Erosion only moves the alpha edge, so it cannot touch either: two passes and
three passes left the streak in exactly the same place. The script cuts them
on the alpha plane instead.

Separating leftovers from the figure's own dark features is the whole problem.
Darkness alone will not do it -- the left pupil is rgb 23,5,0, nearly as black
as the backdrop. What separates them is shape: the pupil is a solid blob about
20px across, so a 13px window centred on it sees nothing light, while the
crevice is ~6px wide and that window always catches the wood and the shoe on
either side. Pupils, glasses, Apple logo, watch and pen are all checked to
survive.

### Why the clip is crf 50 now, and why transparent pixels are not black

These two are a pair; changing one without the other makes things worse.

Cutting the crevices adds real detail to the alpha plane, so at the old crf 40
the file went from 985 KB to 1.48 MB. Raising crf is the obvious answer, but a
lossier alpha plane leaves faint partial-alpha noise along every edge -- and
with black under the transparent pixels, that noise composites as new dark
specks. Measured on frame 0, counting dark pixels that touch a light part of
the figure:

| build                       | size    | dark-on-light |
|-----------------------------|---------|---------------|
| crf 40, black, no crevice   |  985 KB |      592      |
| crf 44, black, crevice cut  | 1.15 MB |     1672      |
| crf 46, ground, crevice cut | 1.46 MB |      359      |
| crf 50, ground, crevice cut | 1.10 MB |      377      |

So the colour under transparent pixels is filled with the page ground. The
compositor ignores it, but the encoder does not, and neither does any scaler.
Bleeding the subject's own colour outwards was tried and is the worst of the
three (2.54 MB): it writes streaky high-frequency colour into the transparent
area for the encoder to pay for.

The clip is lazy-loaded, so its size does not touch LCP.
