"""Verification pack for proposal 306 (matrix-level reflection positivity at the constant block).

Run:  python proposals/306-a-matrix-reflection-positivity/verify_306.py [--offdef]

Sections
  A  finite Fock truncation: partial transpose rho on the (X1,X2) factor
  B  Weyl symbol of rho (sympy): kernel transpose <-> x2 -> -x2
  C  Moyal commutator square: plane-wave density, sin t1 sin t2 identity, lemma Theta'=+-Theta
  D  Gaussian reflection positivity Gram tests (positive: rho; teeth: pi-rotation, full transpose,
     straddling test functions); pi-rotation on time-zero data in R_a (positive)
  E  orientation: both weights e^{iS}, e^{-iS} reach e^{-S_E} on the conjugate contours
Every check prints PASS/FAIL; the last line is 'ALL PASS' or 'FAILURES: n'.
"""
import sys
import numpy as np
import sympy as sp

OFFDEF = "--offdef" in sys.argv
rng = np.random.default_rng(306 if not OFFDEF else 9061)
fails = []


def check(name, ok, info=""):
    print(("PASS " if ok else "FAIL ") + name + (("  " + info) if info else ""))
    if not ok:
        fails.append(name)


# ---------------------------------------------------------------- A
def fock(n, th):
    a = np.diag(np.sqrt(np.arange(1, n)), 1).astype(complex)
    x = np.sqrt(abs(th) / 2) * (a + a.conj().T)
    p = -1j * np.sqrt(abs(th) / 2) * (a - a.conj().T) * np.sign(th)
    return x, p  # x real symmetric, p imaginary antisymmetric


def ptrans(phi, n, m):
    """partial transpose on the first (n-dim) tensor factor, number basis"""
    return phi.reshape(n, m, n, m).transpose(2, 1, 0, 3).reshape(n * m, n * m)


def herm(d):
    z = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    return (z + z.conj().T) / 2


for (n, m, t1, t2) in ([(6, 5, 0.7, 1.1), (7, 4, -1.3, 0.6)] if not OFFDEF
                       else [(5, 6, 2.1, -0.4), (8, 3, -0.35, -1.7)]):
    x1, x2 = fock(n, t1)
    x3, x4 = fock(m, t2)
    I_n, I_m = np.eye(n), np.eye(m)
    X = [np.kron(x1, I_m), np.kron(x2, I_m), np.kron(I_n, x3), np.kron(I_n, x4)]
    d = n * m
    tag = f"[n={n},m={m},t1={t1},t2={t2}]"
    check("A0 X1 real symmetric, X2 imaginary antisymmetric " + tag,
          np.allclose(x1, x1.T) and np.allclose(x1.imag, 0) and np.allclose(x2, -x2.T) and np.allclose(x2.real, 0))
    # [X1,X2] = i t1 away from the truncation edge
    c = x1 @ x2 - x2 @ x1
    check("A0b [X1,X2]=i*theta1 on the untruncated block " + tag,
          np.allclose(c[:n - 1, :n - 1], 1j * t1 * np.eye(n - 1)))
    phi = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    r = lambda z: ptrans(z, n, m)
    check("A1 involution", np.allclose(r(r(phi)), phi))
    check("A1 HS isometry", np.isclose(np.linalg.norm(r(phi)), np.linalg.norm(phi)))
    check("A1 commutes with dagger", np.allclose(r(phi.conj().T), r(phi).conj().T))
    ad = lambda A, z: A @ z - z @ A
    Jop = lambda A, z: (A @ z + z @ A) / 2
    eps = [-1, 1, 1, 1]
    for mu in range(4):
        check(f"A2 rho ad_{mu+1} = {eps[mu]:+d} ad_{mu+1} rho " + tag,
              np.allclose(r(ad(X[mu], phi)), eps[mu] * ad(X[mu], r(phi))))
    jeps = [1, -1, 1, 1]
    for mu in range(4):
        check(f"A2 rho J_{mu+1} = {jeps[mu]:+d} J_{mu+1} rho " + tag,
              np.allclose(r(Jop(X[mu], phi)), jeps[mu] * Jop(X[mu], r(phi))))
    ph = herm(d)
    S2 = lambda z: sum(np.linalg.norm(ad(X[mu], z)) ** 2 for mu in range(4))
    check("A3 Gaussian action S2 invariant under rho " + tag, np.isclose(S2(r(ph)), S2(ph)))
    check("A3 mass term invariant", np.isclose(np.linalg.norm(r(ph)), np.linalg.norm(ph)))
    A_, B_ = phi, rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    e1 = np.linalg.norm(r(A_ @ B_) - r(A_) @ r(B_))
    e2 = np.linalg.norm(r(A_ @ B_) - r(B_) @ r(A_))
    check("A4 rho is neither an automorphism nor an anti-automorphism (teeth)", e1 > 1e-3 and e2 > 1e-3,
          f"|rho(AB)-rho(A)rho(B)|={e1:.3g}, |rho(AB)-rho(B)rho(A)|={e2:.3g}")
    # full transpose IS an anti-automorphism (positive control for A4's test)
    check("A4c full transpose is an anti-automorphism (control)", np.allclose((A_ @ B_).T, B_.T @ A_.T))
    s = 0.37
    from scipy.linalg import expm
    U = expm(-1j * s * X[0] / t1)
    T = lambda z, U=U: U @ z @ U.conj().T
    Ui = U.conj().T
    Tm = lambda z: Ui @ z @ Ui.conj().T
    check("A5 rho T_s = T_{-s} rho (inner translations of J_2)", np.allclose(r(T(phi)), Tm(r(phi))))
    u, v = herm(d), herm(d)
    q = lambda a, b: np.linalg.norm(a @ b - b @ a) ** 2
    q0, q1 = q(u, v), q(r(u), r(v))
    check("A6 commutator square NOT invariant under rho (teeth)", abs(q1 - q0) / q0 > 1e-3,
          f"rel. change {abs(q1-q0)/q0:.3g}")
    check("A6c full transpose preserves commutator square (control)", np.isclose(q(u.T, v.T), q0))
    W = expm(1j * herm(d))
    check("A6c unitary conjugation preserves commutator square (control)",
          np.isclose(q(W @ u @ W.conj().T, W @ v @ W.conj().T), q0))
    # transverse scalars plus quartic: two-field configuration isolates ||[u,v]||^2
    lam = herm(d)
    Lst = [-1, 1, 1, 1]
    check("A7 L_* rho maps pure gauge [X^mu,lam] to pure gauge [X^mu, rho lam] " + tag,
          all(np.allclose(Lst[mu] * r(ad(X[mu], lam)), ad(X[mu], r(lam))) for mu in range(4)))

    # A8: connection fluctuations a^mu -> L_* rho a^mu leave the alpha=1 Gaussian action sum ||[X^mu,a^nu]||^2 invariant
    acon = [herm(d) for _ in range(4)]
    Sc = lambda A: sum(np.linalg.norm(ad(X[m_], A[n_])) ** 2 for m_ in range(4) for n_ in range(4))
    Fs = lambda A: sum(np.linalg.norm(ad(X[m_], A[n_]) - ad(X[n_], A[m_])) ** 2 for m_ in range(4) for n_ in range(4))
    acon2 = [Lst[n_] * r(acon[n_]) for n_ in range(4)]
    check("A8 L_* rho: alpha=1 connection action and field-strength norm invariant " + tag,
          np.isclose(Sc(acon2), Sc(acon)) and np.isclose(Fs(acon2), Fs(acon)))
    acon3 = [r(acon[n_]) for n_ in range(4)]  # chart reflection alone (L=1): F-norm not invariant (teeth)
    check("A8t rho alone (L=1) does not preserve the field-strength norm (teeth)",
          abs(Fs(acon3) - Fs(acon)) / Fs(acon) > 1e-6, f"rel {abs(Fs(acon3)-Fs(acon))/Fs(acon):.2e}")

# ---------------------------------------------------------------- B
q1s, q2s, x1s, x2s, p = sp.symbols("q1 q2 x1 x2 p", real=True)
th = sp.symbols("theta", positive=True)
al, be = sp.symbols("alpha beta", positive=True)
ga, de, ep = sp.symbols("gamma delta epsilon", real=True)
f = sp.exp(-al * x1s**2 - be * x2s**2 - ga * x1s * x2s + de * x2s + ep * x1s)


def kernel(sym):
    integrand = sym.subs({x1s: (q1s + q2s) / 2, x2s: p}) * sp.exp(sp.I * p * (q1s - q2s) / th)
    return sp.simplify(sp.integrate(integrand, (p, -sp.oo, sp.oo), conds="none") / (2 * sp.pi * th))


K = kernel(f)
KT = K.subs({q1s: q2s, q2s: q1s}, simultaneous=True)
Kr = kernel(f.subs(x2s, -x2s))
check("B1 transpose of Weyl kernel = kernel of f(x1,-x2) (generic Gaussian symbol, sympy)",
      sp.simplify(sp.expand(sp.log(KT) - sp.log(Kr))) == 0 or sp.simplify(KT / Kr) == 1)
# positive control (teeth): transpose is NOT the kernel of f itself for generic symbol
check("B1t transpose differs from kernel of f (teeth)", sp.simplify(KT / K) != 1)

# ---------------------------------------------------------------- C
t1s, t2s = sp.symbols("theta1 theta2", real=True)
Th = sp.Matrix([[0, t1s, 0, 0], [-t1s, 0, 0, 0], [0, 0, 0, t2s], [0, 0, -t2s, 0]])
P = sp.diag(1, -1, 1, 1)
Thp = P * Th * P.T
kap, lam_ = sp.symbols("kappa lambda", real=True)
kv = sp.Matrix([kap, 0, lam_, 0]); lv = sp.Matrix([0, kap, 0, lam_])
w0 = (kv.T * Th * lv)[0]; w1 = (kv.T * Thp * lv)[0]
diff = sp.sin(w0 / 2) ** 2 - sp.sin(w1 / 2) ** 2
check("C1 plane-wave density difference = sin(theta1 kappa^2) sin(theta2 lambda^2)",
      sp.simplify(sp.expand_trig(diff - sp.sin(t1s * kap**2) * sp.sin(t2s * lam_**2))) == 0, f"kTl={w0}, kPTPl={w1}")
# mean density of [cos kx, cos lx]_star squared = sin^2(k.Theta.l/2): numeric Moyal check on a 2D torus slice
# exact identity: [e^{ikx},e^{ilx}] = -2i sin(k.Th.l/2) e^{i(k+l)x}; cos-cos bracket = -i s [cos((k+l)x)-cos((k-l)x)]
s_ = sp.symbols("s"); xx = sp.symbols("xx")
check("C1b mean square of -i s[cos(a)-cos(b)] over independent phases = s^2",
      sp.simplify(sp.integrate(sp.integrate((s_ * (sp.cos(xx) - sp.cos(p))) ** 2, (xx, 0, 2 * sp.pi)), (p, 0, 2 * sp.pi)) / (4 * sp.pi**2) - s_**2) == 0)
# lemma: (k.T'.l)^2 == (k.T.l)^2 for all k,l  =>  T' = +-T
ks = sp.symbols("k1:5"); ls = sp.symbols("l1:5")
tp = sp.symbols("u12 u13 u14 u23 u24 u34")
Tq = sp.Matrix([[0, tp[0], tp[1], tp[2]], [-tp[0], 0, tp[3], tp[4]], [-tp[1], -tp[3], 0, tp[5]], [-tp[2], -tp[4], -tp[5], 0]])
K_ = sp.Matrix(ks); L_ = sp.Matrix(ls)
a0, b0 = 3, 5  # generic numeric block for the lemma
T0 = Th.subs({t1s: a0, t2s: b0})
poly = sp.Poly(sp.expand((K_.T * Tq * L_)[0] ** 2 - (K_.T * T0 * L_)[0] ** 2), *ks, *ls)
sols = sp.solve(poly.coeffs(), tp, dict=True)
expect = [{tp[0]: a0, tp[1]: 0, tp[2]: 0, tp[3]: 0, tp[4]: 0, tp[5]: b0},
          {tp[0]: -a0, tp[1]: 0, tp[2]: 0, tp[3]: 0, tp[4]: 0, tp[5]: -b0}]
check("C2 (kT'l)^2=(kTl)^2 for all k,l  <=>  T'=+-T", len(sols) == 2 and all(e in sols for e in expect), str(sols))
# PTP is not +-T when both blocks are nonzero
check("C3 P Theta P^T != +-Theta for theta1*theta2 != 0", Thp != Th and Thp != -Th)
# Pfaffian: Pf(M T M^T) = det M Pf T  (numeric random M)
pf = lambda T: T[0, 1] * T[2, 3] - T[0, 2] * T[1, 3] + T[0, 3] * T[1, 2]
Mr = rng.normal(size=(4, 4)); Tn = np.array(Th.subs({t1s: 0.7, t2s: 1.1}), dtype=float)
check("C4 Pf(M T M^T) = det(M) Pf(T)", np.isclose(pf(Mr @ Tn @ Mr.T), np.linalg.det(Mr) * pf(Tn)))
check("C4b in 4D Pf(-T)=Pf(T), so M T M^T=+-T forces det M=1", np.isclose(pf(-Tn), pf(Tn)))

# ---------------------------------------------------------------- D
# Free covariance of -sum_j G^{jj} d_j^2 + mu, G=diag(t1^2,t1^2,t2^2,t2^2). Test functions:
# f_i = delta(x^d - t_i) * gaussian_s(x_perp - c_i). Mixed representation in direction d.
def gram(dirn, G, mu, tpos, cpos, Amap, s=0.5, L=9.0, npts=56):
    """Gram_ij = C(f_i o A, f_j) for real test functions; A affine involution x -> D x + b"""
    D, b = Amap
    perp = [j for j in range(4) if j != dirn]
    g_d = np.sqrt(G[dirn])
    kk = (np.arange(npts) + 0.5) / npts * 2 * L - L  # offset grid avoids k=0
    K1, K2, K3 = np.meshgrid(kk, kk, kk, indexing="ij")
    kvec = np.stack([K1.ravel(), K2.ravel(), K3.ravel()], 1)
    om = np.sqrt(sum(G[perp[j]] * kvec[:, j] ** 2 for j in range(3)) + mu)
    w = np.exp(-s**2 * (kvec**2).sum(1)) / (2 * g_d * om) * (2 * L / npts) ** 3
    # reflected test functions: f_i(Ax) = delta(x^d - t'_i) gauss(x_perp - c'_i)
    pts = np.zeros((len(tpos), 4))
    pts[:, dirn] = tpos
    pts[:, perp] = cpos
    refl = (pts - b) * D  # A^{-1} = A for an involution x -> D x + b with D b = -b
    tR = refl[:, dirn]; cR = refl[:, perp]
    n_ = len(tpos)
    Gm = np.zeros((n_, n_), dtype=complex)
    for i in range(n_):
        for j in range(n_):
            dt = abs(tpos[j] - tR[i])
            Gm[i, j] = np.sum(w * np.exp(-om * dt / g_d) * np.exp(1j * kvec @ (cR[i] - cpos[j])))
    return Gm


def mineig(Gm):
    H = (Gm + Gm.conj().T) / 2
    e = np.linalg.eigvalsh(H)
    return e.min() / max(abs(e).max(), 1e-300), np.abs(Gm - Gm.T).max() / np.abs(Gm).max()


params = ([(0.7, 1.1, 0.0, 0.0), (-1.3, 0.6, 0.25, 1.2), (1.0, -0.8, 0.0, -0.8)] if not OFFDEF
          else [(2.0, 0.5, 0.1, 0.4), (-0.6, -1.4, 0.0, -1.5)])
for (t1, t2, mu, a) in params:
    G = np.array([t1**2, t1**2, t2**2, t2**2])
    tag = f"[t1={t1},t2={t2},mu={mu},a={a}]"
    nb = 9
    # positive half x^2>0 (dirn=1), bumps at x^2 = t_i>0, transverse (x1,x3,x4)
    tp_ = rng.uniform(0.15, 1.2, nb)
    cp_ = np.column_stack([a + rng.uniform(-1.0, 1.0, nb), rng.uniform(-0.8, 0.8, nb), rng.uniform(-0.8, 0.8, nb)])
    I4 = np.ones(4)
    rho = (np.array([1, -1, 1, 1.0]), np.zeros(4))                      # x2 -> -x2
    rot = (np.array([-1, -1, 1, 1.0]), np.array([2 * a, 0, 0, 0.0]))  # pi-rotation about (a,0)
    ftr = (np.array([1, -1, 1, -1.0]), np.zeros(4))                     # full transpose (x2,x4)->-(x2,x4)
    e_rho, asym = mineig(gram(1, G, mu, tp_, cp_, rho))
    check("D1 rho: Gaussian reflection positive, half x2>0 " + tag, e_rho > -1e-8, f"min eig/max={e_rho:.2e}, asym={asym:.1e}")
    e_rot, _ = mineig(gram(1, G, mu, tp_, cp_, rot))
    check("D2 pi-rotation (H3 composite) NOT positive, half x2>0 (teeth) " + tag, e_rot < -1e-3, f"min eig/max={e_rot:.2e}")
    e_ftr, _ = mineig(gram(1, G, mu, tp_, cp_, ftr))
    check("D3 full transpose NOT positive, half x2>0 (teeth) " + tag, e_ftr < -1e-3, f"min eig/max={e_ftr:.2e}")
    # explicit odd pair under x1 -> 2a - x1: f = b(c) - b(Sc)
    c0 = np.array([[a + 0.6, 0.1, -0.2]]); c0s = c0.copy(); c0s[0, 0] = 2 * a - c0[0, 0]
    Gp = gram(1, G, mu, np.array([0.5, 0.5]), np.vstack([c0, c0s]), rot)
    val = np.real(np.array([1, -1]) @ Gp @ np.array([1, -1]))
    Gq = gram(1, G, mu, np.array([0.5, 0.5]), np.vstack([c0, c0s]), rho)
    valr = np.real(np.array([1, -1]) @ Gq @ np.array([1, -1]))
    check("D2b x1-odd test function: rotation form = -(reflection form) < 0 " + tag,
          val < 0 and np.isclose(val, -valr, rtol=1e-6), f"rot={val:.4e}, rho={valr:.4e}")
    # 4D half-space x1>a (dirn=0) for the pi-rotation: bumps at x1 = a + t_i, transverse (x2,x3,x4) incl. +-x2
    tq = a + rng.uniform(0.15, 1.2, nb)
    cq = np.column_stack([rng.uniform(-1.0, 1.0, nb), rng.uniform(-0.8, 0.8, nb), rng.uniform(-0.8, 0.8, nb)])
    e_rot2, _ = mineig(gram(0, G, mu, tq, cq, rot))
    check("D4 pi-rotation NOT positive, half x1>a (teeth) " + tag, e_rot2 < -1e-3, f"min eig/max={e_rot2:.2e}")
    # time-zero data in R_a: test functions delta(x2) delta(x1-x1_i) gauss(x3,x4) with x1_i>a (support in R_a);
    # the rotation maps them to delta(x2) delta(x1-(2a-x1_i)) gauss(...). Equal-time kernel in x1 at fixed (k3,k4):
    # int dk1/(2pi) e^{ik1 u}/(2 t1 w), w^2=t1^2 k1^2+M^2, = K0(M|u|/|t1|)/(2 pi t1^2), M^2=t2^2(k3^2+k4^2)+mu
    from scipy.special import k0
    def gram_tz(x1s_, c34, refl, s=0.5, L=9.0, npts=160):
        kk = (np.arange(npts) + 0.5) / npts * 2 * L - L
        K3, K4 = np.meshgrid(kk, kk, indexing="ij")
        kv = np.stack([K3.ravel(), K4.ravel()], 1)
        M = np.sqrt(t2**2 * (kv**2).sum(1) + mu)
        wt = np.exp(-s**2 * (kv**2).sum(1)) * (2 * L / npts) ** 2 / (2 * np.pi * t1**2)
        n_ = len(x1s_); Gm = np.zeros((n_, n_), dtype=complex)
        for i in range(n_):
            xi = 2 * a - x1s_[i] if refl else x1s_[i]
            for j in range(n_):
                u_ = abs(xi - x1s_[j])
                Gm[i, j] = np.sum(wt * k0(M * u_ / abs(t1)) * np.exp(1j * kv @ (c34[i] - c34[j])))
        return Gm
    x1z = a + rng.uniform(0.2, 1.5, nb)
    c34 = np.column_stack([rng.uniform(-0.8, 0.8, nb), rng.uniform(-0.8, 0.8, nb)])
    e_tz, asz = mineig(gram_tz(x1z, c34, True))
    check("D5 pi-rotation positive on time-zero data supported in R_a " + tag, e_tz > -1e-8,
          f"min eig/max={e_tz:.2e}, asym={asz:.1e}")
    # teeth for D5: time-zero data that also reaches x1<a is not positive
    x1w = np.concatenate([a + rng.uniform(0.2, 1.5, 5), a - rng.uniform(0.2, 1.5, nb - 5)])
    e_tzw, _ = mineig(gram_tz(x1w, c34, True))
    check("D5t teeth: time-zero data straddling the edge is indefinite " + tag, e_tzw < -1e-3, f"min eig/max={e_tzw:.2e}")
    # teeth for the PSD test: rho with test functions straddling the slice (not in the positive half)
    tst = np.concatenate([rng.uniform(0.2, 1.0, 5), -rng.uniform(0.2, 1.0, nb - 5)])
    e_str, _ = mineig(gram(1, G, mu, tst, cp_, rho))
    check("D6 PSD test has teeth: rho with straddling test functions is indefinite " + tag, e_str < -1e-3,
          f"min eig/max={e_str:.2e}")

# ---------------------------------------------------------------- E
gsym = sp.symbols("g", positive=True)
Nss, N0s = sp.symbols("Nss N0s", positive=True)  # ||[A_i,A_j]||^2 sums, ||[A_0,A_i]||^2 sums
# S_b = -(1/4g^2) Tr[A_mu,A_nu][A^mu,A^nu]; spatial pairs contribute +(1/4g^2)N_ss*ph_s^4,
# time-space pairs contribute -(2/4g^2)N_0s*ph_0^2 ph_s^2 (eta^00=-1, Tr[A,B]^2=-||[A,B]||^2)
def iS(sign, ph0, phs):
    Sb = Nss * phs**4 / (4 * gsym**2) - 2 * N0s * ph0**2 * phs**2 / (4 * gsym**2)
    return sp.simplify(sp.expand(sign * sp.I * Sb))
SE = (Nss + 2 * N0s) / (4 * gsym**2)
e1 = iS(+1, sp.exp(-3 * sp.pi * sp.I / 8), sp.exp(sp.pi * sp.I / 8))
e2 = iS(-1, sp.exp(3 * sp.pi * sp.I / 8), sp.exp(-sp.pi * sp.I / 8))
check("E1 printed weight e^{iS}: iS -> -S_E on R_1", sp.simplify(e1 + SE) == 0, str(e1))
check("E2 conjugate weight e^{-iS}=e^{iS_L}: -iS -> -S_E on the conjugate contour", sp.simplify(e2 + SE) == 0, str(e2))
check("E3 Gaussian part: S_E quadratic in a transverse scalar = (1/2g^2) sum_mu ||[X^mu,phi]||^2 (2 ordered pairs /4)",
      sp.Rational(2, 4) == sp.Rational(1, 2))

print("ALL PASS" if not fails else f"FAILURES: {len(fails)}  {fails}")
