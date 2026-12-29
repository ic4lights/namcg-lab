"""Package 318 round 2: genuine tanh limit, closed-form extension, prefactor fix, scoping.

Findings addressed (review-r1 of proposal 318):
  F1   the genuine delta_s -> 0 limit of the tanh profile (NOT the r1 hard-coded
       delta_s <= 0 branch): at even n the limit differs from the sharp cut by
       the boundary-site value chi_s[n/2] = 1/2 vs 0; odd n is tested as a
       real limit control.
  F6   the item-228 spectral form is (1/2) sum_{i<k}, i.e. prefactor 0.25 over
       all ordered pairs; the r1 script's 0.5 prefactor double-counts.  Fixed
       here with a control comparing C2_spec to C2_trace, plus a diagnostic
       reproducing the r1 printed value 0.862221 = 2 x 0.431111.
  F10  scoping: chi_s is not a projection (max|chi_s^2 - chi_s| = 1/4) and the
       smooth weight is nonzero on all pairs at separation m, so the smooth
       construction lies outside the established no-go class in two clauses.
  Closed-form extension (derivation-grade fact): S(eps)/eps^2 -> C2_trace for
  the smooth-cut Xi, confirmed by first-order Richardson extrapolation.

The builders reproduce smoothcut_318.py / closedform_317.py exactly (per-axis
kron weighted shift, eigh-based expm, C2_trace = (1/2)(Tr Xi^2 - Tr D^{1/2} Xi
D^{-1/2} Xi)), so the sharp values are comparable with the r1 record.

Positive controls with teeth (each mutation must make the named check FAIL):
  PC-A antisymmetry check vs a symmetrically perturbed Xi.
  PC-B "limit equals sharp" assertion vs the genuine even-n limit.
  PC-C C2_spec(0.25) == C2_trace assertion vs a 0.3 prefactor.
  PC-D crossing-support assertion vs the smooth weight.
  PC-E Richardson agreement vs a deliberately wrong coefficient.

Run from the repository root:
    python -I proposals/318-a-smooth-boundary-cut-growth/r2_limit_318.py
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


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


def shift_axis0(n, m, w):
    T = np.zeros((n, n))
    for y in range(n):
        if y + m < n:
            T[y, y + m] += w[y]
        if y - m >= 0:
            T[y, y - m] += w[y - m]
    return T


def build_profile(d, n, m, chi):
    """D, D^{+-1/2}, Xi for the axis-0 profile chi; weight on ALL pairs {y,y+m}
    (for a sharp chi the off-boundary differences vanish automatically)."""
    N = n ** d
    D = kron_list([lap1(n)] * d)
    ev, V = np.linalg.eigh(D)
    s = np.sqrt(ev)
    D12 = (V * s) @ V.T
    Dm12 = (V / s) @ V.T
    w = np.zeros(n)
    for yi in range(n - m):
        w[yi] = -0.5 * (chi[yi] - chi[yi + m])
    mats = [shift_axis0(n, m, w)] + [np.eye(n)] * (d - 1)
    T = kron_list(mats)
    chi_diag = kron_list([chi if a == 0 else np.ones(n) for a in range(d)])
    CH = np.diag(chi_diag)
    Xi = T @ CH - CH @ T
    return dict(d=d, n=n, m=m, N=N, D=D, ev=ev, V=V, D12=D12, Dm12=Dm12,
                Xi=Xi, w=w, chi=chi)


def sharp_chi(n):
    v = np.zeros(n)
    v[: n // 2] = 1.0
    return v


def tanh_chi(n, ds):
    y = np.arange(n, dtype=float)
    return 0.5 * (1.0 - np.tanh((y - n / 2.0) / ds))


def c2_trace(b):
    Xi, D12, Dm12 = b["Xi"], b["D12"], b["Dm12"]
    TrXi2 = float(np.trace(Xi @ Xi))
    Q = float(np.trace(D12 @ Xi @ Dm12 @ Xi))
    return 0.5 * (TrXi2 - Q)


def c2_spec(b, pref):
    """Item-228 spectral form with prefactor `pref` over ALL ordered pairs.
    Correct value: pref = 0.25 (since (1/2) sum_{i<k} = (1/4) sum_all)."""
    Xi, ev, V = b["Xi"], b["ev"], b["V"]
    Xi_eig = V.T @ Xi @ V
    sq = np.sqrt(ev)
    diff = sq[:, None] - sq[None, :]
    denom = sq[:, None] * sq[None, :]
    wgt = np.where(diff != 0, diff ** 2 / denom, 0.0)
    return pref * float(np.sum(wgt * Xi_eig ** 2))


def shale(b, eps):
    """S(eps) = Tr(D^{1/2} beta^T D^{-1/2} beta), beta = (O - D^{1/2} O
    D^{-1/2})/2, O = expm(eps Xi), via eigh of -1j*Xi (as in 316/317)."""
    Xi, D12, Dm12 = b["Xi"], b["D12"], b["Dm12"]
    H = -1j * Xi
    lam, U = np.linalg.eigh(H)
    O = ((U * np.exp(1j * eps * lam)) @ U.conj().T).real
    beta = 0.5 * (O - D12 @ O @ Dm12)
    return float(np.real(np.trace(D12 @ beta.T @ Dm12 @ beta)))


def richardson(b, es=(2e-3, 1e-3)):
    rat = [shale(b, e) / e ** 2 for e in es]
    return 2.0 * rat[1] - rat[0]


def main():
    print("Package 318 r2: limit / closed-form / prefactor / scoping checks")

    # ---------- structural checks + PC-A ----------
    b = build_profile(1, 32, 3, tanh_chi(32, 2.0))
    Xi = b["Xi"]
    asym = float(np.max(np.abs(Xi + Xi.T)))
    print("S1 smooth Xi antisymmetry max|Xi+Xi^T| = %.3e (must be 0)" % asym)
    assert asym == 0.0
    bad = Xi + 1e-3 * np.eye(Xi.shape[0])
    fired = float(np.max(np.abs(bad + bad.T))) > 0.0
    print("PC-A antisymmetry control on perturbed Xi fires: %s" % fired)
    assert fired
    nz = np.nonzero(np.abs(Xi) > 0)
    offs = set((nz[0] - nz[1]).tolist())
    print("S2 smooth Xi support offsets: %s (must be {-3, 3})" % sorted(offs))
    assert offs == {3, -3}
    lam, U = np.linalg.eigh(-1j * Xi)
    O = ((U * np.exp(1j * 0.7 * lam)) @ U.conj().T).real
    err = float(np.max(np.abs(O.T @ O - np.eye(O.shape[0]))))
    print("S3 orthogonality max|O^T O - I| = %.3e (must be < 1e-13)" % err)
    assert err < 1e-13

    # ---------- F1: genuine tanh limit ----------
    print("\nF1 genuine delta_s -> 0 limit (NOT the r1 hard branch):")
    sharp = build_profile(1, 32, 3, sharp_chi(32))
    c2s = c2_trace(sharp)
    print("  sharp d=1 n=32 m=3: C2_trace = %.7f" % c2s)
    vals = []
    for ds in (1e-2, 1e-3, 1e-4):
        bb = build_profile(1, 32, 3, tanh_chi(32, ds))
        c2 = c2_trace(bb)
        vals.append(c2)
        print("  ds=%-8.0e C2 = %.7f  rel deficit vs sharp = %.4f"
              % (ds, c2, abs(c2 - c2s) / c2s))
    flat = max(vals) - min(vals)
    print("  flatness max-min over ds in [1e-4,1e-2] = %.3e (must be < 1e-9)"
          % flat)
    assert flat < 1e-9
    fired = abs(vals[-1] - c2s) / c2s > 0.3
    print("PC-B 'limit equals sharp' control fires on genuine even-n limit: %s"
          % fired)
    assert fired
    for (n, m) in ((17, 2), (33, 3)):
        sh = build_profile(1, n, m, sharp_chi(n))
        cs = c2_trace(sh)
        cl = c2_trace(build_profile(1, n, m, tanh_chi(n, 1e-4)))
        rel = abs(cl - cs) / cs
        print("  odd n=%d m=%d: limit C2 = %.10f  sharp C2 = %.10f  rel = %.3e"
              % (n, m, cl, cs, rel))

    # ---------- F6: prefactor fix + control ----------
    print("\nF6 C2_spec prefactor (item-228 form: (1/2) sum_{i<k} = 0.25 sum_all):")
    c2t = c2_trace(sharp)
    c2025 = c2_spec(sharp, 0.25)
    c205 = c2_spec(sharp, 0.5)
    print("  C2_trace = %.7f  C2_spec(0.25) = %.7f  C2_spec(0.5) = %.7f"
          % (c2t, c2025, c205))
    rel = abs(c2025 - c2t) / c2t
    print("  rel(C2_spec(0.25), C2_trace) = %.3e (must be < 1e-12)" % rel)
    assert rel < 1e-12
    print("  C2_spec(0.5) / C2_trace = %.6f (must be 2)" % (c205 / c2t))
    assert abs(c205 / c2t - 2.0) < 1e-12
    print("  r1 printed value reproduced: %.6f == 0.862221 -> %s"
          % (c205, "%.6f" % c205 == "0.862221"))
    assert "%.6f" % c205 == "0.862221"
    c203 = c2_spec(sharp, 0.3)
    fired = abs(c203 - c2t) / c2t > 1e-12
    print("PC-C prefactor-0.3 control fires: %s" % fired)
    assert fired

    # ---------- F10: scoping ----------
    print("\nF10 scoping of the smooth construction:")
    chis = tanh_chi(32, 2.0)
    dev = float(np.max(np.abs(chis ** 2 - chis)))
    print("  max|chi_s^2 - chi_s| = %.6f (must be 0.25)" % dev)
    assert abs(dev - 0.25) < 1e-12
    dev_sharp = float(np.max(np.abs(sharp_chi(32) ** 2 - sharp_chi(32))))
    print("  sharp max|chi^2 - chi| = %.1e (projection: must be 0)" % dev_sharp)
    assert dev_sharp == 0.0
    wsh = sharp["w"]
    wsm = b["w"]
    nz_sharp = int(np.sum(np.abs(wsh) > 0))
    nz_smooth = int(np.sum(np.abs(wsm) > 0))
    print("  nonzero weight entries: sharp = %d (crossing pairs = m = 3)"
          % nz_sharp)
    print("  nonzero weight entries: smooth = %d (all pairs = n-m = 29)"
          % nz_smooth)
    assert nz_sharp == 3
    assert nz_smooth == 29
    fired = nz_smooth != nz_sharp
    print("PC-D crossing-support control fires on smooth weight: %s" % fired)
    assert fired

    # ---------- Richardson extension of the closed form ----------
    print("\nRichardson extension of the item-228 closed form to smooth Xi:")
    for (d, n, m, ds) in ((1, 16, 2, 2.0), (1, 32, 3, 5.0), (2, 6, 1, 1.0)):
        bb = build_profile(d, n, m, tanh_chi(n, ds))
        ct = c2_trace(bb)
        cr = richardson(bb)
        rel = abs(cr - ct) / abs(ct)
        print("  d=%d n=%-3d m=%d ds=%.1f: C2_trace=%.8f  C2_rich=%.8f  rel=%.3e"
              % (d, n, m, ds, ct, cr, rel))
        assert rel < 1e-6
    for (d, n, m) in ((1, 16, 2), (1, 32, 3)):
        bb = build_profile(d, n, m, sharp_chi(n))
        ct = c2_trace(bb)
        cr = richardson(bb)
        rel = abs(cr - ct) / abs(ct)
        print("  sharp d=%d n=%-3d m=%d: C2_trace=%.8f  C2_rich=%.8f  rel=%.3e"
              % (d, n, m, ct, cr, rel))
        assert rel < 1e-5
    bb = build_profile(1, 32, 3, tanh_chi(32, 5.0))
    ct = c2_trace(bb)
    cr = richardson(bb)
    fired = abs(cr - 2.0 * ct) / abs(ct) > 1e-6
    print("PC-E wrong-coefficient control fires: %s" % fired)
    assert fired

    print("\nALL CHECKS PASS")


if __name__ == "__main__":
    main()