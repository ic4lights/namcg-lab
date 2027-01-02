"""One-character fix to patch_352_r2_pairs.py.

The first replacement's OLD string ended with an extra period after the closing
double quote of the ledger citation, so it matched 0 occurrences.  The file line
ends with UNCHANGED." and no trailing period.  Remove the stray period from both
the OLD and the NEW literal.  Idempotent: asserts the count before and after.
"""
import hashlib
import io
import os
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "patch_352_r2_pairs.py")

raw = open(P, "rb").read()
print("PRE  %d B  sha1 %s" % (len(raw), hashlib.sha1(raw).hexdigest()))
t = raw.decode("utf-8")

BAD = 'UNCHANGED.".' + "'''"
GOOD = 'UNCHANGED."' + "'''"
n = t.count(BAD)
print("stray-period literals found: %d (expected 2)" % n)
assert n == 2, n
t = t.replace(BAD, GOOD)
assert t.count(BAD) == 0
assert t.count(GOOD) == 2

out = t.encode("utf-8")
open(P, "wb").write(out)
print("POST %d B  sha1 %s  (delta %+d B)"
      % (len(out), hashlib.sha1(out).hexdigest(), len(out) - len(raw)))
print("VERDICT: ALL OK")