"""Bridge-side 1:1 crops of the A8-X panel for reading only (no figure rendering)."""
import sys
import numpy as np
from PIL import Image

src, outdir = sys.argv[1], sys.argv[2]
im = Image.open(src).convert('RGB')
a = np.array(im)
nw = (a < 250).any(axis=2)

y0, y1 = 2600, 3200
band = nw[y0:y1]
rows = np.where(band.any(axis=1))[0]
groups = []
if rows.size:
    s = p = rows[0]
    for r in rows[1:]:
        if r > p + 1:
            groups.append((y0 + s, y0 + p))
            s = r
        p = r
    groups.append((y0 + s, y0 + p))
print("content row groups in y %d..%d:" % (y0, y1))
for g in groups:
    sub = nw[g[0]:g[1]+1]
    c = np.where(sub.any(axis=0))[0]
    print("  y %d..%d (h=%d)  x %d..%d (w=%d)" % (g[0], g[1], g[1]-g[0]+1, c.min(), c.max(), c.max()-c.min()+1))

# per-line crops, 1:1, x limited to content +- 40 px, y padded 12 px
for i, (gy0, gy1) in enumerate(groups):
    sub = nw[gy0:gy1+1]
    c = np.where(sub.any(axis=0))[0]
    xa, xb = max(0, int(c.min())-40), min(a.shape[1], int(c.max())+40)
    ya, yb = max(0, gy0-14), min(a.shape[0], gy1+15)
    crop = im.crop((xa, ya, xb, yb))
    name = "%s/line%d_y%d-%d.png" % (outdir, i, gy0, gy1)
    crop.save(name)
    print("saved", name, crop.size)
    # horizontal thirds for wide lines
    if crop.size[0] > 1500:
        w = crop.size[0]
        k = 3
        for j in range(k):
            part = crop.crop((int(w*j/k), 0, int(w*(j+1)/k), crop.size[1]))
            pn = "%s/line%d_part%d.png" % (outdir, i, j)
            part.save(pn)
            print("saved", pn, part.size)