"""Byte-surgery fix #3: re-add the `rescale` profile definition used by V5-b/V5-c.

The round-1 V5 block replacement removed the `rescale = (...)` definition that the V5-b and
V5-c checks unpack (`resA, resC, resB3, resB4 = rescale`).  Re-insert it immediately before the
`# the rescaling is a full-system solution and not gauge` comment, using the recorded rescaling
profile (A = -t2/(2 t1), C = 0, B3 = 0, B4 = x3) from the item-221/222 record.  Asserted
exactly-once; py_compile checked afterwards.
"""
import io

path = r"C:\Users\redgi\Projects\namcg-lab@gpu\proposals\223-b-pstar-smooth-class-claim8\verify_smooth.py"
with io.open(path, "r", encoding="utf-8", newline="") as f:
    src = f.read()

old = "# the rescaling is a full-system solution and not gauge\nresA, resC, resB3, resB4 = rescale\n"
new = ("# the rescaling is a full-system solution and not gauge\n"
       "rescale = (-t2 / (2 * t1), sp.Integer(0), sp.Integer(0), x3)\n"
       "resA, resC, resB3, resB4 = rescale\n")
assert src.count(old) == 1, "anchor count = %d" % src.count(old)
src = src.replace(old, new)

with io.open(path, "w", encoding="utf-8", newline="") as f:
    f.write(src)

import py_compile
py_compile.compile(path, doraise=True)
with io.open(path, "r", encoding="utf-8", newline="") as f:
    chk = f.read()
assert chk.count("rescale = (-t2 / (2 * t1)") == 1
print("FIX3 OK: rescale definition re-added; py_compile passes")