# Byte-patch for verify_328_r1.py: apply three harness fixes (A12, A14, E2).
# Each substitution is asserted to occur EXACTLY ONCE before replacing.
# Run:  python -I -B proposals/328-a-induced-density-symmetry-from-corpus/patch_verify_328_r1.py
import io, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.join(HERE, "verify_328_r1.py")

with io.open(TARGET, "r", encoding="utf-8", newline="") as f:
    src = f.read()

edits = []

# --- Fix 1: A12 - the status-label sentence is shared by Problems A, E, N, so
#     assert membership (line 16 present) rather than uniqueness.
old1 = '    check("A12", len(lh) == 1 and lh[0] == 16, "Problem A status label at %s (expect [16])" % lh)'
new1 = ('    check("A12", 16 in lh,\n'
        '          "Problem A status label line in %s (expect 16; sentence shared by Problems A/E/N)" % lh)')
edits.append(("A12", old1, new1))

# --- Fix 2: A14 - slice the whole edge entry (up to the next "  - id: ") so the
#     long named_as string does not push "state: untried" out of a 400-char window.
old2 = (
    '    rank1 = False\n'
    '    if has_edge:\n'
    '        idx = fr.index(edge)\n'
    '        block = fr[idx:idx + 400]\n'
    '        rank1 = "rank_post337: 1" in block and "state: untried" in block\n'
    '    check("A14", has_edge and rank1, "frontier edge present=%s rank1+untried=%s" % (has_edge, rank1))'
)
new2 = (
    '    rank1 = untried = False\n'
    '    if has_edge:\n'
    '        idx = fr.index(edge)\n'
    '        nxt = fr.find("\\n  - id: ", idx + len(edge))\n'
    '        block = fr[idx: nxt if nxt != -1 else idx + 8000]\n'
    '        rank1 = "rank_post337: 1" in block\n'
    '        untried = "state: untried" in block\n'
    '    check("A14", has_edge and rank1 and untried,\n'
    '          "frontier edge present=%s rank1=%s untried=%s" % (has_edge, rank1, untried))'
)
edits.append(("A14", old2, new2))

# --- Fix 3: E2 - use exact rationals so the first-order coefficient difference is
#     exactly zero (float 0.7*1.3 leaves a ~1e-16 residual that fails == 0).
old3 = '    thv, Bv = 0.7, 1.3'
new3 = '    thv, Bv = sp.Rational(7, 10), sp.Rational(13, 10)'
edits.append(("E2", old3, new3))

fail = False
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print("PATCH-FAIL %s: pattern occurs %d times (expect 1)" % (name, n))
        fail = True
    else:
        src = src.replace(old, new)
        print("PATCH-OK   %s: replaced exactly once" % name)

if fail:
    print("ABORT: no write performed")
    sys.exit(1)

with io.open(TARGET, "w", encoding="utf-8", newline="") as f:
    f.write(src)
print("WRITE    %s updated" % TARGET)