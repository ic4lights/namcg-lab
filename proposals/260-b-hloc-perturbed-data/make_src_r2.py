#!/usr/bin/env python3
"""Item 260 round 2: build payload_src_r2.tex from payload_src_r1.tex by applying the gatekeeper's snippets A-D
(review-r1.md, findings F1-F4) verbatim. Each old string must occur exactly once; each replacement is printed.
Run from the proposal folder:  python make_src_r2.py
"""
import hashlib

src = open('payload_src_r1.tex', 'rb').read()
assert b'\r' not in src
print('r1 src sha1 %s %d B' % (hashlib.sha1(src).hexdigest(), len(src)))
EDITS = [
 ('A/F1',
  rb"""At first order about the constant block the local expansion assumed in the paragraph on locality of the \(\LUV^2\)
term is derived through the order \(s^{-1/2}\), and of the two hypotheses under which that paragraph gives the
fixed-volume stationarity of the \(\LUV^2\) term on small balls, only the proper-time limits remain.""",
  rb"""At first order about the constant block the coefficients of the local expansion assumed in the paragraph on
locality of the \(\LUV^2\) term are thus obtained through the order \(s^{-1/2}\), and of the two hypotheses under
which that paragraph gives the fixed-volume stationarity of the \(\LUV^2\) term on small balls, only the proper-time
limits remain once the remainder of the parametrix is bounded."""),
 ('B1/F2',
  rb"""Laplacian of \(G\). For such smooth \(G\), of any amplitude, the torus branched along \(\partial D\) with a smooth
metric equal to \(G\) near \(\bar D\) is again""",
  rb"""Laplacian of \(G\). For such \(G\), of any amplitude, with data on the cover smooth across \(\Pi\), the torus
branched along \(\partial D\) with a smooth metric equal to \(G\) near \(\bar D\) is again"""),
 ('B2/F2',
  rb"""scalar and ghost operators, for smooth \(G\) with constant \(\rho\), with the values of the coefficients obtained, as
there, from""",
  rb"""scalar and ghost operators, for \(G\) with constant \(\rho\) and data on the cover smooth across \(\Pi\), with
the values of the coefficients obtained, as there, from"""),
 ('C/F3',
  rb"""depends on Problem~F. The region is a region of the joint spectrum of the \(J_\mu\) of the paragraph on the Jordan
cut; its identification with a diamond of Assumption~\ref{ass:EE} uses Assumption~\ref{ass:emergent-op}, and the
reading""",
  rb"""depends on Problem~F. The region is a region of the chart of the Poisson limit, which uses
Assumption~\ref{ass:dictionary}, the Jordan cut not being constructed away from the constant block; its identification with a diamond of
Assumption~\ref{ass:EE}, like that of \(G\) with the emergent metric, uses Assumption~\ref{ass:emergent-op}, and the
reading"""),
 ('D/F4',
  rb"""area. The weight and \(E\) enter at order \(s^0\), \(E\) through the term recorded for a constant endomorphism in the
paragraph on locality of the coupling on the replica cover. Since the doubled metric is continuous at \(\partial D\),
this holds for every reading.""",
  rb"""area. The weight and \(E\) do not enter this coefficient; for data smooth across \(\Pi\) they enter at order
\(s^0\), \(E\) through the term recorded for a constant endomorphism in the paragraph on locality of the coupling on
the replica cover. Since the doubled metric is continuous at \(\partial D\), the coefficient of \(s^{-1}\) is the
same for every reading."""),
]
for tag, old, new in EDITS:
    n = src.count(old)
    assert n == 1, (tag, n)
    src = src.replace(old, new)
    print('%-6s applied (old %d B -> new %d B)' % (tag, len(old), len(new)))
# reflow (whitespace only) the text runs that contain an edit: break at spaces outside inline math, width <= 118
def _words(t):
    out, cur, depth = [], b'', 0
    i = 0
    while i < len(t):
        if t[i:i+2] == b'\\(': depth += 1; cur += t[i:i+2]; i += 2; continue
        if t[i:i+2] == b'\\)': depth -= 1; cur += t[i:i+2]; i += 2; continue
        ch = t[i:i+1]
        if ch == b' ' and depth == 0:
            if cur: out.append(cur)
            cur = b''
        else: cur += ch
        i += 1
    if cur: out.append(cur)
    return out
def _wrap(text, width=118):
    lines, cur = [], b''
    for w in _words(text):
        if cur and len(cur) + 1 + len(w) > width: lines.append(cur); cur = w
        else: cur = cur + b' ' + w if cur else w
    lines.append(cur)
    return b'\n'.join(lines)
before_ws = b''.join(src.split())
lines = src.split(b'\n'); out = []; run = []
NEWS = [e[2] for e in EDITS]
def flush():
    if not run: return
    blk = b'\n'.join(run)
    if any(b' '.join(n.split()) in b' '.join(blk.split()) for n in NEWS) and not blk.startswith(b'\\paragraph{'):
        out.append(_wrap(b' '.join(blk.split())))
    else: out.append(blk)
    run.clear()
for ln in lines:
    if ln.strip() == b'' or ln.startswith(b'\\[') or ln.startswith(b'\\]') or ln.startswith(b'  '):
        flush(); out.append(ln)
    else: run.append(ln)
flush()
src = b'\n'.join(out)
assert b''.join(src.split()) == before_ws
print('reflow of edited runs: whitespace-only change verified')
# snippet texts, whitespace-normalised, must appear verbatim (whitespace-insensitive) in the result
SNIP = {
 'A': rb"""At first order about the constant block the coefficients of the local expansion assumed in the paragraph on locality of the \(\LUV^2\) term are thus obtained through the order \(s^{-1/2}\), and of the two hypotheses under which that paragraph gives the fixed-volume stationarity of the \(\LUV^2\) term on small balls, only the proper-time limits remain once the remainder of the parametrix is bounded.""",
 'B1': rb"""For such \(G\), of any amplitude, with data on the cover smooth across \(\Pi\), the torus""",
 'B2': rb"""for \(G\) with constant \(\rho\) and data on the cover smooth across \(\Pi\)""",
 'C': rb"""The region is a region of the chart of the Poisson limit, which uses Assumption~\ref{ass:dictionary}, the Jordan cut not being constructed away from the constant block; its identification with a diamond of Assumption~\ref{ass:EE}, like that of \(G\) with the emergent metric, uses Assumption~\ref{ass:emergent-op},""",
 'D': rb"""The weight and \(E\) do not enter this coefficient; for data smooth across \(\Pi\) they enter at order \(s^0\), \(E\) through the term recorded for a constant endomorphism in the paragraph on locality of the coupling on the replica cover. Since the doubled metric is continuous at \(\partial D\), the coefficient of \(s^{-1}\) is the same for every reading.""",
}
flat = b' '.join(src.split())
for k, v in SNIP.items():
    c = flat.count(b' '.join(v.split()))
    print('snippet %-2s verbatim (whitespace-normalised) count %d' % (k, c)); assert c == 1, k
# positive control: an altered snippet must not be found
assert flat.count(b' '.join(SNIP['A'].replace(b'thus obtained', b'derived').split())) == 0
print('CTRL-SNIP FIRED (altered snippet A not found)')
mx = max(len(l) for l in src.split(b'\n') if not l.startswith(b'\\paragraph{'))
print('max source line length (excl. \\paragraph line) %d' % mx)
open('payload_src_r2.tex', 'wb').write(src)
print('wrote payload_src_r2.tex sha1 %s %d B' % (hashlib.sha1(src).hexdigest(), len(src)))
