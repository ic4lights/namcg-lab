import io

P = "ghost_frame_match_132B.py"
s = io.open(P, "r").read()          # universal newlines -> \n

old_h = "def frame_data(xs, g, tet, cotet, eta):"
new_h = '''def xdeg(co, xs):
    """Total x-degree of a rational coefficient (numerator)."""
    co = sp.expand(co)
    if co == 0:
        return 0
    num = sp.expand(sp.together(co).as_numer_denom()[0])
    try:
        return sp.Poly(num, *xs).total_degree()
    except sp.PolynomialError:
        return 99


def frame_data(xs, g, tet, cotet, eta):'''
assert s.count(old_h) == 1, "helper anchor"
s = s.replace(old_h, new_h)

old_c = """            poly = sp.Poly(d, *atoms, domain='EX')
            for mono, co in zip(poly.monoms(), poly.coeffs()):
                if iszero(co) in (True, "num"):
                    continue
                Kdeg = sum(mono[n:n + nK])
                Qdeg = sum(mono[n + nK:]) if quad else 0
                if quad and Qdeg > 0 and Kdeg == 0:
                    if sinkq is not None:
                        sinkq.append((a, mono, co))
                else:
                    sinkm.append((a, mono, co))"""
new_c = """            poly = sp.Poly(d, *atoms, domain='EX')
            for mono, co in zip(poly.monoms(), poly.coeffs()):
                if iszero(co) in (True, "num"):
                    continue
                Kdeg = sum(mono[n:n + nK])
                Qdeg = sum(mono[n + nK:]) if quad else 0
                # Differential order: the Q atom IS the Hessian of f, the K
                # atom grad f, A atom f; a coefficient carrying x lowers the
                # operator order seen through the quadratic ansatz.
                xd = xdeg(co, F['xs'])
                if quad and Qdeg == 1 and Kdeg == 0 and xd == 0:
                    if sinkq is not None:
                        sinkq.append((a, mono, co, xd))
                else:
                    sinkm.append((a, mono, co, xd))"""
assert s.count(old_c) == 1, "class block"
s = s.replace(old_c, new_c)

old_i = "    ddfbad, lowbad, lowbad_plus = [], [], []"
new_i = "    ddfbad, lowbad, lowbad_plus = [], [], []"
assert s.count(old_i) == 1, "init"

old_b2 = """                if dd:
                    ddfok = False
                    rec("B2.ddfbad.%s(%d,%d,%d)" % (ftag, sT, sR, swap),
                        str([(a, co) for a, mono, co in dd[:2]]))"""
new_b2 = """                if dd:
                    ddfok = False
                    rec("B2.ddfbad.%s(%d,%d,%d)" % (ftag, sT, sR, swap),
                        str([(a, [i for i, v in enumerate(mono) if v],
                              co) for a, mono, co, xdv in dd[:3]]))"""
assert s.count(old_b2) == 1, "b2 rec"
s = s.replace(old_b2, new_b2)

s = s.replace("for a, mono, co in low[:8]:",
              "for a, mono, co, xdv in low[:8]:")

io.open(P, "w", newline="\n").write(s)
print("patched OK")
