# probe_ricci.py -- is the scripts' ric_scalar the true Ricci scalar?
# (a) block-product metrics: trusted product formula R = R2(A) + R2(C)
# (b) generic 2D metric: trusted 2D formula R = -2/Omega^2 * Delta ln Omega
import sympy as sp
import mpmath as mp

mp.mp.dps = 40
XS = sp.symbols("x1 x2 x3 x4", real=True)
x1, x2, x3, x4 = XS
r2 = x1 ** 2 + x2 ** 2


def metric(f, bb):
    G = sp.zeros(4, 4)
    G[0, 0] = G[1, 1] = f ** 2
    G[2, 2] = G[3, 3] = bb ** 2
    return G


def chris(g, sm=sp.simplify):
    gi = g.inv()
    c = [[[sp.Integer(0)] * 4 for _ in range(4)] for _ in range(4)]
    for k in range(4):
        for i in range(4):
            for j in range(4):
                s = sp.Integer(0)
                for l in range(4):
                    s += gi[i, l] * sp.Rational(1, 2) * (
                        sp.diff(g[l, j], XS[k]) + sp.diff(g[l, k], XS[j]) - sp.diff(g[j, k], XS[l]))
                c[k][i][j] = sm(s)
    return c


def ricci(g, c=None, sm=sp.simplify):
    if c is None:
        c = chris(g, sm=sm)
    Ric = sp.zeros(4, 4)
    for k in range(4):
        for j in range(4):
            s = sp.Integer(0)
            for i in range(4):
                s += sp.diff(c[i][k][j], XS[i]) - sp.diff(c[i][i][j], XS[k])
                for l in range(4):
                    s += c[i][k][j] * c[l][i][l] - c[l][k][j] * c[i][i][l]
            Ric[k, j] = sm(s)
    return Ric, c


def ric_scalar(g, sm=sp.simplify):
    Ric, c = ricci(g, sm=sm)
    gi = g.inv()
    return sm(sum(gi[k, j] * Ric[k, j] for k in range(4) for j in range(4)))


def ricci_correct(g, sm=sp.simplify):
    """R_{kj} = d_i G^i_{kj} - d_j G^i_{ki} + G^i_{kj} G^l_{li} - G^l_{kj} G^i_{li},
    c[a][b][c] = G^b_{ca} (a = derivative slot)."""
    c = chris(g, sm=sm)
    Ric = sp.zeros(4, 4)
    for k in range(4):
        for j in range(4):
            s = sp.Integer(0)
            for i in range(4):
                s += sp.diff(c[j][i][k], XS[i]) - sp.diff(c[j][i][i], XS[k])
                for l in range(4):
                    s += c[j][i][k] * c[l][l][i] - c[i][l][k] * c[l][i][j]
            Ric[k, j] = sm(s)
    return Ric, c


def ric_scalar_correct(g, sm=sp.simplify):
    Ric, c = ricci_correct(g, sm=sm)
    gi = g.inv()
    return sm(sum(gi[k, j] * Ric[k, j] for k in range(4) for j in range(4)))


Fex = sp.exp(r2 / 7) + r2 ** 3 / 50 + sp.sin(r2) / 9
Bex = 1 + sp.cos(x3) / 3 + sp.cos(2 * x4) / 5
pts = [(0.71, 1.13, 0.37, 1.91), (-1.21, 0.53, 2.37, 0.13)]

# (a) product metric: trusted R = R2(f^2 delta2) + R2(b^2 delta4)
print("== (a) block-product metric G == (test scripts' ric_scalar)")
# r2: RAW mode + NUMERIC comparison at points. Any symbolic simplify/expand of the
# second-derivative trig-exponential scalar stalled (>8 min CPU in both modes; the
# slot-contraction bug being validated is mode-independent, and the two-way numeric
# discrimination -- O(1) for the buggy slots, ~machine zero for the corrected ones
# at 40 digits -- is what this validator has to establish).
RAW = lambda e: e
RG_script = ric_scalar(metric(Fex, Bex), sm=RAW)
RG_corr = ric_scalar_correct(metric(Fex, Bex), sm=RAW)
ln_f = sp.log(Fex)
ln_b = sp.log(Bex)
R2f = -2 / Fex ** 2 * (sp.diff(ln_f, x1, 2) + sp.diff(ln_f, x2, 2))
R2b = -2 / Bex ** 2 * (sp.diff(ln_b, x3, 2) + sp.diff(ln_b, x4, 2))
RG_trusted = R2f + R2b
d1 = sp.lambdify(list(XS), RG_script - RG_trusted, "mpmath")
d2 = sp.lambdify(list(XS), RG_corr - RG_trusted, "mpmath")
rv1 = [abs(d1(*p)) for p in pts]
rv2 = [abs(d2(*p)) for p in pts]
for p, a, b in zip(pts, rv1, rv2):
    print("  at", p, " script-trusted = %.3e   corrected-trusted = %.3e"
          % (float(a), float(b)))
ok_a = max(rv1) > 1e-2 and max(rv2) < 1e-12
print("  (a) discriminates: buggy max %.3e (> 1e-2), corrected max %.3e (< 1e-12)"
      % (float(max(rv1)), float(max(rv2))))

# (b) generic 2D metric on (x1,x2): A = Omega^2 * generic symmetric 2x2
print("== (b) generic 2D block: is the 2D trusted formula even valid off conformally-flat? ==")
A = sp.zeros(2, 2)
A[0, 0] = 1 + sp.sin(x1) / 10 + r2 / 5
A[1, 1] = 2 + sp.cos(x2) / 8
A[0, 1] = A[1, 0] = x1 * x2 / 9
Om = sp.sqrt(sp.sqrt(sp.det(A)))  # Omega with Omega^4 = det A, Omega^2 delta not iso to A
# proper 2D scalar: R = g^{ij}R_ij (2D chris) vs conformal formula only for A=Omega^2 delta
gA = A


def chris2(g, cs, sm=sp.simplify):
    gi = g.inv()
    c = [[[sp.Integer(0)] * 2 for _ in range(2)] for _ in range(2)]
    for k in range(2):
        for i in range(2):
            for j in range(2):
                s = sp.Integer(0)
                for l in range(2):
                    s += gi[i, l] * sp.Rational(1, 2) * (
                        sp.diff(g[l, j], cs[k]) + sp.diff(g[l, k], cs[j]) - sp.diff(g[j, k], cs[l]))
                c[k][i][j] = sm(s)
    return c


def ricci2_correct(g, cs, sm=sp.simplify):
    c = chris2(g, cs, sm=sm)
    Ric = sp.zeros(2, 2)
    for k in range(2):
        for j in range(2):
            s = sp.Integer(0)
            for i in range(2):
                s += sp.diff(c[j][i][k], cs[i]) - sp.diff(c[j][i][i], cs[k])
                for l in range(2):
                    s += c[j][i][k] * c[l][l][i] - c[i][l][k] * c[l][i][j]
            Ric[k, j] = sm(s)
    return Ric


cs = (x1, x2)
RgA = ricci2_correct(gA, cs, sm=RAW)
gi = gA.inv()
# conformal-formula value if we (WRONGLY) assumed A = Omega^2 delta with Omega^2 = sqrt(det A)
Om2 = sp.sqrt(sp.det(A))
RAW = lambda e: e
R_gA = sum(gi[k, j] * RgA[k, j] for k in range(2) for j in range(2))
R_conf = -2 / Om2 * (sp.diff(sp.log(Om2), x1, 2) + sp.diff(sp.log(Om2), x2, 2))
fc1 = sp.lambdify([x1, x2], R_gA - R_conf, "mpmath")
diffs = [abs(fc1(*q)) for q in [(0.4, 0.9), (-1.1, 0.3), (1.7, -0.6)]]
print("  generic (non-diagonal) 2D: correct R and wrong conformal surrogate differ?"
      " min |diff| = %.3e (> 1e-2 expected: %s)"
      % (float(min(diffs)), min(diffs) > 1e-2))
# conformally flat diagonal check: A2 = w^2 * delta, trusted formula must match correct R
w = 1 + Fex.rewrite(sp.exp)  # any 2D function of (x1,x2)
W = sp.exp(r2 / 5) + sp.cos(x1 * x2) / 11
A2 = sp.zeros(2, 2)
A2[0, 0] = A2[1, 1] = W ** 2
R2c = ricci2_correct(A2, cs, sm=RAW)
gi2 = A2.inv()
R_A2 = sum(gi2[k, j] * R2c[k, j] for k in range(2) for j in range(2))
R_W = -2 / W ** 2 * (sp.diff(sp.log(W), x1, 2) + sp.diff(sp.log(W), x2, 2))
fc2 = sp.lambdify([x1, x2], R_A2 - R_W, "mpmath")
flat = [abs(fc2(*q)) for q in [(0.4, 0.9), (-1.1, 0.3), (1.7, -0.6)]]
# threshold 1e-12 (not 1e-25): the RAW (un-simplified) difference tree is evaluated
# at 40 digits with O(10^2) intermediate terms, so the flat-block residual is at the
# 1e-17 conditioning floor; a genuine slot/formula mismatch is O(1e-2)+ (the generic
# case above measures 2.4e-2), so 1e-12 still separates the two by 10 digits.
print("  conformally flat 2D block: correct 2D Ricci == trusted formula:"
      " max |diff| = %.3e (< 1e-12 expected: %s)"
      % (float(max(flat)), max(flat) < 1e-12))
ok_b = min(diffs) > 1e-2 and max(flat) < 1e-12
print("RICCIPROBE %s (discriminating checks: (a)=%s (b)=%s)"
      % ("OK" if (ok_a and ok_b) else "FAIL", ok_a, ok_b))
print("RICCIPROBE DONE")
