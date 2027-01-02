"""One-shot patch for proposal-r2.md: account for the two round-2 check defects.

Five edits, each asserting its anchor occurs exactly once:
 1. add patch_ident_354_r2.py and patch_partc_354_r2.py to the folder listing
 2. extend the patch-script table row to all four and correct its description
 3. insert the vacuous-guard disclosure after the gs_scan3 FAIL disclosure
 4. extend the payload_identity expected-invariant lines, including the
    "(Part C ran: yes)" requirement
 5. "The two patch_*.py scripts" -> "The four", and fix the singular/plural

Writes nothing outside this proposal folder.
"""
import io
import os

HERE = os.path.dirname(os.path.abspath(__file__))
tgt = os.path.join(HERE, "proposal-r2.md")
s = io.open(tgt, encoding="utf-8", newline="").read()
before = s

EDITS = []

EDITS.append((
    "`accounting_354_r2.py`, `patch_gs_scan2_354_r2.py`, `patch_gs_complete_354_r2.py`.\n",
    "`accounting_354_r2.py`, `patch_gs_scan2_354_r2.py`, `patch_gs_complete_354_r2.py`,\n"
    "`patch_ident_354_r2.py`, `patch_partc_354_r2.py`.\n",
))

EDITS.append((
    "| `patch_gs_scan2_354_r2.py`, `patch_gs_complete_354_r2.py` | One-shot editors, "
    "not re-runnable by design: each asserts its anchor occurs exactly once, so a "
    "second run raises `AssertionError`. The first corrects my own transcription of "
    "the review's appH line range into the `SIX` set; the second corrects three "
    "mis-anchored quotes in `gs_sites_complete_354_r2.py` **before its first run** | "
    "(no output file; both print one line to stdout, captured in the console records "
    "above) |",
    "| `patch_gs_scan2_354_r2.py`, `patch_gs_complete_354_r2.py`, "
    "`patch_ident_354_r2.py`, `patch_partc_354_r2.py` | One-shot editors, not "
    "re-runnable by design: each asserts its anchor occurs exactly once, so a second "
    "run raises `AssertionError`. In order: the first corrects my own transcription "
    "of the review's appH line range into the `SIX` set; the second corrects three "
    "mis-anchored quotes in `gs_sites_complete_354_r2.py` **before its first run**; "
    "the third makes an unrun Part C a FAIL instead of a PASS and normalises its "
    "argument to a basename; the fourth fixes the CRLF-versus-LF fragment comparison "
    "and the vacuous empty-list pass, and reverts this file's `### The correction` "
    "heading to round 1's exact text | (no output file; each prints its edit count "
    "to stdout, captured in the console records above) |",
))

EDITS.append((
    "is why the assert-teeth exist.\n",
    "is why the assert-teeth exist.\n"
    "\n"
    "**Two defects in my own round-2 check, found by running it, and fixed.** Neither "
    "is a defect in the payload, and both are the vacuous-guard class the "
    "generator-join-guard note warns about, so I record them rather than quietly "
    "re-running.\n"
    "\n"
    "*(a) A skipped Part C still printed PASS.* `payload_identity_354_r2.py` was "
    "first run with the repo-relative path from the reproduction pack; its existence "
    "test then looked for `<proposal folder>/proposals/.../proposal-r2.md`, found "
    "nothing, printed `Part C ... SKIPPED` and still ended `PAYLOAD IDENTITY "
    "FAILURES: 0` / `PAYLOAD IDENTITY PASS`. A guard that cannot fail is not a guard. "
    "`patch_ident_354_r2.py` normalises the argument to a basename, makes an unrun "
    "Part C a FAIL, and the tally now prints `(Part C ran: yes|NO - not a PASS)`.\n"
    "\n"
    "*(b) The fragment test compared CRLF bytes against LF bytes and passed on empty "
    "lists.* The manuscript payload is CRLF-joined; the markdown blocks are LF-joined, "
    "so every `NEW1`/`OLD1`/`NEW2`/`OLD2` fragment test found **0** blocks on both "
    "sides and the multiset equality then passed with two empty lists. "
    "`patch_partc_354_r2.py` normalises both to LF and makes an empty match a FAIL "
    "rather than a pass. The same patch reverts this file's heading "
    "`### The correction (payload unchanged from round 1)` to round 1's exact "
    "`### The correction`, because Part C pairs blocks by (nearest preceding heading, "
    "block sha1) and the suffix broke the pairing for two blocks whose sha1s were in "
    "fact identical. The unchanged-payload note is already in the body of that "
    "subsection, so nothing is lost.\n"
    "\n"
    "After both fixes, with Part C actually run: `PAYLOAD IDENTITY FAILURES: 0`, "
    "`(Part C ran: yes)`, `every r1 (heading, block sha1) pair occurs in r2: ALL "
    "MATCH`, and each payload core is found on both sides with an equal sha1 "
    "multiset - `NEW1` in 2 blocks (`7932dad3324c`), `OLD1` in 1 (`de4ec4bc6fca`), "
    "`NEW2` in 2 (`9c2552aac8f9`), `OLD2` in 1 (`df0763d0da76`).\n",
))

EDITS.append((
    "  The Part C verdict lines to check are\n"
    "  `same number of fenced latex blocks (6 vs 6)` and\n"
    "  `every r1 (heading, block sha1) pair occurs in r2: ALL MATCH`.\n",
    "  The Part C verdict lines to check are `(Part C ran: yes)`,\n"
    "  `same number of fenced latex blocks (6 vs 6)`,\n"
    "  `every r1 (heading, block sha1) pair occurs in r2: ALL MATCH`, and\n"
    "  `NEW1-core: both sides non-empty before comparing (r1 2, r2 2)`, with the same\n"
    "  shape for `OLD1` (1, 1), `NEW2` (2, 2) and `OLD2` (1, 1). **If the tally does\n"
    "  not print `(Part C ran: yes)`, the run is not a pass** - see the vacuous-guard\n"
    "  disclosure under \"Verification scripts\".\n",
))

EDITS.append((
    "The two `patch_*.py` scripts are **not** in the pack: they are one-shot, already\n"
    "applied, and re-running them raises `AssertionError` by design. To reproduce the\n"
    "pre-patch state, delete the patched lines and re-apply by hand; both patches print\n"
    "their edit count.\n",
    "The four `patch_*.py` scripts are **not** in the pack: they are one-shot, already\n"
    "applied, and re-running them raises `AssertionError` by design. To reproduce the\n"
    "pre-patch state, delete the patched lines and re-apply by hand; each patch prints\n"
    "its edit count.\n",
))

for i, (old, new) in enumerate(EDITS, 1):
    n = s.count(old)
    assert n == 1, "edit %d anchor count %d for %r" % (i, n, old[:70])
    s = s.replace(old, new)

assert s != before, "no change applied"
io.open(tgt, "w", encoding="utf-8", newline="").write(s)
print("PATCH APPLIED to proposal-r2.md (%d edits)" % len(EDITS))