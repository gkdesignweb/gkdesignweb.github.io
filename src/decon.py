import sys, os
sys.path.append('/Users/kokjared/Library/Python/3.9/lib/python/site-packages')
import numpy as np

# Edge decontamination.
#
# Every bright object in this artwork carries a one-pixel ring of near-black
# at its silhouette: the key left the outermost opaque pixels holding the
# black backdrop while still marking them fully opaque. Composited on the
# page it reads as a black outline round the shoes, the chair legs and the
# table. Averaged over 60 sampled edges the luma goes 243 (page) - 207 - 52
# - 158 (inside the object), so the darkest point of the whole crossing is
# INSIDE the object, which is not something a real edge does.
#
# This is identified by POSITION, not by colour: a pixel that is opaque and
# touches a pixel that is not. That is unambiguous, unlike trying to tell a
# dark crevice from the artwork's own black, which cannot be done here.
#
# It rewrites COLOUR ONLY and never touches alpha, so it cannot open a hole
# in the figure. An earlier attempt at the black edges did change alpha and
# punched 65 holes in a single frame; this one structurally cannot.
#
# A pixel is only rewritten where the artwork just inside it is much lighter,
# so a genuinely dark object -- the hair, the coat, the glasses -- keeps its
# own dark edge.

DROP  = 45     # how much darker than the inside a ring pixel must be
RING  = 2      # how many pixels in from the silhouette to repair
REACH = 3      # how far inward to look for the replacement colour

def luma(rgb):
    return (rgb[:,:,0]*299 + rgb[:,:,1]*587 + rgb[:,:,2]*114)//1000

def decontaminate(f):
    a   = f[:,:,3]
    rgb = f[:,:,:3].astype(np.int32)
    opaque = a >= 250
    outside = ~opaque

    # distance from the silhouette, 1 for the outermost opaque ring
    depth = np.zeros(a.shape, dtype=np.int32)
    cur = outside.copy()
    for k in range(1, RING+1):
        grown = cur.copy()
        grown[1:,:] |= cur[:-1,:]; grown[:-1,:] |= cur[1:,:]
        grown[:,1:] |= cur[:,:-1]; grown[:,:-1] |= cur[:,1:]
        ring = grown & opaque & (depth == 0)
        depth[ring] = k
        cur = grown

    # the colour to take: the nearest pixel deeper than the repaired ring
    src = rgb.copy()
    have = opaque & (depth == 0)
    for _ in range(REACH + RING):
        for dy, dx in ((1,0),(-1,0),(0,1),(0,-1)):
            n_have = np.roll(np.roll(have, dy, 0), dx, 1)
            n_src  = np.roll(np.roll(src,  dy, 0), dx, 1)
            take = n_have & (~have)
            src[take] = n_src[take]
            have |= take

    lf, ls = luma(rgb), luma(src)
    fix = (depth > 0) & have & ((ls - lf) > DROP)
    rgb[fix] = src[fix]
    out = f.copy()
    out[:,:,:3] = rgb.astype(np.uint8)
    return out, int(fix.sum())

if __name__ == '__main__':
    W, H = 896, 1344
    FS = W*H*4
    n = tot = 0
    while True:
        buf = sys.stdin.buffer.read(FS)
        if len(buf) < FS: break
        f = np.frombuffer(buf, dtype=np.uint8).reshape(H, W, 4).copy()
        out, c = decontaminate(f)
        sys.stdout.buffer.write(out.tobytes())
        n += 1; tot += c
    sys.stderr.write('  decontaminated %d frames, %d px/frame average\n' % (n, tot//max(n,1)))
