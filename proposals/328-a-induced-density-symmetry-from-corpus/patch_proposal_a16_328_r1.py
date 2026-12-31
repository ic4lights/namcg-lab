# Byte-patch for proposal-r1.md: propagate the new corpus pin A16 ("basis" is
# absent from the Darboux-lift region L3556-3700, 0 vs 52 across appH) and the
# 33 -> 34 check count. Every substitution asserted to occur EXACTLY ONCE.
# Run:  python -I -B proposals/328-a-induced-density-symmetry-from-corpus/patch_proposal_a16_328_r1.py
import io, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.join(HERE, "proposal-r1.md")

with io.open(TARGET, "r", encoding="utf-8", newline="") as f:
    src = f.read()

edits = []

# R1: Result - strengthen the no-basis fact.
edits.append((
    "**no basis** (the phrase \"graph basis\" occurs **0** times across\n"
    "`chapters/*.tex`),",
    "**no basis** (the phrase \"graph basis\" occurs **0** times across\n"
    "`chapters/*.tex`, and the word \"basis\" is absent from the entire Darboux-lift\n"
    "region L3556-3700, though 52 times across `appH`),",
))

# R2: Source reading - A1-A15 -> A1-A16.
edits.append((
    "(pack checks **A1**–**A15**).",
    "(pack checks **A1**–**A16**).",
))

# R3: section 4 (L-2) - add the A16 fact.
edits.append((
    "  (**A6**). The corpus CCR data *is* real (",
    "  (**A6**), and the word \"basis\" occurs **0** times anywhere in the Darboux-lift\n"
    "  region L3556-3700, though **52** times across `appH` (eigenbases, function-space\n"
    "  bases) - the lift construction records no basis under any name (**A16**). The\n"
    "  corpus CCR data *is* real (",
))

# R4: claim classification row 2 - add A16.
edits.append((
    "| 2 | \"graph basis\" occurs **0** times in `chapters/*.tex` | **established** (**A6**) |",
    "| 2 | \"graph basis\" occurs **0** times in `chapters/*.tex`; \"basis\" occurs **0** times in the Darboux-lift region L3556-3700 (52 across `appH`) | **established** (**A6**, **A16**) |",
))

# R5: verification header - 33 -> 34 checks.
edits.append((
    "### `verify_328_r1.py` — 33 checks, 0 failures; self-test 5 perturbations, 0 dead controls",
    "### `verify_328_r1.py` — 34 checks, 0 failures; self-test 5 perturbations, 0 dead controls",
))

# R6a: Part A table header - (15) -> (16).
edits.append((
    "| **A** (15) | A1–A15 | Corpus pins and anchors:",
    "| **A** (16) | A1–A16 | Corpus pins and anchors:",
))
# R6b: Part A table - append A16 to the A-row content.
edits.append((
    "ledger 327 heading count `== 1` (**A15**) |",
    "ledger 327 heading count `== 1` (**A15**); \"basis\" = 0 in the Darboux-lift region "
    "L3556-3700 vs 52 across `appH` (**A16**) |",
))

# R7: add the patch_add_a16 subsection before "### Reproduction pack".
edits.append((
    "mathematical check (B, C, D, E) was already green before the patch.\n"
    "\n"
    "### Reproduction pack",
    "mathematical check (B, C, D, E) was already green before the patch.\n"
    "\n"
    "### `patch_add_a16_328_r1.py` — one-shot build step, already applied\n"
    "\n"
    "Inserts corpus pin **A16** after A15: the word \"basis\" is absent from the entire\n"
    "Darboux-lift region L3556-3700 (0 occurrences) though it occurs **52** times across\n"
    "`appH` (eigenbases, function-space bases), pinning the (L-2) absence - the lift\n"
    "construction records no basis under any name. Asserted to occur exactly once before\n"
    "inserting; re-running aborts by design (exit 1). This raises the check count from 33\n"
    "to 34; it adds no perturbation (the self-test stays at 5 perturbations, 0 dead).\n"
    "\n"
    "### Reproduction pack",
))

# R8a: reproduction pack baseline line - 33 -> 34.
edits.append((
    "| `verify_328_r1.py` | last line `--- summary: 33 checks, 0 failures ---`;",
    "| `verify_328_r1.py` | last line `--- summary: 34 checks, 0 failures ---`;",
))
# R8b: reproduction pack baseline - add the A16 expected line after A6.
edits.append((
    "`PASS  A6   \\| 'graph basis' occurrences in chapters/*.tex = 0 (expect 0)`;",
    "`PASS  A6   \\| 'graph basis' occurrences in chapters/*.tex = 0 (expect 0)`; "
    "`PASS  A16  \\| 'basis' in Darboux-lift region L3556-3700 = 0 (expect 0); in appH overall = 52`;",
))

# R9: reproduction pack selftest line - 33 -> 34.
edits.append((
    "| `verify_328_r1.py --selftest` | baseline `--- summary: 33 checks, 0 failures ---`;",
    "| `verify_328_r1.py --selftest` | baseline `--- summary: 34 checks, 0 failures ---`;",
))

# R10: file pins - verify_328_r1.py size/hash/count.
edits.append((
    "| `verify_328_r1.py` | 25,327 | `bb149a717ef81973` | 33 checks; after the three harness fixes |",
    "| `verify_328_r1.py` | 26,021 | `d80a93f075270ab5` | 34 checks; after the three harness fixes + A16 |",
))

# R11: file pins - add patch_add_a16 row and update output sizes/hashes.
edits.append((
    "| `patch_verify_328_r1.py` | 2,672 | `8a3eb5caab58087d` | one-shot build step, already applied |\n"
    "| `output_verify_328_r1.txt` | 3,337 | `0e694fd84c81a60e` | captured baseline output |\n"
    "| `output_selftest_328_r1.txt` | 3,583 | `69265f474dd1887d` | captured self-test output |",
    "| `patch_verify_328_r1.py` | 2,672 | `8a3eb5caab58087d` | one-shot build step, already applied |\n"
    "| `patch_add_a16_328_r1.py` | 1,868 | `69073ccfd0411f43` | one-shot build step, already applied |\n"
    "| `output_verify_328_r1.txt` | 3,474 | `419128a47d7e33e7` | captured baseline output |\n"
    "| `output_selftest_328_r1.txt` | 3,720 | `7cd7b243801bb45e` | captured self-test output |",
))

# R12: special instructions item 6 - A1-A15 -> A1-A16 and add the A16 fact.
edits.append((
    "6. **The corpus pins (A1–A15)**, especially \"graph basis\" = 0 occurrences (**A6**),\n"
    "   \"induced density\" at `[3595, 3597, 3664]` (**A7**), and the anchors at the",
    "6. **The corpus pins (A1–A16)**, especially \"graph basis\" = 0 occurrences (**A6**)\n"
    "   and \"basis\" = 0 in the lift region vs 52 across appH (**A16**), \"induced density\"\n"
    "   at `[3595, 3597, 3664]` (**A7**), and the anchors at the",
))

fail = False
for i, (old, new) in enumerate(edits, 1):
    n = src.count(old)
    if n != 1:
        print("PATCH-FAIL R%d: pattern occurs %d times (expect 1)" % (i, n))
        fail = True
    else:
        src = src.replace(old, new)
        print("PATCH-OK   R%d" % i)

if fail:
    print("ABORT: no write performed")
    sys.exit(1)

with io.open(TARGET, "w", encoding="utf-8", newline="") as f:
    f.write(src)
print("WRITE    %s updated" % TARGET)