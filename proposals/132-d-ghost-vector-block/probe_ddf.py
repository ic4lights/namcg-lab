import io, sympy as sp

src = io.open("ghost_frame_match_132B.py").read()
cut = src.index("# ---------------- B0")
head = src[:cut]
ns = {}
exec(compile(head, "head", "exec"), ns)
fr_kasner, fr_schwarz, make_ad = ns['fr_kasner'], ns['fr_schwarz'], ns['make_ad']


def qcoeff(F, a_out, aq, mq, sT, sR, swap):
    n = F['n']
    ad, ad2 = make_ad(F, sT, sR, swap)
    xs = F['xs']
    Qs = {}
    xl = []
    atoms = []
    for a in range(n):
        row = []
        for m in range(n):
            for q in range(m, n):
                Qs[(a, m, q)] = sp.Symbol('Q%d_%d_%d' % (a, m, q))
                atoms.append(Qs[(a, m, q)])
    for a in range(n):
        s = sp.Integer(0)
        for m in range(n):
            for q in range(m, n):
                s += Qs[(a, m, q)] * xs[m] * xs[q]   # m<q once; m==q once
        xl.append(sp.expand(s))
    res = ad2({('D', c): xl[c] for c in range(n)})
    q = sp.expand_trig(sp.expand(res.get(('D', a_out), sp.Integer(0))))
    m_ = sp.expand(F['Mframe'](a_out, xl))
    cq = sp.Poly(q, *atoms, domain='EX')
    cm = sp.Poly(m_, *atoms, domain='EX')
    def coef(P):
        mono = [0] * len(atoms)
        idx = atoms.index(Qs[(aq, mq[0], mq[1])])
        mono[idx] = 1
        d = dict(zip(P.monoms(), P.coeffs()))
        return sp.expand_trig(sp.expand(d.get(tuple(mono), 0)))
    return coef(cq), coef(cm)

K = fr_kasner()
for (aq, mq, aout) in [(0, (0, 0), 0), (1, (0, 1), 1), (3, (0, 3), 3)]:
    cQ, cM = qcoeff(K, aout, aq, mq, 1, 1, 0)
    print("KAS Q%d_%s out a=%d: ad2=%s  M=%s" % (aq, mq, aout, cQ, cM))

S = fr_schwarz()
for (aq, mq, aout) in [(2, (1, 3), 3), (2, (1, 1), 2), (1, (0, 1), 1)]:
    cQ, cM = qcoeff(S, aout, aq, mq, 1, 1, 0)
    print("SCH Q%d_%s out a=%d: ad2=%s  M=%s" % (aq, mq, aout, cQ, cM))
