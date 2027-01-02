"""Record the citation-check round in proposal-r2.md.

Four exactly-once-style replacements (each accepts (1,0) to apply and (0,1) to
skip, so the script is replayable):

  1. two rows added to the verification-script table for the citation repairs;
  2. the shared-tooling block: verify_pairs now run on BOTH proposal files,
     with the expected per-file and total counts, and the captured-output list
     extended with the four new output files;
  3. a new subsection recording the first draft's 10 unparsed lines, the root
     cause read off the checker, the fix, the three-way verification, and the
     two defects the patch script itself had (a false idempotence claim and a
     __pycache__ write outside the folder), plus the recovered hash chain;
  4. the gatekeeper's re-verification line extended.

No replacement introduces a NEW citation-shaped fragment (a backticked path
immediately followed by L<digits>), so the checker's OK count must stay at 34.
That is asserted after the fact by re-running scripts/verify_pairs.py, not here.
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
    "table: rows for the citation-repair scripts",
    """| `verify_352_r1_bridge.py` | the KN-to-Weyl bridge at `c''/4` | 13 | 0 | 560 s | 0.8 s |
""",
    """| `verify_352_r1_bridge.py` | the KN-to-Weyl bridge at `c''/4` | 13 | 0 | 560 s | 0.8 s |
| `patch_352_r2_pairs.py` re-run | the 11 citation repairs are already in place; shaped == parsed on every line; teeth control fires | 2 OK + 1 CTRL | 0 | 120 s | 0.2 s |
| `patch_352_r2_pairs_roundtrip.py` | the 11 repairs are exactly reversible and reproduce both recorded hashes | 3 OK | 0 | 120 s | 0.2 s |
""",
))

# ------------------------------------------------------------------ 2. shared tooling
R.append((
    "shared tooling: both proposal files, expected counts, captured outputs",
    """```
python scripts/payload_kit.py selftest
python scripts/verify_pairs.py --selftest
python scripts/verify_pairs.py proposals/352-composition-convention-clause/proposal-r1.md
```
Expect `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`, `SELFTEST: 0 failure(s)`, and `TOTAL: OK 33` / `RESULT: CLEAN` with no unparsed citation-shaped line.

Captured outputs are committed alongside the scripts: `output_gen_352_r2.txt`, `output_cert_352_r2_splice.txt`, `output_cert_352_r2_baseline.txt`, `output_verify_352_r2.txt`, `output_verify_352_r1.txt`, `output_verify_352_r1_weyl.txt`, `output_verify_352_r1_bridge.txt`, `output_verify_pairs_352_r1.txt`.
""",
    """```
python scripts/payload_kit.py selftest
python scripts/verify_pairs.py --selftest
python scripts/verify_pairs.py proposals/352-composition-convention-clause/proposal-r1.md proposals/352-composition-convention-clause/proposal-r2.md
```
Expect `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`, `SELFTEST: 0 failure(s)`, and `TOTAL: OK 67` / `RESULT: CLEAN` with no unparsed citation-shaped line, broken down as `proposal-r1.md: OK 33` and `proposal-r2.md: OK 34`.

Captured outputs are committed alongside the scripts: `output_gen_352_r2.txt`, `output_cert_352_r2_splice.txt`, `output_cert_352_r2_baseline.txt`, `output_verify_352_r2.txt`, `output_verify_352_r1.txt`, `output_verify_352_r1_weyl.txt`, `output_verify_352_r1_bridge.txt`, `output_verify_pairs_352_r1.txt`, `output_verify_pairs_352_r2.txt`, `output_patch_352_r2_pairs.txt`, `output_patch_352_r2_pairs_rerun.txt`, `output_patch_352_r2_pairs_roundtrip.txt`.
""",
))

# ------------------------------------------------------------------ 3. new subsection
R.append((
    "new subsection: the citation check on this proposal, and its two defects",
    """### Capped and dropped runs
""",
    """### The citation check on this proposal, and two defects it exposed

`scripts/verify_pairs.py` was run on this file as well as on `proposal-r1.md`. The first draft gave `TOTAL: OK 24` together with `WARNING: 10 citation-shaped line(s) did NOT parse`, at document lines 60, 74, 78, 94, 102, 125, 176, 210, 252 and 404. The dispatch requires round 1's standard to be kept - `RESULT: CLEAN` with no unparsed citation-shaped line - so the draft did not meet it and was repaired rather than submitted.

**Root cause, read off the checker rather than guessed.** The pair regex's quote capture is greedy to end of line, so a line carrying two citations parses exactly one pair and the second is never checked; the shaped-fragment regex counts citations per line, and the checker warns whenever the two counts differ. A location reference with no quoted text at all is unparsed by construction. Ten lines of the draft had one of the two shapes.

**Fix.** `patch_352_r2_pairs.py` applies 11 exactly-once replacements. Crowded citations were split onto separate lines. Bare location references were given paired quotes. References to passages already quoted earlier in this document were turned into named prose back-references, so no citation is duplicated and none is left unchecked. The two site headings were stripped of the citation shape, with machine-checkable anchors added on the first replaced line of each site; those anchors are quoted under Proposed changes. One of the 11 was not a citation defect at all: the threshold paragraph carried the two `scripts/build_check.py` lines on one line, so the second sat inside the greedy capture and had never been checked.

**Verification of the fix, three ways.** First, the patched file gives `OK 34` and `RESULT: CLEAN` with no warning, and every line satisfies shaped-count == parsed-count - 34 citation-shaped fragments, tested with the checker's own regexes imported from the shared tool so the predicate cannot drift from it. Second, a teeth control: the same predicate fires on a synthetic two-citation line, so a clean result is not a vacuous one. Third, `patch_352_r2_pairs_roundtrip.py` applies the 11 replacements backwards to reconstruct the first draft and forwards again, asserting the recorded hashes: backwards gives 47094 B and sha1 `f236988f3cddb3ab38906f19ea15abce1863be5a`, forwards gives 47834 B and sha1 `0336c7c5902e57b9d767469157443058bf790ef2`, byte-for-byte equal to the file on disk. That regenerates the evidence a successful application run would have supplied, without overwriting anything.

**Two defects in the patch script itself, corrected and recorded here rather than buried.** Its first version's docstring claimed idempotence; it was not idempotent. Re-running it on the patched file gave 11 `FAIL ... (count 0)` lines and `rc=1`, preserved in `output_patch_352_r2_pairs.txt`. The script was rewritten so that an old-count of 0 with a new-count of exactly 1 is reported `APPLIED-SKIPPED` and exits 0; the replay is `output_patch_352_r2_pairs_rerun.txt`, giving `0 applied, 11 already in place` and `VERDICT: ALL OK (idempotent re-run)`. Separately, the rewrite imported the checker from `scripts/`, which wrote a bytecode cache file into the repository's `scripts` directory - a filesystem write outside this proposal folder. It is git-ignored, so `git status` is unaffected and no tracked file changed, but it should not have happened; `sys.dont_write_bytecode` is now set before the import so it cannot recur. The pre-rewrite bytes were also not copied before the edit, contrary to the pinned-file supersession rule. `recover_352_r2_pairs_v1.py` recovers the original 14895 B version, sha1 `f5398a078d397a642c53c8987e3567f516873ee7`, from the session transcript, and `recover_352_r2_pairs_v1b.py` reconstructs the 14893 B version, sha1 `4514f8fea14776e9eddd7da2325529686f2b8c0e`, deterministically by re-applying the one-character fix and asserting that hash. Both are preserved as `patch_352_r2_pairs_v1_f5398a07.py` and `patch_352_r2_pairs_v1_4514f8fe.py`, and all 11 replacement names are confirmed present in the current script.

**Hash chain for `patch_352_r2_pairs.py`, end to end.** `f5398a07...` 14895 B, original; `4514f8fe...` 14893 B, after the stray-period fix; `7de74202...` 15817 B, the idempotence rewrite; `ef9e94a4...` 16103 B, after the bytecode guard, which is the version on disk.

### Capped and dropped runs
""",
))

# ------------------------------------------------------------------ 4. gatekeeper line
R.append((
    "gatekeeper re-verification line: citation check on this file",
    """`verify_pairs.py` re-run on `proposal-r1.md` at `TOTAL OK 33, RESULT CLEAN`.
""",
    """`verify_pairs.py` re-run on `proposal-r1.md` at `TOTAL OK 33, RESULT CLEAN` and on this file at `TOTAL OK 34, RESULT CLEAN` with no unparsed citation-shaped line.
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
else:
    print("  OK    text state consistent with %d applied / %d skipped" % (n_applied, n_skipped))

# no NEW citation-shaped fragment may be introduced
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "scripts")))
import verify_pairs as vp  # noqa: E402


def bad_lines(t):
    return [(n, len(vp.SHAPED_RE.findall(l)), len(vp.PAIR_RE.findall(l)))
            for n, l in enumerate(t.split("\n"), 1)
            if len(vp.SHAPED_RE.findall(l)) != len(vp.PAIR_RE.findall(l))]


before = {n for n, _, _ in bad_lines(raw.decode("utf-8"))}
after = {n for n, _, _ in bad_lines(text)}
added = sorted(after - before)
if added:
    fails.append("introduced %d mismatched line(s): %s" % (len(added), added[:8]))
    print("  FAIL  new mismatched lines: %s" % added[:8])
else:
    tot = sum(len(vp.SHAPED_RE.findall(l)) for l in text.split("\n"))
    print("  OK    no new mismatched line; %d citation-shaped fragments, all parsed" % tot)

synth = '`a/b.tex` L1 - "one" and `c/d.tex` L2 - "two"'
if bad_lines(synth):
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