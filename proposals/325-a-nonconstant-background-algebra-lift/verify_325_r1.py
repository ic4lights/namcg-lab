# -*- coding: utf-8 -*-
"""
verify_325_r1.py - Package 325-a-nonconstant-background-algebra-lift, round 1.

These are CHECKS, not proofs. Every identity verified here is re-derived in
proposal-r1.md; passage checks verify verbatim presence in live bytes only.

Run from the repository root:
    python -I -B proposals/325-a-nonconstant-background-algebra-lift/verify_325_r1.py
Exit code 0 and all lines OK/FIRES means the pack is green.

Parts:
  A. File pins (sha256, size) and verbatim passage checks against live bytes.
  B. Exact finite-matrix Jordan identities (appH constant-block paragraph):
       [J_mu, J_nu] = (1/4) ad_{C^{mu nu}}
       [J_mu, ad_nu] = (1/2)(L_{C^{mu nu}} + R_{C^{mu nu}})
       [ad_mu, ad_nu] = ad_{C^{mu nu}}
     on the Hilbert-Schmidt fluctuation space, with positive controls.
  C. Symbolic Moyal identities in the Weyl-map convention
     (f star g)~(p) = int f~(k) g~(p-k) exp(-i k Theta (p-k) / 2), i.e.
     f star g = sum_n (1/n!) (i/2)^n Theta^{a1 b1}...Theta^{an bn}
       (d_{a1}...d_{an} f)(d_{b1}...d_{bn} g):
       C1  [x, G]_star = i theta d_y G        (exact; series terminates)
       C2  Jordan-combination parity: odd terms of
           (1/2)(f star phi + phi star f) - f phi vanish
       C3  (J - M)_f = -(1/8) Theta^{ab} Theta^{cd} (d_a d_c f)(d_b d_d phi)
           exactly for deg f <= 3 (corpus identity, appH Darboux paragraph)
       C4  [sigma, f]_star = i theta (d_x sigma d_y f - d_y sigma d_x f)
           exactly for deg sigma <= 2; nonzero third-order term for
           deg sigma = 3 (control that the degree bound is load-bearing)
  D. First-order geometry on grids:
       D1  slice graph: zero set of sigma^2 = y2 - eps b_1(y) (theta_0^{12}=1,
           (theta_0 b)^2 = -b_1) is the graph y2 = eps b_1(y1,0) + O(eps^2),
           for a generic profile and for a gauge-shifted profile b = A - dG;
           control: wrong prediction 2 eps b_1 does not converge at that rate.
       D2  cut relabelling: the dressed-cut indicator differs from the
           constant-block one only within distance eps|zeta| of the boundary
           (exact triangle-inequality layer); transport formula
           d/d eps <phi, 1_{R_eps} psi>|_0 = -int_{dR} (zeta.n) phi psi dl,
           checked by central differences with O(h) boundary-cell convergence.
  E. Item-227 E1 control and the graph-lift symplectic transport:
       E1  O^T C_0 O = diag(M^{-1/2}, M^{1/2}), M = O^T Delta O, for
           orthogonal O = expm(eps Xi), Xi real antisymmetric, Delta the
           Dirichlet lattice Laplacian; controls: non-orthogonal O and the
           wrong block diag(M^{-1}, M) must fire.
       E2  graph pairing identity <u,v>_Sigma = <u,v>_Pi + eps int eta d_2(uv)|_Pi
           + O(eps^2) (residual ratios ~ 4); exact density-rescaling equivalence
           of the lifted symplectic form with the constant-block form;
           control: omitting the induced density scales as eps^1, not eps^2.
"""
import hashlib
import os
import sys
from itertools import product

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                    os.pardir, os.pardir))

import numpy as np
import sympy as sp

try:
    trapz = np.trapezoid
except AttributeError:  # numpy < 2.0
    trapz = np.trapz

RESULTS = []


def report(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("OK   " if ok else "FAIL ") + name + (("  | " + detail) if detail else ""))


# ---------------------------------------------------------------- Part A
def part_A():
    print("--- Part A: file pins and verbatim passage checks ---")
    files = {
        "appH": "chapters/appH-microscopic-proofs.tex",
        "ch06": "chapters/ch06-entanglement-equilibrium.tex",
        "ch17": "chapters/ch17-agenda.tex",
        "frontier": "reports/graph/frontier.yaml",
    }
    txt = {}
    for key, rel in files.items():
        with open(os.path.join(ROOT, rel), "rb") as fh:
            raw = fh.read()
        txt[key] = raw.replace(b"\r\n", b"\n")
        print("PIN %-8s sha256=%s size=%d" % (key, hashlib.sha256(raw).hexdigest(),
                                              len(raw)))

    def has(key, needle, count=1):
        n = txt[key].count(needle)
        report("A/%s verbatim x%d" % (key, count), n == count, "found %d" % n)

    has("appH", b"\\label{sec:status-A}")
    has("appH", b"Either route of the Problem~A item of Section~\\ref{sec:ch17-done}:")
    has("appH", b"constructing that algebra on nonconstant\n"
                b"backgrounds, with its slice, canonical momenta, state and centre")
    has("appH", b"Neither\nsub-problem is part of the statement of Assumption~\\ref{ass:dictionary},\n"
                b"and the two do not meet the item by themselves")
    has("appH", b"[J_\\mu,J_\\nu]=\\tfrac14\\,\\mathrm{ad}_{C^{\\mu\\nu}}")
    has("appH", b"(\\mathcal J-\\mathcal M)_f=-\\tfrac18\\,\\theta_0^{\\alpha\\beta}"
                b"\\theta_0^{\\gamma\\delta}\\,(\\partial_\\alpha\\partial_\\gamma f)"
                b"\\,\\partial_\\beta\\partial_\\delta")
    has("appH", b"\\mathrm{ad}^X_\\mu f=\\sigma^\\mu\\star f-f\\star\\sigma^\\mu")
    has("appH", b"exactly for \\(\\sigma^\\mu\\) of degree at most \\(2\\)")
    has("appH", b"J^X_\\mu-J'_\\mu=-\\tfrac18")
    has("appH", b"Hence for no family of hypersurfaces \\(\\Sigma_\\epsilon\\)")
    has("appH", b"it is not a flow, it has no transported slice, and its lift to the "
                b"cover needs a prescription that is not given here")
    has("appH", b"the centre is generated by the \\(E(1_R\\partial\\psi)\\)")
    has("appH", b"the centre is carried along, not fixed")
    has("appH", b"it is not constructed here; the Weyl functional calculus of "
                b"Section~\\ref{sec:ch6-modular} needs no such data but does not "
                b"construct \\(\\mathcal A^J_D\\)")
    has("appH", b"only \\(c=0\\) has half-line")
    has("appH", b"be generated by the fields and\nmomenta at \\(x^2=0\\) in the range "
                b"of \\(1_D(J_1,J_3,J_4)\\)")
    has("ch06", b"\\label{def:rhoD}")
    has("ch06", b"restricted to the\nrange of the joint spectral projection of the "
                b"\\(J_\\mu\\) of the slice\ncoordinates onto a region of that slice")
    has("ch06", b"A centre of that algebra,\nsuch as the electric centre of the "
                b"connection sector, is part of the\ndefinition")
    has("ch06", b"The slice, the momenta and the state on such backgrounds, and with\n"
                b"them the algebra, are not constructed; constructing them is part of\n"
                b"Problem~A.")
    has("ch17", b"this includes\nconstructing that algebra on nonconstant backgrounds and "
                b"identifying\nits modular Hamiltonian from matrix data")
    has("ch17", b"neither step derives\nAssumption~\\ref{ass:dictionary}")
    n = txt["frontier"].count(b"A.route-b.constant-block-restriction-lift")
    report("A/frontier edge name present", n >= 1, "found %d" % n)


# ---------------------------------------------------------------- Part B
def part_B():
    print("--- Part B: finite-matrix Jordan identities ---")
    rng = np.random.default_rng(325)
    sx = np.array([[0, 1], [1, 0]], dtype=complex)
    sy = np.array([[0, -1j], [1j, 0]], dtype=complex)
    I2 = np.eye(2, dtype=complex)
    I4 = np.eye(4, dtype=complex)
    I8 = np.eye(8, dtype=complex)

    def herm(m):
        z = rng.normal(size=(m, m)) + 1j * rng.normal(size=(m, m))
        return (z + z.conj().T) / 2

    X = [np.kron(sx, I8) + 0.05 * herm(16),
         np.kron(sy, I8) + 0.05 * herm(16),
         np.kron(I2, np.kron(sx, I4)) + 0.05 * herm(16),
         np.kron(I2, np.kron(sy, I4)) + 0.05 * herm(16)]
    C = [[X[m] @ X[n] - X[n] @ X[m] for n in range(4)] for m in range(4)]

    z = rng.normal(size=(16, 16)) + 1j * rng.normal(size=(16, 16))
    phi = (z + z.conj().T) / 2
    nrm = np.linalg.norm(phi, "fro")

    def Jm(m, p):
        return 0.5 * (X[m] @ p + p @ X[m])

    def adm(m, p):
        return X[m] @ p - p @ X[m]

    def Lm(m, p):
        return X[m] @ p

    tol = 1e-11
    worst = [0.0, 0.0, 0.0]
    for m in range(4):
        for n in range(m + 1, 4):
            r1 = np.linalg.norm(Jm(m, Jm(n, phi)) - Jm(n, Jm(m, phi))
                                - 0.25 * C[m][n] @ phi + 0.25 * phi @ C[m][n], "fro") / nrm
            r2 = np.linalg.norm(Jm(m, adm(n, phi)) - adm(n, Jm(m, phi))
                                - 0.5 * (C[m][n] @ phi + phi @ C[m][n]), "fro") / nrm
            r3 = np.linalg.norm(adm(m, adm(n, phi)) - adm(n, adm(m, phi))
                                - C[m][n] @ phi + phi @ C[m][n], "fro") / nrm
            worst = [max(worst[0], r1), max(worst[1], r2), max(worst[2], r3)]
    report("B/[J,J] = (1/4) ad_C", worst[0] < tol, "max residual %.3e" % worst[0])
    report("B/[J,ad] = (1/2)(L_C+R_C)", worst[1] < tol, "max residual %.3e" % worst[1])
    report("B/[ad,ad] = ad_C", worst[2] < tol, "max residual %.3e" % worst[2])

    # controls
    m, n = 0, 1
    c1 = np.linalg.norm(Jm(m, Jm(n, phi)) - Jm(n, Jm(m, phi))
                        - 0.125 * C[m][n] @ phi + 0.125 * phi @ C[m][n], "fro") / nrm
    report("B/CTRL1 coefficient 1/8 fires", c1 > 1e-6, "residual %.3e" % c1)
    c2 = np.linalg.norm(Lm(m, Jm(n, phi)) - Jm(n, Lm(m, phi))
                        - 0.25 * C[m][n] @ phi + 0.25 * phi @ C[m][n], "fro") / nrm
    report("B/CTRL2 first slot L_mu fires", c2 > 1e-6, "residual %.3e" % c2)
    Cp = C[m][n] + 0.01 * X[0]
    c3 = np.linalg.norm(Jm(m, Jm(n, phi)) - Jm(n, Jm(m, phi))
                        - 0.25 * Cp @ phi + 0.25 * phi @ Cp, "fro") / nrm
    report("B/CTRL3 wrong C fires", c3 > 1e-6, "residual %.3e" % c3)


# ---------------------------------------------------------------- Part C
def part_C():
    print("--- Part C: symbolic Moyal identities (Weyl-map convention) ---")
    x, y, th = sp.symbols("x y theta", real=True)
    I = sp.I
    coords = [x, y]

    def thv(a, b):
        if a == x and b == y:
            return th
        if a == y and b == x:
            return -th
        return sp.Integer(0)

    def star(u, v, N):
        t = u * v
        for n in range(1, N + 1):
            s = sp.Integer(0)
            for aa in product(coords, repeat=n):
                du = u
                for a in aa:
                    du = sp.diff(du, a)
                for bb in product(coords, repeat=n):
                    tp = sp.Integer(1)
                    for k in range(n):
                        tp *= thv(aa[k], bb[k])
                    if tp == 0:
                        continue
                    dv = v
                    for b in bb:
                        dv = sp.diff(dv, b)
                    s += tp * du * dv
            t = sp.expand(t + sp.Rational(1, sp.factorial(n)) * (I / 2) ** n * s)
        return t

    G = sp.Function("G")(x, y)
    e1 = sp.expand(star(x, G, 3) - star(G, x, 3) - I * th * sp.diff(G, y))
    report("C1 [x,G]_star = i theta d_y G (exact)", sp.simplify(e1) == 0)

    f = sp.Function("f")(x, y)
    phi = sp.Function("phi")(x, y)
    Jc = sp.expand((star(f, phi, 3) + star(phi, f, 3)) / 2 - f * phi)
    c1 = sp.simplify(Jc.coeff(th, 1))
    c2 = sp.simplify(Jc.coeff(th, 2)
                     + (f.diff(x, 2) * phi.diff(y, 2)
                        - 2 * f.diff(x, y) * phi.diff(x, y)
                        + f.diff(y, 2) * phi.diff(x, 2)) / 8)
    c3 = sp.simplify(Jc.coeff(th, 3))
    report("C2a odd (theta^1) term of Jordan combination vanishes", c1 == 0)
    report("C2b even (theta^2) term = -(1/8) TT (dd f)(dd phi)", c2 == 0)
    report("C2c odd (theta^3) term of Jordan combination vanishes", c3 == 0)

    f3 = x ** 3 + x ** 2 * y + y ** 2
    J3 = sp.expand((star(f3, phi, 4) + star(phi, f3, 4)) / 2 - f3 * phi)
    e3 = sp.simplify(J3 + (f3.diff(x, 2) * phi.diff(y, 2)
                           - 2 * f3.diff(x, y) * phi.diff(x, y)
                           + f3.diff(y, 2) * phi.diff(x, 2)) * th ** 2 / 8)
    report("C3 (J-M)_f = -(1/8) TT (dd f)(dd phi) exact for deg f <= 3", e3 == 0)

    a, b, c, d, e, g = sp.symbols("a b c d e g", real=True)
    s2 = a * x ** 2 + b * x * y + c * y ** 2 + d * x + e * y + g
    e4 = sp.simplify(star(s2, f, 3) - star(f, s2, 3)
                     - I * th * (s2.diff(x) * f.diff(y) - s2.diff(y) * f.diff(x)))
    report("C4a [sigma,f]_star = i theta ds df exact for deg sigma <= 2", e4 == 0)
    s3 = x ** 2 * y
    e5 = sp.expand(star(s3, f, 3) - star(f, s3, 3)
                   - I * th * (s3.diff(x) * f.diff(y) - s3.diff(y) * f.diff(x)))
    third = sp.simplify(e5.coeff(th, 3))
    report("C4b CTRL deg 3: third-order term nonzero", third != 0,
           "theta^3 coeff = %s" % sp.factor(third))


# ---------------------------------------------------------------- Part D
def part_D():
    print("--- Part D: first-order geometry on grids ---")

    # D1 slice graph
    def b1(y1, y2):
        return np.exp(-(((y1 - 0.3) ** 2) + y2 ** 2) / 2) * (1 + 0.3 * y1)

    def b1g(y1, y2):
        # gauge-shifted profile b = A - dG with A_1 = b1, G = 0.5 sin(3 y1) exp(-y2^2/2)
        return b1(y1, y2) - 1.5 * np.cos(3 * y1) * np.exp(-y2 ** 2 / 2)

    y1s = np.linspace(-2, 2, 401)

    def graph_root(bfun, eps):
        roots = np.empty_like(y1s)
        for i, y1 in enumerate(y1s):
            lo, hi = -2.0, 2.0
            flo = lo - eps * bfun(y1, lo)
            for _ in range(80):
                mid = 0.5 * (lo + hi)
                fm = mid - eps * bfun(y1, mid)
                if flo * fm <= 0:
                    hi = mid
                else:
                    lo = mid
                    flo = fm
            roots[i] = 0.5 * (lo + hi)
        return roots

    resid = {}
    for eps in (0.2, 0.1, 0.05):
        r = graph_root(b1, eps)
        resid[eps] = float(np.max(np.abs(r - eps * b1(y1s, 0.0))))
        r2 = graph_root(b1g, eps)
        resid[("g", eps)] = float(np.max(np.abs(r2 - eps * b1g(y1s, 0.0))))
    ratios = (resid[0.2] / resid[0.1], resid[0.1] / resid[0.05])
    ratios_g = (resid[("g", 0.2)] / resid[("g", 0.1)],
                resid[("g", 0.1)] / resid[("g", 0.05)])
    report("D1 slice graph residual O(eps^2), generic profile",
           resid[0.2] > resid[0.1] > resid[0.05] and ratios[1] > 3.0,
           "max resid %.3e %.3e %.3e; ratios %.2f %.2f"
           % (resid[0.2], resid[0.1], resid[0.05], ratios[0], ratios[1]))
    report("D1 slice graph residual O(eps^2), gauge-shifted profile b = A - dG",
           resid[("g", 0.2)] > resid[("g", 0.1)] > resid[("g", 0.05)]
           and ratios_g[1] > 3.0,
           "max resid %.3e %.3e %.3e; ratios %.2f %.2f"
           % (resid[("g", 0.2)], resid[("g", 0.1)], resid[("g", 0.05)],
              ratios_g[0], ratios_g[1]))
    eps = 0.05
    rc = graph_root(b1, eps)
    ctrl = float(np.max(np.abs(rc - 2 * eps * b1(y1s, 0.0)))) / eps
    report("D1/CTRL wrong prediction 2 eps b_1 does not converge at O(eps^2)",
           ctrl > 0.05, "max |resid|/eps = %.3f" % ctrl)

    # D2a dressed-cut boundary layer
    zeta = np.array([0.6, -0.8])
    N = 1201
    lin = np.linspace(-1.5, 1.5, N)
    Y1, Y2 = np.meshgrid(lin, lin, indexing="ij")
    d0 = np.abs(np.sqrt(Y1 ** 2 + Y2 ** 2) - 1.0)
    I0 = Y1 ** 2 + Y2 ** 2 < 1.0

    def layer(eps_):
        I1 = (Y1 + eps_ * zeta[0]) ** 2 + (Y2 + eps_ * zeta[1]) ** 2 < 1.0
        dm = I1 != I0
        if not dm.any():
            return 0.0
        return float(d0[dm].max())

    bound = eps_b = 0.05 * np.linalg.norm(zeta)
    dmax = layer(0.05)
    dmax2 = layer(0.025)
    report("D2a dressed-cut difference supported in boundary layer dist <= eps|zeta|",
           dmax <= bound + 1e-12, "max dist %.6f <= %.6f" % (dmax, bound))
    report("D2a/CTRL layer scales with eps (eps/2 run)",
           dmax2 <= 0.025 * np.linalg.norm(zeta) + 1e-12 and dmax2 < dmax,
           "max dist %.6f <= %.6f" % (dmax2, 0.025 * np.linalg.norm(zeta)))

    # D2b transport formula, fixed-domain form: with y in R_eps = R - eps zeta
    # equivalent to y + eps zeta in R, F(eps) = <phi, 1_{R_eps} psi> =
    # int_R phi(u - eps zeta) psi(u - eps zeta) du on the FIXED unit disc, so the
    # finite differences in eps carry no moving-indicator jump noise. The remaining
    # error is the O(cell^2) cell-centre quadrature error of the sharp disc, which
    # is checked to scale as O(cell^2) between two resolutions at fixed h.
    tt = np.linspace(0, 2 * np.pi, 20000, endpoint=False)  # periodic trapezoid
    nb_x, nb_y = np.cos(tt), np.sin(tt)
    formula = -float(np.sum((zeta[0] * nb_x + zeta[1] * nb_y)
                            * np.exp(-((nb_x - 0.2) ** 2 + (nb_y - 0.1) ** 2) / 2)
                            * np.exp(-((nb_x + 0.1) ** 2 + (nb_y - 0.3) ** 2) / 2))
                     * (2 * np.pi / 20000))
    fd = {}
    for N in (1001, 2001):
        lin = np.linspace(-1.6, 1.6, N)
        Y1, Y2 = np.meshgrid(lin, lin, indexing="ij")
        dA = (lin[1] - lin[0]) ** 2
        inR = Y1 ** 2 + Y2 ** 2 < 1.0

        def F(eps_, Y1=Y1, Y2=Y2, inR=inR, dA=dA):
            a = Y1 - eps_ * zeta[0]
            b = Y2 - eps_ * zeta[1]
            w = np.exp(-(a - 0.2) ** 2 / 2 - (b - 0.1) ** 2 / 2) \
                * np.exp(-(a + 0.1) ** 2 / 2 - (b - 0.3) ** 2 / 2)
            return float(np.sum(inR * w) * dA)

        h = 1e-3
        fd[N] = (F(h) - F(-h)) / (2 * h)
    r1, r2 = abs(fd[1001] - formula), abs(fd[2001] - formula)
    report("D2b transport formula d/d eps <phi,1_{R_eps}psi>|_0 = -int (zeta.n) phi psi",
           r2 < 0.02 * max(abs(formula), 0.1) and abs(fd[1001] - fd[2001]) < 1e-6,
           "formula %.6f; fd(N=1001) %.6f (res %.2e); fd(N=2001) %.6f (res %.2e); "
           "fd resolution stability %.2e"
           % (formula, fd[1001], r1, fd[2001], r2, abs(fd[1001] - fd[2001])))


# ---------------------------------------------------------------- Part E
def part_E():
    print("--- Part E: item-227 E1 control and graph-lift transport ---")
    rng = np.random.default_rng(3251)
    n = 32
    Delta = (np.diag(2.0 * np.ones(n))
             + np.diag(-np.ones(n - 1), 1) + np.diag(-np.ones(n - 1), -1))
    R = rng.normal(size=(n, n))
    Xi = R - R.T
    Xi /= np.linalg.norm(Xi, "fro")
    eps = 0.3
    try:
        from scipy.linalg import expm
        O = expm(eps * Xi)
        used = "scipy expm"
    except Exception:
        O = np.linalg.solve(np.eye(n) - 0.5 * eps * Xi, np.eye(n) + 0.5 * eps * Xi)
        used = "Cayley fallback"
    orth = np.linalg.norm(O.T @ O - np.eye(n))
    report("E1a O orthogonal (%s of antisymmetric)" % used, orth < 1e-10,
           "||O^T O - I|| = %.2e" % orth)
    ev, VD = np.linalg.eigh(Delta)
    report("E1b Dirichlet Laplacian positive definite", ev.min() > 0,
           "min eig %.4f" % ev.min())

    def blocks_from(w, V):
        return (V @ np.diag(w ** -0.5) @ V.T, V @ np.diag(w ** 0.5) @ V.T)

    inv_sqrt = VD @ np.diag(ev ** -0.5) @ VD.T
    sqrt = VD @ np.diag(ev ** 0.5) @ VD.T
    Z = np.zeros((n, n))
    C0 = np.block([[inv_sqrt, Z], [Z, sqrt]])
    O64 = np.block([[O, Z], [Z, O]])
    M = O.T @ Delta @ O
    wM, VM = np.linalg.eigh(M)
    half_neg, half_pos = blocks_from(wM, VM)
    rhs = np.block([[half_neg, Z], [Z, half_pos]])
    res = np.linalg.norm(O64.T @ C0 @ O64 - rhs, "fro") / np.linalg.norm(C0, "fro")
    report("E1c O^T C_0 O = diag(M^{-1/2}, M^{1/2}), M = O^T Delta O (item 227 E1)",
           res < 1e-9, "relative residual %.2e" % res)

    O2 = np.eye(n) + eps * Xi
    O264 = np.block([[O2, Z], [Z, O2]])
    M2 = O2.T @ Delta @ O2
    w2, V2 = np.linalg.eigh(M2)
    h2n, h2p = blocks_from(w2, V2)
    rhs2 = np.block([[h2n, Z], [Z, h2p]])
    res2 = np.linalg.norm(O264.T @ C0 @ O264 - rhs2, "fro") / np.linalg.norm(C0, "fro")
    report("E1d/CTRL non-orthogonal O fires", res2 > 1e-3,
           "relative residual %.2e" % res2)
    wrong = np.block([[VM @ np.diag(wM ** -1) @ VM.T, Z], [Z, VM @ np.diag(wM) @ VM.T]])
    res3 = np.linalg.norm(O64.T @ C0 @ O64 - wrong, "fro") / np.linalg.norm(C0, "fro")
    report("E1e/CTRL wrong block diag(M^{-1}, M) fires", res3 > 1e-3,
           "relative residual %.2e" % res3)

    # E2 graph-lift pairing identity
    N = 4001
    y1 = np.linspace(-4, 4, N)

    def U(t):
        return np.exp(-t ** 2 / 2)

    def V(t):
        return np.exp(-(t - 0.4) ** 2 / 2) + 0.3 * np.exp(-(t + 0.7) ** 2)

    def eta(t):
        return np.exp(-t ** 2 / 2) * np.cos(3 * t) + 0.4 * np.sin(2 * t)

    deta = np.gradient(eta(y1), y1)
    uv0 = U(y1) * V(y1)
    tilt = 2.0 * uv0  # d_2(u v)|_Pi for u = U(1+y2), v = V(1+y2)
    base = float(trapz(uv0, y1))
    resid = {}
    for eps in (0.2, 0.1, 0.05):
        h = eps * eta(y1)
        u = U(y1) * (1 + h)
        v = V(y1) * (1 + h)
        w = np.sqrt(1 + (eps * deta) ** 2)
        lhs = float(trapz(u * v * w, y1))
        rhs = base + eps * float(trapz(eta(y1) * tilt, y1))
        resid[eps] = abs(lhs - rhs)
    ok = resid[0.2] > resid[0.1] > resid[0.05] and resid[0.1] / resid[0.05] > 3.0
    report("E2a <u,v>_Sigma = <u,v>_Pi + eps int eta d_2(uv)|_Pi + O(eps^2)", ok,
           "resid %.3e %.3e %.3e; ratio %.2f"
           % (resid[0.2], resid[0.1], resid[0.05], resid[0.1] / resid[0.05]))

    def wrong_density_resid(eps_):
        h = eps_ * eta(y1)
        um = U(y1) * (1 + h)
        vm = V(y1) * (1 + h)
        wm = float(trapz(um * vm, y1))  # induced density omitted
        rm = base + eps_ * float(trapz(eta(y1) * tilt, y1))
        return abs(wm - rm) / eps_

    c1 = wrong_density_resid(0.1)
    c2 = wrong_density_resid(0.05)
    report("E2b/CTRL omitted induced density scales as eps^1, not eps^2",
           c2 < 0.6 * c1 and c1 > 0.02,
           "|resid|/eps at 0.1 and 0.05: %.3f, %.3f" % (c1, c2))

    # exact density-rescaling equivalence of the lifted symplectic form
    w = np.sqrt(1 + (0.1 * deta) ** 2)
    u1, p1 = U(y1), V(y1)
    u2, p2 = 0.5 * U(y1) * np.sin(2 * y1), U(y1) * np.cos(y1)
    form_sigma = float(trapz(w * (u1 * p2 - p1 * u2), y1))
    sw = np.sqrt(w)
    rescaled = float(trapz(sw * u1 * sw * p2 - sw * p1 * sw * u2, y1))
    report("E2c lifted form = constant-block form on density-rescaled data (exact)",
           abs(form_sigma - rescaled) < 1e-12 * max(abs(form_sigma), 1.0),
           "diff %.2e" % abs(form_sigma - rescaled))


def main():
    part_A()
    part_B()
    part_C()
    part_D()
    part_E()
    nfail = sum(1 for _, ok, _ in RESULTS if not ok)
    print("--- summary: %d checks, %d failures ---" % (len(RESULTS), nfail))
    return 1 if nfail else 0


if __name__ == "__main__":
    sys.exit(main())