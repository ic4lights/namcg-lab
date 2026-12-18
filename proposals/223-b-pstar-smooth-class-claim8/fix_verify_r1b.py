"""Byte-surgery fix #2: close the V5 report() call in verify_smooth.py.

The round-1 replacement of the V5 block ended the report('...') string list with a trailing
comma but dropped the closing `v5_ok)` argument, leaving an unclosed call (SyntaxError at the
report line).  Insert `       v5_ok)\n` before the `# the rescaling is a full-system solution`
comment.  Asserted exactly-once.
"""
import io

path = r"C:\Users\redgi\Projects\namcg-lab@gpu\proposals\223-b-pstar-smooth-class-claim8\verify_smooth.py"
with io.open(path, "r", encoding="utf-8", newline="") as f:
    src = f.read()

old = ("       'is a closed-gauge mode',\n"
       "# the rescaling is a full-system solution and not gauge\n")
new = ("       'is a closed-gauge mode',\n"
       "       v5_ok)\n"
       "# the rescaling is a full-system solution and not gauge\n")
assert src.count(old) == 1, "anchor count = %d" % src.count(old)
src = src.replace(old, new)

with io.open(path, "w", encoding="utf-8", newline="") as f:
    f.write(src)

with io.open(path, "r", encoding="utf-8", newline="") as f:
    chk = f.read()
assert chk.count("       v5_ok)\n") == 1
import py_compile
py_compile.compile(path, doraise=True)
print("FIX2 OK: V5 report call closed; py_compile passes")