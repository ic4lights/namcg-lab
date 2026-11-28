import io

P = "ghost_frame_match_132B.py"
s = io.open(P, "r").read()

# (1) defect(): raw atom grading cannot see through 1/x-type coefficients of
# first-order terms acting on the quadratic ansatz; keep ALL nonzero atom
# monomials in lowbad (full operator defect) and drop the ddf sink.
old = """                xd = xdeg(co, F['xs'])
                if quad and Qdeg == 1 and Kdeg == 0 and xd == 0:
                    if sinkq is not None:
                        sinkq.append((a, mono, co, xd))
                else:
                    sinkm.append((a, mono, co, xd))"""
new = """                xd = xdeg(co, F['xs'])
                sinkm.append((a, mono, co, xd))"""
assert s.count(old) == 1, "cls"
s = s.replace(old, new)

# (2) add symbol test after defect()
old2 = "# ---------------- frames ----------------"
new2 = '''def symcheck(F, sT, sR, swap, tflag=0):
    """Principal-symbol test: f^a = g_a exp(i k.x); compare ad2(f) and M(f)
    after dividing by the exponential; all k-degree >= 2 coefficients of the
    difference must vanish. Invariant: first-order operator terms with
    x-dependent (e.g. 1/x) coefficients cannot masquerade as symbol data."""
    n = F['n']
    ad, ad2 = make_ad(F, sT, sR, swap, tflag)
    ks = sp.symbols('k0:%d' % n)
    gs = sp.symbols('g0:%d' % n)
    s = sp.exp(sp.I * sum(ks[m] * F['xs'][m] for m in range(n)))
    res = ad2({('D', c): gs[c] * s for c in range(n)})
    bad = []
    for a in range(n):
        q = sp.expand(res.get(('D', a), sp.Integer(0)) / s)
        mq = sp.expand(F['Mframe'](a, [gs[x] * s for x in range(n)]) / s)
        d = sp.expand_trig(sp.expand(q - mq))
        P = sp.Poly(d, *ks, domain='EX')
        for mono, co in zip(P.monoms(), P.coeffs()):
            if sum(mono) >= 2 and sp.simplify(co) != 0:
                bad.append((a, mono, co))
    return bad


# ---------------- frames ----------------'''
assert s.count(old2) == 1, "sym anchor"
s = s.replace(old2, new2)

# (3) B2 loop: symbol check drives the pass/fail; low counts recorded
old3 = """                dd, low, lowp = defect(F, sT, sR, swap, quad=True)
                if dd:
                    ddfok = False
                    rec("B2.ddfbad.%s(%d,%d,%d)" % (ftag, sT, sR, swap),
                        str([(a, [i for i, v in enumerate(mono) if v],
                              co) for a, mono, co, xdv in dd[:3]]))
                if not low:
                    matchm.setdefault(ftag, []).append((sT, sR, swap))
                if not lowp:
                    matchp.setdefault(ftag, []).append((sT, sR, swap))"""
new3 = """                low, lowp = lowpair(F, sT, sR, swap)
                sb = symcheck(F, sT, sR, swap)
                if sb:
                    ddfok = False
                    rec("B2.symdefect.%s(%d,%d,%d)" % (ftag, sT, sR, swap),
                        str([(a, mono, co) for a, mono, co in sb[:3]]))
                if not low:
                    matchm.setdefault(ftag, []).append((sT, sR, swap))
                if not lowp:
                    matchp.setdefault(ftag, []).append((sT, sR, swap))"""
assert s.count(old3) == 1, "b2 loop"
s = s.replace(old3, new3)

s = s.replace('chk("B2.ddf-identical-all-frames-assignments", ddfok,\n    "pure-second-order part of the ad2 D-block equals the box second "\n    "order in all tested frames and assignments")',
              'chk("B2.symbol-agreement-all-frames-assignments", ddfok,\n    "principal symbols of the ad2 D-block and of M agree in all tested "\n    "frames and assignments (plane-wave symbol test)")')

# helper lowpair: full defect on quadratic ansatz, low lists only
old4 = "# B4: geometric reading (-1,+1,0) defect content"
new4 = '''def lowpair(F, sT, sR, swap, tflag=0):
    d, low, lowp = defect(F, sT, sR, swap, quad=True, tflag=tflag)
    return low, lowp


# B4: geometric reading (-1,+1,0) defect content'''
assert s.count(old4) == 1, "lowpair anchor"
s = s.replace(old4, new4)

old5 = """for ftag, F in (("S2", S2), ("FRW", FW)):
    dd, low, lowp = defect(F, -1, 1, 0, quad=False)
    rec("B4.geometric-reading(-1,+1,0).%s" % ftag,
        "n_low(Q-M)=%d n_low(Q+M)=%d" % (len(low), len(lowp)))"""
new5 = """for ftag, F in (("S2", S2), ("FRW", FW)):
    low, lowp = lowpair(F, -1, 1, 0, tflag=0)
    dd2 = defect(F, -1, 1, 0, quad=False)
    rec("B4.geometric-reading(-1,+1,0).%s" % ftag,
        "n_def(Q-M)=%d n_def(Q+M)=%d" % (len(low), len(lowp)))"""
assert s.count(old5) == 1, "b4 anchor"
s = s.replace(old5, new5)

old6 = """for ftag, F in (("S2", S2), ("FRW", FW)):
    for sT in (1, -1):
        dd, low, lowp = defect(F, sT, 1, 0, quad=False, tflag=1)
        rec("B5.tflag1.%s(sT=%d,sR=1,swap=0)" % (ftag, sT),
            "n_low(Q-M)=%d n_low(Q+M)=%d" % (len(low), len(lowp)))"""
new6 = """for ftag, F in (("S2", S2), ("FRW", FW)):
    for sT in (1, -1):
        low, lowp = lowpair(F, sT, 1, 0, tflag=1)
        rec("B5.tflag1.%s(sT=%d,sR=1,swap=0)" % (ftag, sT),
            "n_def(Q-M)=%d n_def(Q+M)=%d" % (len(low), len(lowp)))
        sbt = symcheck(F, sT, 1, 0, tflag=1)
        rec("B5.sym.tflag1.%s(sT=%d)" % (ftag, sT),
            "sym-defect n=%d" % len(sbt))"""
assert s.count(old6) == 1, "b5 anchor"
s = s.replace(old6, new6)

# (4) B1 diag: print first MISMATCHING row
old7 = """                if not (okp or okm) and ftag == "FRW":
                    for a2 in range(n):
                        if any(F['RicL'][(a2, x)] != 0
                               for x in range(n)):"""
new7 = """                if not (okp or okm) and ftag == "FRW":
                    for a2 in range(n):
                        if any(iszero(REP[a2][x]
                                     - sp.simplify(F['RicL'][(a2, x)]))
                               not in (True, "num") for x in range(n)):"""
assert s.count(old7) == 1, "b1 diag"
s = s.replace(old7, new7)

io.open(P, "w", newline="\n").write(s)
print("patched OK")
