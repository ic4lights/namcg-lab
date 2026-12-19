# gen240_r2.py -- item 240 round r2: build the canonical r2 payload.
#
# Reads the pinned r1 payload (payload_240_r1.tex, sha1 f84555e1...), applies the four
# directed edits (review-r1 Majors 1-2 as one region [Finding 1 clarifying variant +
# Finding 2 exact snippet], Major 3 [exact snippet], Minor 3, Minor 4), normalizes to
# the item-239 lineage convention (trailing blank line EMBEDDED INSIDE the file, so the
# file ends \r\n\r\n), and writes scratch/payload240_r2_canonical.tex.
#
# RAW byte strings ONLY everywhere (item-144 backslash-eating class). Every replacement
# asserts count==1. Pre-flight checks: per-line inline balance, line width <= 94 (r1 max),
# ESCAPE_TAIL scan with the kit's own regex, smallmatrix body length vs max_inline=90
# (strict >), backslash-command survival diff vs r1.
#
# Run: python -I gen240_r2.py   (from anywhere; paths are absolute)
import sys, os, re, hashlib

ROOT = r"C:\Users\redgi\Projects\namcg-lab@gpu"
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import payload_kit as pk

HERE = os.path.dirname(os.path.abspath(__file__))
R1 = os.path.join(HERE, "payload_240_r1.tex")
OUT = os.path.join(ROOT, "scratch", "payload240_r2_canonical.tex")
CRLF = b"\r\n"

r1 = open(R1, "rb").read()
assert hashlib.sha1(r1).hexdigest() == "f84555e1bf43cd2703436e0236a05d19b8b8c828"
assert len(r1) == 4884
print("r1 pin OK: sha1 f84555e1bf43cd2703436e0236a05d19b8b8c828, 4884 B")

# ------------------------------------------------------------------ the four edits

edits = []

# Edit A: review-r1 Major 1 (Finding 1, clarifying variant: M=(PJ)^{2n} conjugate to the
# classification's (JP)^{2n}) + Major 2 (Finding 2, corrected sentence adopted exactly;
# only the line wrapping differs from the review snippet).
edits.append((
    "A/Major1+2",
    [
        rb"shift are the uniform ones. For uniform data \(M=(JP)^{2n}\) and",
        rb"\(\operatorname{tr}M=2T_{2n}(T(\mu)/2)\), recovering the branch equation above, with the free",
        rb"lattice \(\mu\in\tfrac1n\mathbb{Z}\) at \((\tau,\sigma)=(1,0)\). Reversing the traversal",
        rb"reverses the word and changes \(\operatorname{tr}M\) in general, while interchanging the two",
        rb"factors of each product is the conjugation \(M\mapsto P^{-1}MP\), which leaves the spectrum",
        rb"unchanged. When the data have period \(n\), \(\tau_{j+n}=\tau_j\) and",
    ],
    [
        rb"shift are the uniform ones. For uniform data \(M=(PJ)^{2n}\), conjugate to the",
        rb"classification's \((JP)^{2n}\), and \(\operatorname{tr}M=2T_{2n}(T(\mu)/2)\), recovering",
        rb"the branch equation above, with the free lattice \(\mu\in\tfrac1n\mathbb{Z}\) at",
        rb"\((\tau,\sigma)=(1,0)\). Reversing the order of the factors changes",
        rb"\(\operatorname{tr}M\) in general, while interchanging the two factors of each product is",
        rb"the conjugation \(M\mapsto P^{-1}MP\), which leaves the spectrum unchanged. When the data",
        rb"have period \(n\), \(\tau_{j+n}=\tau_j\) and",
    ],
))

# Edit B: review-r1 Major 3 (Finding 3, corrected sentence adopted exactly; only the line
# wrapping differs from the review snippet).
edits.append((
    "B/Major3",
    [
        rb"angular projection is \(\chi\bmod 2\pi\): the \(2n\) rays fall in pairs over the two sides of",
        rb"the slice, and the deck transformations are the sheet shifts \(\chi\mapsto\chi+2\pi k\). The",
    ],
    [
        rb"angular projection is \(\chi\bmod 2\pi\): the \(2n\) rays fall over the two halves of the",
        rb"slice in the transverse chart, \(n\) rays over each (even \(j\) over \(x^1>0\), odd \(j\) over",
        rb"\(x^1<0\)), and the deck transformations are the sheet shifts \(\chi\mapsto\chi+2\pi k\). The",
    ],
))

# Edit C: review-r1 Minor 4 (mirror appH L3145: "the rotation by \(\pi\) of the
# \((x^3,x^4)\) plane" replaces the loose "a rotation along \(\Sigma\)").
edits.append((
    "C/Minor4",
    [
        rb"additional factor being a rotation along \(\Sigma\). The data invariant under the \(k=0\) lift",
        rb"are exactly the uniform data, so the uniformity of the classification is the equivariance",
        rb"condition of the shift used in the reduction. When \(n\) is odd the half-turn",
    ],
    [
        rb"additional factor being the rotation by \(\pi\) of the \((x^3,x^4)\) plane. The data",
        rb"invariant under the \(k=0\) lift are exactly the uniform data, so the uniformity of the",
        rb"classification is the equivariance condition of the shift used in the reduction. When",
        rb"\(n\) is odd the half-turn",
    ],
))

# Edit D: review-r1 Minor 3 (tighten the roots/spectrum shorthand: the roots are \(\mu\);
# the angular spectrum is the set of \(\mu^2\), appH L2262).
edits.append((
    "D/Minor3",
    [
        rb"not equivariant under the chosen lift. The roots of the trace condition are the angular",
        rb"spectrum and hence the spectral input to the heat-trace coefficients and the area",
    ],
    [
        rb"not equivariant under the chosen lift. The roots \(\mu\) of the trace condition give the",
        rb"angular spectrum and hence the spectral input to the heat-trace coefficients and the area",
    ],
))

out = r1
for name, old_lines, new_lines in edits:
    ob = CRLF.join(old_lines)
    nb = CRLF.join(new_lines)
    n = out.count(ob)
    assert n == 1, "%s: old block count %d != 1" % (name, n)
    out = out.replace(ob, nb)
    print("edit %s applied: old block count==1, %d -> %d lines" % (name, len(old_lines), len(new_lines)))

# ------------------------------------------------------------------ normalize (item-239 lineage convention)
canon = pk.to_crlf_payload(out)
assert canon.endswith(b"\r\n\r\n"), "canonical payload must end with the embedded blank line"
assert b"\r\n\r\n\r\n" not in canon, "no double blank line"
with open(OUT, "wb") as f:
    f.write(canon)
print("wrote", OUT)

# ------------------------------------------------------------------ pre-flight checks on the canonical bytes
lines = canon.split(CRLF)
assert canon.endswith(CRLF + CRLF) and lines[-1] == b"" and lines[-2] == b""
# line 1 is the pre-existing \paragraph heading (102 B, byte-identical to r1; TeX reflows
# headings, source width is not a guard); every other line must stay <= 94 = r1 body max.
assert lines[0] == r1.split(CRLF)[0] and len(lines[0]) == 102
widths = [(i + 1, len(ln)) for i, ln in enumerate(lines[1:-1], start=2) if len(ln) > 94]
assert not widths, widths
print("line widths: heading 102 B (pre-existing); body max %d over %d lines (r1 body max 94)"
      % (max(len(ln) for ln in lines[1:-1]), len(lines) - 2))

for i, ln in enumerate(lines[:-1]):
    assert ln.count(b"\\(") == ln.count(b"\\)"), ("inline split at line", i + 1)
    assert not re.search(rb"[ \t]\r?$", CRLF.join([ln, b""])), ("trailing ws line", i + 1)
print("per-line inline balance OK; no trailing whitespace")

et = list(re.finditer(pk.ESCAPE_TAIL, canon))
assert not et, [(m.start(), canon[max(0, m.start() - 20):m.start() + 20]) for m in et]
print("ESCAPE_TAIL scan (kit regex): clean; note 'angular...' line starts are regex-safe (fragment 'angle' followed by letter 'a')")

# smallmatrix inline body length vs max_inline (guard is strict >)
bodies = re.findall(rb"\\\((.*?)\\\)", canon, re.S)
mx = max(bodies, key=len)
assert len(mx) == 90 and len(mx) <= 90, len(mx)
print("longest inline body: %d bytes (smallmatrix), max_inline=90, guard strict >: PASS" % len(mx))

# the false r1 texts are gone; the corrected texts are present exactly once
gone = [b"M=(JP)^{2n}", b"Reversing the traversal", b"reverses the word", b"fall in pairs",
        rb"rotation along \(\Sigma\)", b"roots of the trace condition are the angular"]
for g in gone:
    assert canon.count(g) == 0, g
present = [rb"conjugate to the", b"Reversing the order of the factors changes",
           b"fall over the two halves of the",
           rb"the rotation by \(\pi\) of the \((x^3,x^4)\) plane",
           rb"The roots \(\mu\) of the trace condition give the"]
for s in present:
    assert canon.count(s) == 1, s
print("false r1 texts gone (6/6); corrected texts present exactly once (5/5)")

# backslash-command survival: expected diff is exactly Edit C's \Sigma -> \pi swap
diff = pk.escape_survival(out, canon)
print("escape_survival(edited-src, canonical):", diff, "(normalization only; no command change)")
assert diff == {}, diff
# expected r1->canonical command diff, tied to the edits that cause it:
#   Edit C: removes one \Sigma (L53; the L50 \Sigma is kept), adds one \pi
#   Edit D: adds one \mu
#   Edits A and B: no backslash-command change
n_sig = len(re.findall(rb"\\Sigma", r1))
n_mu = len(re.findall(rb"\\mu", r1))
n_pi = len(re.findall(rb"\\pi", r1))
diff_r1 = pk.escape_survival(r1, canon)
print("escape_survival(r1, canonical):", diff_r1)
assert diff_r1 == {"\\Sigma": (n_sig, n_sig - 1), "\\mu": (n_mu, n_mu + 1),
                   "\\pi": (n_pi, n_pi + 1)}, diff_r1

h = hashlib.sha1(canon).hexdigest()
print("CANONICAL: sha1 %s, %d B, %d CRLF pairs, %d lines (content %d + final blank)"
      % (h, len(canon), canon.count(CRLF), len(lines) - 1, len(lines) - 2))
print("tail bytes:", repr(canon[-95:]))