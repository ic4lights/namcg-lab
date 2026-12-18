"""Round-2 surgery: derive splice224_r2.py from splice224_r1.py byte-safely.

The byte-heavy OLD_A/NEW_A/OLD_B/NEW_B/ANCHOR/STATUS literals and the GuardConfig are copied
UNTOUCHED from r1 (edits (2)/(3) are unchanged per review Q2 ACCEPT).  Only the functional
r1->r2 renames, a round-2 docstring marker, and extra exact-count prints are applied.
This file contains no backslash escapes (CR/LF/BOM built from integer byte lists) so it cannot
suffer escape-eating; run once, then it is superseded.
"""
import hashlib

D = "proposals/224-b-pstar-nullspace-decomposition/"
R1, R2 = D + "splice224_r1.py", D + "splice224_r2.py"
NL = bytes([10])
src = open(R1, "rb").read()
assert hashlib.sha1(src).hexdigest() == "4501281fd21bc3b2638682dd3e1bd56367342127", "r1 pin drift"

# 1. docstring: round-2 marker + F2 note (single anchored replacement)
old_doc = b"Item 224 r1 splice: the insert-only"
new_doc = (b"Item 224 r2 splice (round 2).  F2 correction (variant A): payload line 5 re-attributes the" + NL +
           b"    nullities 20/35/56 to arithmetic consequences of the nullity formula, because the" + NL +
           b"    solution-space paragraph records d=2,3 direct-sum structure only (no nullity numbers," + NL +
           b"    no d=4).  Edits (2)/(3), guards, pins and the manual teeth are unchanged from r1." + NL +
           b"The insert-only")
assert src.count(old_doc) == 1, "docstring anchor count %d" % src.count(old_doc)
src = src.replace(old_doc, new_doc, 1)

# 2. functional renames
for a, b in [(b"payload_src_r1.tex", b"payload_src_r2.tex"),
             (b"appH-spliced-r1.tex", b"appH-spliced-r2.tex"),
             (b"splice224_r1.py", b"splice224_r2.py"),
             (b"SPlice224_r1 OK", b"SPlice224_r2 OK")]:
    assert src.count(a) >= 1, "rename source missing: %r" % a
    src = src.replace(a, b)

# 3. extra exact-count prints inserted before the final tag
lines = [
    b"CRLFB = bytes([13, 10]); LFB = bytes([10]); BOMB = bytes([239, 187, 191])",
    b"print('PRE  CRLF %d bare-LF %d BOM %s' % (pre.count(CRLFB), pre.count(LFB) - pre.count(CRLFB), pre[:3] == BOMB))",
    b"print('POST CRLF %d bare-LF %d' % (post.count(CRLFB), post.count(LFB) - post.count(CRLFB)))",
    b"print('status exact-sentence count PRE %d -> POST %d' % (pre.count(STATUS), post.count(STATUS)))",
    b"print('byte accounting: POST %d = PRE %d + INS %d + (%d) + (%d)' % (len(post), len(pre), len(payload), len(NEW_A) - len(OLD_A), len(NEW_B) - len(OLD_B)))",
]
extra = NL.join(lines) + NL
tag = b"print('SPlice224_r2 OK')"
assert src.count(tag) == 1, "final tag count %d" % src.count(tag)
src = src.replace(tag, extra + tag, 1)

open(R2, "wb").write(src)
print("wrote", R2)
print("r2 sha1", hashlib.sha1(src).hexdigest(), len(src), "B")
# sanity: the byte-heavy clause literals must be byte-identical to r1
r1 = open(R1, "rb").read()
for name in [b"OLD_A = ", b"NEW_A = ", b"OLD_B = ", b"NEW_B = ", b"ANCHOR_PREFIX = ", b"STATUS = "]:
    i1 = r1.index(name); i2 = src.index(name)
    seg1 = r1[i1:i1 + 400].split(b"\n")[0:6]
    seg2 = src[i2:i2 + 400].split(b"\n")[0:6]
    print(name.decode().strip(), "literal-preserved:", seg1 == seg2)