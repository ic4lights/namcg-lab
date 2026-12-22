"""Item 253 verification: transported-tip response of the normalised Gaussian
conical-contact class as a Hessian of the one-loop functional.

Finite N, D background matrices, bosonic matrix action of eq:Smatrix
(Yang-Mills quartic + cubic C-term) with background Feynman gauge fixing,
transverse scalar sector (Box_X), connection sector, ghost sector (Box_X).
A constant regulator m2 keeps every operator invertible (affine, X-independent).

Run:  python proposals/253-b-trace-bgp-on-shell/verify253.py
Expected final line: ALL CHECKS PASSED (n_checks, n_controls_fired)
"""
import sys
import numpy as np

FAILS = []
NCHK = [0]
NCTRL = [0]


def check(name, ok, info=""):
    NCHK[0] += 1
    print(("PASS " if ok else "FAIL ") + name + ("  " + info if info else ""))
    if not ok:
        FAILS.append(name)


def control(name, fired, info=""):
    """Counterexample tooth: must FIRE (i.e. the identity must FAIL off-hypothesis)."""
    NCTRL[0] += 1
    print(("CTRL-FIRED " if fired else "CTRL-SILENT ") + name + ("  " + info if info else ""))
    if not fired:
        FAILS.append("control:" + name)


# ---------------------------------------------------------------- basis
def herm_basis(N):
    B = []
    for j in range(N):
        E = np.zeros((N, N), complex); E[j, j] = 1; B.append(E)
    for j in range(N):
        for k in range(j + 1, N):
            E = np.zeros((N, N), complex); E[j, k] = E[k, j] = 1 / np.sqrt(2); B.append(E)
            E = np.zeros((N, N), complex); E[j, k] = 1j / np.sqrt(2); E[k, j] = -1j / np.sqrt(2); B.append(E)
    return B


def ip(P, Q):
    return float(np.real(np.trace(P @ Q)))


def com(A, B):
    return A @ B - B @ A


class Model:
    def __init__(self, N, D, rng, m2=1.0, cubic=True):
        self.N, self.D, self.m2 = N, D, m2
        self.E = herm_basis(N)
        self.d1 = len(self.E)          # N^2
        C = np.zeros((D, D, D))
        if cubic:
            c = rng.normal(size=(D, D, D))
            for a in range(D):
                for b in range(D):
                    for e in range(D):
                        # totally antisymmetrise
                        C[a, b, e] = (c[a, b, e] - c[b, a, e] - c[a, e, b] - c[e, b, a] + c[b, e, a] + c[e, a, b]) / 6
        self.C = C

    # vectors in X-space: list of D Hermitian matrices <-> real array of length D*N^2
    def to_mats(self, v):
        d1 = self.d1; T = self._T()
        return [(T @ v[a * d1:(a + 1) * d1]).reshape(self.N, self.N, order="F") for a in range(self.D)]

    def to_vec(self, M):
        T = self._T()
        return np.concatenate([np.real(T.conj().T @ M[a].reshape(-1, order="F")) for a in range(self.D)])

    def rand_X(self, rng, scale=1.0):
        return rng.normal(size=self.D * self.d1) * scale

    # ---------------- tree action (Euclidean, real) and its gradient
    def S_tree(self, x, g2=1.0, mu2=0.0):
        X = self.to_mats(x); D = self.D
        s = 0.0
        for a in range(D):
            for b in range(D):
                F = com(X[a], X[b]); s += 0.25 * float(np.real(np.trace(F @ F.conj().T)))
        sc = 0.0
        for a in range(D):
            for b in range(D):
                for e in range(D):
                    if self.C[a, b, e] != 0:
                        sc += float(np.real(1j / 6 * self.C[a, b, e] * np.trace(com(X[a], X[b]) @ X[e])))
        return (s + sc) / g2 + 0.5 * mu2 * float(x @ x)

    # ---------------- operators (as real symmetric matrices in the orthonormal basis), via superoperators
    def _T(self):
        if not hasattr(self, "_Tm"):
            self._Tm = np.array([E.reshape(-1, order="F") for E in self.E]).T
        return self._Tm

    def _L(self, A):
        return np.kron(np.eye(self.N), A)

    def _R(self, B):
        return np.kron(B.T, np.eye(self.N))

    def _ad(self, A):
        return self._L(A) - self._R(A)

    def _real(self, K, blocks):
        T = self._T()
        TT = np.kron(np.eye(blocks), T)
        M = TT.conj().T @ K @ TT
        assert np.abs(M.imag).max() < 1e-8 * (1 + np.abs(M.real).max())
        M = M.real
        return 0.5 * (M + M.T)

    def A_scalar(self, x):
        X = self.to_mats(x)
        K = sum(self._ad(Xa) @ self._ad(Xa) for Xa in X) + self.m2 * np.eye(self.N ** 2)
        return self._real(K, 1)

    def A_conn(self, x, g2=1.0, with_gf=True, mu2=0.0):
        X = self.to_mats(x); D = self.D; n2 = self.N ** 2
        box = sum(self._ad(Xa) @ self._ad(Xa) for Xa in X)
        K = np.zeros((D * n2, D * n2), complex)
        for b in range(D):
            for a in range(D):
                F = com(X[a], X[b])
                blk = -self._ad(F)                                   # [a^a, F_ab]
                blk = blk - self._ad(X[a]) @ self._ad(X[b])           # [X^a,[a^a,X^b]] = -ad(X^a)ad(X^b) a
                if a == b:
                    blk = blk + box
                for bb in range(D):
                    if self.C[a, bb, b] != 0:
                        blk = blk - 1j * self.C[a, bb, b] * self._ad(X[bb])   # i C [a^a, X^bb]
                blk = blk / g2
                if with_gf:
                    blk = blk + self._ad(X[b]) @ self._ad(X[a])       # [X^b,[X^a,a^a]]
                if a == b:
                    blk = blk + (self.m2 if with_gf else mu2) * np.eye(n2)
                K[b * n2:(b + 1) * n2, a * n2:(a + 1) * n2] = blk
        return self._real(K, D)

    def A_ghost(self, x):
        return self.A_scalar(x)


def ensure_pd(model, x):
    """Choose the constant (X-independent) regulator so every operator is positive definite at x."""
    model.m2 = 0.0
    lmin = min(np.linalg.eigvalsh(model.A_conn(x)).min(), np.linalg.eigvalsh(model.A_scalar(x)).min())
    model.m2 = max(1.0, 1.0 - lmin)
    return model.m2


def sectors(model, include_ghost=True):
    s = [(1.0, model.A_scalar), (1.0, model.A_conn)]
    if include_ghost:
        s.append((-2.0, model.A_ghost))
    return s


def Gamma1(model, x, secs):
    return sum(w * 0.5 * np.linalg.slogdet(A(x))[1] for w, A in secs)


def d2S_exact(model, x, v, u, g2=1.0, mu2=0.0):
    """Mixed second derivative of the (degree<=4) tree action, exact 5-point stencil, unit steps."""
    def q(w):
        f = [model.S_tree(x + t * w, g2=g2, mu2=mu2) for t in (-2, -1, 0, 1, 2)]
        return (-f[4] + 16 * f[3] - 30 * f[2] + 16 * f[1] - f[0]) / 12
    return (q(v + u) - q(v - u)) / 4


def DA(A, x, u):            # exact for A quadratic in x
    return 0.5 * (A(x + u) - A(x - u))


def D2A(A, x, v, u):        # exact for A quadratic in x
    return A(x + v + u) - A(x + v) - A(x + u) + A(x)


def main():
    rng = np.random.default_rng(253)

    # ================= T1: degree <= 2 in X (affine in (X, X(x)X)) for every sector, with C-term
    for N in (2, 3):
        mod = Model(N, 4, rng, m2=1.0, cubic=True)
        x, v = mod.rand_X(rng), mod.rand_X(rng)
        for name, A in (("scalar", mod.A_scalar), ("conn", mod.A_conn)):
            f = [A(x + t * v) for t in (0, 1, 2, 3)]
            third = f[3] - 3 * f[2] + 3 * f[1] - f[0]
            second = f[2] - 2 * f[1] + f[0]
            check(f"T1 third difference of A_{name}(X+tV) vanishes N={N}", np.abs(third).max() < 1e-9 * (1 + np.abs(f[0]).max()),
                  f"max|D3|={np.abs(third).max():.2e}")
            check(f"T1 second difference nonzero (genuinely quadratic) A_{name} N={N}", np.abs(second).max() > 1e-3,
                  f"max|D2|={np.abs(second).max():.2e}")
        # tooth: ln det A (not polynomial) has nonzero third difference
        g = [np.linalg.slogdet(mod.A_scalar(x + t * v))[1] for t in (0, 1, 2, 3)]
        control("T1 tooth: ln det A is not quadratic in X", abs(g[3] - 3 * g[2] + 3 * g[1] - g[0]) > 1e-6)
        # self-consistency: connection Hessian (no gf, no C, no m2) equals d^2 S_tree
        mod0 = Model(N, 4, rng, m2=0.0, cubic=True)
        x0, a0 = mod0.rand_X(rng), mod0.rand_X(rng)
        H = mod0.A_conn(x0, with_gf=False)
        h = 1e-3
        fd = (mod0.S_tree(x0 + h * a0) - 2 * mod0.S_tree(x0) + mod0.S_tree(x0 - h * a0)) / h ** 2
        check(f"T1 A_conn(no gf) is the Hessian of S_tree (YM+C) N={N}", abs(a0 @ H @ a0 - fd) < 1e-4 * (1 + abs(fd)),
              f"{a0 @ H @ a0:.6f} vs {fd:.6f}")

    # ================= T2: normalised replica, S_D = -Tr(G P), for two covers with partial trace P
    mod = Model(3, 4, rng, m2=1.0)
    x = mod.rand_X(rng, 0.7)
    ensure_pd(mod, x)
    A = mod.A_scalar(x); G = np.linalg.inv(A)
    u = mod.rand_X(rng)
    P = DA(mod.A_scalar, x, u)
    n_ = A.shape[0]

    def W_case1(n):   # Ptilde_n = P (x) E_11 : ln det = ln det(A + cP) + (n-1) ln det A
        c = 1 / n - n
        return -0.5 * (np.linalg.slogdet(A + c * P)[1] + (n - 1) * np.linalg.slogdet(A)[1]) + 0.5 * n * np.linalg.slogdet(A)[1]

    def W_case2(n):   # Ptilde_n = (P/n) (x) I_n : ln det = n ln det(A + cP/n)
        c = 1 / n - n
        return -0.5 * n * np.linalg.slogdet(A + c * P / n)[1] + 0.5 * n * np.linalg.slogdet(A)[1]

    # integer-n cover check of the closed forms
    for nint in (2, 3):
        c = 1 / nint - nint
        E11 = np.zeros((nint, nint)); E11[0, 0] = 1
        cov1 = np.kron(np.eye(nint), A) + c * np.kron(E11, P)
        cov2 = np.kron(np.eye(nint), A) + c * np.kron(np.eye(nint), P / nint)
        w1 = -0.5 * np.linalg.slogdet(cov1)[1] + 0.5 * nint * np.linalg.slogdet(A)[1]
        w2 = -0.5 * np.linalg.slogdet(cov2)[1] + 0.5 * nint * np.linalg.slogdet(A)[1]
        check(f"T2 closed form = integer cover n={nint} (case1)", abs(w1 - W_case1(nint)) < 1e-9)
        check(f"T2 closed form = integer cover n={nint} (case2)", abs(w2 - W_case2(nint)) < 1e-9)
    hh = 1e-5
    for nm, W in (("case1", W_case1), ("case2", W_case2)):
        SD = W(1.0) - (W(1 + hh) - W(1 - hh)) / (2 * hh)
        check(f"T2 S_D=(1-n d_n)W|_1 = -Tr(G P) [{nm}]", abs(SD + np.trace(G @ P)) < 1e-6, f"{SD:.8f} vs {-np.trace(G @ P):.8f}")
    # S_D = -2 D Gamma_1[u] (single sector), by finite difference of (1/2) ln det
    h = 1e-5
    dG = (0.5 * np.linalg.slogdet(mod.A_scalar(x + h * u))[1] - 0.5 * np.linalg.slogdet(mod.A_scalar(x - h * u))[1]) / (2 * h)
    check("T2 S_D = -2 D Gamma_1(X)[u] (transported tip)", abs(-np.trace(G @ P) + 2 * dG) < 1e-6)

    # ================= T3: transported tip response = -2 Hess_X Gamma_1[dX,u]; split into fixed-P + dP
    for N in (2, 3, 4):
        for seed_scale in (0.4, 1.0):
            mod = Model(N, 4, rng, m2=1.0)
            x = mod.rand_X(rng, seed_scale); dX = mod.rand_X(rng); u = mod.rand_X(rng)
            ensure_pd(mod, x)
            for name, Af in (("scalar", mod.A_scalar), ("conn", mod.A_conn)):
                def SD(xx):
                    return -np.trace(np.linalg.solve(Af(xx), DA(Af, xx, u)))
                h = 1e-5
                resp = (SD(x + h * dX) - SD(x - h * dX)) / (2 * h)
                A0 = Af(x); G0 = np.linalg.inv(A0)
                B = DA(Af, x, dX); P = DA(Af, x, u); dP = D2A(Af, x, dX, u)
                fixedP = np.trace(G0 @ B @ G0 @ P)
                hess = 0.5 * (-np.trace(G0 @ B @ G0 @ P) + np.trace(G0 @ dP))
                # independent: mixed finite difference of (1/2) ln det
                def g1(xx):
                    return 0.5 * np.linalg.slogdet(Af(xx))[1]
                k = 1e-4
                mixed = (g1(x + k * dX + k * u) - g1(x + k * dX - k * u) - g1(x - k * dX + k * u) + g1(x - k * dX - k * u)) / (4 * k * k)
                sc = 1 + abs(resp)
                check(f"T3 dS_D = -2 Hess_X Gamma1[dX,u] (analytic) N={N} s={seed_scale} {name}", abs(resp + 2 * hess) < 1e-5 * sc,
                      f"resp={resp:.6e} -2H={-2 * hess:.6e}")
                check(f"T3 dS_D = -2 Hess_X Gamma1[dX,u] (fd ln det) N={N} s={seed_scale} {name}", abs(resp + 2 * mixed) < 1e-4 * sc,
                      f"-2H_fd={-2 * mixed:.6e}")
                check(f"T3 dS_D = Tr(GBGP) - Tr(G dP) N={N} s={seed_scale} {name}", abs(resp - (fixedP - np.trace(G0 @ dP))) < 1e-5 * sc)
                control(f"T3 tooth: fixed-P response != transported response N={N} s={seed_scale} {name}",
                        abs(fixedP - resp) > 1e-6 * sc, f"Tr(G dP)={np.trace(G0 @ dP):.3e}")

    # tooth: a tip NOT of the form DA[u] (random symmetric) has no displacement representation in general
    mod = Model(2, 4, rng, m2=1.0)
    x = mod.rand_X(rng)
    ensure_pd(mod, x)
    Af = mod.A_conn
    n = Af(x).shape[0]
    Ls = np.array([DA(Af, x, e).ravel() for e in np.eye(len(x))]).T   # columns DA[e_i]
    Prand = rng.normal(size=(n, n)); Prand = Prand + Prand.T
    coef, res, rk, _ = np.linalg.lstsq(Ls, Prand.ravel(), rcond=None)
    resid = np.linalg.norm(Ls @ coef - Prand.ravel()) / np.linalg.norm(Prand)
    control("T3 tooth: generic symmetric P is not DA(X)[u] for any u (range deficiency)", resid > 1e-3,
            f"rank DA={rk} of {n * (n + 1) // 2} sym dims, rel resid={resid:.3f}")

    # ================= T4: fixed P = L(w) (H2): Fisher form; xi-kernel trivial for positive weights
    mod = Model(3, 4, rng, m2=1.0)
    x = mod.rand_X(rng)
    ensure_pd(mod, x)
    for name, Af in (("scalar", mod.A_scalar), ("conn", mod.A_conn)):
        A0 = Af(x); G0 = np.linalg.inv(A0)
        mins = []
        for _ in range(20):
            B = DA(Af, x, mod.rand_X(rng))
            mins.append(np.trace(G0 @ B @ G0 @ B) / max(np.trace(B @ B), 1e-30))
            # equality with -2 * second derivative of (1/2)ln det(A + sB)
        B = DA(Af, x, mod.rand_X(rng))
        s = 1e-4
        sec = (0.5 * np.linalg.slogdet(A0 + s * B)[1] - np.linalg.slogdet(A0)[1] + 0.5 * np.linalg.slogdet(A0 - s * B)[1]) / s ** 2
        check(f"T4 -2 d2/ds2 (1/2)ln det(A+sB) = Tr(GBGB) [{name}]", abs(-2 * sec - np.trace(G0 @ B @ G0 @ B)) < 1e-4 * (1 + abs(sec)))
        check(f"T4 Tr(GBGB)/Tr(BB) > 0 on 20 random B in Ran DA [{name}]", min(mins) > 0, f"min ratio={min(mins):.3e}")
    # informational (no claim): conn + ghost(-2) weighted Fisher form at sampled directions
    secs = [(1.0, mod.A_conn), (-2.0, mod.A_ghost)]
    vals = []
    for _ in range(40):
        vv = mod.rand_X(rng); tot = 0.0
        for w, Af in secs:
            A0 = Af(x); G0 = np.linalg.inv(A0); B = DA(Af, x, vv)
            tot += w * np.trace(G0 @ B @ G0 @ B)
        vals.append(tot)
    print(f"INFO T4 conn+ghost(-2) weighted Fisher form at 40 samples: #pos={sum(t > 0 for t in vals)} #neg={sum(t < 0 for t in vals)} (no claim made)")

    # ================= T5: one-loop shell. Gamma = S_tree/g2 + Gamma_1 (single scalar-type sector set: scalar + conn)
    for N in (2, 3):
        mod = Model(N, 4, rng, m2=1.0)
        x = mod.rand_X(rng, 0.6)
        ensure_pd(mod, x)
        secs = sectors(mod, include_ghost=False)
        dim = len(x)
        I = np.eye(dim)

        def hessG1(xx):
            Hm = np.zeros((dim, dim))
            data = []
            for w, Af in secs:
                A0 = Af(xx); G0 = np.linalg.inv(A0)
                Es = [DA(Af, xx, I[i]) for i in range(dim)]
                GE = [G0 @ E for E in Es]
                data.append((w, Af, G0, Es, GE))
            for i in range(dim):
                for j in range(i, dim):
                    val = 0.0
                    for w, Af, G0, Es, GE in data:
                        val += w * 0.5 * (-np.trace(GE[i] @ GE[j]) + np.trace(G0 @ D2A(Af, xx, I[i], I[j])))
                    Hm[i, j] = Hm[j, i] = val
            return Hm

        def resp_transport(xx, dX, u):
            # response of S_D (summed over sectors, weights w) with tip transported along fixed u
            def SD(xv):
                return sum(-w * np.trace(np.linalg.solve(Af(xv), DA(Af, xv, u))) for w, Af in secs)
            h = 1e-5
            return (SD(xx + h * dX) - SD(xx - h * dX)) / (2 * h)

        HG1 = hessG1(x)
        HS = mod.A_conn(x, with_gf=False)  # Hessian of S_tree at g2 = 1 (with_gf=False uses mu2 = 0)
        # exact zero modes: the translations X^a -> X^a + c^a 1 leave S_tree and every operator invariant
        tr = []
        for a in range(4):
            M = [np.zeros((N, N), complex) for _ in range(4)]; M[a] = np.eye(N)
            tr.append(mod.to_vec(M))
        tr = np.array(tr).T
        check(f"T5 translations are exact zero modes of HS and HessGamma1 N={N}",
              np.abs(HS @ tr).max() < 1e-9 * (1 + np.abs(HS).max()) and np.abs(HG1 @ tr).max() < 1e-9 * (1 + np.abs(HG1).max()))
        Qf, _ = np.linalg.qr(np.hstack([tr, rng.normal(size=(dim, dim - tr.shape[1]))]))
        V = Qf[:, tr.shape[1]:]                       # orthonormal basis of the complement of the translations
        dX, u = V @ rng.normal(size=V.shape[1]), V @ rng.normal(size=V.shape[1])
        r = resp_transport(x, dX, u)
        check(f"T5 summed-sector response = -2 dX.HessGamma1.u N={N}", abs(r + 2 * dX @ HG1 @ u) < 1e-5 * (1 + abs(r)),
              f"{r:.6e} vs {-2 * dX @ HG1 @ u:.6e}")
        check(f"T5 HS = Hessian of S_tree (exact stencil) N={N}", abs(dX @ HS @ u - d2S_exact(mod, x, dX, u)) < 1e-8 * (1 + abs(dX @ HS @ u)))
        for g2 in (0.5, 2.0):
            Htot = V.T @ (HS / g2 + HG1) @ V
            cond = np.linalg.cond(Htot)
            dJr = rng.normal(size=V.shape[1])
            dXr = np.linalg.solve(Htot, dJr)
            sc = np.linalg.norm(dXr); dXr = dXr / sc; dJr = dJr / sc
            dXs, dJ = V @ dXr, V @ dJr
            check(f"T5 dXs solves the linearised one-loop equation with source dJ N={N} g2={g2}",
                  np.linalg.norm((HS / g2 + HG1) @ dXs - dJ) < 1e-8 * (1 + np.linalg.norm(dJ)), f"cond={cond:.1e} |dJ|={np.linalg.norm(dJ):.3e}")
            r_nc = resp_transport(x, dXs, u)
            tree = d2S_exact(mod, x, dXs, u, g2=g2)
            pred_nc = 2 * tree - 2 * dJ @ u
            check(f"T5 on shell, tree not carried: dS = 2 D2S[dX,u] - 2<dJ,u>  N={N} g2={g2}", abs(r_nc - pred_nc) < 1e-5 * (1 + abs(r_nc)),
                  f"{r_nc:.6e} vs {pred_nc:.6e}")
            check(f"T5 nonvacuous: |dS| and |2<dJ,u>| both O(1e-2) or larger N={N} g2={g2}", abs(r_nc) > 1e-2 and abs(2 * dJ @ u) > 1e-3,
                  f"|dS|={abs(r_nc):.3e} |2dJu|={abs(2 * dJ @ u):.3e}")
            r_c = r_nc - 2 * tree        # tree carried at order (1/n - n): extra -2 D2S[dX,u]
            check(f"T5 on shell, tree carried: dS = -2<dJ,u>  N={N} g2={g2}", abs(r_c + 2 * dJ @ u) < 1e-5 * (1 + abs(r_c)),
                  f"{r_c:.6e} vs {-2 * dJ @ u:.6e}")
            dXo = V @ rng.normal(size=V.shape[1]); dXo /= np.linalg.norm(dXo)
            r_off = resp_transport(x, dXo, u) - 2 * d2S_exact(mod, x, dXo, u, g2=g2)
            control(f"T5 tooth: off-shell dX gives dS != -2<dJ,u> (tree carried) N={N} g2={g2}", abs(r_off + 2 * dJ @ u) > 1e-4,
                    f"{r_off:.3e} vs {-2 * dJ @ u:.3e}")

        # sourceless nontrivial shell + tip along a tree zero mode (in the translation complement)
        HSr = V.T @ HS @ V; HGr = V.T @ HG1 @ V; Ir = np.eye(V.shape[1])
        ev, evec = np.linalg.eigh(HSr)
        k0 = len(ev) // 2
        u0r = evec[:, k0]; mu2 = -ev[k0]
        HS0r = HSr + mu2 * Ir                         # tree mass shift: u0 becomes a tree zero mode
        check(f"T5 constructed tree zero mode u0 N={N}", np.linalg.norm(HS0r @ u0r) < 1e-9 * (1 + np.abs(HSr).max()))
        def lam(gg):
            return np.linalg.eigvalsh(HS0r / gg + HGr)
        grid = np.geomspace(0.02, 200, 600)
        negs = [int((lam(gg) < 0).sum()) for gg in grid]
        found = None
        for i in range(len(grid) - 1):
            if negs[i] != negs[i + 1]:
                lo, hi = grid[i], grid[i + 1]
                for _ in range(200):
                    mid = np.sqrt(lo * hi)
                    if int((lam(mid) < 0).sum()) == negs[i]:
                        lo = mid
                    else:
                        hi = mid
                found = np.sqrt(lo * hi)
                break
        check(f"T5 found coupling with a sourceless one-loop shell direction N={N}", found is not None)
        if found is not None:
            Ht = HS0r / found + HGr
            w_, V_ = np.linalg.eigh(Ht)
            k = np.argmin(np.abs(w_)); dX0r = V_[:, k]
            check(f"T5 dX0 is on the sourceless shell N={N}", abs(w_[k]) < 1e-7 * np.abs(w_).max(), f"lambda={w_[k]:.2e}")
            dX0, u0 = V @ dX0r, V @ u0r
            nB = np.abs(DA(mod.A_conn, x, dX0)).max()
            check(f"T5 dX0 is not a trivial direction (B != 0) N={N}", nB > 1e-3, f"max|B|={nB:.3e}")
            r0 = resp_transport(x, dX0, u0)           # tree not carried; equals -2 dX0.HG1.u0 = 2 dX0.HS0.u0/g2 = 0
            check(f"T5 sourceless shell + tree-zero-mode tip => dS_D = 0 (fd response) N={N}", abs(r0) < 1e-5, f"dS={r0:.2e}")
            u1 = V @ rng.normal(size=V.shape[1])
            r1 = resp_transport(x, dX0, u1)
            control(f"T5 tooth: same dX0, generic tip u => dS_D != 0 N={N}", abs(r1) > 1e-3, f"dS={r1:.3e}")
            dXr2 = V @ rng.normal(size=V.shape[1])
            r2 = resp_transport(x, dXr2, u0)
            control(f"T5 tooth: off-shell dX, tree-zero-mode tip => dS_D != 0 N={N}", abs(r2) > 1e-3, f"dS={r2:.3e}")

    # ================= T6: tip transported along the gauge orbit u(X) = [L, X]: S_D == 0 identically
    for N in (2, 3):
        mod = Model(N, 4, rng, m2=1.0)
        x = mod.rand_X(rng)
        ensure_pd(mod, x)
        Lh = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N)); Lam = 1j * (Lh + Lh.conj().T) / 2  # antihermitian
        Lam = Lam - np.trace(Lam) / N * np.eye(N)
        def ufield(xx):
            return mod.to_vec([com(Lam, Xa) for Xa in mod.to_mats(xx)])
        for name, Af in (("scalar", mod.A_scalar), ("conn", mod.A_conn)):
            uX = ufield(x)
            sd = -np.trace(np.linalg.solve(Af(x), DA(Af, x, uX)))
            check(f"T6 gauge-orbit tip gives S_D = 0 N={N} {name}", abs(sd) < 1e-8, f"S_D={sd:.2e}")
            dX = mod.rand_X(rng)
            A0 = Af(x); G0 = np.linalg.inv(A0)
            hess = 0.5 * (-np.trace(G0 @ DA(Af, x, dX) @ G0 @ DA(Af, x, uX)) + np.trace(G0 @ D2A(Af, x, dX, uX)))
            control(f"T6 tooth: fixed u = [L,X] (not transported along the orbit) gives -2Hess != 0 N={N} {name}", abs(hess) > 1e-6,
                    f"-2H={-2 * hess:.3e}")
            # transport term: -2 D Gamma1[Du(dX)] cancels it
            DudX = mod.to_vec([com(Lam, Xa) for Xa in mod.to_mats(dX)])
            dGam = 0.5 * np.trace(G0 @ DA(Af, x, DudX))
            check(f"T6 -2Hess[dX,u] - 2 DGamma1[Du dX] = 0 along the orbit N={N} {name}", abs(-2 * hess - 2 * dGam) < 1e-8,
                  f"sum={-2 * hess - 2 * dGam:.2e}")

    print()
    if FAILS:
        print("FAILURES:", FAILS)
        print(f"SOME CHECKS FAILED ({NCHK[0]} checks, {NCTRL[0]} controls)")
        sys.exit(1)
    print(f"ALL CHECKS PASSED ({NCHK[0]} checks, {NCTRL[0]} controls fired)")


if __name__ == "__main__":
    main()
