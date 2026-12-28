import sys
from PIL import Image
import numpy as np
src = sys.argv[1]; x0=int(sys.argv[2]); x1=int(sys.argv[3]); y0=int(sys.argv[4]); y1=int(sys.argv[5])
im = Image.open(src).convert("L")
a = np.asarray(im)[y0:y1, x0:x1]
dark = (a < 128)
rc = dark.sum(axis=1)
runs=[]; inrun=False
for i,c in enumerate(rc):
    if c>2 and not inrun: s=i; inrun=True
    elif c<=2 and inrun: runs.append((y0+s,y0+i-1)); inrun=False
if inrun: runs.append((y0+s,y0+len(rc)-1))
for i,r in enumerate(runs): print("line %2d rows %d..%d h=%d"%(i+1,r[0],r[1],r[1]-r[0]+1))
