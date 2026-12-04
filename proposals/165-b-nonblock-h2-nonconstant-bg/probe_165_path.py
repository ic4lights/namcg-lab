# probe_165_path.py -- two honesty checks for the block path used in item 165:
# (P1) is Theta(t) Poisson at t != 0? (Schouten component N_134 to first order)
# (P2) is sqrt(G_Sigma) tr E exactly t-invariant at Sigma when F is constant?
# Standalone (no import of verify_165_r1 to avoid re-running it).
import sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import sympy as sp

XS = sp.symbols("x1 x2 x3 x4", real=True)
x1, x2, x3, x4 = XS
t = sp.symbols("t", real=True)
r2 = x1 ** 2 + x2 ** 2
F = sp.Function("F")(r2)
B = sp.Function("B")(x3, x4)
Q = sp.Function("Q")(r2)
ft = F * (1 + t * Q)
bt = B * (1 - t * Q)


def blocks(f, bb):
    w = sp.zeros(4, 4)
    w[0, 1], w[1, 0] = -f, f
    w[2, 3], w[3, 2] = -bb, bb
    return w, w.inv()


def nij_comp(th, a, b, c):
    N = sp.Integer(0)
    for p_, q_, r_ in ((a, b, c), (b, c, a), (c, a, b)):
        for m in range(4):
            N += th[p_, m] * sp.diff(th[q_, r_], XS[m])
    return sp.simplify(N)


# ---- P1 Poisson-ness of Theta(t)
wt, tht = blocks(ft, bt)
N134 = nij_comp(tht, 0, 2, 3)
N134_1 = sp.simplify(sp.diff(N134, t).subs(t, 0))
print("P1 N_134(Theta(t)) first-order coefficient (expect nonzero for Q' != 0):")
sp.pprint(sp.factor(N134_1))
nzP1 = sp.simplify(N134_1.rewrite(sp.sin)) != 0
print("P1 nonzero at generic profiles:", nzP1)
N134_constQ = sp.simplify(N134.subs(Q, sp.Symbol("q")))
print("P1 with Q=const:", N134_constQ, "(expect 0)")
N134_t0 = nij_comp(blocks(F, B)[1], 0, 2, 3)
print("P1 background t=0 Schouten:", sp.simplify(N134_t0), "(expect 0)")

# ---- P2 exact t-invariance at Sigma for constant F
def metric(f, bb):
    G = sp.zeros(4, 4)
    G[0, 0] = G[1, 1] = f ** 2
    G[2, 2] = G[3, 3] = bb ** 2
    return G


def boxG(g, phi, sqG):
    gi = g.inv()
    s = sp.Integer(0)
    for mu in range(4):
        for nu in range(4):
            s += sp.diff(sqG * gi[mu, nu] * sp.diff(phi, XS[nu]), XS[mu])
    return sp.simplify(s / sqG)


def normsq(g, phi):
    gi = g.inv()
    return sp.simplify(sum(gi[mu, nu] * sp.diff(phi, XS[mu]) * sp.diff(phi, XS[nu])
                            for mu in range(4) for nu in range(4)))


def Bmat(f, bb):
    w, th = blocks(f, bb)
    out = []
    for sig in range(4):
        M = sp.zeros(4, 4)
        for mu in range(4):
            for nu in range(4):
                e = sp.Integer(0)
                for rr in range(4):
                    e += th[rr, sig] * sp.diff(w[mu, nu], XS[rr])
                M[mu, nu] = sp.simplify(e)
        out.append(M)
    return out


def trEv(f, bb):
    G = metric(f, bb)
    rho = f * bb
    ln = sp.log(f) + sp.log(bb)
    Bs = Bmat(f, bb)
    gi = G.inv()
    trBB = sp.simplify(sum(gi[s, q] * (Bs[s] * Bs[q]).trace() for s in range(4) for q in range(4)))
    return sp.simplify(-2 * boxG(G, ln, rho ** 2) + normsq(G, ln) + trBB)


Fc = sp.Symbol("Fc", positive=True)
Jt_fc = sp.simplify(bt ** 2 * trEv(Fc * (1 + t * Q), bt))
Jt_fc_s = sp.simplify(Jt_fc.subs({x1: 0, x2: 0}))
diff_t = sp.simplify(sp.diff(Jt_fc_s, t))
print("P2 d/dt [sqrt(G_S) tr E] at Sigma, F const, t kept symbolic:")
sp.pprint(diff_t)
print("P2 exactly t-invariant (expect True):", diff_t == 0)
