"""Bridge-side 1:1 crops of dark text inside the A8-X panel (reading only)."""
import sys
import numpy as np
from PIL import Image

src, outdir = sys.argv[1], sys.argv[2]
y0, y1 = int(sys.argv[3]), int(sys.argv[4])
thr = int(sys.argv[5]) if len(sys.argv) > 5 else 140
im = Image.open(src).convert('RGB')
a = np.array(im)
dk = (a.min(axis=2) < thr)

rows = np.where(dk[y0:y1].any(axis=1))[0] + y0
groups = []
if rows.size:
    s = p = rows[0]
    for r in rows[1:]:
        if r > p + 1:
            groups.append((s, p)); s = r
        p = r
    groups.append((s, p))
print("dark-text row groups (thr %d) in y %d..%d:" % (thr, y0, y1))
for g in groups:
    sub = dk[g[0]:g[1]+1]
    c = np.where(sub.any(axis=0))[0]
    print("  y %d..%d (h=%d)  x %d..%d (w=%d)" % (g[0], g[1], g[1]-g[0]+1, c.min(), c.max(), c.max()-c.min()+1))

for i, (gy0, gy1) in enumerate(groups):
    sub = dk[gy0:gy1+1]
    c = np.where(sub.any(axis=0))[0]
    xa, xb = max(0, int(c.min())-30), min(a.shape[1], int(c.max())+30)
    ya, yb = max(0, gy0-12), min(a.shape[0], gy1+13)
    crop = im.crop((xa, ya, xb, yb))
    name = "%s/t%02d_y%d.png" % (outdir, i, gy0)
    crop.save(name)
    print("saved", name, crop.size)
    w = crop.size[0]
    if w > 1450:
        k = 3
        for j in range(k):
            part = crop.crop((max(0, int(w*j/k)-25), 0, min(w, int(w*(j+1)/k)+25), crop.size[1]))
            pn = "%s/t%02d_p%d.png" % (outdir, i, j)
            part.save(pn)
            print("saved", pn, part.size)