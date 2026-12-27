"""Lattice core for package 301: invariant subalgebra with centre of the componentwise vacuum on a periodic chain
normal to the cut, at continuous tangential momentum k (two components: t along k, n normal; the third component is
orthogonal to k and decouples).  Entropy = classical (L2-orthonormal reference on the centre) + conditional (quantum)."""
import numpy as np
from numpy.linalg import eigh, svd


def _pw(K, p):
    w, V = eigh(K)
    return (V * w ** p) @ V.T


def vacuum(N, k):
    L = 2 * np.eye(N) - np.roll(np.eye(N), 1, 0) - np.roll(np.eye(N), -1, 0)
    K = k * k * np.eye(N) + L
    return 0.5 * _pw(K, -0.5), 0.5 * _pw(K, 0.5)


def setup(N, M, variant):
    Rt = list(range(M))
    Rn = list(range(M)) if variant == 1 else list(range(M - 1))
    return Rt, Rn


def constraint_vectors(N, M, k, Rt, Rn, Ymat, eps, back=False):
    """columns: 1_R (1+eps*Y) grad psi_j, grad psi = (k psi, forward difference) on sites; Y acts sitewise on (t,n)."""
    nt, nn = len(Rt), len(Rn)
    it = {s: i for i, s in enumerate(Rt)}
    inn = {s: nt + i for i, s in enumerate(Rn)}
    A = np.eye(2) + eps * np.asarray(Ymat, float)
    cols = []
    for j in range(N):
        g = {}  # site -> [t, n] gradient components
        g.setdefault(j, [0.0, 0.0])[0] += k
        if not back:
            g.setdefault((j - 1) % N, [0.0, 0.0])[1] += 1.0
            g.setdefault(j, [0.0, 0.0])[1] -= 1.0
        else:
            g.setdefault(j, [0.0, 0.0])[1] += 1.0
            g.setdefault((j + 1) % N, [0.0, 0.0])[1] -= 1.0
        v = np.zeros(nt + nn)
        for site, comp in g.items():
            tc, ncmp = A @ np.array(comp)
            if site in it: v[it[site]] += tc
            if site in inn: v[inn[site]] += ncmp
        if np.linalg.norm(v) > 0:
            cols.append(v)
    return np.array(cols).T


def restrict(Xf, Pf, Rt, Rn):
    nt, nn = len(Rt), len(Rn)
    XR = np.zeros((nt + nn,) * 2); PR = np.zeros((nt + nn,) * 2)
    XR[:nt, :nt] = Xf[np.ix_(Rt, Rt)]; XR[nt:, nt:] = Xf[np.ix_(Rn, Rn)]
    PR[:nt, :nt] = Pf[np.ix_(Rt, Rt)]; PR[nt:, nt:] = Pf[np.ix_(Rn, Rn)]
    return XR, PR


def ent_from(Z, XR, PR):
    U, s, _ = svd(Z, full_matrices=True)
    r = int((s > 1e-10 * s[0]).sum())
    QZ, QP = U[:, :r], U[:, r:]
    PZ = QZ.T @ PR @ QZ
    Hc = 0.5 * np.linalg.slogdet(2 * np.pi * np.e * PZ)[1]
    Xp = QP.T @ XR @ QP
    Ppz = QP.T @ PR @ QZ
    S = QP.T @ PR @ QP - Ppz @ np.linalg.solve(PZ, Ppz.T)
    ev = np.linalg.eigvals(Xp @ S).real
    nu = np.sqrt(np.clip(ev, 0.25, None))
    nu = nu[nu > 0.5 + 1e-13]
    Sq = float(np.sum((nu + 0.5) * np.log(nu + 0.5) - (nu - 0.5) * np.log(nu - 0.5)))
    return Hc, Sq, r, QZ


def S_tilted(N, M, k, Y, eps, variant=1, back=False):
    Xf, Pf = vacuum(N, k)
    Rt, Rn = setup(N, M, variant)
    XR, PR = restrict(Xf, Pf, Rt, Rn)
    Z = constraint_vectors(N, M, k, Rt, Rn, Y, eps, back)
    Hc, Sq, r, _ = ent_from(Z, XR, PR)
    return Hc, Sq


def sitewise(Y, Rt, Rn, eps):
    """the multiplication 1+eps*Y on the restricted test space; returns None if it does not preserve it."""
    nt, nn = len(Rt), len(Rn)
    Nm = np.eye(nt + nn)
    it = {s: i for i, s in enumerate(Rt)}; inn = {s: nt + i for i, s in enumerate(Rn)}
    Y = np.asarray(Y, float)
    for s_ in set(Rt) | set(Rn):
        idx = [it.get(s_), inn.get(s_)]
        for a in range(2):
            for b in range(2):
                if Y[a, b] != 0:
                    if idx[a] is None or idx[b] is None:
                        return None
                    Nm[idx[a], idx[b]] += eps * Y[a, b]
    return Nm


def S_dressed(N, M, k, Y, eps, variant=1):
    """S(omega_0 o beta_eps | flat constraint) with beta: momenta by N=1+eps*Y, fields by N^{-T}; also the
    L2 Jacobian 1/2 ln det Gram(N u) on the flat centre.  Identity: S_tilted = S_dressed - Jacobian."""
    Xf, Pf = vacuum(N, k)
    Rt, Rn = setup(N, M, variant)
    XR, PR = restrict(Xf, Pf, Rt, Rn)
    Nm = sitewise(Y, Rt, Rn, eps)
    if Nm is None:
        return None
    Ni = np.linalg.inv(Nm)
    Z0 = constraint_vectors(N, M, k, Rt, Rn, np.zeros((2, 2)), 0.0)
    Hc, Sq, r, QZ = ent_from(Z0, Ni @ XR @ Ni.T, Nm.T @ PR @ Nm)
    Jac = 0.5 * np.linalg.slogdet(QZ.T @ Nm.T @ Nm @ QZ)[1]
    return Hc, Sq, Jac


def d_tilted(N, M, k, Y, h=1e-5, variant=1, back=False):
    a = S_tilted(N, M, k, Y, h, variant, back); b = S_tilted(N, M, k, Y, -h, variant, back)
    return (a[0] - b[0]) / (2 * h), (a[1] - b[1]) / (2 * h)
