# Reads 896x1344 RGBA frames on stdin, writes cleaned frames to stdout.
#
# Two separate defects, both leftovers of the original background removal,
# whose background was pure black (99.5% of the transparent pixels are 0,0,0):
#
#  1. FRINGE -- a ring of near-black opaque pixels hugging the silhouette.
#     Erosion cannot touch these because they are opaque, which is why two and
#     three passes left them in place.
#
#  2. UNCUT CREVICE -- narrow gaps between objects that were never cut out at
#     all. The channel between the shoe and the chair leg is fully opaque for
#     its whole length and still holds the original black, which is what reads
#     as a black line on the feet and the chair.
#
# The danger is the figure's own dark features. Measured on the source, the
# left pupil is rgb 23,5,0 -- nearly as black as the background -- so darkness
# alone cannot separate them. What does separate them is shape: the pupil is a
# solid blob about 20px across, so a 13px window centred on it sees nothing
# light; the crevice is ~6px wide, so the same window always sees the wood and
# the shoe on either side. Hence the "light nearby" term. Pupils, glasses,
# Apple logo, watch and pen are all verified to survive.
import sys, os
# Run under -I so nothing is importable from the cwd or the script's own
# directory while this reads a downloaded clip. Isolated mode also drops user
# site-packages, so numpy's location is named explicitly rather than giving up
# the isolation.
try:
    import numpy as np
except ImportError:
    import glob
    for c in glob.glob(os.path.expanduser('~/Library/Python/*/lib/python/site-packages')):
        sys.path.append(c)
    import numpy as np

W, H = 896, 1344
GROUND   = np.array([244, 243, 240], dtype=np.uint8)
FILL     = sys.argv[1] if len(sys.argv) > 1 else 'ground'   # ground|black|bleed
PUREBLK  = 16    # every channel under this is the old background, not the art
FRINGE   = 40    # luma at or below this, next to transparency, is fringe
REACH    = 3     # how far from transparency a fringe pixel can sit
WIN      = 13    # window for the "is this a narrow crevice" test
SHOULDER = 90    # how dark a pixel must still be to be grown into
NEEDLIGHT= 0.35  # ... and how much of that window must be light

def grow(mask, n):
    m = mask
    for _ in range(n):
        g = m.copy()
        g[1:, :] |= m[:-1, :]; g[:-1, :] |= m[1:, :]
        g[:, 1:] |= m[:, :-1]; g[:, :-1] |= m[:, 1:]
        m = g
    return m

def boxmean(mask, k):
    """mean of a k x k window, edge-clamped, via an integral image"""
    r = k // 2
    p = np.pad(mask.astype(np.float32), r + 1, mode='edge')
    s = p.cumsum(0).cumsum(1)
    a = s[k:, k:] - s[:-k, k:] - s[k:, :-k] + s[:-k, :-k]
    return a[:H, :W] / float(k * k)

frame_bytes = W * H * 4
n = 0; cut_fringe = 0; cut_crev = 0
while True:
    buf = sys.stdin.buffer.read(frame_bytes)
    if len(buf) < frame_bytes:
        break
    f = np.frombuffer(buf, dtype=np.uint8).reshape(H, W, 4).copy()
    a   = f[:, :, 3]
    rgb = f[:, :, :3]
    lum = (rgb[:, :, 0].astype(np.uint32) * 299 +
           rgb[:, :, 1].astype(np.uint32) * 587 +
           rgb[:, :, 2].astype(np.uint32) * 114) // 1000
    mx  = rgb.max(axis=2)

    fringe = (a >= 128) & (lum <= FRINGE) & grow(a < 128, REACH)

    light = ((lum > 100) & (a >= 128)) | (a < 128)
    crev  = (a >= 200) & (mx < PUREBLK) & (boxmean(light, WIN) >= NEEDLIGHT)
    # The crevice has a gradient: pure black down the middle, shoulders where
    # it blends into the wood. The shoulders sit just above the pure-black
    # threshold and are the part still read as a line, so grow the mask into
    # them -- but only into pixels that are themselves dark, so it stops at
    # the wood instead of eating it. Safe to grow because the mask is already
    # confined to narrow gaps by the test above; it is nowhere near a pupil.
    crev = grow(crev, 2) & (lum <= SHOULDER) & (a >= 128)

    cut_fringe += int(fringe.sum()); cut_crev += int(crev.sum())
    a[fringe | crev] = 0

    # Under a transparent pixel the colour is ignored by the compositor but not
    # by the encoder or by any scaler. Leaving it pure black puts a big luma
    # cliff at the silhouette, which lossy VP9 smears back inward as a dark
    # halo. Filling it with the page ground removes the cliff, so what bleeds
    # is the colour the figure sits on anyway.
    if FILL == 'black':
        rgb[a == 0] = 0
    elif FILL == 'bleed':
        # push the subject's own colour outwards into the transparent
        # area. Smoothest possible colour plane across the silhouette:
        # nothing dark to bleed inward, and nothing for the encoder to
        # spend bits on either.
        known = a > 0
        cur = rgb.copy()
        for _ in range(12):
            if known.all(): break
            nxt = cur.copy(); got = known.copy()
            for sh in ((1,0),(-1,0),(0,1),(0,-1)):
                src = np.roll(cur, sh, axis=(0,1))
                srk = np.roll(known, sh, axis=(0,1))
                take = srk & ~got
                nxt[take] = src[take]; got |= take
            cur, known = nxt, got
        cur[~known] = GROUND
        rgb[a == 0] = cur[a == 0]
    else:
        rgb[a == 0] = GROUND
    f[:, :, 3] = a
    sys.stdout.buffer.write(f.tobytes())
    n += 1

sys.stderr.write('  %d frames   fringe %d   uncut crevice %d   (avg %d+%d per frame)\n'
                 % (n, cut_fringe, cut_crev,
                    cut_fringe // max(n,1), cut_crev // max(n,1)))
