import sys, os
sys.path.append('/Users/kokjared/Library/Python/3.9/lib/python/site-packages')
import numpy as np
# Reads 768x1344 RGBA frames of the ProRes master on stdin, writes 896x1344.
# The master is cropped at its left edge: 283 opaque pixels sit on column 0,
# which is the plant running off the frame. Those pixels do not exist in any
# form in this file, so they are taken from the clip already on the site,
# where the same 128px strip was painted in. That strip is safe to reuse as a
# single still: measured across frames 0, 60, 120 and 200 it varies by 0.02 of
# a grey level and its alpha not at all, so it is a static layer, not part of
# the animation, and trimming the opening cannot put it out of sync.
W0,W,H = 768,896,1344
PAD = 128
GROUND = np.array([244,243,240], dtype=np.uint8)
plant = np.frombuffer(open(os.path.join(os.path.dirname(__file__),'plant.rgba'),'rb').read(),
                      dtype=np.uint8).reshape(H,PAD,4)
fsz = W0*H*4
out = np.zeros((H,W,4), dtype=np.uint8)
n = 0
while True:
    buf = sys.stdin.buffer.read(fsz)
    if len(buf) < fsz: break
    f = np.frombuffer(buf, dtype=np.uint8).reshape(H,W0,4)
    out[:,PAD:,:] = f
    # The strip the plant goes in is empty, so this is a copy, not a blend.
    # Blending it with source-over would run the plant's own alpha through
    # the formula twice and square it: a leaf edge at alpha 200 would come
    # out at 157, and the layer would lose about 270 of its 3454 solid
    # pixels. Nothing of the master reaches x < 128, so there is nothing
    # here to blend against.
    out[:,:PAD,:] = plant
    # Fully transparent pixels carry pure black in the master (99.9% of them).
    # The compositor never shows that colour, but the encoder pays for it and
    # any softening of the alpha edge then composites black, which is what a
    # dark fringe is made of. Filling with the page ground makes the same
    # softening invisible instead.
    out[:,:,:3][out[:,:,3] == 0] = GROUND
    sys.stdout.buffer.write(out.tobytes())
    n += 1
sys.stderr.write('  composed %d frames\n' % n)
