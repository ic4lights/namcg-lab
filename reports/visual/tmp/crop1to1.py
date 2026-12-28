import sys
from PIL import Image

src, out, x0, y0, x1, y1 = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:7])
im = Image.open(src)
w, h = im.size
print("src size", w, h, im.mode)
x0 = max(0, x0); y0 = max(0, y0); x1 = min(w, x1); y1 = min(h, y1)
c = im.crop((x0, y0, x1, y1))
c.save(out)
print("crop", out, c.size, "no resample" if c.size == (x1 - x0, y1 - y0) else "CHANGED")