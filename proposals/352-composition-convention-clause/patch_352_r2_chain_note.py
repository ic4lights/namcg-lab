"""Add (or, with --reverse, remove) the document-chain note in proposal-r2.md.

Written in the same self-contained `R = [] ... R.append((name, old, new)) ...
fails = []` form as the other document patches, so that
verify_352_r2_docchain.py can load this patch's replacement list by exec'ing
only that segment.  An earlier version defined ANCHOR and NOTE as separate
variables before building R; the loader then raised NameError, because those
definitions sit outside the segment.  The anchor text is therefore repeated
inline inside the replacement, which is what makes the segment self-contained.

The `--reverse` swap sits AFTER the `fails = []` marker, so it is outside the
loaded segment and the loader sees the forward-direction list.

Usage:
    python patch_352_r2_chain_note.py             # apply
    python patch_352_r2_chain_note.py --reverse   # remove
"""
import hashlib
import io
import os
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.join(HERE, "proposal-r2.md")

raw = open(TARGET, "rb").read()
print("PRE  %d B  sha1 %s" % (len(raw), hashlib.sha1(raw).hexdigest()))
text = raw.decode("utf-8")
assert "\r\n" not in text, "expected LF"

R = []

R.append((
    "document-chain note",
    """No other capped or dropped runs. No background work is live.
""",
    """No other capped or dropped runs. No background work is live.

### Reproducing the document edits from the file on disk

`proposal-r2.md` was edited four times after its first draft: by `patch_352_r2_pairs.py` (11 replacements, the citation repairs), by `patch_352_r2_recording.py` (4 replacements, recording that round), by `patch_352_r2_recording2.py` (4 replacements, registering the chain check, the recovery scripts and the count correction), and by this note. All four are exactly-once and exactly reversible, and `verify_352_r2_docchain.py` checks that without pinning a digest of this document, so it stays valid as the proposal grows. It reverses the four patches in reverse order, asserts the result is the 47094-byte first draft carrying exactly the 10 unparsed citation-shaped lines recorded above, then re-applies them forward and asserts the re-applied bytes equal the file on disk. It exec's each patch's replacement list out of the patch script rather than copying it, so the check cannot drift from the edits it verifies, and `patch_352_r2_docchain_update.py` keeps its CHAIN list equal to the set of document patches actually on disk. Run it as:

```
python scripts/run_capped.py --timeout 200 -- python proposals/352-composition-convention-clause/verify_352_r2_docchain.py
```
""",
))

fails = []

REVERSE = "--reverse" in sys.argv[1:]
if REVERSE:
    R = [(name, new, old) for name, old, new in R]
    print("  --   REVERSE mode")

n_applied = n_skipped = 0
for name, old, new in R:
    n_old, n_new = text.count(old), text.count(new)
    if n_old == 1 and n_new == 0:
        text = text.replace(old, new, 1)
        n_applied += 1
        print("  OK    %s" % name)
    elif n_old == 0 and n_new == 1:
        n_skipped += 1
        print("  APPLIED-SKIPPED  %s" % name)
    else:
        fails.append("%s: old=%d new=%d" % (name, n_old, n_new))
        print("  FAIL  %s (old %d, new %d)" % (name, n_old, n_new))

if n_applied and text == raw.decode("utf-8"):
    fails.append("splice was a no-op")
    print("  FAIL  text unchanged")

A, B = "\nR = []\n", "\nfails = []\n"


def load_spans(fname):
    """Exec the literal R = [] ... fails = [] segment of a patch script."""
    path = os.path.join(HERE, fname)
    src = open(path, "rb").read().decode("utf-8")
    if src.count(A) != 1 or src.count(B) != 1:
        raise ValueError("%s: segment markers not unique (A=%d B=%d)"
                         % (fname, src.count(A), src.count(B)))
    seg = src.split(A)[1].split(B)[0]
    qdef = "LQ, RQ = chr(0x201C), chr(0x201D)"
    head = (qdef + "\n") if qdef in src else ""
    ns = {}
    exec(compile(head + "R = []" + seg, fname, "exec"), ns)
    return ns["R"]


# ---- chain-reversibility precheck (apply direction only) -------------------
# this patch's anchor must not lie inside a span inserted by an earlier patch,
# or the anchor would occur more than once and this patch could be neither
# applied nor reversed unambiguously.  In reverse direction the check is not
# meaningful.
if not REVERSE:
    earlier = ["patch_352_r2_pairs.py", "patch_352_r2_recording.py",
               "patch_352_r2_recording2.py"]
    anchor = R[0][1]
    nspan = 0
    for fname in earlier:
        path = os.path.join(HERE, fname)
        if not os.path.isfile(path):
            continue
        try:
            reps = load_spans(fname)
        except Exception as exc:
            fails.append("cannot load replacement list from %s: %s" % (fname, exc))
            print("  FAIL  cannot load %s: %s" % (fname, exc))
            continue
        for _, _, span in reps:
            nspan += 1
            if anchor in span:
                fails.append("anchor lies inside a span inserted by %s" % fname)
                print("  FAIL  anchor collides with a %s span" % fname)
    print("  %s  anchor checked against %d earlier inserted span(s)"
          % ("OK  " if not fails else "FAIL", nspan))

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "scripts")))
import verify_pairs as vp  # noqa: E402


def bad(t):
    return [n for n, l in enumerate(t.split("\n"), 1)
            if len(vp.SHAPED_RE.findall(l)) != len(vp.PAIR_RE.findall(l))]


before, after = set(bad(raw.decode("utf-8"))), set(bad(text))
added = sorted(after - before)
if added:
    fails.append("introduced %d mismatched line(s): %s" % (len(added), added[:8]))
    print("  FAIL  new mismatched lines: %s" % added[:8])
else:
    print("  OK    no new citation-shaped mismatch; %d fragment(s), all parsed"
          % sum(len(vp.SHAPED_RE.findall(l)) for l in text.split("\n")))

if bad("`a/b.tex` L1 - \"one\" and `c/d.tex` L2 - \"two\""):
    print("  CTRL-FIRED  the predicate fires on a synthetic two-citation line")
else:
    fails.append("control could not fire")
    print("  FAIL  control could not fire")

if fails:
    print("\nFAILURES: %d" % len(fails))
    for f in fails:
        print("  - " + f)
    sys.exit(1)

if n_applied == 0:
    print("\nno change written (already in the requested state)")
    print("VERDICT: ALL OK (replay)")
    sys.exit(0)

out = text.encode("utf-8")
open(TARGET, "wb").write(out)
print("\nPOST %d B  sha1 %s  (delta %+d B)"
      % (len(out), hashlib.sha1(out).hexdigest(), len(out) - len(raw)))
print("VERDICT: ALL OK")