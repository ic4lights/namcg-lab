r"""Proposal 274: lattice check of the leading equivariant heat-trace term on the orbifold branch.

For the rotation R by 2*pi/N about a fixed point of R^2 (N = 4, exact on a square grid with the fixed point at a
plaquette centre) and a lift M acting on a two-component fibre with M^N = 1, the equivariant trace
    F(s) = Tr( T e^{-s O} ),   (T psi)(x) = M psi(R^{-1} x),
of a Z_N-equivariant Laplace-type operator O has the leading term tr(M)/|det(1-R)| = tr(M)/(4 sin^2(pi/N)),
independent of the metric (conformal factor), the weight, the fibre connection and the endomorphism, as long as
these are smooth and bounded at the fixed point (Donnelly 1976).  The check: F_var(s) - F_flat(s) -> 0 linearly in
s (relative order s/l^2), on the same lattice, for
  * a non-central lift M = diag(i, 1)  (tr M = 1 + i; the Dirac lift -diag(e^{i pi/N}, e^{-i pi/N}) has M^N = -1
    for even N and is therefore not a Z_4 action; the theorem does not use the form of M),
  * a Z_4-invariant, anisotropic conformal factor w (G = e^{2w} delta), nonzero at the fixed point,
  * an azimuthal fibre connection A = a(r) (-y, x) sigma_3 with nonzero curvature at the fixed point,
  * an endomorphism E nonzero at the fixed point.
Teeth: (i) a potential concentrated on the four plaquette sites next to the fixed point shifts the leading term by
-lambda tr(M)/(4 pi) at first order (lambda = lattice integral of the potential), i.e. data that are not bounded at
the fixed point do enter; (ii) the flat value is tr(M)/(4 sin^2(pi/4)) and not the rotation-by-pi value tr(M)/4;
(iii) l -> 1.5 l reduces the remainder by about 1.5^2.
Run:  python proposals/274-b-dirac-extension-item257/orbifold_lattice.py   (about 1-2 minutes)
"""
import numpy as np
import scipy.linalg as sla

Lg = 56
c = (Lg - 1) / 2.0
xs = np.arange(Lg) - c
X, Y = np.meshgrid(xs, xs, indexing='ij')
idx = np.arange(Lg * Lg).reshape(Lg, Lg)


def rot_perm():
    # (x,y) -> (-y, x): site (i,j) with x=i-c, y=j-c maps to x'=-(j-c) -> i'= -j+2c = Lg-1-j, y'= x -> j' = i
    P = np.zeros(Lg * Lg, dtype=int)
    for i in range(Lg):
        for j in range(Lg):
            P[idx[i, j]] = idx[Lg - 1 - j, i]
    return P


PERM = rot_perm()  # PERM[s] = image of site s under R


def build(ell, wamp=0.3, aamp=0.6, eamp=0.4, comp_sign=+1, spike=0.0):
    """Hermitian matrix of O for one sigma_3 component (sign comp_sign of the connection)."""
    r2 = X**2 + Y**2
    g = np.exp(-r2 / ell**2)
    cos4 = (X**4 - 6 * X**2 * Y**2 + Y**4) / ell**4
    w = wamp * g * (1 + 0.5 * cos4)
    E = eamp / ell**2 * g * (1 + 0.3 * r2 / ell**2) * (1.0 if comp_sign > 0 else -0.5)
    a_of = lambda xx, yy: aamp / ell**2 * np.exp(-(xx**2 + yy**2) / ell**2)
    n = Lg * Lg
    H = np.zeros((n, n), dtype=complex)
    for i in range(Lg):
        for j in range(Lg):
            s = idx[i, j]
            for di, dj in ((1, 0), (0, 1)):
                ii, jj = i + di, j + dj
                if ii >= Lg or jj >= Lg:
                    continue
                t = idx[ii, jj]
                mx, my = X[i, j] + 0.5 * di, Y[i, j] + 0.5 * dj
                a = a_of(mx, my)
                Ax, Ay = -a * my, a * mx
                theta = comp_sign * (Ax * di + Ay * dj)
                u = np.exp(1j * theta)
                H[s, t] -= u
                H[t, s] -= np.conj(u)
                H[s, s] += 1
                H[t, t] += 1
    # Dirichlet outside: add the missing neighbours to the diagonal
    deg = np.real(np.diag(H)).copy()
    H[np.diag_indices(n)] += 4 - deg
    W = np.exp(-w).ravel()
    O = (W[:, None] * H) * W[None, :] + np.diag(E.ravel())
    if spike:
        near = [idx[int(Lg / 2) - 1, int(Lg / 2) - 1], idx[int(Lg / 2), int(Lg / 2) - 1],
                idx[int(Lg / 2) - 1, int(Lg / 2)], idx[int(Lg / 2), int(Lg / 2)]]
        for q in near:
            O[q, q] += spike / 4.0
    return O


def eq_trace(O, s_list):
    lam, V = sla.eigh(O)
    # Tr(R e^{-sO}) with (R psi)(x) = psi(R^{-1} x): sum_x K(x, R^{-1}x) = sum_x K(R x, x)
    VR = V[PERM, :]
    out = []
    for s in s_list:
        e = np.exp(-s * lam)
        out.append(np.sum(V * np.conj(VR) * e[None, :]))
    return np.array(out)


def full(ell, Mdiag, s_list, **kw):
    """sum over the two sigma_3 components of M_c * Tr(R e^{-s O_c})."""
    tot = 0
    for cmp_, m in zip((+1, -1), Mdiag):
        tot = tot + m * eq_trace(build(ell, comp_sign=cmp_, **kw), s_list)
    return tot


if __name__ == '__main__':
    s_list = np.array([3.0, 4.5, 6.0, 8.0, 10.0, 13.0])
    M = (1j, 1.0)
    pred = (M[0] + M[1]) / 2.0  # tr M / (4 sin^2(pi/4)) = tr M / 2
    flat = full(10.0, M, s_list, wamp=0, aamp=0, eamp=0)
    print('N=4, lift M=diag(i,1), continuum leading value trM/2 =', pred)
    print('flat lattice F(s):', np.round(flat, 5), ' (lattice artefact O(1/s) only)')
    res = {}
    for ell in (10.0, 15.0):
        var = full(ell, M, s_list)
        d = var - flat
        res[ell] = d
        p = np.polyfit(s_list, d.real, 1); q = np.polyfit(s_list, d.imag, 1)
        print('ell=%4.1f  F_var-F_flat:' % ell, np.round(d, 5))
        print('          linear fit: intercept %.2e%+.2ei  slope*ell^2 %.3f%+.3fi' % (p[1], q[1], p[0] * ell**2,
                                                                                    q[0] * ell**2))
        res[(ell, 'int')] = complex(p[1], q[1])
        res[(ell, 'slope')] = complex(p[0], q[0])
    ratio = abs(res[10.0][0]) / abs(res[15.0][0])
    print('remainder ratio at s=3 (ell 10 vs 15): %.2f  (expected about 2.25)' % ratio)
    ok_int = all(abs(res[(e, 'int')]) < 0.01 for e in (10.0, 15.0))
    ok_scale = 1.6 < ratio < 3.2
    # tooth (i): concentrated potential at the fixed point (first order in lambda: shift -lambda tr M/(4 pi))
    lam = 0.3
    sp = full(10.0, M, s_list, wamp=0, aamp=0, eamp=0, spike=lam) - flat
    target = -lam * (M[0] + M[1]) / (4 * np.pi)
    print('tooth (i) spike lambda=%.1f: F_spike-F_flat:' % lam, np.round(sp, 5), ' first-order target -lambda trM/4pi =',
          np.round(target, 5))
    ok_spike = all(abs(v - target) < 0.3 * abs(target) for v in sp) and min(abs(sp)) > 10 * max(
        abs(res[(e, 'int')]) for e in (10.0, 15.0))
    # tooth (ii): a wrong frozen prediction (the rotation-by-pi value trM/4) is excluded by the flat lattice value
    ok_conj = abs(flat[-1] - pred) < 0.01 and abs(flat[-1] - (M[0] + M[1]) / 4.0) > 0.3
    print('tooth (ii) flat lattice value %s matches trM/(4 sin^2(pi/4)) and excludes trM/4:' % np.round(flat[-1], 4),
          ok_conj)
    print('CHECK intercept |.|<0.01 for ell=10,15:', ok_int)
    print('CHECK remainder scales like 1/ell^2:', ok_scale)
    print('CHECK spike shifts the leading term (tooth fires):', ok_spike)
    print('ALL', 'PASS' if (ok_int and ok_scale and ok_spike and ok_conj) else 'FAIL')
