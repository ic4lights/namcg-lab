"""Create the r2 sources from the r1 files (r1 files are not modified). Run from the repo root."""
D = 'proposals/145-a-rank4-trace-closedness-local-moyal/'

# ---- payload source r2 (M1, m1, m2)
s = open(D + 'payload_src_r1.tex', 'rb').read()
old_m1 = (rb"To leading order in \(s/r_*\), the trace formula gives a coordinate ball of radius \(s\) about \(x_*\) the weight "
          rb"\((2\pi)^{-2}\pi^2s^4/(2\ell^2r_*^2)\), so the trace of a smooth cutoff to the ball is large only if \(s^2\gg\ell r_*\); "
          rb"together with \(s\ll r_*\) this requires \(r_*\gg\ell\), which is how the regime \(r\gg\ell\) of the paragraph on the stationary point enters the local form.")
new_m1 = (rb"To leading order in \(s/r_*\), the trace formula gives the region where \(|(x_2,x_3)-(x_{*2},x_{*3})|\le s\) and \(|(x_0,x_1)-(x_{*0},x_{*1})|\le t\) the weight" + b"\n"
          rb"\[" + b"\n"
          rb"\frac{1}{(2\pi)^2}\,\frac{\pi^2s^2t^2}{\ell^2r_*^2}," + b"\n"
          rb"\]" + b"\n"
          rb"which is invariant under these dilations, so the trace of a smooth cutoff to it is large only if \(st\gg\ell r_*\). "
          rb"For a coordinate ball, \(t=s\), this reads \(s^2\gg\ell r_*\), and together with \(s\ll r_*\) it requires \(r_*\gg\ell\); "
          rb"coordinate balls are not preserved by the dilations, and for \(t\gg s\) the window is not empty at any \(r_*\).")
old_m2 = rb"Closedness does not select the ordering datum."
new_m2 = (rb"Closedness with respect to the matrix trace, in the sense of the trace and pairing identities of the preceding paragraph, "
          rb"does not select the ordering datum within formal gauges of the following kind.")
old_c = rb"These two paragraphs therefore do not derive the dictionary assumption and do not close Problem~A."
new_c = rb"These three paragraphs therefore do not derive the dictionary assumption and do not close Problem~A."
for o, n in ((old_m1, new_m1), (old_m2, new_m2), (old_c, new_c)):
    assert s.count(o) == 1, o[:60]
    s = s.replace(o, n)
open(D + 'payload_src_r2.tex', 'wb').write(s)

# ---- generator r2
g = open(D + 'mk_payload_145_r1.py', 'rb').read()
greps = [
    (b"mk_payload_145_r1.py", b"mk_payload_145_r2.py"),
    (b"Build, guard and splice the item-145 r1 payload", b"Build, guard and splice the item-145 r2 payload"),
    (b"insert payload-r1.tex", b"insert payload-r2.tex"),
    (b"Writes: payload-r1.tex (CRLF) and appH-spliced-r1.tex", b"Writes: payload-r2.tex (CRLF) and appH-spliced-r2.tex"),
    (b"PRE_SHA1, PRE_LEN = 'eeb15cd337824e578acd750dab6067632c6d3883', 957084",
     b"PRE_SHA1, PRE_LEN = '134a5aaa63af4e843b95a80b8e2de536cc22e866', 964231  # live after item 146 (ordinal 71)"),
    (b"open(D + 'payload_src_r1.tex', 'rb')", b"open(D + 'payload_src_r2.tex', 'rb')"),
    (b"closer = b'These two paragraphs", b"closer = b'These three paragraphs"),
    (b"open(D + 'payload-r1.tex', 'wb')", b"open(D + 'payload-r2.tex', 'wb')"),
    (b"open(D + 'appH-spliced-r1.tex', 'wb')", b"open(D + 'appH-spliced-r2.tex', 'wb')"),
    (b"print('wrote payload-r1.tex, appH-spliced-r1.tex')", b"print('wrote payload-r2.tex, appH-spliced-r2.tex')"),
]
for o, n in greps:
    c = g.count(o)
    assert c >= 1, o
    g = g.replace(o, n)
open(D + 'mk_payload_145_r2.py', 'wb').write(g)

# ---- verification script r2 (m3)
v = open(D + 's145_trace_bridge.py', 'rb').read()
o = b"rep('C7 Lebesgue divergence of V_k = -ell * tr ad E_k ... ', True, 'divL=%s, tr ad E_k=%s' % (divL, trad))"
n = (b"rep('C7 Lebesgue divergence of V_k equals +ell * tr ad E_k, i.e. divL == [2 ell, 0, 0, 0]', "
     b"[sp.simplify(divL[k] - l*trad[k]) for k in range(4)] == [0, 0, 0, 0] and [sp.simplify(divL[k] - [2*l, 0, 0, 0][k]) for k in range(4)] == [0, 0, 0, 0], "
     b"'divL=%s, tr ad E_k=%s' % (divL, trad))\n"
     b"ctrl('C7 teeth: the sign-flipped claim divL == -ell tr ad E fails', [sp.simplify(divL[k] + l*trad[k]) for k in range(4)] != [0, 0, 0, 0])")
assert v.count(o) == 1
v = v.replace(o, n)
o2 = b"rep('C7 |div_Lebesgue V_0| = 2 ell = ell tr ad E_0 (A_{4,12} not unimodular; d^4x not a trace)', sp.simplify(abs(divL[0]) - 2*l) == 0"
n2 = b"rep('C7 div_Lebesgue V_0 = 2 ell = ell tr ad E_0 (A_{4,12} not unimodular; d^4x not a trace)', sp.simplify(divL[0] - 2*l) == 0"
assert v.count(o2) == 1
v = v.replace(o2, n2)
open(D + 's145_trace_bridge_r2.py', 'wb').write(v)
print('r2 files written')
