"""Second recording patch for proposal-r2.md: register the document-chain check
and the recovery scripts.

Three replacements, each (1,0)-to-apply / (0,1)-to-skip so the script is
replayable:

  1. a table row for verify_352_r2_docchain.py and the two recovery scripts;
  2. the captured-output list extended with the four new files;
  3. the "Verification of the fix" list extended from three ways to four.

All three anchors lie INSIDE spans inserted by patch_352_r2_recording.py.  That
is safe and is the point of the chain design: verify_352_r2_docchain.py reverses
the patches in reverse chronological order, so reversing this patch restores the
recording span before recording itself is reversed.  The earlier draft of this
script asserted the opposite (that anchors must avoid earlier spans); that
assertion was wrong and is replaced by the check below, which simulates the
apply-then-reverse round trip on the spot.

Introduces no citation-shaped fragment.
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

# ------------------------------------------------------------------ 1. table rows
R.append((
    "table: rows for the chain check and the recovery scripts",
    """| `patch_352_r2_pairs_roundtrip.py` | the 11 repairs are exactly reversible and reproduce both recorded hashes | 3 OK | 0 | 120 s | 0.2 s |
""",
    """| `patch_352_r2_pairs_roundtrip.py` | the 11 repairs are exactly reversible and reproduce both recorded hashes | 3 OK | 0 | 120 s | 0.2 s |
| `verify_352_r2_docchain.py` | all four document patches reverse to the first draft and re-apply byte-for-byte; pins no digest of the proposal itself | 7 OK + 1 CTRL | 0 | 200 s | 0.2 s |
| `recover_352_r2_pairs_v1.py` | recovers the original 14895 B bytes of `patch_352_r2_pairs.py` from the session transcript; the 14893 B version was written by a byte patch and appears in no Write record, so this run reports 1 HIT and 1 MISS and exits rc=2 by design | 1 HIT, 1 MISS | 0 | 200 s | 0.3 s |
| `recover_352_r2_pairs_v1b.py` | reconstructs the 14893 B version deterministically and asserts its recorded hash | 2 OK | 0 | 120 s | 0.2 s |
""",
))

# ------------------------------------------------------------------ 2. outputs list
R.append((
    "captured outputs: four more files",
    """`output_patch_352_r2_pairs_roundtrip.txt`.
""",
    """`output_patch_352_r2_pairs_roundtrip.txt`, `output_patch_352_r2_recording.txt`, `output_patch_352_r2_recording2.txt`, `output_patch_352_r2_chain_note.txt`, `output_verify_352_r2_docchain.txt`.
""",
))

# ------------------------------------------------------------------ 3. four ways
R.append((
    "verification of the fix: the chain check added as a fourth way",
    """That regenerates the evidence a successful application run would have supplied, without overwriting anything.
""",
    """That regenerates the evidence a successful application run would have supplied, without overwriting anything. Fourth, and stronger: `verify_352_r2_docchain.py` reverses **all four** later document patches - the 11 citation repairs, the 4 recording replacements, the 3 replacements of `patch_352_r2_recording2.py` and the chain note itself - and asserts the result is the 47094-byte first draft carrying exactly the 10 unparsed lines listed above, then re-applies them forward and asserts the re-applied bytes equal the file on disk. It exec's each patch's replacement list out of the patch script rather than copying it, so the check cannot drift from the edits it verifies, and it pins no digest of the proposal, so it stays valid as this document grows. Its teeth control is two-sided: the predicate is clean on disk and fires on the reversed first draft. Note that three of this patch's own anchors lie inside spans inserted by the recording patch; that is safe precisely because reversal runs in reverse chronological order, and the chain check is what demonstrates it.
""",
))

fails = []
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

print("  -- %d applied, %d already in place, %d defined" % (n_applied, n_skipped, len(R)))

if n_applied and text == raw.decode("utf-8"):
    fails.append("splice was a no-op")
    print("  FAIL  text unchanged")

# ---- self-check: this patch's own edits must be exactly reversible ----------
# Simulate the chain contract on the spot: apply, then reverse, then assert the
# bytes are back.  A replacement whose new-string is not uniquely identifiable
# after application would break verify_352_r2_docchain.py, and this catches it
# before anything is written.
work = text
rev_ok = True
for name, old, new in reversed(R):
    c = work.count(new)
    if c != 1:
        print("  FAIL  self-check: reversing %s finds new %d times" % (name, c))
        rev_ok = False
        break
    work = work.replace(new, old, 1)
if rev_ok and work.encode("utf-8") != raw:
    print("  FAIL  self-check: apply-then-reverse does not restore the PRE bytes")
    rev_ok = False
if rev_ok:
    print("  OK    self-check: apply-then-reverse of all %d replacements restores PRE"
          % len(R))
else:
    fails.append("apply-then-reverse self-check failed")

# ---- no new citation-shaped fragment ---------------------------------------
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
    print("\nno change written (all %d replacements already in place)" % n_skipped)
    print("VERDICT: ALL OK (replay)")
    sys.exit(0)

out = text.encode("utf-8")
open(TARGET, "wb").write(out)
print("\nPOST %d B  sha1 %s  (delta %+d B)"
      % (len(out), hashlib.sha1(out).hexdigest(), len(out) - len(raw)))
print("VERDICT: ALL OK")