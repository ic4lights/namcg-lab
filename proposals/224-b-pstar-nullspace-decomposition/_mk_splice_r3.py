"""Round-3 surgery: derive splice224_r3.py from splice224_r2.py byte-safely.

The review-r2 required revision is a payload-only wording change; the splice logic is otherwise
unchanged.  The byte-heavy OLD_A/NEW_A/OLD_B/NEW_B/ANCHOR_PREFIX/STATUS literals and the whole
GuardConfig are copied UNTOUCHED from r2 (edits (2)/(3) are byte-identical to r2 and closed under
review Q2).  Only the docstring header, the functional r2->r3 file renames, and the final tag are
applied.  The PRE pin (1851ca8c.../1347220 B) and the status count 20->21 are unchanged.  This file
contains no backslash escapes in the inserted text (the new docstring uses plain "81"/"P_*"), so it
cannot suffer escape-eating; run once, then superseded.
"""
import hashlib

D = "proposals/224-b-pstar-nullspace-decomposition/"
R2, R3 = D + "splice224_r2.py", D + "splice224_r3.py"
NL = bytes([10])
src = open(R2, "rb").read()
assert hashlib.sha1(src).hexdigest() == "beb72b7691c8ba46328d06a6c782ea41b3bdc882", "r2 splice pin drift"
assert len(src) == 9950, "r2 splice length drift: %d" % len(src)

# 1. docstring header: replace the 4-line r2/F2 block with the r3 clause-fix block (single anchored match)
R2_HEADER = NL.join([
    b'"""Item 224 r2 splice (round 2).  F2 correction (variant A): payload line 5 re-attributes the',
    b'    nullities 20/35/56 to arithmetic consequences of the nullity formula, because the',
    b'    solution-space paragraph records d=2,3 direct-sum structure only (no nullity numbers,',
    b'    no d=4).  Edits (2)/(3), guards, pins and the manual teeth are unchanged from r1.',
])
R3_HEADER = NL.join([
    b'"""Item 224 r3 splice (round 3).  Review-r2 required revision: the payload line-4 clause',
    b'    "satisfies all 81 residuals" becomes "satisfies every residual of the P_* system" (the',
    b'    unanchored count 81 removed; no new physics, no new assumptions, no 1+16+64 spelled out).',
    b'    PRE pin, edits (2)/(3), the GuardConfig, the anchor and the manual teeth are byte-identical',
    b'    to r2; only the payload INS pin and the POST pin change (INS +19 B, CRLF count unchanged).',
])
assert src.count(R2_HEADER) == 1, "docstring header count %d" % src.count(R2_HEADER)
src = src.replace(R2_HEADER, R3_HEADER, 1)

# 2. functional renames (all occurrences)
for a, b in [(b"payload_src_r2.tex", b"payload_src_r3.tex"),
             (b"appH-spliced-r2.tex", b"appH-spliced-r3.tex"),
             (b"splice224_r2.py", b"splice224_r3.py"),
             (b"SPlice224_r2 OK", b"SPlice224_r3 OK")]:
    assert src.count(a) >= 1, "rename source missing: %r" % a
    src = src.replace(a, b)

open(R3, "wb").write(src)
print("wrote", R3)
print("r3 splice sha1", hashlib.sha1(src).hexdigest(), len(src), "B")

# sanity: the byte-heavy clause literals and GuardConfig must be byte-identical to r2
r2 = open(R2, "rb").read()
for name in [b"OLD_A = ", b"NEW_A = ", b"OLD_B = ", b"NEW_B = ", b"ANCHOR_PREFIX = ", b"STATUS = ",
             b"PRE_SHA = ", b"PRE_LEN = "]:
    i1 = r2.index(name); i2 = src.index(name)
    seg1 = r2[i1:i1 + 420].split(b"\n")[0:8]
    seg2 = src[i2:i2 + 420].split(b"\n")[0:8]
    print(name.decode().strip(), "literal-preserved:", seg1 == seg2)
# the GuardConfig token_counts / extra_forbidden must be preserved
for tok in [b"Osterwalder-Schrader reconstruction", b"with the regularity hypothesis",
            b"not restated here as new facts", b"overclaim-without-regularity",
            b"overclaim-arbitrary-profiles"]:
    print("guard-token present:", tok.decode(), src.count(tok))