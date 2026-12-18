"""Round-2 surgery: derive cert224_r2.py from cert224_r1.py.

Updates: POST pin -> r2, spliced-file name, cert tag, final tag, and the F3 NOTE comment now cites
the CORRECT r2-POST byte offsets (767586/767744) for the "for arbitrary profiles" exclusion, with
the full shift history.  The NEW/CTRL/ABSENT probe lists are unchanged (all verified present/absent
in the r2 POST bytes).  No backslash escapes in this file (the comment block is built from a triple
quoted string; CR/LF are not needed).  Run once, then superseded.
"""
import hashlib

D = "proposals/224-b-pstar-nullspace-decomposition/"
R1, R2 = D + "cert224_r1.py", D + "cert224_r2.py"
src = open(R1, "rb").read()
assert hashlib.sha1(src).hexdigest() == "466056a7288fc7506bbe49bd0695a467b267ed17", "r1 cert pin drift"

# 1. functional renames
ren = [(b"db4e009fe9b37e8a6cd9fd5ca269fe542d94dbf5", b"399491ff1d5146b75bad75c7aef67feabc5fa4d8"),
       (b"appH-spliced-r1.tex", b"appH-spliced-r2.tex"),
       (b"cert224r1", b"cert224r2"),
       (b"CERT224R1", b"CERT224R2"),
       (b"cert224_r1.py", b"cert224_r2.py"),
       (b"splice224_r1.py", b"splice224_r2.py"),
       (b"Item 224 r1 compile certificate", b"Item 224 r2 compile certificate")]
for a, b in ren:
    assert src.count(a) >= 1, "rename source missing: %r" % a
    src = src.replace(a, b)

# 2. F3 NOTE comment: cite the correct r2 offsets + shift history (replace the 4-line r1 block)
old_note = ("""# NOTE: "for arbitrary profiles" is NOT used as an ABSENT probe because the phrase occurs twice in
# pre-existing unrelated text (the rotated-frame/bundle section, "only a constant chi solves the
# equation (exact, for arbitrary profiles)"); the arbitrary-profiles overclaim is instead guarded at
# the payload level by splice224_r2.py's extra_forbidden guard overclaim-arbitrary-profiles.""")
new_note = ("""# NOTE (r2, F3 refreshed): "for arbitrary profiles" is NOT used as an ABSENT probe because the phrase
# occurs EXACTLY TWICE in pre-existing unrelated text (the rotated-frame/bundle section, "only a
# constant chi solves the equation (exact, for arbitrary profiles)"), at r2-POST byte offsets 767586
# and 767744.  Shift history: 767499/767657 (first generation) -> 767510/767668 (after the r1
# in-round delta change, +11 B) -> 767586/767744 (after the r2 payload-wording correction, +76 B =
# the payload delta).  A whole-book ABSENT probe would fail on these two pre-existing hits; the
# arbitrary-profiles overclaim is instead guarded at the payload level by splice224_r2.py's
# extra_forbidden guard overclaim-arbitrary-profiles, whose injection tooth fires in the splice run.""")
assert src.count(old_note.encode()) == 1, "NOTE block count %d" % src.count(old_note.encode())
src = src.replace(old_note.encode(), new_note.encode(), 1)

open(R2, "wb").write(src)
print("wrote", R2)
print("r2 sha1", hashlib.sha1(src).hexdigest(), len(src), "B")
print("POST_SHA pin in file:", b"399491ff1d5146b75bad75c7aef67feabc5fa4d8" in src)
print("r2 offsets in NOTE:", b"767586" in src and b"767744" in src)