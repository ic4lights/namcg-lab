# manifest_r2.py -- sha1/size manifest for every file in the 157 proposal folder,
# plus the live manuscript file referenced by the integration pins.
# Run: python -I manifest_r2.py
import hashlib
import os

FOLDER = r"C:\Users\redgi\Projects\namcg-lab@gpu\proposals\157-a-h3-state-compatibility"
EXTRA = [r"C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex"]


def h(p):
    d = open(p, "rb").read()
    return hashlib.sha1(d).hexdigest(), len(d)


rows = []
for name in sorted(os.listdir(FOLDER)):
    p = os.path.join(FOLDER, name)
    if os.path.isfile(p):
        s, n = h(p)
        rows.append((name, s, n))
print("FOLDER MANIFEST (sha1 / bytes):")
for name, s, n in rows:
    print("%-34s %s %9d" % (name, s, n))
print("REFERENCED OUTSIDE FOLDER:")
for p in EXTRA:
    s, n = h(p)
    print("%-34s %s %9d" % ("chapters/appH-microscopic-proofs.tex", s, n))
