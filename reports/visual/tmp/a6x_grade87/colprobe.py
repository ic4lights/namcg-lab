import sys
from PIL import Image
import numpy as np
src = sys.argv[1]
y0, y1 = int(sys.argv[2]), int(sys.argv[3])
im = Image.open(src).convert("L")
a = np.asarray(im)
sub = a[y0:y1, :]
dark = (sub < 128)
colcount = dark.sum(axis=0)
runs = []
inrun = False
for i, c in enumerate(colcount):
    if c > 0 and not inrun:
        s = i; inrun = True
    elif c == 0 and inrun:
        runs.append((s, i - 1)); inrun = False
if inrun: runs.append((s, len(colcount)-1))
print("col runs (start,end,width):")
for r in runs[:12]:
    print("  %d..%d w=%d" % (r[0], r[1], r[1]-r[0]+1))
print("total runs", len(runs))
