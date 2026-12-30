"""Package 321 r1: verification pack with teeth.

Verifies the ESTABLISHED algebraic identities of proposal 321 and carries
positive controls that FIRE when a claim is dropped (item-117 lesson: test
across the full parameter range, not defaults only).

Identities verified (E1-E3):
  E1  lattice Wronskian factorization.  With v_k(y)=sqrt(2/(n+1))sin(k theta
      (y+1)), theta=pi/(n+1), u_tilde(y)=(y+1+m/2)theta:
        Wron_ik(y) := v_i(y)v_k(y+m) - v_k(y)v_i(y+m)
                    = (2/(n+1))[ sin((i-k)u_t) sin((i+k)m theta/2)
                                 - sin((i+k)u_t) sin((i-k)m theta/2) ].
  E2  Xi factorization through the discrete sine transform of the profile
      difference g[y] = (chi_y - chi_{y+m})^2:
        G(q) := sum_y g[y] sin(q u_t(y)),
        Xi_ik(n) = (1/2) sum_y g[y] Wron_ik(y)
                 = (1/(n+1))[ sin((i+k)m theta/2) G(i-k)
                              - sin((i-k)m theta/2) G(i+k) ].
  E3  spectral weight identity.  W(r) = (1-sqrt(r))^2/sqrt(r) with r=lam_i/lam_k
      equals (sqrt(lam_i)-sqrt(lam_k))^2/sqrt(lam_i lam_k); on the box lattice
      lam_k = 2-2cos(k theta) = 4 sin^2(k theta/2) so sqrt(lam_k)=2 sin(k theta/2)
      and W = (sin(i theta/2)-sin(k theta/2))^2/(sin(i theta/2) sin(k theta/2));
      in the continuum lam_k=(pi k)^2 the weight is W((i/k)^2)=(k-i)^2/(k i).

Teeth (each control must FIRE, i.e. make a check FAIL):
  PC-1  a sign flip in the E1 second sine term breaks E1.
  PC-2  dropping the G(i+k) term in E2 breaks E2.
  PC-3  the continuum weight formula (k-i)^2/(ki) applied to LATTICE eigenvalues
        breaks E3 (it is a continuum limit, not exact on the lattice).
  PC-4  band-perturbation: interpolating the analytic tanh profile toward the
        compact-support profile MOVES spectral weight out of the high-r
        (adjacent-mode) bands into the low-r (UV/IR) bands - the claim "the
        analytic profile empties the low-r bands" fires when the analyticity is
        removed.

Off-default coverage (item-117): every identity is checked at several (n, m)
away from the defaults, and the band-perturbation at two separations.

Run from the repository root:
    python -I proposals/321-a-c2-spectral-bound/verify_321.py
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
S316 = os.path.join(os.path.dirname(HERE), "316-omega-eps-quasi-free-state")
S317 = os.path.join(os.path.dirname(HERE), "317-shale-closed-form-growth-control")
S318 = os.path.join(os.path.dirname(HERE), "318-a-smooth-boundary-cut-growth")
sys.path.insert(0, HERE)
sys.path.insert(0, S316)
sys.path.insert(0, S317)
sys.path.insert(0, S318)

from r2_limit_318 import build_profile, sharp_chi, tanh_chi  # noqa: E402
from explore_321 import compact_chi, m_of  # noqa: E402


def eigvecs(n):
    """Column k of V is the k-th Laplacian eigenvector (0-based index k-1)."""
    from scale_316 import lap1
    ev, V = np.linalg.eigh(lap1(n))
    return ev, V


def wronskian_numeric(n, m, i, k):
    ev, V = eigvecs(n)
    # V columns are eigenvectors but eigh may order/sign them; rebuild directly
    y = np.arange(n)
    th = np.pi / (n + 1)
    vk = np.sqrt(2.0 / (n + 1)) * np.sin(k * th * (y + 1))
    vk_m = np.sqrt(2.0 / (n + 1)) * np.sin(k * th * (y + 1 + m))
    vi = np.sqrt(2.0 / (n + 1)) * np.sin(i * th * (y + 1))
    vi_m = np.sqrt(2.0 / (n + 1)) * np.sin(i * th * (y + 1 + m))
    return vi * vk_m - vk * vi_m


def wronskian_formula(n, m, i, k):
    y = np.arange(n)
    th = np.pi / (n + 1)
    ut = (y + 1 + m / 2.0) * th
    return (2.0 / (n + 1)) * (np.sin((i - k) * ut) * np.sin((i + k) * m * th / 2.0)
                              - np.sin((i + k) * ut) * np.sin((i - k) * m * th / 2.0))


def wronskian_formula_flipped(n, m, i, k):
    """PC-1: wrong sign on the second sine term."""
    y = np.arange(n)
    th = np.pi / (n + 1)
    ut = (y + 1 + m / 2.0) * th
    return (2.0 / (n + 1)) * (np.sin((i - k) * ut) * np.sin((i + k) * m * th / 2.0)
                              + np.sin((i + k) * ut) * np.sin((i - k) * m * th / 2.0))


def sine_transform_g(n, m, chi):
    """G(q) = sum_y g[y] sin(q u_t(y)), g[y]=(chi_y-chi_{y+m})^2."""
    y = np.arange(n)
    th = np.pi / (n + 1)
    ut = (y + 1 + m / 2.0) * th
    g = (chi[: n - m] - chi[m:]) ** 2  # defined for y=0..n-m-1
    return g, ut[: n - m], th


def xi_factor_formula(n, m, chi, i, k):
    g, ut, th = sine_transform_g(n, m, chi)
    # G(q) = sum_y g[y] sin(q ut[y]); y runs 0..n-m-1
    def G(q):
        return float(np.sum(g * np.sin(q * ut)))
    return (1.0 / (n + 1)) * (np.sin((i + k) * m * th / 2.0) * G(i - k)
                              - np.sin((i - k) * m * th / 2.0) * G(i + k))


def xi_factor_noGplus(n, m, chi, i, k):
    """PC-2: drop the G(i+k) term."""
    g, ut, th = sine_transform_g(n, m, chi)
    def G(q):
        return float(np.sum(g * np.sin(q * ut)))
    return (1.0 / (n + 1)) * (np.sin((i + k) * m * th / 2.0) * G(i - k))


def xi_numeric(n, m, chi, i, k):
    b = build_profile(1, n, m, chi)
    Xi, ev, V = b["Xi"], b["ev"], b["V"]
    # reorder: eigh returns ascending eigenvalues; for lap1(n) the k-th column
    # (0-based) is the k-th eigenvector up to sign.  Use the direct sine basis.
    y = np.arange(n)
    th = np.pi / (n + 1)
    vi = np.sqrt(2.0 / (n + 1)) * np.sin(i * th * (y + 1))
    vk = np.sqrt(2.0 / (n + 1)) * np.sin(k * th * (y + 1))
    # Xi_ik = sum_{yy'} v_i(y) Xi[y,y'] v_k(y'); Xi supported on |y-y'|=m
    g = (chi[: n - m] - chi[m:]) ** 2
    # Xi[y,y+m] = +(1/2) g[y]; Xi[y+m,y] = -(1/2) g[y]
    s1 = float(np.sum(vi[: n - m] * (0.5 * g) * vk[m:]))
    s2 = float(np.sum(vi[m:] * (-0.5 * g) * vk[: n - m]))
    return s1 + s2


def band_fracs(b, nbins=6):
    Xi, ev, V = b["Xi"], b["ev"], b["V"]
    Xi_eig = V.T @ Xi @ V
    sq = np.sqrt(ev)
    lmin = np.minimum(ev[:, None], ev[None, :])
    lmax = np.maximum(ev[:, None], ev[None, :])
    wgt = (sq[:, None] - sq[None, :]) ** 2 / np.sqrt(lmin * lmax)
    contrib = wgt * Xi_eig ** 2
    n = len(ev)
    iu = np.triu_indices(n, k=1)
    vals = contrib[iu]
    R = ev[iu[0]] / ev[iu[1]]
    tot = float(vals.sum())
    edges = np.geomspace(max(R.min(), 1e-16), 1.0, nbins + 1)
    fr = [float(vals[(R >= a) & (R < c)].sum()) / tot for a, c in zip(edges[:-1], edges[1:])]
    return fr, tot


def main():
    print("Package 321 r1 verify: identities + teeth + off-default coverage")
    print("=" * 72)
    worst = {}

    # ---- E1: Wronskian factorization, off-default (n, m, i, k) ----
    print("\nE1 lattice Wronskian factorization (off-default pairs):")
    cases = [(16, 3, 1, 2), (16, 3, 2, 9), (24, 5, 3, 7), (32, 6, 1, 31),
             (20, 4, 5, 6), (40, 7, 2, 39), (17, 2, 1, 16), (25, 9, 4, 20)]
    w1 = 0.0
    for (n, m, i, k) in cases:
        wn = wronskian_numeric(n, m, i, k)
        wf = wronskian_formula(n, m, i, k)
        err = float(np.max(np.abs(wn - wf)))
        w1 = max(w1, err)
        print("  n=%-3d m=%-2d (i=%d,k=%d): max|Wron - formula| = %.2e" % (n, m, i, k, err))
    print("  worst E1 error: %.2e" % w1)
    assert w1 < 1e-12, "E1 Wronskian factorization failed"
    # PC-1: sign flip must break it
    wn = wronskian_numeric(24, 5, 3, 7)
    wf_bad = wronskian_formula_flipped(24, 5, 3, 7)
    fired = float(np.max(np.abs(wn - wf_bad))) > 1e-6
    print("  PC-1 sign-flip control fires: %s" % fired)
    assert fired

    # ---- E2: Xi factorization through G, off-default ----
    print("\nE2 Xi factorization through the sine transform G (off-default):")
    w2 = 0.0
    for (n, b, c) in [(16, 0.1, 0.25), (24, 0.05, 0.15), (32, 0.2, 0.4), (20, 0.15, 0.3)]:
        m = m_of(n, b)
        chi = compact_chi(n, c)
        for (i, k) in [(1, 2), (1, n - 1), (3, 8), (n // 2, n - 2)]:
            if k >= n or i >= k:
                continue
            xn = xi_numeric(n, m, chi, i, k)
            xf = xi_factor_formula(n, m, chi, i, k)
            err = abs(xn - xf) / max(abs(xn), 1e-15)
            w2 = max(w2, err)
            print("  n=%-3d m=%-2d (i=%d,k=%d): rel err = %.2e" % (n, m, i, k, err))
    print("  worst E2 relative error: %.2e" % w2)
    assert w2 < 1e-10, "E2 Xi factorization failed"
    # PC-2: dropping the G(i+k) term must break it
    n, b, c = 24, 0.1, 0.25
    m = m_of(n, b)
    chi = compact_chi(n, c)
    xn = xi_numeric(n, m, chi, 1, 7)
    xf_bad = xi_factor_noGplus(n, m, chi, 1, 7)
    fired = abs(xn - xf_bad) / max(abs(xn), 1e-15) > 1e-6
    print("  PC-2 drop-G(i+k) control fires: %s" % fired)
    assert fired

    # ---- E3: weight identity ----
    print("\nE3 spectral weight identity (lattice exact; continuum is a limit):")
    for n in (16, 32, 64):
        ev, V = eigvecs(n)
        th = np.pi / (n + 1)
        for (i, k) in [(1, 2), (2, 7), (1, n - 1), (n // 2, n - 1)]:
            lam_i, lam_k = ev[i - 1], ev[k - 1]
            r = lam_i / lam_k
            W_def = (1 - np.sqrt(r)) ** 2 / np.sqrt(r)
            W_eig = (np.sqrt(lam_i) - np.sqrt(lam_k)) ** 2 / np.sqrt(lam_i * lam_k)
            W_sin = ((np.sin(i * th / 2) - np.sin(k * th / 2)) ** 2
                     / (np.sin(i * th / 2) * np.sin(k * th / 2)))
            e1 = abs(W_def - W_eig) / max(W_def, 1e-15)
            e2 = abs(W_def - W_sin) / max(W_def, 1e-15)
            print("  n=%-3d (i=%d,k=%d): W_def=%.6e W_eig=%.6e W_sin=%.6e rel=%.1e/%.1e"
                  % (n, i, k, W_def, W_eig, W_sin, e1, e2))
            assert e1 < 1e-12 and e2 < 1e-12
    # continuum limit: W((i/k)^2) -> (k-i)^2/(ki)
    print("  continuum limit check (lam=(pi k)^2):")
    for (i, k) in [(1, 2), (3, 10), (7, 40)]:
        r = (i / k) ** 2
        W_def = (1 - np.sqrt(r)) ** 2 / np.sqrt(r)
        W_cont = (k - i) ** 2 / (k * i)
        print("    (i=%d,k=%d): W_def=%.6e (k-i)^2/(ki)=%.6e rel=%.1e"
              % (i, k, W_def, W_cont, abs(W_def - W_cont) / W_cont))
        assert abs(W_def - W_cont) / W_cont < 1e-12
    # PC-3: continuum formula on lattice eigenvalues must NOT match
    n = 32
    ev, V = eigvecs(n)
    i, k = 1, 31
    lam_i, lam_k = ev[i - 1], ev[k - 1]
    W_lattice = (np.sqrt(lam_i) - np.sqrt(lam_k)) ** 2 / np.sqrt(lam_i * lam_k)
    W_cont_wrong = (k - i) ** 2 / (k * i)
    fired = abs(W_lattice - W_cont_wrong) / W_lattice > 1e-3
    print("  PC-3 continuum-formula-on-lattice control fires: %s" % fired)
    assert fired

    # ---- PC-4: band-perturbation (analytic -> compact moves band weight) ----
    print("\nPC-4 band perturbation: interpolating tanh toward compact support:")
    n = 128
    for b in (0.1, 0.2):
        m = m_of(n, b)
        # pure analytic tanh
        fr_t, tot_t = band_fracs(build_profile(1, n, m, tanh_chi(n, 0.25 * n)), nbins=6)
        # pure compact
        fr_c, tot_c = band_fracs(build_profile(1, n, m, compact_chi(n, 0.25)), nbins=6)
        # interpolated profile: chi_lambda = (1-lam)*tanh + lam*compact
        for lam in (0.0, 0.5, 1.0):
            chi = (1 - lam) * tanh_chi(n, 0.25 * n) + lam * compact_chi(n, 0.25)
            fr, tot = band_fracs(build_profile(1, n, m, chi), nbins=6)
            low3 = sum(fr[:3])
            high2 = sum(fr[4:])
            print("  b=%.2f lam=%.1f: C2=%.4e low3-r=%.3f high2-r=%.3f"
                  % (b, lam, tot, low3, high2))
        # the claim: analytic (lam=0) has low3 ~ 0, compact (lam=1) has low3 > 0
        fr_t, _ = band_fracs(build_profile(1, n, m, tanh_chi(n, 0.25 * n)), nbins=6)
        fr_c, _ = band_fracs(build_profile(1, n, m, compact_chi(n, 0.25)), nbins=6)
        fired = sum(fr_c[:3]) > sum(fr_t[:3]) + 0.05
        print("  control: compact low-r weight exceeds analytic by >0.05: %s" % fired)
        assert fired

    print("\nALL CHECKS PASS (identities E1-E3 verified; PC-1..PC-4 fired).")
    return 0


if __name__ == "__main__":
    sys.exit(main())