"""Package 317, round 1: closed form of the O(eps^2) coefficient of the
mean-number (Shale) sum of the first-order quasi-free lift.

Object (appH L3089-3122, item 227; conventions identical to scale_316.py):
  d-dim box lattice, n sites/axis, spacing a=1/n, physical box 1.
  Delta = kron of d copies of the n x n tridiagonal(2,-1) Laplacian (SPD).
  Region chi = indicator of the first n//2 sites along axis 0.
  kappa weight w[y] = -0.5 (chi[y]-chi[y+m]) on the pairs {y,y+m} crossing
  the boundary;  T = weighted shift by m along axis 0 (appH L2763 form).
  Xi = [T, chi]  (real antisymmetric, supported on crossing pairs).
  O(eps) = expm(eps*Xi);  beta = (1/2)(O - D^{1/2} O D^{-1/2}).
  S(eps) = Tr( D^{1/2} beta^T D^{-1/2} beta )   (mean number, appH E2b).

Claim under test (C2 = lim_{eps->0} S(eps)/eps^2), four equivalent forms:
  C2 = (1/2)[ Tr(Xi^2) - Tr( D^{1/2} Xi D^{-1/2} Xi ) ]                       (trace)
     = (1/2)[ || D^{1/4} Xi D^{-1/4} ||_F^2 - || Xi ||_F^2 ]                  (conjugation)
     = (1/4) Tr[ (Xi - D^{1/2} Xi D^{-1/2})^2 ]                               (square)
     = (1/2) sum_{i<k} (sqrt(lam_i)-sqrt(lam_k))^2 / sqrt(lam_i lam_k) Xi_{ik}^2
                                                                               (spectral)
  with lam, Xi_{ik} Delta and Xi in the eigenbasis of Delta.  The spectral form
  is manifestly >= 0, which also yields || D^{1/4} Xi D^{-1/4} ||_F >= || Xi ||_F
  for every real antisymmetric Xi and SPD Delta.

Checks:
  (V1) trace == conjugation == square == spectral (machine precision).
  (V2) all == the direct first-order coefficient Tr(D^{1/2} b1^T D^{-1/2} b1),
       b1 = -(1/2)[D^{1/2},Xi]D^{-1/2}  (= scale_316 'shale_first_order').
  (V3) all == lim_{eps->0} S(eps)/eps^2 from the full expm (Richardson, O(eps^2)).
  (V4) positivity C2 >= 0 and ||D^{1/4}XiD^{-1/4}||_F >= ||Xi||_F.
  (V5) area law ||Xi||_F^2 == m * n^{d-1} / 2 for the half-box cut.
  (V6) my reconstructed S(eps) and shale_first_order match scale_316.run.

Positive controls with teeth (each must FIRE, i.e. make a check FAIL):
  (C1) flip the sign of the Tr(D^{1/2}XiD^{-1/2}Xi) term -> C2 != direct.
  (C2) drop the 1/2 prefactor -> C2 != direct.
  (C3) S/eps^2 is NOT constant in eps (O(eps) correction present) but -> C2.

Run from the repository root:
    python -I proposals/317-shale-closed-form-growth-control/closedform_317.py
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
S316 = os.path.join(os.path.dirname(HERE), "316-omega-eps-quasi-free-state")
sys.path.insert(0, S316)

from scale_316 import lap1, kron_list, shift_axis, chi_axis, kappa_axis, run  # noqa: E402


def build(d, n, m):
    """Rebuild D, D^{+-1/2/4}, Xi exactly as scale_316.run does."""
    N = n ** d
    D = kron_list([lap1(n)] * d)
    ev, V = np.linalg.eigh(D)
    s = np.sqrt(ev)
    D12 = (V * s) @ V.T
    Dm12 = (V / s) @ V.T
    D14 = (V * ev ** 0.25) @ V.T
    Dm14 = (V * ev ** -0.25) @ V.T

    chi_vec = np.zeros(n)
    chi_vec[: n // 2] = 1.0
    w = kappa_axis(n, 0, m, chi_vec)
    T = shift_axis(N, n, d, 0, m, w)
    CH = np.diag(chi_axis(n, d, 0))
    Xi = T @ CH - CH @ T
    return dict(N=N, D=D, ev=ev, V=V, D12=D12, Dm12=Dm12, D14=D14, Dm14=Dm14, Xi=Xi)


def shale_from_Xi(b, eps):
    """S(eps) and the direct first-order coefficient from built matrices."""
    Xi, D12, Dm12 = b["Xi"], b["D12"], b["Dm12"]
    H = -1j * Xi
    lam, U = np.linalg.eigh(H)
    O = ((U * np.exp(1j * eps * lam)) @ U.conj().T).real
    beta = 0.5 * (O - D12 @ O @ Dm12)
    S = float(np.real(np.trace(D12 @ beta.T @ Dm12 @ beta)))
    b1 = -0.5 * (D12 @ Xi - Xi @ D12) @ Dm12
    C2_direct = float(np.real(np.trace(D12 @ b1.T @ Dm12 @ b1)))
    return S, C2_direct


def closed_forms(b):
    Xi, D12, Dm12, D14, Dm14, ev, V = (b["Xi"], b["D12"], b["Dm12"],
                                       b["D14"], b["Dm14"], b["ev"], b["V"])
    TrXi2 = float(np.trace(Xi @ Xi))
    Q = float(np.trace(D12 @ Xi @ Dm12 @ Xi))
    C2_trace = 0.5 * (TrXi2 - Q)
    C2_conj = 0.5 * (np.linalg.norm(D14 @ Xi @ Dm14, "fro") ** 2
                     - np.linalg.norm(Xi, "fro") ** 2)
    P = D12 @ Xi @ Dm12
    C2_sq = 0.25 * float(np.trace((Xi - P) @ (Xi - P)))
    Xi_eig = V.T @ Xi @ V
    sq = np.sqrt(ev)
    diff = sq[:, None] - sq[None, :]
    denom = sq[:, None] * sq[None, :]
    wgt = np.where(diff != 0, diff ** 2 / denom, 0.0)
    # C2 = (1/2) sum_{i<k} wgt Xi^2 = (1/4) sum_{all i,k} wgt Xi^2 (wgt, Xi^2 symmetric)
    C2_spec = 0.25 * float(np.sum(wgt * Xi_eig ** 2))
    return dict(C2_trace=C2_trace, C2_conj=C2_conj, C2_sq=C2_sq, C2_spec=C2_spec,
                normXi2=float(np.linalg.norm(Xi, "fro") ** 2),
                normW2=float(np.linalg.norm(D14 @ Xi @ Dm14, "fro") ** 2))


def main():
    print("Package 317 r1: closed form of the O(eps^2) mean-number coefficient")
    b = 0.1
    cases = []
    for n in (8, 16, 32, 64):
        cases.append((1, n, max(1, int(round(b * n)))))
    cases += [(2, 6, 1), (2, 8, 1), (2, 12, 1), (3, 5, 1), (3, 6, 1), (3, 8, 1)]
    cases += [(1, 16, 3), (1, 24, 2)]  # off-default m

    worst_alg = 0.0
    worst_rich = 0.0
    worst_area = 0.0
    worst_match = 0.0
    for (d, n, m) in cases:
        bb = build(d, n, m)
        cf = closed_forms(bb)
        S_small, C2_direct = shale_from_Xi(bb, 1e-3)
        es = np.array([2e-3, 1e-3, 5e-4])
        Ss = np.array([shale_from_Xi(bb, float(e))[0] for e in es])
        rat = Ss / es ** 2
        C2_rich = 2 * rat[1] - rat[0]  # removes the O(eps) term, leaves O(eps^2)
        scale = max(abs(cf["C2_trace"]), 1e-12)
        e_alg = max(abs(cf["C2_trace"] - cf["C2_conj"]),
                    abs(cf["C2_trace"] - cf["C2_sq"]),
                    abs(cf["C2_trace"] - cf["C2_spec"]),
                    abs(cf["C2_trace"] - C2_direct)) / scale
        e_rich = abs(cf["C2_trace"] - C2_rich) / scale
        area_pred = m * n ** (d - 1) / 2.0
        e_area = abs(cf["normXi2"] - area_pred) / max(area_pred, 1e-12)
        # V6: compare the algebraic coefficient tightly and S at a moderate eps.
        # At eps=1e-3 the trace Tr(D12 beta^T Dm12 beta) suffers ~1e5-fold
        # cancellation (S ~ 1e-6 while intermediates ~ 1e-2), so its relative
        # error is ~1e-9; that is numerical noise, not a construction mismatch.
        r = run(d, n, m, eps=0.3, verbose=False)
        S_03 = shale_from_Xi(bb, 0.3)[0]
        e_match = max(abs(cf["C2_trace"] - r["shale_first_order"])
                      / max(abs(r["shale_first_order"]), 1e-12),
                      abs(S_03 - r["shale"]) / max(abs(r["shale"]), 1e-12))
        worst_alg = max(worst_alg, e_alg)
        worst_rich = max(worst_rich, e_rich)
        worst_area = max(worst_area, e_area)
        worst_match = max(worst_match, e_match)
        pos = cf["C2_trace"] >= -1e-12 and cf["normW2"] >= cf["normXi2"] - 1e-9
        print("  d=%d n=%-3d m=%-2d  C2=%.6f  spec=%.6f  rich=%.6f  |Xi|^2=%.1f/%.1f"
              "  ||W||>=||Xi||:%s  alg=%.1e rich=%.1e area=%.1e match=%.1e" %
              (d, n, m, cf["C2_trace"], cf["C2_spec"], C2_rich, cf["normXi2"],
               area_pred, pos, e_alg, e_rich, e_area, e_match))
        assert pos, "positivity failed at d=%d n=%d m=%d" % (d, n, m)

    print("worst algebraic-form/direct error:   %.2e" % worst_alg)
    print("worst Richardson-limit error:        %.2e" % worst_rich)
    print("worst area-law error:                %.2e" % worst_area)
    print("worst match to scale_316.run:        %.2e" % worst_match)
    assert worst_alg < 1e-9, "closed forms disagree"
    assert worst_rich < 1e-4, "eps->0 limit does not approach C2"
    assert worst_area < 1e-9, "area law failed"
    assert worst_match < 1e-6, "reconstruction does not match scale_316"

    print("\npositive controls (each must FIRE):")
    d, n, m = 1, 16, 2
    bb = build(d, n, m)
    cf = closed_forms(bb)
    Xi, D12, Dm12 = bb["Xi"], bb["D12"], bb["Dm12"]
    Q = float(np.trace(D12 @ Xi @ Dm12 @ Xi))
    TrXi2 = float(np.trace(Xi @ Xi))
    _, C2_direct = shale_from_Xi(bb, 1e-3)
    C2_bad = 0.5 * (TrXi2 + Q)  # C1: wrong sign on Q
    fired1 = abs(C2_bad - C2_direct) > 1e-6 * max(abs(C2_direct), 1e-12)
    print("  C1 sign-flip control fires (bad C2 != direct):", fired1)
    assert fired1, "C1 control did not fire"
    C2_half = TrXi2 - Q  # C2: missing 1/2
    fired2 = abs(C2_half - C2_direct) > 1e-6 * max(abs(C2_direct), 1e-12)
    print("  C2 missing-1/2 control fires:", fired2)
    assert fired2, "C2 control did not fire"
    # C3: a pure-quadratic model S = C2*eps^2 must FAIL to match the full-expm S
    # at eps=0.3 (the O(eps) correction is real, above machine noise), while
    # S/eps^2 -> C2 as eps -> 0.  This gives the leading-order claim teeth.
    es = [0.3, 0.1, 0.03, 0.01, 0.003, 0.001]
    rats = [shale_from_Xi(bb, e)[0] / e ** 2 for e in es]
    spread = (max(rats) - min(rats)) / min(rats)
    S_03_full = shale_from_Xi(bb, 0.3)[0]
    S_03_quad = cf["C2_trace"] * 0.3 ** 2
    rel_dev = abs(S_03_full - S_03_quad) / S_03_full
    close_small = abs(rats[-1] - cf["C2_trace"]) / cf["C2_trace"] < 1e-2
    fired3 = rel_dev > 1e-4 and close_small
    print("  C3 pure-quadratic control: S(0.3) deviates from C2*eps^2 by %.3f%%"
          " (> machine noise), ratio spread %.3f%%, small-eps->C2: %s -> fires: %s"
          % (100 * rel_dev, 100 * spread, close_small, fired3))
    assert fired3, "C3 control did not fire"

    print("\nALL CHECKS PASS. C2 closed form verified across d=1,2,3 with teeth.")


if __name__ == "__main__":
    main()
