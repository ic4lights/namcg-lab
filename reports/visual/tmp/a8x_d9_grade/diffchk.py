"""Bridge-side verification: tEXt chunk, alpha audit, old->new pixel diff. No rendering."""
import struct, sys
import numpy as np
from PIL import Image

new_p, old_p = sys.argv[1], sys.argv[2]

for tag, p in (("NEW", new_p), ("OLD", old_p)):
    d = open(p, 'rb').read()
    o = 8
    while o < len(d):
        ln = struct.unpack('>I', d[o:o+4])[0]
        typ = d[o+4:o+8]
        if typ == b'tEXt':
            print(tag, "tEXt payload:", repr(d[o+8:o+8+ln]))
        if typ == b'IEND':
            break
        o += 12 + ln

a = np.array(Image.open(new_p))
b = np.array(Image.open(old_p))
print("NEW shape", a.shape, a.dtype, "OLD shape", b.shape, b.dtype)
print("NEW alpha min/max", a[..., 3].min(), a[..., 3].max(),
      "unique count", np.unique(a[..., 3]).size)
print("OLD alpha min/max", b[..., 3].min(), b[..., 3].max(),
      "unique count", np.unique(b[..., 3]).size)

if a.shape != b.shape:
    print("SHAPE MISMATCH")
    sys.exit(1)

diff = (a != b).any(axis=2)
n = int(diff.sum())
print("differing pixels:", n)
rows = np.where(diff.any(axis=1))[0]
cols = np.where(diff.any(axis=0))[0]
if n:
    print("row range:", rows.min(), rows.max(), "n rows with diff:", rows.size)
    print("col range:", cols.min(), cols.max(), "n cols with diff:", cols.size)
    # contiguous row bands
    bands = []
    start = rows[0]
    prev = rows[0]
    for r in rows[1:]:
        if r != prev + 1:
            bands.append((start, prev))
            start = r
        prev = r
    bands.append((start, prev))
    print("row bands:", bands)
    for (y0, y1) in bands:
        sub = diff[y0:y1+1]
        c = np.where(sub.any(axis=0))[0]
        print("  band y %d..%d: x %d..%d, pixels %d" % (y0, y1, c.min(), c.max(), int(sub.sum())))
    print("claimed 104824 -> match:", n == 104824)

# channel-wise check: did any pixel change only in alpha?
alpha_only = (a[..., :3] == b[..., :3]).all(axis=2) & diff
print("pixels differing ONLY in alpha:", int(alpha_only.sum()))
# RGB-only diff bounding box
rgbdiff = (a[..., :3] != b[..., :3]).any(axis=2)
print("RGB differing pixels:", int(rgbdiff.sum()))
if rgbdiff.any():
    rr = np.where(rgbdiff.any(axis=1))[0]
    print("RGB row range:", rr.min(), rr.max())
# edge whitespace check on new face (RGBA composited over white)
comp = a[..., :3].astype(float)
al = a[..., 3:4].astype(float) / 255.0
flat = comp * al + 255.0 * (1 - al)
nonwhite = (flat < 254).any(axis=2)
print("NEW edge non-white: top", int(nonwhite[0, :].sum()), "bottom", int(nonwhite[-1, :].sum()),
      "left", int(nonwhite[:, 0].sum()), "right", int(nonwhite[:, -1].sum()))