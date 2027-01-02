"""Dry-run reversibility check for patch_352_r2_pairs.py.

The first draft of proposal-r2.md (47094 B, sha1 f236988f...) was overwritten by
the patch, so the successful application run has no saved output.  This script
regenerates the evidence without touching the manuscript or the proposal:

  1. read the current proposal-r2.md;
  2. apply the same 11 replacements BACKWARDS (new -> old) to reconstruct the
     first draft, and assert it reproduces the recorded PRE hash and length;
  3. apply them FORWARDS (old -> new) and assert it reproduces the recorded POST
     hash and length, byte for byte;
  4. write nothing.

A clean round trip proves the patch is exactly reversible, that the recorded
hashes are the true ones, and that the forward direction is what produced the
file now on disk.

The replacement list is taken from patch_352_r2_pairs.py itself rather than
copied, so the two cannot drift.  Only the two lines defining the curly quotes
and the literal `R = [] ... fails = []` segment are exec'd: the rest of that
script reassigns sys.stdout and reads the target, neither of which belongs in a
dry run.
"""
import hashlib
import io
import os
import sys

REAL = sys.stdout
sys.stdout = io.TextIOWrapper(REAL.buffer, encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.join(HERE, "proposal-r2.md")
PATCH = os.path.join(HERE, "patch_352_r2_pairs.py")

PRE_SHA1 = "f236988f3cddb3ab38906f19ea15abce1863be5a"
PRE_LEN = 47094
POST_SHA1 = "0336c7c5902e57b9d767469157443058bf790ef2"
POST_LEN = 47834

fails = []

src = open(PATCH, "rb").read().decode("utf-8")

# the curly-quote definition, taken from the patch source, not retyped
QDEF = "LQ, RQ = chr(0x201C), chr(0x201D)"
if src.count(QDEF) != 1:
    print("FAIL  curly-quote definition occurs %d times" % src.count(QDEF))
    sys.exit(1)

A, B = "\nR = []\n", "\nfails = []\n"
if src.count(A) != 1 or src.count(B) != 1:
    print("FAIL  segment markers not unique (A=%d B=%d)" % (src.count(A), src.count(B)))
    sys.exit(1)
segment = QDEF + "\n" + A + src.split(A)[1].split(B)[0]

ns = {}
exec(compile(segment, PATCH, "exec"), ns)
R = ns["R"]
print("loaded %d replacements from the patch source (not copied)" % len(R))
if len(R) != 11:
    fails.append("expected 11 replacements, loaded %d" % len(R))

raw = open(TARGET, "rb").read()
cur = raw.decode("utf-8")
print("on disk  %d B  sha1 %s" % (len(raw), hashlib.sha1(raw).hexdigest()))
if hashlib.sha1(raw).hexdigest() != POST_SHA1 or len(raw) != POST_LEN:
    fails.append("on-disk file is not the recorded POST")

# ---- backwards ------------------------------------------------------------
back = cur
for name, old, new in R:
    if back.count(new) != 1:
        fails.append("backwards %s: new occurs %d times, expected 1" % (name, back.count(new)))
        print("  FAIL  backwards %s (new count %d)" % (name, back.count(new)))
        back = None
        break
    back = back.replace(new, old, 1)

if back is not None:
    bb = back.encode("utf-8")
    h = hashlib.sha1(bb).hexdigest()
    ok = (h == PRE_SHA1 and len(bb) == PRE_LEN)
    print("  %s  backwards round trip -> %d B  sha1 %s  (recorded PRE %d B %s)"
          % ("OK  " if ok else "FAIL", len(bb), h, PRE_LEN, PRE_SHA1))
    if not ok:
        fails.append("backwards round trip does not reproduce the recorded PRE")

    # ---- forwards ----------------------------------------------------------
    fwd = back
    for name, old, new in R:
        if fwd.count(old) != 1:
            fails.append("forwards %s: old occurs %d times, expected 1" % (name, fwd.count(old)))
            print("  FAIL  forwards %s (old count %d)" % (name, fwd.count(old)))
            fwd = None
            break
        fwd = fwd.replace(old, new, 1)
    if fwd is not None:
        fb = fwd.encode("utf-8")
        h = hashlib.sha1(fb).hexdigest()
        ok = (h == POST_SHA1 and len(fb) == POST_LEN and fb == raw)
        print("  %s  forwards round trip  -> %d B  sha1 %s  (recorded POST %d B %s)"
              % ("OK  " if ok else "FAIL", len(fb), h, POST_LEN, POST_SHA1))
        if not ok:
            fails.append("forwards round trip does not reproduce the on-disk POST")
        else:
            print("  OK    forward direction reproduces the file on disk byte for byte")
            print("  --    delta %+d B over %d replacements" % (POST_LEN - PRE_LEN, len(R)))

if fails:
    print("\nFAILURES: %d" % len(fails))
    for f in fails:
        print("  - " + f)
    sys.exit(1)

print("\nnothing written")
print("VERDICT: ALL OK")
sys.stdout.flush()