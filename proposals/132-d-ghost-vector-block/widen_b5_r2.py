# Patcher (line-range surgery): widen B5r2 t_a sweep from 2 frames to the
# four package frames. Line indices verified by substring anchors before
# any write; no multi-line quoted-string matching (heredoc/quote-escape
# fragility of this round). 1-based line numbers refer to the pre-edit
# file, checked bottom-up so earlier replacements do not shift later
# anchors.
import io

P = "ghost_frame_match_132B_r2.py"
Q = chr(39)
lines = io.open(P, encoding="utf-8", newline="").read().split(chr(10))


def at(i, sub):
    assert sub in lines[i - 1], (i, lines[i - 1][:80])


def span(a, b):
    return lines[a - 1:b]


# verify anchors
at(762, 'rec("B5r2.tnonvacuity",')
at(765, "FW[")
at(768, 'for ftag, F in (("S2", S2), ("FRW", FW)):')
at(787, 'chk("B5r2.symbol-untouched-all-cells"')
at(790, 'chk("B5r2.defect-nonzero-all-cells"')
at(794, "contaminated model")

# --- edit 1: per-frame tnonvacuity records (lines 762-765) ---
new10 = [
    "for _ft, _F in FRAMES:",
    '    rec("B5r2.tnonvacuity." + _ft,',
    '        "t_a(sT=1) = %s" % str([tt_of(_F, e) for e',
    "                                in range(_F[" + Q + "n" + Q + ")]))",
]

# --- edit 2: B5 loop over all four frames (line 768) ---
new20 = ["for ftag, F in FRAMES:"]

# --- edit 3: chk texts (lines 787-794) ---
D = chr(34)
new30 = [
    'chk("B5r2.symbol-untouched-all-cells", oks5,',
    '    "t_a-adjoined bracket keeps the principal symbol on all 32 cells "',
    '    "(4 frames x 8 assignments; F4-gamma sweep widened to the full "',
    '    "frame list, repaired model)")',
    'chk("B5r2.defect-nonzero-all-cells", nz5,',
    '    "Q-M and Q+M defects are nonzero on all 32 cells for tflag=0 and "',
    '    "tflag=1: the bounded negative (iii) is stable under the repaired "',
    '    "t_a adjacency on the full four-frame list, and the adjoining "',
    '    "t_a sentence is scoped to this sweep (r1: 4 cells, two of eight, "',
    '    "contaminated model)")',
]

lines[786:794] = new30
lines[767:768] = new20
lines[761:765] = new10
io.open(P, "w", encoding="utf-8", newline="").write(chr(10).join(lines))
print("B5 widened by line surgery")
