"""Change "three ways" to "four ways" in patch_352_r2_recording.py.

The lead-in "**Verification of the fix, three ways.**" was written when the
list had three entries.  patch_352_r2_recording2.py appends a fourth (the
document-chain check), so the label understates its own list.  Exactly-once,
replayable, and the corrected phrase is asserted present afterwards.
"""
import hashlib
import io
import os
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "patch_352_r2_recording.py")

raw = open(P, "rb").read()
print("PRE  %d B  sha1 %s" % (len(raw), hashlib.sha1(raw).hexdigest()))
t = raw.decode("utf-8")

OLD = "**Verification of the fix, three ways.**"
NEW = "**Verification of the fix, four ways.**"

n_old, n_new = t.count(OLD), t.count(NEW)
if n_old == 1 and n_new == 0:
    t = t.replace(OLD, NEW, 1)
    out = t.encode("utf-8")
    open(P, "wb").write(out)
    print("  OK    %r -> %r" % (OLD, NEW))
    print("POST %d B  sha1 %s  (delta %+d B)"
          % (len(out), hashlib.sha1(out).hexdigest(), len(out) - len(raw)))
elif n_old == 0 and n_new == 1:
    print("  APPLIED-SKIPPED  already corrected")
    out = raw
else:
    print("  FAIL  old=%d new=%d" % (n_old, n_new))
    sys.exit(1)

# teeth: the corrected script must still load, and its replacement list must be
# unchanged in every other respect
A, B = "\nR = []\n", "\nfails = []\n"
src = open(P, "rb").read().decode("utf-8")
if src.count(A) != 1 or src.count(B) != 1:
    print("  FAIL  segment markers not unique")
    sys.exit(1)
ns = {}
qdef = "LQ, RQ = chr(0x201C), chr(0x201D)"
exec(compile(("" if qdef in src else "") + "R = []" + src.split(A)[1].split(B)[0], P, "exec"), ns)
R = ns["R"]
print("  OK    corrected script still loads: %d replacement(s)" % len(R))

old_src = open(os.path.join(HERE, "patch_352_r2_recording_v2.py"), "rb").read().decode("utf-8")
ons = {}
exec(compile("R = []" + old_src.split(A)[1].split(B)[0], "v2", "exec"), ons)
oldR = ons["R"]
if len(oldR) != len(R):
    print("  FAIL  replacement count changed: %d -> %d" % (len(oldR), len(R)))
    sys.exit(1)
ndiff = sum(1 for a, b in zip(oldR, R) if a != b)
print("  %s  %d of %d replacement(s) differ from the preserved pre-edit version"
      % ("OK  " if ndiff == 1 else "FAIL", ndiff, len(R)))
if ndiff != 1:
    sys.exit(1)

print("\nVERDICT: ALL OK")