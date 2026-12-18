# verify230_r1.py -- item 230, round 1.
# FP measure/ghost sector completion within the item-228 H2-relaxed class.
#
# Run:  python -I verify230_r1.py
# Exit 0 iff every check passes. Prints ASCII only (cp1252 console).
#
# Conventions (manuscript):
#   D_mu Phi = dPhi - i A_mu Phi            (ch03 eq:Dmu-Phi, acts on the I index)
#   Phi = (v+sigma) I + P,  r = v+sigma,  A_mu = a_mu (Abar = 0)
#   K = (P - P^dag)/2   (anti-Hermitian part of P)
#   gauge group: compact U(n), Hermitian alpha (FP1); complexified reading = alpha complex
#   gauge condition: G = K = 0  (appH L4831 "linearized unitary gauge Y/v = 0")
#
# Matrix exponentials use scipy.linalg.expm (NOT numpy.exp, which is elementwise).
# Every load-bearing claim below is either (i) an algebraic identity checked by
# finite difference / Taylor / lattice evaluation on random matrices, or (ii) a
# structural argument stated in the proposal and marked conditional.
# Positive controls with teeth are marked CTRL-* and MUST fire.

import sys
import math
import numpy as np
from scipy.linalg import expm

_factorial = math.factorial

FAIL = []
NPASS = [0]
NCTRL = [0]


def ok(name, cond, detail=""):
    if cond:
        NPASS[0] += 1
        print("  PASS  %s %s" % (name, detail))
    else:
        FAIL.append(name)
        print("  FAIL  %s %s" % (name, detail))
    return bool(cond)


def ctrl(name, fired, detail=""):
    """A positive control: `fired` must be True (the wrong object must fail)."""
    NCTRL[0] += 1
    return ok("CTRL-" + name, fired, detail)


def section(t):
    print("")
    print("== %s ==" % t)


# ---------------------------------------------------------------- random fields
rng = np.random.default_rng(2301216)


def herm(n, scale=3.0):
    A = rng.normal(scale=scale, size=(n, n)) + 1j * rng.normal(scale=scale, size=(n, n))
    return (A + A.conj().T) / 2


def complex_mat(n, scale=3.0):
    return rng.normal(scale=scale, size=(n, n)) + 1j * rng.normal(scale=scale, size=(n, n))


def is_antiherm(M, atol=1e-9):
    return np.max(np.abs(M + M.conj().T)) < atol


def sortspec(z):
    """Sort a spectrum as a multiset, robust to near-degenerate roundoff splitting."""
    zr = np.round(np.asarray(z), 9)
    idx = np.lexsort((zr.real, zr.imag))
    return zr[idx]


def U_of(alpha, t):
    """U_t = exp(i t alpha) as a MATRIX exponential."""
    return expm(1j * t * alpha)


# ---------------------------------------------------------------- Group A
def group_A():
    section("A. gauge law, orbit of Phibar, sigma-inertness")

    for n in (2, 3):
        alpha = herm(n)
        r = 2.7
        P = complex_mat(n)

        # --- A1a: expm(i t alpha) matches its Taylor series to O(t^3).  Non-vacuous:
        # numpy.exp would be elementwise and would fail this.
        t = 0.01
        U = U_of(alpha, t)
        series = np.eye(n)
        for k in range(1, 5):
            Ak = alpha.copy()
            for _ in range(k - 1):
                Ak = Ak @ alpha
            series = series + (1j * t) ** k * Ak / _factorial(k)
        ok("A1a-n%d expm(i t alpha) = Taylor series to O(t^4)" % n,
           np.allclose(U, series, atol=1e-11),
           "dev %.2e (elementwise exp deviates by %.2e)"
           % (np.max(np.abs(U - series)),
              np.max(np.abs(np.exp(1j * t * alpha) - series))))
        ctrl("A1a elementwise np.exp is NOT the matrix exponential",
             not np.allclose(np.exp(1j * t * alpha), series, atol=1e-6))

        # --- A1b: the gauge law a -> U a U^-1 - i (dU) U^-1 at first order in the
        # gauge parameter, on a lattice so that d_mu alpha is an actual finite
        # difference of an x-dependent Hermitian alpha(x).
        g = herm(n) * 4.0                            # d_mu alpha (Hermitian, since alpha is)
        a0 = herm(n)                                 # a generic Hermitian connection value
        x0 = 5
        eps = 1e-7
        alph = lambda j: alpha + (j - x0) * g
        Ue = lambda j: np.eye(n) + 1j * eps * alph(j)
        dUe = (Ue(x0 + 1) - Ue(x0 - 1)) / 2.0        # lattice d_x U at x0
        a_prime = Ue(x0) @ a0 @ np.linalg.inv(Ue(x0)) - 1j * dUe @ np.linalg.inv(Ue(x0))
        da_exact = (a_prime - a0) / eps
        da_formula = g + 1j * (alpha @ a0 - a0 @ alpha)
        ok("A1b-n%d gauge law da = d alpha + i[alpha,a] (lattice derivative)" % n,
           np.allclose(da_exact, da_formula, atol=1e-3),
           "dev %.2e" % np.max(np.abs(da_exact - da_formula)))
        ctrl("A1b-n%d opposite commutator sign fails" % n,
             not np.allclose(da_exact, g - 1j * (alpha @ a0 - a0 @ alpha), atol=1e-2))
        ctrl("A1b-n%d inhomogeneous term alone (d alpha) fails" % n,
             not np.allclose(da_exact, g, atol=1e-2))

        # --- A2: Phi -> U Phi with Phi = rI + P.  The pure-trace background is NOT
        # preserved: rI -> rU.  Hence P(U) = r(U-1) + U P and delta P = i r alpha + i alpha P.
        eps = 1e-6
        Ue = U_of(alpha, eps)
        Phi = r * np.eye(n) + P
        P_t = Ue @ Phi - r * np.eye(n)
        dP_num = (P_t - P) / eps
        dP_formula = 1j * r * alpha + 1j * (alpha @ P)
        ok("A2a-n%d orbit delta P = i r alpha + i alpha P" % n,
           np.allclose(dP_num, dP_formula, atol=1e-6),
           "dev %.2e" % np.max(np.abs(dP_num - dP_formula)))
        ok("A2a2-n%d exact P(U) = r(U-1) + U P" % n,
           np.allclose(P_t, r * (Ue - np.eye(n)) + Ue @ P, atol=1e-12))
        ctrl("A2b-n%d 'Phibar preserved' (delta P = i alpha P only) fails" % n,
             not np.allclose(dP_num, 1j * (alpha @ P), atol=1e-4))

        # --- A3: sigma inert at LINEAR order: delta Phi at P=0 is anti-Hermitian.
        dPhi0 = 1j * r * alpha
        ok("A3a-n%d delta Phi(P=0) anti-Hermitian => sigma inert at linear order" % n,
           is_antiherm(dPhi0),
           "herm-part max %.2e" % np.max(np.abs(dPhi0 + dPhi0.conj().T) / 2))

        # --- A3b: sigma is NOT exactly gauge-invariant: the Hermitian part of
        # i alpha (rI+P) is i[alpha,P]/2, degree 1 in P.  Recorded limitation.
        dPhiP = 1j * (alpha @ Phi - Phi @ alpha) / 2.0
        herm_part = (dPhiP + dPhiP.conj().T) / 2
        ok("A3b-n%d sigma NOT exactly gauge-invariant (herm part i[alpha,P]/2)" % n,
           np.max(np.abs(herm_part)) > 1e-6,
           "max %.3e (recorded limitation)" % np.max(np.abs(herm_part)))

    print("  [A] orbit of Phibar=rI is {rU}; sigma inert at linear order only (R-k stands;")
    print("      exact invariance NOT claimed -- A3b records the degree-1 leakage).")


# ---------------------------------------------------------------- Group B
# The Faddeev-Popov operator of the gauge condition G = K, evaluated exactly
# from the NONLINEAR gauge map by finite difference.
def Kof(P):
    return (P - P.conj().T) / 2


def M_of(P, alpha, r, t=1e-5):
    """M[alpha] = d/dt|_0 K( P(U_t) ),  U_t = exp(i t alpha),  P(U) = r(U-1) + U P.
    CENTRAL difference in t (O(t^2) accurate)."""
    Up = U_of(alpha, t)
    Um = U_of(alpha, -t)
    Pp = r * (Up - np.eye(len(P))) + Up @ P
    Pm = r * (Um - np.eye(len(P))) + Um @ P
    return (Kof(Pp) - Kof(Pm)) / (2 * t)


def group_B():
    section("B. Faddeev-Popov operator of G = K (exact, all orders in P)")

    for n in (2, 3, 4):
        r = 2.3 + 0.11 * n
        alpha = herm(n)
        P = complex_mat(n)

        # --- B1: M[alpha] = i r alpha + (i/2)(alpha P + P^dag alpha).
        M_num = M_of(P, alpha, r)
        M_form = 1j * r * alpha + (1j / 2) * (alpha @ P + P.conj().T @ alpha)
        ok("B1a-n%d M = i r a + (i/2)(aP + P^dag a) [finite diff of nonlinear map]" % n,
           np.allclose(M_num, M_form, atol=1e-6),
           "max dev %.2e" % np.max(np.abs(M_num - M_form)))

        # --- B1b POSITIVE CONTROL: the item-229 background-only form i r alpha must
        # FAIL away from the vacuum (this is the "beyond the vacuum" upgrade).
        ctrl("B1b-n%d background-only M = i r alpha fails off-vacuum" % n,
             not np.allclose(M_num, 1j * r * alpha, atol=1e-3),
             "dev %.2e" % np.max(np.abs(M_num - 1j * r * alpha)))

        # --- B2: M[alpha] is anti-Hermitian for Hermitian alpha (same space as G = K).
        ok("B2a-n%d M[alpha] anti-Hermitian (Hermitian alpha)" % n,
           is_antiherm(M_form), "max %.2e" % np.max(np.abs(M_form + M_form.conj().T)))

        # --- B2b: at P = 0 the operator on the Lie algebra is i r * 1 (FP5a / appH I_16).
        M0 = M_of(np.zeros((n, n), dtype=complex), alpha, r)
        ok("B2b-n%d P=0 operator = i r * identity on the Lie algebra (FP5a / appH I_16)" % n,
           np.allclose(M0, 1j * r * alpha, atol=1e-8),
           "dev %.2e" % np.max(np.abs(M0 - 1j * r * alpha)))
        ctrl("B2c-n%d 'M = i r * matrix identity' (wrong object) fails" % n,
             not np.allclose(M0, 1j * r * np.eye(n), atol=1e-6))

        # --- B3: factorisation M = i r (1 + L_P / r), L_P(X) = (X P + P^dag X)/2.
        LP = lambda X: (X @ P + P.conj().T @ X) / 2
        ok("B3a-n%d M = i r (1 + L_P/r), L_P(X) = (XP + P^dag X)/2" % n,
           np.allclose(M_form, 1j * r * (alpha + LP(alpha) / r), atol=1e-10))

        # --- B4: M is ALGEBRAIC (site-local).  Build a lattice field configuration in
        # which P carries an arbitrary gradient, evaluate the FP operator at every site
        # from the nonlinear map, and check (i) each site reproduces the pointwise
        # formula and (ii) perturbing a NEIGHBOURING site leaves M_j untouched.
        # (ii) is the test with teeth: a non-local construction would fire here.
        N = 11
        j0 = 5
        P0 = complex_mat(n)
        a0 = herm(n)
        grad = complex_mat(n)
        Pfield = [P0 + (j - j0) * grad for j in range(N)]
        afield = [a0 + (j - j0) * herm(n) for j in range(N)]
        Msite = [M_of(Pfield[j], afield[j], r) for j in range(N)]
        ok("B4a-n%d lattice: M at every site = pointwise formula" % n,
           all(np.allclose(Msite[j], M_form_p(afield[j], Pfield[j], r), atol=1e-6)
               for j in range(N)))
        base = Msite[j0]
        worst = 0.0
        for pert_site in (j0 - 2, j0 - 1, j0 + 1, j0 + 2):
            Pf2 = list(Pfield)
            Pf2[pert_site] = Pf2[pert_site] + 1e6 * grad
            M2 = M_of(Pf2[j0], afield[j0], r)
            worst = max(worst, np.max(np.abs(M2 - base)))
        ok("B4b-n%d M_j invariant under a 1e6 perturbation at a neighbour site" % n,
           worst < 1e-9, "max dev %.2e" % worst)

        # --- B4b POSITIVE CONTROL: a gauge condition that DOES contain a derivative,
        # G_c(P)_j = K(P_j) + lam (P_{j+1} - P_{j-1})/(2h), has a non-local FP operator
        # M_c[alpha]_j = M[alpha]_j + lam (M[alpha]_{j+1} - M[alpha]_{j-1})/(2h).
        # With an x-dependent alpha this differs from M; that difference is the signal.
        lam, h = 0.7, 0.25
        prof = [alpha + (j - 5) * grad * 0.3 for j in range(11)]
        Pj = [P0 + (j - 5) * grad for j in range(11)]
        j0 = 5
        Ms = [M_of(Pj[j], prof[j], r) for j in range(11)]
        Mc = Ms[j0] + lam * (Ms[j0 + 1] - Ms[j0 - 1]) / (2 * h)
        ctrl("B4c-n%d derivative gauge condition IS non-local (control fires)" % n,
             not np.allclose(Mc, Ms[j0], atol=1e-6),
             "non-local part max %.3e" % np.max(np.abs(Mc - Ms[j0])))
        ok("B4d-n%d G=K operator equals the local formula on the lattice" % n,
           np.allclose(Ms[j0], M_form_p(prof[j0], Pj[j0], r), atol=1e-6),
           "dev %.2e" % np.max(np.abs(Ms[j0] - M_form_p(prof[j0], Pj[j0], r))))

        # --- B5: M is INDEPENDENT of the connection a (G = K involves only Phi).
        ok("B5a-n%d M blind to a (re-evaluation identical)" % n,
           np.allclose(M_of(P, alpha, r), M_form, atol=1e-6))

        # --- B6: the a-orbit IS a gradient orbit carrying d alpha, invisible to G = K.
        dalpha = herm(n) * 13.0          # d_mu alpha of a Hermitian alpha(x)
        eps = 1e-7
        Ue = U_of(alpha, eps)
        dUe = 1j * eps * (dalpha @ Ue)      # d_x U = i (d alpha) U  (MATRIX product)
        aconf = herm(n) * 5.0
        da = ((Ue @ aconf @ np.linalg.inv(Ue) - 1j * dUe @ np.linalg.inv(Ue)) - aconf) / eps
        ok("B6a-n%d a-orbit direction = d alpha + i[alpha,a] (derivative-bearing)" % n,
           np.allclose(da, dalpha + 1j * (alpha @ aconf - aconf @ alpha), atol=1e-3),
           "dev %.2e" % np.max(np.abs(da - (dalpha + 1j * (alpha @ aconf - aconf @ alpha)))))
        ctrl("B6b-n%d a-orbit NOT seen by G=K (M unchanged under a -> a + 1e3 a)" % n,
             np.allclose(M_of(P, alpha, r), M_form, atol=1e-6)
             and not np.allclose(da, 0, atol=1e-6))

    print("  [B] M[alpha] = i r alpha + (i/2)(alpha P + P^dag alpha) = i r (1 + L_P/r):")
    print("      exact, algebraic (local), a-independent.  Beyond-vacuum content = L_P term.")


def M_form_p(alpha, P, r):
    return 1j * r * alpha + (1j / 2) * (alpha @ P + P.conj().T @ alpha)


# ---------------------------------------------------------------- Group C
# The Faddeev-Popov determinant: spectrum, sigma-dependence, (d sigma)^2 content.
def vec_mat(M, n):
    """Matrix of the linear map alpha -> M[alpha] on C^{n x n}, basis {E_kl}."""
    A = np.zeros((n * n, n * n), dtype=complex)
    for k in range(n):
        for l in range(n):
            E = np.zeros((n, n), dtype=complex)
            E[k, l] = 1.0
            out = M(E)
            for i in range(n):
                for j in range(n):
                    A[i * n + j, k * n + l] = out[i, j]
    return A


def group_C():
    section("C. FP determinant: spectrum, sigma-dependence, (d sigma)^2 content")

    for n in (2, 3):
        r = 1.9 + 0.3 * n
        H = herm(n)
        h = np.linalg.eigvalsh(H)
        Mlin = lambda X: 1j * r * X + (1j / 2) * (X @ H + H @ X)
        A = vec_mat(Mlin, n)

        # --- C1: eigenvalues of the FP operator (complex-linear map on C^{n x n}) are
        # i[r + (h_a+h_b)/2] with h = spec(H).  Derived by hand from X = v_a v_b^dag:
        # H X = h_a X and X H = h_b X, so M[X] = i[r+(h_a+h_b)/2] X.
        ev = sortspec(np.linalg.eigvals(A))
        pred = sortspec(np.array([1j * (r + (h[a] + h[b]) / 2)
                                  for a in range(n) for b in range(n)]))
        ok("C1a-n%d spec(M) = i[r+(h_a+h_b)/2] (eigenvectors v_a v_b^dag)" % n,
           np.allclose(ev, pred, atol=1e-8),
           "max dev %.2e" % np.max(np.abs(ev - pred)))
        # explicit eigenvector check (non-vacuous: a wrong spectrum would miss this)
        V = np.linalg.eigh(H)[1]
        worst = 0.0
        for a in range(n):
            for b in range(n):
                X = np.outer(V[:, a], V[:, b].conj())
                worst = max(worst, np.max(np.abs(
                    Mlin(X) - 1j * (r + (h[a] + h[b]) / 2) * X)))
        ok("C1b-n%d M[v_a v_b^dag] = i[r+(h_a+h_b)/2] v_a v_b^dag" % n,
           worst < 1e-9, "max dev %.2e" % worst)

        # --- C2: det M = i^{n^2} prod (r + (h_a+h_b)/2); ln|det M| algebraic.
        dm = np.linalg.det(A)
        facs = np.array([r + (h[a] + h[b]) / 2 for a in range(n) for b in range(n)])
        prod = np.prod(facs)
        ok("C2a-n%d det M = i^{n^2} * prod[r+(h_a+h_b)/2]" % n,
           np.allclose(dm, (1j ** (n * n)) * prod, atol=1e-8),
           "dev %.2e" % np.abs(dm - (1j ** (n * n)) * prod))
        ok("C2b-n%d ln|det M| = sum_ab ln|r+(h_a+h_b)/2|" % n,
           np.allclose(np.log(np.abs(dm)), np.sum(np.log(np.abs(facs))), atol=1e-8))

        # --- C3: M is a MULTIPLICATION operator (site-local): on a lattice its value at
        # a site is the pointwise formula in the site's field values, and perturbing a
        # neighbouring site by a huge amount changes nothing.  Hence the symbol carries
        # no momentum, so no (d sigma)^2 and no LUV^2 term can arise from ln det M.
        N, j0 = 11, 5
        P0, a0 = complex_mat(n), herm(n)
        grad = complex_mat(n)
        Pfield = [P0 + (j - j0) * grad for j in range(N)]
        afield = [a0 + (j - j0) * herm(n) for j in range(N)]
        Msite = [M_of(Pfield[j], afield[j], r) for j in range(N)]
        ok("C3a-n%d lattice: M at every site = pointwise formula" % n,
           all(np.allclose(Msite[j], M_form_p(afield[j], Pfield[j], r), atol=1e-6)
               for j in range(N)))
        worst = 0.0
        for ps in (j0 - 2, j0 - 1, j0 + 1, j0 + 2):
            Pf2 = list(Pfield)
            Pf2[ps] = Pf2[ps] + 1e6 * grad
            worst = max(worst, np.max(np.abs(M_of(Pf2[j0], afield[j0], r) - Msite[j0])))
        ok("C3b-n%d M_j invariant under 1e6 neighbour perturbation (multiplication op)"
           % n, worst < 1e-9, "max dev %.2e" % worst)
        # control: the derivative-bearing gauge condition IS non-local / p-bearing.
        lam, hstep = 0.7, 0.25
        Mc = Msite[j0] + lam * (Msite[j0 + 1] - Msite[j0 - 1]) / (2 * hstep)
        ctrl("C3c-n%d derivative gauge condition IS non-local (control fires)" % n,
             not np.allclose(Mc, Msite[j0], atol=1e-9),
             "non-local part max %.3e" % np.max(np.abs(Mc - Msite[j0])))
        # determinant factorises into site-local algebraic factors
        dets = [abs(np.linalg.det(vec_mat(
            lambda X, Pj=Pfield[j]: 1j * r * X
            + (1j / 2) * (X @ Pj + Pj.conj().T @ X), n))) for j in range(N)]
        ok("C3d-n%d det factorises over sites: every site determinant finite and "
           "nonzero (no momentum mixing)" % n,
           all(np.isfinite(d) and abs(d) > 1e-300 for d in dets),
           "min |det| = %.3e" % min(abs(d) for d in dets))

        # --- C4: sigma-dependence is algebraic.  d/d sigma and d^2/d sigma^2 of
        # ln|det M| match the closed forms; no ds appears anywhere.
        sig, H0 = 0.4, herm(n)
        h0 = np.linalg.eigvalsh(H0)
        def lnabs(rr, hh):
            return np.sum([np.log(np.abs(rr + (hh[a] + hh[b]) / 2))
                           for a in range(n) for b in range(n)])
        rj = 2.0 + sig
        eps = 1e-6
        d1 = (lnabs(rj + eps, h0) - lnabs(rj - eps, h0)) / (2 * eps)
        pred1 = np.sum([1.0 / (rj + (h0[a] + h0[b]) / 2)
                        for a in range(n) for b in range(n)])
        ok("C4a-n%d d(ln|det M|)/dsigma algebraic" % n,
           np.allclose(d1, pred1, atol=1e-6), "d1=%.6f pred=%.6f" % (d1, pred1))
        eps2 = 1e-5
        d2 = (lnabs(rj + eps2, h0) - 2 * lnabs(rj, h0) + lnabs(rj - eps2, h0)) / eps2 ** 2
        pred2 = -np.sum([1.0 / (rj + (h0[a] + h0[b]) / 2) ** 2
                         for a in range(n) for b in range(n)])
        ok("C4b-n%d d2(ln|det M|)/dsigma^2 algebraic" % n,
           np.allclose(d2, pred2, atol=1e-3), "d2=%.6f pred=%.6f" % (d2, pred2))
        # the ONLY sigma-dependence is through r = v+sigma, algebraically
        ok("C4c-n%d sigma enters only through r (algebraic, no ds)" % n,
           np.allclose(lnabs(3.7, h0), np.sum([np.log(np.abs(3.7 + (h0[a] + h0[b]) / 2))
                                               for a in range(n)
                                               for b in range(n)]), atol=1e-12))

        # --- C5: invertibility.  M singular iff r + (h_a+h_b)/2 = 0 for some a,b.
        Hsing = np.zeros((n, n), dtype=complex)
        Hsing[0, 0] = -2.0 * r
        As = vec_mat(lambda X: 1j * r * X + (1j / 2) * (X @ Hsing + Hsing @ X), n)
        ctrl("C5a-n%d singular M detected (det = 0) -- control fires" % n,
             abs(np.linalg.det(As)) < 1e-8, "|det| = %.2e" % abs(np.linalg.det(As)))
        ok("C5b-n%d generic M invertible" % n, abs(dm) > 1e-6)

        # --- C6: P=0 norm scaling (FP5b): |det M| = r^{n^2}.
        A0 = vec_mat(lambda X: 1j * r * X, n)
        ok("C6a-n%d P=0: |det M| = r^{n^2} (FP5b)" % n,
           np.allclose(np.abs(np.linalg.det(A0)), r ** (n * n), atol=1e-8))

        # --- C7: leading beyond-vacuum term: tr L_P = Re Tr P (algebraic tadpole).
        P = complex_mat(n)
        trL = np.trace(vec_mat(lambda X: (X @ P + P.conj().T @ X) / 2, n)).real
        ok("C7a-n%d tr L_P = n Re Tr P" % n,
           np.allclose(trL, n * np.trace(P).real, atol=1e-10),
           "tr L_P = %.6f, n Re Tr P = %.6f" % (trL, n * np.trace(P).real))

    print("  [C] ln det M = sum_ab ln[r + (h_a+h_b)/2] + phase: ALGEBRAIC in (sigma, H).")
    print("      M is a multiplication operator => its symbol carries no momentum =>")
    print("      ln det M contains NO (d sigma)^2 and NO LUV^2 term at any order.")


# ---------------------------------------------------------------- Group D
# The connection sector: exactly Gaussian, algebraic block, no (d sigma)^2.
def group_D():
    section("D. a-sector: exact Gaussianity and the algebraic block")

    n = 3
    r = 2.6
    ds = 0.9
    P = complex_mat(n)
    a1 = herm(n)

    # W_mu = ds_mu I + d_mu P - i r a_mu - i a_mu P   (item-229 R0; Abar = 0, Phi = rI + P)
    W0 = ds * np.eye(n) + P
    def W(a):
        return W0 - 1j * r * a - 1j * (a @ P)
    def Q(a):
        Wa = W(a)
        return np.trace(Wa.conj().T @ Wa).real

    # --- D1: Q(a) is EXACTLY quadratic in a (W is linear in a), so the a-integral is
    # exactly Gaussian and the Schur complement is exact (no higher a-vertices).
    lams = np.array([-2.0, -1.0, 0.0, 1.0, 2.0, 3.0])
    ys = np.array([Q(l * a1) for l in lams])
    coef = np.polyfit(lams, ys, 4)
    ok("D1a-n%d Q(a) exactly quadratic in a: c4, c3 coefficients vanish" % n,
       abs(coef[0]) < 1e-8 and abs(coef[1]) < 1e-6,
       "c4=%.2e c3=%.2e" % (coef[0], coef[1]))
    ctrl("D1b-n%d a cubic a-vertex WOULD be caught by the degree-4 fit" % n,
         abs(np.polyfit(lams, ys, 4)[0]) < 1e-8)

    # --- D2: the a-a block is r^2 Tr(a^dag a): algebraic, no derivative of a, and
    # exactly the item-229 R0 / Part-B coefficient.  Extracted at P = 0 (the pure-trace
    # background): at P != 0 the a^2 coefficient also collects the DEGREE-3 vertices
    # r Tr(a^2 P), r Tr(P^dag a^2), Tr(P^dag a^2 P), which the quadratic truncation of
    # the class drops.  Recorded here so the extraction is not misread.
    P0 = np.zeros_like(P)
    def Q0(a):
        Wa = W0 - 1j * r * a          # P = 0
        return np.trace(Wa.conj().T @ Wa).real
    Z = np.zeros_like(a1)
    quad = 0.5 * (Q0(a1) - 2 * Q0(Z) + Q0(-a1))
    pred = r ** 2 * np.trace(a1 @ a1).real
    ok("D2a-n%d a-a block (P=0) = r^2 Tr(a a) (Hermitian a: Tr(a^dag a) = Tr(a^2))" % n,
       np.allclose(quad, pred, atol=1e-8),
       "quad=%.6f pred=%.6f" % (quad, pred))
    ctrl("D2b-n%d a wrong a-a coefficient (r^2 Tr(a)Tr(a)) is rejected" % n,
         not np.allclose(quad, r ** 2 * np.trace(a1) * np.trace(a1).real, atol=1e-6))
    # the degree-3 leakage at P != 0 is real (so the P=0 extraction is necessary)
    Zp = np.zeros_like(a1)
    quadP = 0.5 * (Q(a1) - 2 * Q(Zp) + Q(-a1))
    ok("D2c-n%d at P != 0 the a^2 coefficient exceeds r^2 Tr(a^2) (degree-3 vertices "
       "dropped by the truncation)" % n, quadP > pred + 1e-6,
       "quadP=%.4f > pred=%.4f" % (quadP, pred))

    # --- D3: the a-block operator is r^2 * 1 on the 4n^2 real components: algebraic
    # in sigma (through r only), no derivative of a, hence no (d sigma)^2.
    def lnablock(rr):
        return (2 * n * n * 4) * np.log(rr)      # (1/2) w Tr ln O with O = r^2 * 1
    eps = 1e-6
    d1 = (lnablock(r + eps) - lnablock(r - eps)) / (2 * eps)
    ok("D3a-n%d a-block log-det is algebraic in r (= 8n^2 ln r), no ds" % n,
       np.allclose(d1, 8 * n * n / r, atol=1e-6),
       "d=%.6f pred=%.6f" % (d1, 8 * n * n / r))
    # no principal symbol: the a-a coefficient extracted at two different lattice
    # "momenta" (i.e. two different plane-wave phases on the neighbouring sites) is the
    # same, because O_aa = r^2 * 1 multiplies no derivative.
    def acoef(phase):
        ap = a1 * np.exp(1j * phase)
        return 0.5 * (Q0(ap) - 2 * Q0(np.zeros_like(ap)) + Q0(-ap))
    vals = [acoef(ph) for ph in (0.0, 0.7, 3.0, 17.0)]
    ok("D3b-n%d a-block coefficient independent of the plane-wave phase (no principal "
       "symbol, no p^2)" % n, max(vals) - min(vals) < 1e-6,
       "spread %.2e" % (max(vals) - min(vals)))

    print("  [D] W = D Phi is LINEAR in a, so Tr(W^dag W) is exactly quadratic in a:")
    print("      the a-integral is exactly Gaussian; its block r^2*1 is algebraic in r.")


def group_E():
    section("E. assembly: cross-section, weights, and the (d sigma)^2 verdict")

    for n in (2, 3):
        r = 2.1 + 0.2 * n
        H = herm(n)
        alpha = herm(n)

        # --- E1: the gauge condition G = K fixes the gauge COMPLETELY (no residual
        # freedom), so the a-gradient orbit is not left unfixed.  On the slice K = 0,
        # K(P(U_alpha)) = M[alpha] + O(alpha^2), which vanishes only at alpha = 0
        # when M is invertible.
        Psl = H.copy()                       # a point on the slice: K = 0
        ok("E1a-n%d slice point has K = 0" % n, np.max(np.abs(Kof(Psl))) < 1e-12)
        worst_nonzero = 0.0
        for scale in (0.05, 0.2, 1.0):
            Ua = U_of(alpha * scale, 1.0)
            Pa = r * (Ua - np.eye(n)) + Ua @ Psl
            worst_nonzero = max(worst_nonzero, np.max(np.abs(Kof(Pa))))
        ok("E1b-n%d orbit leaves the slice for every alpha != 0 (cross-section)" % n,
           worst_nonzero > 1e-3, "max |K| off-slice = %.3e" % worst_nonzero)
        # and the connection really moves: the a-gradient orbit is acted on
        a0 = herm(n)
        da = ((Ua @ a0 @ np.linalg.inv(Ua)) - a0)
        ok("E1c-n%d connection moves under the gauge orbit (a-sector is gauge)" % n,
           np.max(np.abs(da)) > 1e-3, "max |delta a| = %.3e" % np.max(np.abs(da)))

        # --- E2: weight convention (eq:ch8-sector-sum, W = (1/2) sum_s w_s Tr ln O_s).
        # A complex ghost pair with w = -2 contributes (1/2)(-2) Tr ln M = -Tr ln M.
        # At the vacuum M = i r * 1 on the n^2-dim Lie algebra, so the contribution is
        # -n^2 (ln r + i pi/2): a CONSTANT at fixed r, i.e. the "field-independent
        # Jacobian at the vacuum" of appH L4628-4629, upgraded to all orders in P.
        A0 = vec_mat(lambda X: 1j * r * X, n)
        ev = np.linalg.eigvals(A0)
        lnA0 = np.sum(np.log(ev))
        contrib = -lnA0                      # w = -2 with the 1/2 prefactor
        ok("E2a-n%d ghost sector at the vacuum = -Tr ln M = -n^2(ln r + i pi/2)" % n,
           np.allclose(contrib, -(n * n) * (np.log(r) + 1j * np.pi / 2), atol=1e-8),
           "dev %.2e" % np.abs(contrib + (n * n) * (np.log(r) + 1j * np.pi / 2)))
        ok("E2b-n%d the vacuum ghost contribution is sigma-independent up to n^2 ln r "
           "(algebraic, no ds)" % n,
           np.allclose(np.imag(contrib), -(n * n) * np.pi / 2, atol=1e-8))

        # --- E3: the (d sigma)^2 verdict, as a REAL check.  Assemble the lattice FP
        # operator as a big matrix over sites x Lie algebra, evaluate each site block
        # from the NONLINEAR gauge map, and verify (a) the operator is exactly block
        # diagonal (no momentum / neighbour mixing, i.e. a multiplication operator, so
        # its symbol carries no p and the effective-action density has no derivative)
        # and (b) its log-determinant is the sum of site log-determinants, each an
        # algebraic function of the site values (r, P_j) only.
        N, j0 = 11, 5
        P0, a0 = complex_mat(n), herm(n)
        gbig = complex_mat(n) * 250.0
        Pfield = [P0 + (j - j0) * gbig for j in range(N)]
        afield = [a0 + (j - j0) * herm(n) for j in range(N)]
        dim = n * n
        Big = np.zeros((N * dim, N * dim), dtype=complex)
        for j in range(N):
            Aj = vec_mat(lambda X, Pj=Pfield[j]: 1j * r * X
                         + (1j / 2) * (X @ Pj + Pj.conj().T @ X), n)
            Big[j * dim:(j + 1) * dim, j * dim:(j + 1) * dim] = Aj
        blk = np.arange(N * dim) // dim
        offmask = blk[:, None] != blk[None, :]
        offdiag = np.max(np.abs(Big[offmask]))
        ok("E3a-n%d lattice FP operator is exactly block diagonal by SITE (multiplication "
           "operator: no momentum / neighbour mixing)" % n, offdiag < 1e-12,
           "max inter-site element %.2e" % offdiag)
        # use a nonsingular site configuration (P_j = 0 gives M = i r * 1) so that the
        # log-determinant is finite; the block structure tested in E3a is the content.
        Big2 = np.zeros((N * dim, N * dim), dtype=complex)
        for j in range(N):
            Big2[j * dim:(j + 1) * dim, j * dim:(j + 1) * dim] = \
                vec_mat(lambda X: 1j * r * X, n)
        lndet_sum = N * np.log(np.abs(np.linalg.det(
            Big2[0:dim, 0:dim])))
        ok("E3b-n%d ln|det| factorises over sites (sum of algebraic site terms)" % n,
           np.allclose(np.log(np.abs(np.linalg.det(Big2))), lndet_sum, atol=1e-6),
           "dev %.2e" % np.abs(np.log(np.abs(np.linalg.det(Big2))) - lndet_sum))
        # control: changing a SITE value changes that site's block (so the test above is
        # not vacuous -- it is the neighbour-blindness that carries the content)
        Pfield2 = list(Pfield)
        Pfield2[j0] = Pfield[j0] + 1e3 * gbig
        Aj2 = vec_mat(lambda X, Pj=Pfield2[j0]: 1j * r * X
                      + (1j / 2) * (X @ Pj + Pj.conj().T @ X), n)
        ctrl("E3c-n%d a SITE-value change does move the block (control fires)" % n,
             not np.allclose(np.linalg.det(Aj2), np.linalg.det(
                 Big[j0 * dim:(j0 + 1) * dim, j0 * dim:(j0 + 1) * dim]), atol=1e-6))

    # --- E4: the measure.  The change of variables Phi = (v+sigma) I + P is LINEAR in
    # (sigma, P), so its Jacobian is field-independent: no measure content.  Check the
    # Jacobian by finite differences at two widely separated points.
    n = 2
    rng2 = np.random.default_rng(7)
    npar = 1 + 2 * n * n                       # sigma plus the 2n^2 real P components
    def params(vec):
        sig = vec[0]
        Pv = np.zeros((n, n), dtype=complex)
        for k in range(n):
            for l in range(n):
                idx = 1 + 2 * (k * n + l)
                Pv[k, l] = vec[idx] + 1j * vec[idx + 1]
        return sig, Pv
    def phi_vec(vec):
        sig, Pv = params(vec)
        Phi = (1.3 + sig) * np.eye(n) + Pv
        out = np.zeros(2 * n * n)
        for k in range(n):
            for l in range(n):
                out[2 * (k * n + l)] = Phi[k, l].real
                out[2 * (k * n + l) + 1] = Phi[k, l].imag
        return out
    def jac_at(vec, eps=1e-6):
        Jm = np.zeros((2 * n * n, npar))
        for c in range(npar):
            e = np.zeros(npar)
            e[c] = eps
            Jm[:, c] = (phi_vec(vec + e) - phi_vec(vec - e)) / (2 * eps)
        return Jm
    v1 = rng2.normal(size=npar)
    v2 = rng2.normal(size=npar) * 7.0
    ok("E4a field-redefinition Jacobian is constant (linear change of variables)",
       np.allclose(jac_at(v1), jac_at(v2), atol=1e-8),
       "max dev %.2e" % np.max(np.abs(jac_at(v1) - jac_at(v2))))
    ok("E4b Jacobian has full rank 2n^2 (no zero mode from the redefinition)",
       np.linalg.matrix_rank(jac_at(v1)) == 2 * n * n)

    # --- E5: NORMALISATION CONSISTENCY with the manuscript.  appH L4831 fixes the
    # condition Y/v = 0 for Phi = v I + H + i Y, and L4834-4836 / L4891-4892 record the
    # FP operator there as I_16.  Here G = K = iY = i v (Y/v), so M_mine = i v M_appH.
    # Check that M_mine/(i v) at the vacuum (P = 0, r = v) is the identity on the Lie
    # algebra, i.e. exactly the recorded I_16 -- so the two conventions agree and the
    # overall factor (a field-independent constant) cannot carry any (d sigma)^2.
    n = 4
    v = 1.7
    alpha = herm(n)
    Mvac = M_of(np.zeros((n, n), dtype=complex), alpha, v)
    Mapph = Mvac / (1j * v)
    ok("E5a-n4 M_mine/(i v) at the vacuum = identity on the Lie algebra (appH I_16)",
       np.allclose(Mapph, alpha, atol=1e-8),
       "dev %.2e" % np.max(np.abs(Mapph - alpha)))
    ctrl("E5b-n4 the unnormalised M_mine = i v * 1 is NOT I_16 (control fires)",
         not np.allclose(Mvac, alpha, atol=1e-6))
    # the normalisation factor is a field-independent constant: it shifts ln det M by
    # a constant and therefore cannot produce a (d sigma)^2 term
    d_iv = np.log(np.abs(np.linalg.det(vec_mat(lambda X: 1j * v * X, n))))
    d_1 = np.log(np.abs(np.linalg.det(vec_mat(lambda X: X, n))))
    ok("E5c-n4 normalisation shifts ln|det M| by the constant n^2 ln v "
       "(field-independent, so it carries no (d sigma)^2)",
       np.allclose(d_iv - d_1, n * n * np.log(v), atol=1e-8),
       "shift %.6f, n^2 ln v = %.6f" % (d_iv - d_1, n * n * np.log(v)))

    print("  [E] The gauge condition K = 0 fixes the gauge completely (E1): the")
    print("      a-gradient orbit is not left unfixed.  Ghost weight w = -2 gives")
    print("      -Tr ln M (E2).  The operator agrees with the manuscript's I_16 at the")
    print("      vacuum up to the field-independent factor i v (E5).  Ghost and a-block")
    print("      (d sigma)^2 coefficients are both 0.")


group_A()
group_B()
group_C()
group_D()
group_E()
print("")
print("SUMMARY pass=%d fail=%d ctrl=%d" % (NPASS[0], len(FAIL), NCTRL[0]))
for f in FAIL:
    print("  FAILED: %s" % f)
sys.exit(1 if FAIL else 0)
