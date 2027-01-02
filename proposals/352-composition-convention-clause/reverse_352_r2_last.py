"""Reverse one or more document patches on proposal-r2.md, in the order given.

Usage:
    python reverse_352_r2_last.py <patch.py> [<patch.py> ...] [--check SHA1 LEN]

Exec's each named script's `R = [] ... fails = []` segment (the same loader
verify_352_r2_docchain.py uses, including the LQ/RQ prefix that
patch_352_r2_pairs.py needs) and replaces each `new` with its `old`, requiring
exactly one occurrence each.  Patches are reversed in the order given, which for
the document chain is reverse-chronological.

With --check, the starting bytes are pinned first, so reversing the wrong file
or the wrong state is caught before anything is written.  Without it, the result
is reported but not asserted against a digest, and the script still refuses to
write a no-op.

This exists so a patch can be corrected and re-applied without leaving a stale
statement in the proposal: the chain stays at four patches instead of growing a
correction patch for every inaccuracy.
"""
import hashlib
import io
import os
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.join(HERE, "proposal-r2.md")

argv = sys.argv[1:]
CHECK = None
if "--check" in argv:
    i = argv.index("--check")
    if i + 2 >= len(argv):
        print("FAIL  --check needs SHA1 and LEN")
        sys.exit(2)
    CHECK = (argv[i + 1], int(argv[i + 2]))
    del argv[i:i + 3]
if not argv:
    print(__doc__)
    sys.exit(2)

A, B = "\nR = []\n", "\nfails = []\n"
QDEF = "LQ, RQ = chr(0x201C), chr(0x201D)"


def load(fname):
    src = open(os.path.join(HERE, fname), "rb").read().decode("utf-8")
    if src.count(A) != 1 or src.count(B) != 1:
        raise ValueError("%s: segment markers not unique (A=%d B=%d)"
                         % (fname, src.count(A), src.count(B)))
    seg = src.split(A)[1].split(B)[0]
    head = (QDEF + "\n") if QDEF in src else ""
    ns = {}
    exec(compile(head + "R = []" + seg, fname, "exec"), ns)
    return ns["R"]


raw = open(TARGET, "rb").read()
print("PRE  %d B  sha1 %s" % (len(raw), hashlib.sha1(raw).hexdigest()))
if CHECK:
    if hashlib.sha1(raw).hexdigest() != CHECK[0] or len(raw) != CHECK[1]:
        print("FAIL  --check %s %d does not match the file on disk" % CHECK)
        sys.exit(1)
    print("  OK    --check matched")

text = raw.decode("utf-8")
assert "\r\n" not in text, "expected LF"
fails = []
for fname in argv:
    try:
        R = load(fname)
    except Exception as exc:
        fails.append("%s: %s" % (fname, exc))
        print("  FAIL  %s" % exc)
        continue
    n = 0
    for name, old, new in R:
        c = text.count(new)
        if c != 1:
            fails.append("%s / %s: new occurs %d times, expected 1" % (fname, name, c))
            print("  FAIL  %s / %s (new count %d)" % (fname, name, c))
            continue
        text = text.replace(new, old, 1)
        n += 1
    print("  %s  reversed %s (%d of %d replacement(s))"
          % ("OK  " if n == len(R) else "FAIL", fname, n, len(R)))

if fails:
    print("\nFAILURES: %d - nothing written" % len(fails))
    for f in fails:
        print("  - " + f)
    sys.exit(1)

out = text.encode("utf-8")
if out == raw:
    print("\nFAIL  reversal was a no-op; nothing written")
    sys.exit(1)
open(TARGET, "wb").write(out)
print("\nPOST %d B  sha1 %s  (delta %+d B)"
      % (len(out), hashlib.sha1(out).hexdigest(), len(out) - len(raw)))
print("VERDICT: ALL OK")