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

# All three are cut from creator_transparent_background.mov, the ProRes 4444
# master (768x1344, yuva444p12le, 243 frames). Do NOT build from the webm
# derivatives: they are 8-bit 4:2:0 and their alpha plane has already been
# through a lossy pass, which is what put the soft bright halo on the
# silhouette. Measured on one frame, master vs webm: 7,542 semi-transparent
# edge pixels against 109,269, at a mean luma of 32 against 138.
#
# src/compose.py does two things the master needs: drops its first 12 frames
# and pads the canvas 128px to the left. src/cutgap.py then opens the one
# patch of backdrop that can be cut safely, and src/decon.py lifts the black
# ring off the silhouette. See the notes below.

MASTER=~/Downloads/creator_transparent_background.mov
TRIM="select='gte(n\,12)',setpts=N/24/TB"
RAW="-f rawvideo -pix_fmt rgba -s 896x1344 -r 24"

# Chrome and Firefox. crf 48, not the 40 the webm derivative needed: the
# master carries real detail, so 40 lands at 1.97 MB for no visible gain.
ffmpeg -i $MASTER -vf "$TRIM" -f rawvideo -pix_fmt rgba - \
  | python3 -I src/compose.py | python3 -I src/cutgap.py | python3 -I src/decon.py \
  | ffmpeg -y $RAW -i - -an \
      -c:v libvpx-vp9 -pix_fmt yuva420p -crf 48 -b:v 0 -row-mt 1 -cpu-used 4 assets/figure.webm

# Safari and iOS. hvc1 is what makes Safari accept it, and the premultiply is
# not optional -- see the note further down.
ffmpeg -i $MASTER -vf "$TRIM" -f rawvideo -pix_fmt rgba - \
  | python3 -I src/compose.py | python3 -I src/cutgap.py | python3 -I src/decon.py \
  | ffmpeg -y $RAW -i - -vf premultiply=inplace=1 -an \
      -c:v hevc_videotoolbox -alpha_quality 0.4 -tag:v hvc1 -pix_fmt bgra -q:v 45 assets/figure.mov

# The still MUST be the first frame of the finished clip, flattened onto the
# page ground. Any other image and you see it swap when the video fades in.
ffmpeg -i $MASTER -vf "$TRIM" -f rawvideo -pix_fmt rgba - \
  | python3 -I src/compose.py | python3 -I src/cutgap.py | python3 -I src/decon.py \
  | ffmpeg -y -f rawvideo -pix_fmt rgba -s 896x1344 -i - -filter_complex \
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

## The share card

The arrow in the top bar opens a card instead of scrolling to the contact
section. Its front repeats what `assets/og.jpg` shows -- the figure, the name,
the three disciplines, the URL -- so what the arrow opens is recognisably the
thing that gets shared when the page is linked somewhere. A click turns it
over to the contact rows.

The front is rebuilt in markup rather than being the og.jpg itself, so the
type stays crisp and selectable and the layout can stack on a phone.

Two buttons share the page: an icon in the front's top-right corner and the
labelled one in the back's footer. Where the browser has the Web Share API
they hand the page to the OS share sheet; otherwise they copy the link. The
labelled one then says "Link copied"; the icon has no room for a word, so it
swaps the arrow for a tick, and only on success -- a tick after a failed copy
would lie. Either way what gets shared is the canonical URL from the page
head, not whatever query string the tab happens to carry.

The icon button is a SIBLING of the flip hit area, never inside it: a button
inside a button is invalid and the inner one stops being clickable.

The preview that appears when the link is pasted comes from the og: and
twitter: meta in `build.py` -- og:image points at the absolute URL of
assets/og.jpg at 1200x630, and twitter:card is summary_large_image. The
card's front deliberately repeats that image, so the two match.

Three things about it are easy to break:

- **perspective sits on `.cardFrame`, preserve-3d on `.cardInner`.** A
  backface-hidden face only disappears when its own parent is the 3D context.
  Move either property and both faces paint at once.
- **pointer-events switch with the flip, not just the paint.** A hidden
  backface still takes clicks in Safari, which would leave an invisible
  e-mail link sitting over the front of the card.
- **The Share icon lives OUTSIDE `.cardInner`,** as its sibling, not inside
  a face. Inside, it was in the rotating 3D subtree and Safari painted it
  through the back of the card, mirrored, across the name -- first at rest,
  then for a third of a second during the flip. Removing its `z-index` and
  its own `backface-visibility` was not enough; nothing that relies on WebKit
  culling a backface is. Out here it has no transform at all, so there is no
  backface to cull. It comes after `.cardInner` in the markup and both are
  absolutely positioned, so it still paints on top without a `z-index`, and
  it is still the topmost element at its own centre on both widths.
  It is hidden from `.09s` anyway, where the front-loaded easing puts 90deg,
  because the back has its own Share in the footer and this one would land
  on "GET IN TOUCH".
- **Each face is also hidden with `visibility`,** delayed by half the flip so
  it only goes once it has turned away. Both delays are zeroed under reduced
  motion, where there is no flip to wait for.
- **It ships in the page hidden, not rendered at runtime.** Nothing about it
  varies, so `build.py` unwraps its `sc-if` into static markup with ids and
  `app.js` only shows and flips it. That unwrapping runs *before* the drawer
  is pulled out, because the drawer block is found with
  `rindex('</sc-if>')` and the card would otherwise be the last match.

On a phone the card turns square, the front stacks, and the figure moves to
the left -- centred, the character's head came within 10px of the Share
button on a 320px screen. A 1200x630 card is
181px tall on a 375px screen, which the contact rows do not fit into, and both
faces have to share one box.

Escape and the arrow keys work; the arrow keys flip. Closing returns the
keyboard to the arrow that opened it, resets the flip so the card always opens
on its front, and unlocks the page scroll. The card and the case-study drawer
both lock that scroll, so opening the card closes the drawer first.

## Deploying

Commit and push to `main`. Pages redeploys within a minute or two. Check the
result at the live URL rather than locally — a browser will serve a cached
stylesheet long after the server has the new one.

## Why the master gets trimmed and padded

**The first 12 frames go.** Frame 0 is broken: its background was never keyed
out, so it carries about 69,000 extra opaque pixels and differs from the
settled pose by 19 grey levels where consecutive frames differ by 0.05.
Dropping frame 0 alone would fix that, but the clip loops, and cutting to
frame 12 also repairs the loop. The seam, measured as mean alpha difference:

| loop point       | seam  |
|------------------|-------|
| ordinary step    |  0.05 |
| frame 242 -> 1   |  4.07 |
| frame 242 -> 12  |  1.10 |

The old build started at frame 1 and so jumped visibly once every ten seconds.

**128px is added on the left.** The master is cropped at its left edge: 283
opaque pixels sit on column 0, which is the plant running out of frame. Those
pixels are in no version of the master, so compose.py takes them from the
128px strip in the webm derivative, where they were painted in.

That strip is safe to reuse as a single still because it does not animate.
Across frames 0, 60, 120 and 200 it varies by 0.02 of a grey level and its
alpha not at all, against 17.5 for the figure. So trimming the opening cannot
put it out of sync. Copy it in, do not composite it: the strip it lands on is
empty, and running source-over there squares the layer's own alpha, turning a
leaf edge at 200 into 157 and costing about 270 of its 3,454 solid pixels.

## The patches of backdrop that get cut

src/cutgap.py opens two: the wedge between the plant pot and the laptop
(~1,900px) and the channel between the left shoe and the chair leg (~120px).
Both were left solid black by the matte where the page should show through.

It is NAMED, not detected, from one seed inside it, because detection does
not work on this material: a whole-frame scan for near-black opaque regions
returns the coat at 46,502px, the hair at 29,199 and the chair at 15,041
alongside it. Two of its near neighbours look just like it to any rule and
are artwork -- the dark between the plant stems (916px) and the laptop's
contact shadow (1,202px). Cutting either punches a white hole through the
picture; both were rendered and looked at before being ruled out.

The threshold is 60 and that matters. The plant animates -- only the 128px
strip painted in on the left is a still -- so its stems sway, and at a
cut-off of 90 the dark between them touches the wedge on 58 of the 231
frames and the fill escapes into the plant, at 2,500-2,810px against the
wedge's own ~1,900, which is not far enough off to catch by size. Anywhere
from 30 to 70 never leaks: across 77 sampled frames the size varies by 14 to
22px in total. 60 is the middle of that plateau.

Every frame is checked against the expected size and skipped rather than
guessed at if it does not match, and each fill is walled inside its own box.
Verified over the whole clip: 1,949 to 2,043px cut per frame, with zero
alpha changes outside those boxes on any of them.

A third fragment sits just below the shoe channel, at x 418-422 y 1055-1069,
but it is only ~35px and comes and goes -- a fixed seed lands on black in 55
of the 231 frames. Cutting it on those and not the rest would flicker, so it
is left alone.

## What is still wrong with the artwork

A few narrow gaps still hold the original backdrop. The supplied matte never
cut them open and they are fully opaque, so erosion cannot reach them. The two
worst are named in cutgap.py; the rest are a few dozen pixels each, scattered,
and have no stable seed.

It is in the ProRes master too, at the same pixels (rgb 3,1,0 and 10,0,0 at
alpha 255), so no amount of re-encoding touches it, and the 12-bit alpha gives
nothing to separate it by: those pixels read 65520, exactly as opaque as the
artwork.

Do not try to cut it automatically. Darkness, purity, narrowness and
connectivity to the outside were each tried against known-good and known-bad
samples and each one failed, because the artwork itself contains near-pure
black: the dark edge of the chair is rgb 5,2,2, darker than the leftover
backdrop at 14,5,2. An earlier attempt at this shipped and had to be reverted
-- it punched 65 holes in one frame, including the shadow under the laptop and
the folds of the coat. Fixing it properly means redoing the matte at source.

## The black outline round the shoes, chair and table

Every bright object carried a one-pixel ring of near-black at its silhouette:
the key left the outermost opaque pixels holding the backdrop while still
marking them fully opaque. Averaged over 60 edge crossings, the composited
luma ran 243 (page) - 239 - 207 - **52** - 158 (inside the object), so the
darkest point of the whole crossing sat INSIDE the object, which is not
something a real edge does. src/decon.py takes it to 180.

It is identified by POSITION -- opaque, and touching a pixel that is not --
which is unambiguous. It is not identified by colour, which is what failed
when the crevices were attempted.

**It rewrites colour only and never touches alpha**, so it cannot open a hole
in the figure. That is the whole safety argument, and it is checked: on every
sampled frame the alpha plane comes out bit-identical. A pixel is rewritten
only where the artwork just inside it is more than 45 luma lighter, so dark
things keep their own dark edge -- on frame 0 the coat lost 0.00% of its
pixels, the hair 0.53%, the glasses 0.38%, and the figure 1.11% overall.

This does not touch the enclosed channels, such as the one between the left
shoe and the chair leg: those are nowhere near transparency, so decon.py
never sees them. See the section above for why they cannot be cut safely.
