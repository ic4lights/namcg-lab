import sys
from PIL import Image
import numpy as np
a = np.asarray(Image.open(sys.argv[1]).convert("L"))
y0,y1,x0,x1 = map(int, sys.argv[2:6])
sub = a[y0:y1, x0:x1]
rc = (sub<128).sum(axis=1)
runs=[];s=None;p=None
for i,c in enumerate(rc):
    if c>0:
        if s is None: s=i
        p=i
    else:
        if s is not None:
            runs.append((y0+s,y0+p)); s=None
if s is not None: runs.append((y0+s,y0+p))
for r in runs:
    if r[1]-r[0]>=8: print("band %d..%d h=%d"%(r[0],r[1],r[1]-r[0]+1))
