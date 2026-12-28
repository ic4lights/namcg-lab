import sys, pymupdf
doc = pymupdf.open(sys.argv[1])
page = doc[529]
clip = pymupdf.Rect(30, 380, 504, 500)
pix = page.get_pixmap(matrix=pymupdf.Matrix(300/72, 300/72), clip=clip)
pix.save("p530_crop2.png")
print("crop2", pix.width, pix.height)
out = []
for b in page.get_text("blocks"):
    out.append((round(b[1],1), b[4]))
out.sort()
with open("p530_text.txt", "w", encoding="utf-8") as f:
    for y, t in out:
        f.write("=== y=%.1f ===\n%s\n" % (y, t))
print("wrote p530_text.txt blocks", len(out))
