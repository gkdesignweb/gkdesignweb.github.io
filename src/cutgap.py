import sys
sys.path.append('/Users/kokjared/Library/Python/3.9/lib/python/site-packages')
import numpy as np
from collections import deque

# Cuts the patches of unremoved backdrop that are safe to cut: the wedge
# between the plant pot and the laptop, and the channel between the left shoe
# and the chair leg. Both are left solid black by the supplied matte, and the
# page should show through them.
#
# They are named here rather than detected, because detection does not work on this
# material. A whole-frame scan for near-black opaque regions returns the coat
# (46,502 px), the hair (29,199) and the chair (15,041) alongside it, so size
# and colour separate nothing. Two of its near neighbours were checked by eye
# and are artwork, not backdrop:
#
#   the dark between the plant's stems  (916 px at x 192-228, y 490-567)
#   the laptop's contact shadow         (1,202 px at x 294-575, y 630-649)
#
# Cutting either punches a white hole through the picture. So this works from
# one seed inside the wedge, and every frame is checked against what the wedge
# is known to be; a frame that does not match is left alone rather than
# guessed at.
#
# The threshold is 60 because of where it must NOT go. The plant animates --
# only the 128px strip painted in on the left is a still -- so its stems sway,
# and at a cut-off of 90 the dark between them touches the wedge on 58 of the
# 231 frames and the fill escapes into the plant. Those frames come out with
# a bounding box of (200,270,500,610) against the wedge's own (215,270,
# 522,610), and at 2,500-2,810 px they are not far enough off to be caught by
# size alone.
#
# Across 77 sampled frames a cut-off of 30, 40, 50, 60 or 70 never leaks: the
# size varies by 14 to 22 px in total and the bounding box takes at most four
# values. 60 sits in the middle of that plateau. What it leaves behind is the
# wedge's own outer rim at luma 60-90, and decon.py takes that off afterwards,
# because cutting the wedge is what makes those pixels a silhouette edge.

# Each entry: a seed inside the backdrop, a box the fill may not leave, and
# the size it is expected to come to. A frame whose fill falls outside that
# size is left alone rather than guessed at.
REGIONS = [
    # the wedge between the plant pot and the laptop
    dict(name='wedge', seed=(545, 240),  box=(500, 630, 200, 300), expect=(1700, 2100)),
    # the channel between the left shoe and the chair leg.
    # A second fragment sits just below it, at x 418-422 y 1055-1069, but it
    # is only ~35px and comes and goes: a fixed seed lands on black in just
    # 55 of the 231 frames. Cutting it on those and not the rest would
    # flicker, so it is left alone.
    dict(name='shoe',  seed=(1022, 425), box=(1000, 1050, 415, 435), expect=(25, 220)),
]
TH     = 60                  # max channel; see the note on the plateau
GROUND = np.array([244, 243, 240], dtype=np.uint8)
W, H   = 896, 1344

def cut(f):
    a = f[:,:,3]; mx = f[:,:,:3].max(axis=2)
    out = f.copy(); total = 0; skipped = []
    for r in REGIONS:
        y0, y1, x0, x1 = r['box']
        ok = np.zeros(a.shape, dtype=bool); ok[y0:y1, x0:x1] = True
        cand = (a >= 200) & (mx < TH) & ok
        if not cand[r['seed']]:
            skipped.append((r['name'], 'seed not black')); continue
        seen = np.zeros(a.shape, dtype=bool)
        q = deque([r['seed']]); seen[r['seed']] = True; px = []
        while q:
            y, x = q.popleft(); px.append((y, x))
            for dy, dx in ((1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)):
                yy, xx = y+dy, x+dx
                if cand[yy, xx] and not seen[yy, xx]:
                    seen[yy, xx] = True; q.append((yy, xx))
        n = len(px); lo, hi = r['expect']
        if not (lo <= n <= hi):
            skipped.append((r['name'], 'size %d outside %s' % (n, r['expect']))); continue
        ys = np.array([p[0] for p in px]); xs = np.array([p[1] for p in px])
        out[ys, xs, 3] = 0
        out[ys, xs, :3] = GROUND
        total += n
    return out, total, skipped

if __name__ == '__main__':
    FS = W*H*4
    n = 0; tot = 0
    missed = {}
    while True:
        buf = sys.stdin.buffer.read(FS)
        if len(buf) < FS: break
        f = np.frombuffer(buf, dtype=np.uint8).reshape(H, W, 4).copy()
        out, c, sk = cut(f)
        tot += c
        for nm, why in sk: missed.setdefault(nm, []).append((n, why))
        sys.stdout.buffer.write(out.tobytes())
        n += 1
    sys.stderr.write('  cut %d px per frame over %d frames\n' % (tot//max(n,1), n))
    for nm, lst in missed.items():
        sys.stderr.write('    %s skipped on %d frames, first: %s\n' % (nm, len(lst), lst[0]))
