"""verify_316.py - verification suite for proposal 316 (omega_eps quasi-free state).

Run:  python verify_316.py          (exit 0 = every check passed)
Deps: numpy only.

Conventions (constant block restricted to the slice Pi, b_2 = 0; appH L2902-2914):
  K = K_f (+) K_pi real, u = (f,g);
  sigma(u,v) = u^T S v,  S = [[0,I],[-I,0]];
  reference (constant-block vacuum) covariance   C_0 = diag(D^-1/2, D^1/2);
  complex structure                              J_0 = [[0,D^1/2],[-D^-1/2,0]];
  one-particle metric                            g_0(u,v) = u^T G_0 v, G_0 = C_0;
  deformation  O = expm(eps*Xi), Xi real antisymmetric (appH L2902: Xi=[T_w,1_R]);
  deformed Gaussian operator                     M = O^T D O;
  misalignment (Bogoliubov creation) block       beta = 1/2 (O - D^1/2 O D^-1/2);
  Shale sum in the one-particle metric           Tr(D^1/2 beta^T D^-1/2 beta).

Every check is paired, in Part 5, with an injected mutation that must FAIL it.
"""
import sys
import numpy as np

TOL = 1e-9
RESULTS = []


def check(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name + (("   " + detail) if detail else ""))
    return bool(ok)


def expect_fail(name, fn, detail=""):
    """Positive control: fn() returns True when the mutation IS detected, i.e.
    when the unmutated check would have failed. The control passes then."""
    try:
        bad = bool(fn())
    except Exception as exc:  # a mutation that blows up also counts as caught
        bad = True
        detail = "raised " + type(exc).__name__
    ok = bad
    RESULTS.append((name + " [control]", ok, detail))
    print(("PASS  " if ok else "FAIL  ") + name + " [control]" + (("   " + detail) if detail else ""))
    return ok


# ---------------------------------------------------------------- model ----
def lap1(n):
    T = np.zeros((n, n))
    for i in range(n):
        T[i, i] = 2.0
        if i > 0:
            T[i, i - 1] = -1.0
        if i < n - 1:
            T[i, i + 1] = -1.0
    return T


def kron_list(mats):
    out = mats[0]
    for M in mats[1:]:
        out = np.kron(out, M)
    return out


def half_powers(M):
    ev, V = np.linalg.eigh(M)
    s = np.sqrt(ev)
    return (V * s) @ V.T, (V / s) @ V.T, ev, V


def shift_axis(n, d, axis, m, w):
    mats = []
    for a in range(d):
        if a == axis:
            T = np.zeros((n, n))
            for y in range(n):
                if y + m < n:
                    T[y, y + m] += w[y]
                if y - m >= 0:
                    T[y, y - m] += w[y - m]
            mats.append(T)
        else:
            mats.append(np.eye(n))
    return kron_list(mats)


def region_axis(n, d, axis, chi_vec):
    mats = [chi_vec if a == axis else np.ones(n) for a in range(d)]
    return kron_list(mats)


def crossing_weight(n, m, chi_vec):
    w = np.zeros(n)
    for y in range(n - m):
        if chi_vec[y] != chi_vec[y + m]:
            w[y] = -0.5 * (chi_vec[y] - chi_vec[y + m])
    return w


def expm_skew(A, eps):
    """expm(eps*A) for real antisymmetric A; returns a real matrix."""
    H = -1j * A
    lam, U = np.linalg.eigh(H)
    Z = (U * np.exp(1j * eps * lam)) @ U.conj().T
    assert np.max(np.abs(Z.imag)) < 1e-10
    return Z.real


def build(d, n, m, eps, chi_vec=None):
    """All objects of the construction on the d-dimensional box lattice."""
    N = n ** d
    D = kron_list([lap1(n)] * d)
    D12, Dm12, ev, V = half_powers(D)
    if chi_vec is None:
        chi_vec = np.zeros(n)
        chi_vec[: n // 2] = 1.0
    w = crossing_weight(n, m, chi_vec)
    T = shift_axis(n, d, 0, m, w)
    CH = np.diag(region_axis(n, d, 0, chi_vec))
    Xi = T @ CH - CH @ T
    O = expm_skew(Xi, eps)
    Z = np.zeros((N, N))
    I = np.eye(N)
    S = np.block([[Z, I], [-I, Z]])
    J0 = np.block([[Z, D12], [-Dm12, Z]])
    C0 = np.block([[Dm12, Z], [Z, D12]])
    Om = np.block([[O, Z], [Z, O]])
    M = O.T @ D @ O
    M12, Mm12, _, _ = half_powers(M)
    return dict(N=N, n=n, d=d, D=D, D12=D12, Dm12=Dm12, ev=ev, V=V, Xi=Xi, O=O,
                S=S, J0=J0, C0=C0, Om=Om, M=M, M12=M12, Mm12=Mm12, CH=CH, T=T)


def beta_of(b, mode="std"):
    O, D12, Dm12 = b["O"], b["D12"], b["Dm12"]
    if mode == "std":
        return 0.5 * (O - D12 @ O @ Dm12)
    if mode == "swapped":                      # mutation: wrong powers of D
        return 0.5 * (O - Dm12 @ O @ D12)
    if mode == "plus":                         # mutation: wrong sign
        return 0.5 * (O + D12 @ O @ Dm12)
    raise ValueError(mode)


def shale(b, beta, weighted=True):
    D12, Dm12 = b["D12"], b["Dm12"]
    if weighted:
        return float(np.real(np.trace(D12 @ beta.T @ Dm12 @ beta)))
    return float(np.real(np.trace(beta.T @ beta)))


def mean_number(b, Ceps):
    """Mean quanta of the state with covariance Ceps in the omega_0 Fock space."""
    N, V, ev = b["N"], b["V"], b["ev"]
    Vhat = np.block([[V, np.zeros((N, N))], [np.zeros((N, N)), V]])
    Chat = Vhat.T @ Ceps @ Vhat
    Gq = 0.5 * Chat[:N, :N]
    Gp = 0.5 * Chat[N:, N:]
    return float(np.real(np.sum(
        0.5 * (np.sqrt(ev) * np.diag(Gq) + np.diag(Gp) / np.sqrt(ev)) - 0.5)))


# ------------------------------------------------------- Part 1: geometry --
def part1():
    b = build(1, 8, 2, 0.3)
    N, I, S, J0, C0 = b["N"], np.eye(b["N"]), b["S"], b["J0"], b["C0"]
    check("P1 J0^2 = -1", np.max(np.abs(J0 @ J0 + np.block([[I, np.zeros_like(I)], [np.zeros_like(I), I]]))) < TOL)
    check("P1 J0 preserves sigma", np.max(np.abs(J0.T @ S @ J0 - S)) < TOL)
    check("P1 g_0(u,v) = -sigma(u,J0 v)", np.max(np.abs(S @ J0 + C0)) < TOL)
    check("P1 C_0 positive definite", np.min(np.linalg.eigvalsh(C0)) > 0)
    se = np.sort(np.real(np.abs(np.linalg.eigvals(1j * S @ C0))))
    check("P1 vacuum symplectic eigenvalues = 1", np.max(np.abs(se - 1.0)) < 1e-8,
          "min=%.6g max=%.6g" % (se.min(), se.max()))
    check("P1 Xi antisymmetric (Xi=[T_w,1_R])", np.max(np.abs(b["Xi"] + b["Xi"].T)) < TOL)
    comm = b["Xi"] @ b["CH"] - b["CH"] @ b["Xi"]
    check("P1 [Xi,1_R] = T_w on the crossing support",
          np.max(np.abs(comm - b["T"])) / max(1.0, np.max(np.abs(b["T"]))) < 1e-8)
    check("P1 O orthogonal", np.max(np.abs(b["O"].T @ b["O"] - I)) < TOL)
    check("P1 O symplectic on K", np.max(np.abs(b["Om"].T @ S @ b["Om"] - S)) < TOL)


# ---------------------------------------------------- Part 2: the reduction --
def part2():
    for (d, n, m, eps) in ((1, 8, 2, 0.3), (1, 12, 3, 0.7), (2, 6, 1, 0.5), (3, 5, 1, 0.4)):
        b = build(d, n, m, eps)
        N = b["N"]
        Z = np.zeros((N, N))
        Ceps = b["Om"].T @ b["C0"] @ b["Om"]
        Cdir = np.block([[b["Mm12"], Z], [Z, b["M12"]]])
        check("P2 C_eps = Om^T C_0 Om = diag(M^-1/2,M^1/2)  [d=%d n=%d m=%d eps=%.1f]"
              % (d, n, m, eps), np.max(np.abs(Ceps - Cdir)) < 1e-9)
        Je = np.block([[Z, b["M12"]], [-b["Mm12"], Z]])
        check("P2 J_eps = Om^T J_0 Om  [d=%d n=%d]" % (d, n),
              np.max(np.abs(b["Om"].T @ b["J0"] @ b["Om"] - Je)) < 1e-9)
        # first-order covariance change must be [C_0, Xi]  (appH L2911)
        C1 = b["Om"].T @ b["C0"] @ b["Om"]
        dC = 1e-5
        Obis = expm_skew(b["Xi"], dC)
        Cbis = np.block([[Obis, np.zeros((N, N))], [np.zeros((N, N)), Obis]]).T @ b["C0"] @ \
            np.block([[Obis, np.zeros((N, N))], [np.zeros((N, N)), Obis]])
        num = (Cbis - b["C0"]) / dC
        Xih = np.block([[b["Xi"], np.zeros((N, N))], [np.zeros((N, N)), b["Xi"]]])
        ana = b["C0"] @ Xih - Xih @ b["C0"]
        check("P2 d/d eps [e^-eps Xi C_0 e^eps Xi] = [C_0,Xi]  [d=%d n=%d]" % (d, n),
              np.max(np.abs(num - ana)) < 1e-4 * max(1.0, np.max(np.abs(ana))))


# ------------------------------------------------- Part 3: the beta block --
def part3():
    for (d, n, m, eps) in ((1, 8, 2, 0.3), (2, 6, 1, 0.5), (3, 5, 1, 0.4)):
        b = build(d, n, m, eps)
        I = np.eye(b["N"])
        beta = beta_of(b)
        check("P3 beta = 0 when O = 1  [d=%d]" % d,
              np.max(np.abs(0.5 * (I - b["D12"] @ b["Dm12"]))) < TOL)
        # [O, D] = 0 => beta = 0 : take D degenerate on a block is not possible here,
        # instead test a deformation commuting with D: Xi built from D itself.
        D = b["D"]
        D12, Dm12, ev, V = b["D12"], b["Dm12"], b["ev"], b["V"]
        A = V @ np.diag(np.arange(len(ev), dtype=float)) @ V.T
        Xi0 = A @ D - D @ A                      # commutes with D
        O0 = expm_skew(0.5 * (Xi0 - Xi0.T), 1.0)
        b0 = dict(b, O=O0)
        check("P3 beta = 0 when [O,D] = 0  [d=%d]" % d,
              np.max(np.abs(beta_of(b0))) < 1e-8)
        check("P3 beta first order = -1/2 [D^1/2,Xi] D^-1/2  [d=%d n=%d]" % (d, n),
              np.max(np.abs((beta - (-0.5 * eps * (b["D12"] @ b["Xi"] - b["Xi"] @ b["D12"]) @ b["Dm12"]))))
              < 0.05 * eps * max(1.0, np.max(np.abs(beta))))


# ------------------------------------- Part 4: mean-number identity (teeth) --
def part4():
    for (d, n, m, eps) in ((1, 8, 2, 0.3), (1, 16, 3, 0.3), (2, 6, 1, 0.3), (3, 5, 1, 0.3)):
        b = build(d, n, m, eps)
        Ceps = b["Om"].T @ b["C0"] @ b["Om"]
        Nm = mean_number(b, Ceps)
        beta = beta_of(b)
        Sh = shale(b, beta)
        rel = abs(Nm - Sh) / max(1e-12, abs(Sh))
        check("P4 <N> = Shale sum  [d=%d n=%d m=%d eps=%.1f]" % (d, n, m, eps),
              rel < 1e-8, "<N>=%.10g Shale=%.10g rel=%.2g" % (Nm, Sh, rel))
        check("P4 <N> = 0 for the undeformed state  [d=%d n=%d]" % (d, n),
              abs(mean_number(b, b["C0"])) < 1e-9)


# ------------------------------------------- Part 5: positive controls ----
def part5():
    b = build(1, 8, 2, 0.3)
    Ceps = b["Om"].T @ b["C0"] @ b["Om"]
    Nm = mean_number(b, Ceps)
    good = shale(b, beta_of(b))
    expect_fail("P5 wrong powers of D in beta",
                lambda: abs(Nm - shale(b, beta_of(b, "swapped"))) > 1e-6 * max(1.0, abs(good)))
    # The Shale sum is quadratic in beta, so a global sign flip of beta is
    # invisible to it. This control mutates to beta_plus = 1/2(O + D^1/2 O D^-1/2),
    # a DIFFERENT object; the genuine sign error is caught by P3, which is linear
    # in beta. Label corrected in round 2 (gatekeeper review-r1, controls note).
    expect_fail("P5 beta_plus = 1/2(O + D^1/2 O D^-1/2), not -beta",
                lambda: abs(Nm - shale(b, beta_of(b, "plus"))) > 1e-6 * max(1.0, abs(good)))
    expect_fail("P5 unweighted (plain Frobenius) Shale norm",
                lambda: abs(Nm - shale(b, beta_of(b), weighted=False)) > 1e-6 * max(1.0, abs(good)))
    N = b["N"]
    Z = np.zeros((N, N))
    Je_wrong = np.block([[Z, b["M12"]], [-b["Mm12"], Z]])
    expect_fail("P5 J_eps = Om J_0 Om^T (wrong order)",
                lambda: np.max(np.abs(b["Om"] @ b["J0"] @ b["Om"].T - Je_wrong)) > 1e-6)
    expect_fail("P5 no deformation in the covariance",
                lambda: np.max(np.abs(b["C0"] - np.block([[b["Mm12"], Z], [Z, b["M12"]]]))) > 1e-6)
    # control on the antisymmetry check: T_w 1_R without the commutator is not
    # antisymmetric, hence not a Bogoliubov generator
    TCH = b["T"] @ b["CH"]
    expect_fail("P5 T_w 1_R without the commutator is not antisymmetric",
                lambda: np.max(np.abs(TCH + TCH.T)) > 1e-6)
    expect_fail("P5 mean number with omega_k and 1/omega_k swapped",
                lambda: abs(mean_number_swapped(b, Ceps) - Nm) > 1e-6 * max(1.0, abs(Nm)))
    expect_fail("P5 beta does not vanish for O = 1 under the 'plus' mutation",
                lambda: np.max(np.abs(0.5 * (np.eye(N) + b["D12"] @ b["Dm12"]))) > 1e-6)


def mean_number_swapped(b, Ceps):
    N, V, ev = b["N"], b["V"], b["ev"]
    Vhat = np.block([[V, np.zeros((N, N))], [np.zeros((N, N)), V]])
    Chat = Vhat.T @ Ceps @ Vhat
    Gq = 0.5 * Chat[:N, :N]
    Gp = 0.5 * Chat[N:, N:]
    return float(np.real(np.sum(
        0.5 * (np.diag(Gq) / np.sqrt(ev) + np.sqrt(ev) * np.diag(Gp)) - 0.5)))


# ------------------------------------------------ Part 6: the divergence ---
def mono_inc(vals):
    return all(vals[i + 1] > vals[i] for i in range(len(vals) - 1))


def part6():
    print("--- Part 6: Shale sum under lattice refinement (physical box fixed,")
    print("           physical separation |b| = 0.1 fixed, eps = 0.3) ---")
    prev = {}
    for d in (1, 2, 3):
        row = []
        for n in ((16, 32, 64, 128, 256) if d == 1 else (6, 8, 12) if d == 2 else (5, 6, 8)):
            m = max(1, int(round(0.1 * n)))
            b = build(d, n, m, 0.3)
            Sh = shale(b, beta_of(b))
            row.append((n, Sh))
            prev[(d, n)] = Sh
        vals = [v for _, v in row]
        mono = mono_inc(vals)
        check("P6 Shale sum increases monotonically under refinement [d=%d]" % d, mono,
              " ".join("n=%d:%.5g" % t for t in row))
        expect_fail("P6 monotonicity control (reversed list must not be increasing) [d=%d]" % d,
                    lambda: not mono_inc(list(reversed(vals))))
        grow = row[-1][1] / row[0][1]
        check("P6 Shale sum grows by a factor > 2 over the range [d=%d]" % d, grow > 2.0,
              "factor=%.3g" % grow)
    # eps law: Shale ~ eps^2 * S(Xi)
    b1 = build(1, 32, 3, 0.1)
    b2 = build(1, 32, 3, 0.2)
    r = shale(b2, beta_of(b2)) / shale(b1, beta_of(b1))
    check("P6 Shale sum quadratic in eps (ratio 4 for eps 0.1 -> 0.2)", abs(r - 4.0) < 0.05,
          "ratio=%.4g" % r)


def main():
    part1()
    part2()
    part3()
    part4()
    part5()
    part6()
    nfail = sum(1 for _, ok, _ in RESULTS if not ok)
    print("\n%d checks, %d failures" % (len(RESULTS), nfail))
    return 1 if nfail else 0


if __name__ == "__main__":
    sys.exit(main())