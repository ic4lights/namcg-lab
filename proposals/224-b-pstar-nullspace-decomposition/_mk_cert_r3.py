"""Round-3 surgery: derive cert224_r3.py from cert224_r2.py byte-safely.

Changes (all downstream of the review-r2 required payload clause fix):
  (a) POST pin -> r3 (d39752ea...), spliced-file name, cert tag, final tag, script self-references;
  (b) F3 NOTE comment -> r3 byte offsets (767605/767763) + the r3 shift in the history;
  (c) one NEW (present) probe for the corrected line-4 wording "satisfies every residual of the"
      (the r2 NEW set never probed the changed clause, so this verifies the fix landed, exactly once);
  (d) one ABSENT probe for the old unanchored-count clause "all \\(81\\) residuals" (must be absent
      from the spliced POST, with injection teeth).
The probe LOGIC, the present-controls, the bytes-level teeth loop and the git-diff control are
UNCHANGED.  Backslash and newline are built from integer byte lists so this file cannot suffer
escape-eating; run once, then superseded.
"""
import hashlib

D = "proposals/224-b-pstar-nullspace-decomposition/"
R2, R3 = D + "cert224_r2.py", D + "cert224_r3.py"
NL = bytes([10])
BSL = bytes([92])
src = open(R2, "rb").read()
assert hashlib.sha1(src).hexdigest() == "67bd48ac6a96ea857c60e651c8df99ffe10f53f8", "r2 cert pin drift"
assert len(src) == 5649, "r2 cert length drift: %d" % len(src)

# (b) F3 NOTE block: extract the exact r2 block, replace with the r3 block (re-typed, 9 lines).
i = src.index(b"# NOTE (r2, F3 refreshed)")
j = src.index(b"fires in the splice run.", i) + len(b"fires in the splice run.")
NOTE_OLD = src[i:j]
assert src.count(NOTE_OLD) == 1, "NOTE block count %d" % src.count(NOTE_OLD)
NOTE_NEW = NL.join([
    b'# NOTE (r3, F3 refreshed): "for arbitrary profiles" is NOT used as an ABSENT probe because the phrase',
    b'# occurs EXACTLY TWICE in pre-existing unrelated text (the rotated-frame/bundle section, "only a',
    b'# constant chi solves the equation (exact, for arbitrary profiles)"), at r3-POST byte offsets 767605',
    b'# and 767763.  Shift history: 767499/767657 (first generation) -> 767510/767668 (after the r1',
    b'# in-round delta change, +11 B) -> 767586/767744 (after the r2 payload-wording correction, +76 B) ->',
    b'# 767605/767763 (after the r3 clause fix, +19 B = the payload delta).  A whole-book ABSENT probe would',
    b"# fail on these two pre-existing hits; the arbitrary-profiles overclaim is instead guarded at the",
    b"# payload level by splice224_r3.py's extra_forbidden guard overclaim-arbitrary-profiles, whose",
    b"# injection tooth fires in the splice run.",
])
src = src.replace(NOTE_OLD, NOTE_NEW, 1)

# (c) NEW present-probe for the corrected wording, inserted right after the same-sentence probe.
NEW_OLD = b"       'The converse inclusions are elementary',"
assert src.count(NEW_OLD) == 1, "NEW converse anchor count %d" % src.count(NEW_OLD)
NEW_NEW = NL.join([
    b"       'The converse inclusions are elementary',",
    b"       # item-224 r3: corrected line-4 clause; the probe stops before the inline math:",
    b"       'satisfies every residual of the',",
])
src = src.replace(NEW_OLD, NEW_NEW, 1)

# (d) ABSENT probe for the old unanchored-count clause (raw string; backslash built explicitly).
ABSENT_OLD = b"          'without the regularity hypothesis']"
assert src.count(ABSENT_OLD) == 1, "ABSENT end anchor count %d" % src.count(ABSENT_OLD)
ABSENT_NEW = NL.join([
    b"          'without the regularity hypothesis',",
    b"          # item-224 r3: the old unanchored-count clause must be absent from the spliced POST:",
    b"          r'all " + BSL + b"(81" + BSL + b") residuals']",
])
src = src.replace(ABSENT_OLD, ABSENT_NEW, 1)

# (a) functional renames (all occurrences), each asserted present.
for a, b in [(b"399491ff1d5146b75bad75c7aef67feabc5fa4d8", b"d39752ea2e28b887f800e1f73129dc4c80562bcf"),
             (b"appH-spliced-r2.tex", b"appH-spliced-r3.tex"),
             (b"CERT224R2", b"CERT224R3"),
             (b"cert224r2", b"cert224r3"),
             (b"cert224_r2.py", b"cert224_r3.py"),
             (b"splice224_r2.py", b"splice224_r3.py"),
             (b"Item 224 r2 compile certificate", b"Item 224 r3 compile certificate")]:
    assert src.count(a) >= 1, "rename source missing: %r" % a
    src = src.replace(a, b)

open(R3, "wb").write(src)
print("wrote", R3)
print("r3 cert sha1", hashlib.sha1(src).hexdigest(), len(src), "B")

# verification
print("POST pin r3 present:", b"d39752ea2e28b887f800e1f73129dc4c80562bcf" in src)
print("old POST pin absent:", b"399491ff1d5146b75bad75c7aef67feabc5fa4d8" not in src)
print("spliced-r3 ref:", src.count(b"appH-spliced-r3.tex"), " spliced-r2 ref:", src.count(b"appH-spliced-r2.tex"))
print("tag cert224r3:", src.count(b"cert224r3"), " CERT224R3:", src.count(b"CERT224R3"))
print("NEW-wording probe present:", src.count(b"satisfies every residual of the"))
print("ABSENT old-clause probe present:", src.count(b"r'all " + BSL + b"(81" + BSL + b") residuals'"))
print("r3 NOTE offsets present:", src.count(b"767605"), src.count(b"767763"))
print("LF line endings:", src.count(b"\r\n") == 0, "bare-LF:", src.count(b"\n"))