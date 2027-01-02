"""One-shot patch for proposal-r2.md: close the folder accounting.

accounting_354_r2.py found two files not named in either proposal:
  - patch_r2doc_354_r2.py            (the script that added the vacuous-guard disclosure)
  - output_payload_identity_354_r2_console.txt  (the stdout capture; the script also
    writes output_payload_identity_354_r2.txt itself, which was already named)

This patch names both, names itself so the listing is closed rather than growing an
unguarded tail, and updates the patch-script table row from four to five.

Asserts every anchor occurs exactly once; a second run raises.
"""
import io
import os

HERE = os.path.dirname(os.path.abspath(__file__))
tgt = os.path.join(HERE, "proposal-r2.md")
s = io.open(tgt, encoding="utf-8", newline="").read()
before = s

EDITS = []

EDITS.append((
    "`patch_ident_354_r2.py`, `patch_partc_354_r2.py`.\n",
    "`patch_ident_354_r2.py`, `patch_partc_354_r2.py`, `patch_r2doc_354_r2.py`,\n"
    "`patch_r2doc2_354_r2.py` (this listing names itself, so it is closed).\n",
))

EDITS.append((
    "`output_payload_identity_354_r2.txt`, `output_cert_354_r2.txt`,\n",
    "`output_payload_identity_354_r2.txt`,\n"
    "`output_payload_identity_354_r2_console.txt`, `output_cert_354_r2.txt`,\n",
))

EDITS.append((
    "| `patch_gs_scan2_354_r2.py`, `patch_gs_complete_354_r2.py`, "
    "`patch_ident_354_r2.py`, `patch_partc_354_r2.py` | One-shot editors, not ",
    "| `patch_gs_scan2_354_r2.py`, `patch_gs_complete_354_r2.py`, "
    "`patch_ident_354_r2.py`, `patch_partc_354_r2.py`, `patch_r2doc_354_r2.py`, "
    "`patch_r2doc2_354_r2.py` | One-shot editors, not ",
))

EDITS.append((
    "heading to round 1's exact text | (no output file; each prints its edit count "
    "to stdout, captured in the console records above) |",
    "heading to round 1's exact text; the fifth adds the vacuous-guard disclosure to "
    "this file; the sixth names the fifth and the sixth and the missing console "
    "record, because `accounting_354_r2.py` caught both omissions | (no output file; "
    "each prints its edit count to stdout, captured in the console records above) |",
))

EDITS.append((
    "The four `patch_*.py` scripts are **not** in the pack:",
    "The six `patch_*.py` scripts are **not** in the pack:",
))

for i, (old, new) in enumerate(EDITS, 1):
    n = s.count(old)
    assert n == 1, "edit %d anchor count %d for %r" % (i, n, old[:70])
    s = s.replace(old, new)

assert s != before, "no change applied"
io.open(tgt, "w", encoding="utf-8", newline="").write(s)
print("PATCH APPLIED to proposal-r2.md (%d edits)" % len(EDITS))