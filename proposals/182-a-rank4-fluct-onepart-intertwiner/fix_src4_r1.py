p = 'proposals/182-a-rank4-fluct-onepart-intertwiner/payload_src_r1.tex'
s = open(p, 'rb').read()
n = s.count(rb'\mathsf P_>')
assert n == 2, n
s = s.replace(rb'\mathsf P_>', rb'\Pi_>')
open(p, 'wb').write(s)
m = 'proposals/182-a-rank4-fluct-onepart-intertwiner/make182.py'
t = open(m, 'rb').read()
R = [(rb"rb'\(\mathsf a\mapsto\sqrt2\,\mathsf P_>\mathsf a\)',", rb"rb'\(\mathsf a\mapsto\sqrt2\,\Pi_>\mathsf a\)',"),
     (rb"rb'\mathsf j', rb'\mathsf P_>', rb'\mathcal Y',", rb"rb'\mathsf j', rb'\Pi', rb'\mathcal Y',"),
     (rb"inpay = [t.decode() for t in AVOID if t in payload.replace(rb'\mathsf P_>', b'')]", rb"inpay = [t.decode() for t in AVOID if t in payload]"),
     (rb"""print('\\mathsf P_> is new (\\mathsf P alone used %d times in sec:status-A, never with _>): %s'
      % (secA.count(rb'\mathsf P'), secA.count(rb'\mathsf P_>') == 0))""",
      rb"""print('projection named \\Pi_> (\\Pi unused in sec:status-A: %s); \\mathsf P (25 uses there) avoided'
      % (secA.count(rb'\Pi') == 0))""")]
for a, b in R:
    assert t.count(a) == 1, a[:60]
    t = t.replace(a, b)
open(m, 'wb').write(t)
print('ok')
