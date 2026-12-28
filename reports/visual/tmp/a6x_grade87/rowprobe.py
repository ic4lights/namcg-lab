import sys
from PIL import Image
import numpy as np
src = sys.argv[1]
y0, y1 = int(sys.argv[2]), int(sys.argv[3])
im = Image.open(src).convert("L")
a = np.asarray(im)
sub = a[y0:y1, :]
dark = (sub < 128)
rowcount = dark.sum(axis=1)
runs = []
inrun = False
for i, c in enumerate(rowcount):
    if c > 0 and not inrun:
        s = i; inrun = True
    elif c == 0 and inrun:
        runs.append((y0 + s, y0 + i - 1, int(rowcount[s:i].max())))
        inrun = False
if inrun:
    runs.append((y0 + s, y0 + len(rowcount) - 1, int(rowcount[s:].max())))
for r in runs:
    print("rows %d..%d h=%d maxdark=%d" % (r[0], r[1], r[1]-r[0]+1, r[2]))
