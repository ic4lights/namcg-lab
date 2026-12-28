import sys, pymupdf
path = sys.argv[1]
doc = pymupdf.open(path)
page = doc[529]
print("page rect", page.rect)
hits = page.search_for("(4i/5")
print("hits for (4i/5:", [tuple(round(v,1) for v in h) for h in hits])
hits2 = page.search_for("4i/5")
print("hits for 4i/5:", [tuple(round(v,1) for v in h) for h in hits2])
# full page render at 200 dpi
pix = page.get_pixmap(matrix=pymupdf.Matrix(200/72, 200/72))
pix.save("p530_full.png")
print("full", pix.width, pix.height)
if hits2:
    r = hits2[0]
    clip = pymupdf.Rect(max(0, r.x0-260), max(0, r.y0-140), min(page.rect.width, r.x1+300), min(page.rect.height, r.y1+180))
    pix2 = page.get_pixmap(matrix=pymupdf.Matrix(300/72, 300/72), clip=clip)
    pix2.save("p530_crop.png")
    print("crop", pix2.width, pix2.height, "clip", tuple(round(v,1) for v in clip))
# folio check
txt = page.get_text()
print("--- first 300 chars ---")
print(txt[:300].replace("\n"," | "))
