import sys
from PIL import Image
import numpy as np
a = np.asarray(Image.open(sys.argv[1]).convert("L"))
y0,y1,x0,x1 = map(int, sys.argv[2:6])
sub = a[y0:y1, x0:x1]
rc = (sub<128).sum(axis=1)
for i,c in enumerate(rc):
    if c>0: print(y0+i, c)
