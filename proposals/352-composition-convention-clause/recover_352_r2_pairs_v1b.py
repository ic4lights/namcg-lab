"""Reconstruct the second lost version of patch_352_r2_pairs.py and preserve it.

The transcript recovery found the original Write record for f5398a07... (14895 B)
but not 4514f8fe... (14893 B), because that version was produced by a byte patch
(`patch_352_r2_pairs_fix.py`) rather than by a Write.  It is nevertheless fully
determined: apply the same two stray-period removals to the recovered bytes and
the sha1 must come out at 4514f8fea14776e9eddd7da2325529686f2b8c0e.  Asserting
that hash is what makes the reconstruction a recovery rather than a guess.

Chain recorded here, end to end:
  f5398a078d397a642c53c8987e3567f516873ee7  14895 B  original Write
  4514f8fea14776e9eddd7da2325529686f2b8c0e  14893 B  after patch_352_r2_pairs_fix.py
  7de7420249b15d5588b120fde137b6cc1b58a977  15817 B  idempotence rewrite
  ef9e94a456893e1fef5ae457944440bd8edfb0d3  16103 B  after the bytecode guard
Writes only inside this proposal folder.
"""
import hashlib
import io
import os
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "patch_352_r2_pairs_v1_f5398a07.py")
OUT = os.path.join(HERE, "patch_352_r2_pairs_v1_4514f8fe.py")

TARGET_SHA1 = "4514f8fea14776e9eddd7da2325529686f2b8c0e"
TARGET_LEN = 14893

raw = open(SRC, "rb").read()
print("SRC  %d B  sha1 %s" % (len(raw), hashlib.sha1(raw).hexdigest()))
assert hashlib.sha1(raw).hexdigest() == "f5398a078d397a642c53c8987e3567f516873ee7"

t = raw.decode("utf-8")
BAD = 'UNCHANGED.".' + "'''"
GOOD = 'UNCHANGED."' + "'''"
n = t.count(BAD)
print("stray-period literals: %d (expected 2)" % n)
assert n == 2, n
t = t.replace(BAD, GOOD)
assert t.count(BAD) == 0 and t.count(GOOD) == 2

out = t.encode("utf-8")
h = hashlib.sha1(out).hexdigest()
ok = (h == TARGET_SHA1 and len(out) == TARGET_LEN)
print("%s  RECON %6d B  sha1 %s  (expected %d B %s)"
      % ("OK  " if ok else "FAIL", len(out), h, TARGET_LEN, TARGET_SHA1))
if not ok:
    print("\nVERDICT: FAIL - reconstruction does not reproduce the recorded hash")
    sys.exit(1)

with open(OUT, "wb") as fh:
    fh.write(out)
print("preserved %s" % os.path.basename(OUT))

# the recovered v1 must differ from the current script only in the harness, not
# in the replacement list; check the 11 replacement names survive verbatim.
cur = open(os.path.join(HERE, "patch_352_r2_pairs.py"), "rb").read().decode("utf-8")
names = [ln.split('"')[1] for ln in out.decode("utf-8").split("\n")
         if ln.startswith('    "')]
missing = [nm for nm in names if cur.count(nm) == 0]
print("  %s  %d replacement names from v1 present in the current script (%d missing)"
      % ("OK  " if not missing else "FAIL", len(names), len(missing)))
if missing:
    print("  missing: %s" % missing[:4])
    sys.exit(1)

print("\nVERDICT: ALL OK")