"""Gatekeeper independent Wick engine for package 315 r2.  Written from scratch.

Exact enumeration of all 105 perfect matchings of the 8 legs of (V monomial, O).
V monomial at site x has 4 legs:  slot0 = u at site y  (1st factor of W^2)
                                  slot1 = v at site z  (1st factor)
                                  slot2 = u at site y2 (2nd factor)
                                  slot3 = v at site z2 (2nd factor)
carrying fixed kernel weights B(y,z) and B(y2,z2) (weights, NOT propagators).
Tensor axes: (y, z, y2, z2) = (nu, nv, nu, nv).
"""
import numpy as np

def matchings(items):
    it = list(items)
    if not it:
        yield []
        return
    a = it[0]
    for i in range(1, len(it)):
        for m in matchings(it[1:i] + it[i + 1:]):
            yield [(a, it[i])] + m

ALLM = list(matchings(range(8)))
assert len(ALLM) == 105, len(ALLM)

def spd(n, rng):
    M = rng.normal(size=(n, n))
    return M @ M.T + n * np.eye(n)

def place(M, a, b, nu, nv):
    """matrix M (rows indexed by first leg type) placed on axes a,b; rest size 1"""
    shp = [1, 1, 1, 1]
    r, c = M.shape
    # axis a gets M's row dim, axis b gets M's col dim
    shp[a] = r; shp[b] = c
    return M.reshape(shp)

def placev(v, a):
    shp = [1, 1, 1, 1]
    shp[a] = v.shape[0]
    return v.reshape(shp)

def scalar(s, nu, nv):
    return np.full((nu, nv, nu, nv), float(s))

class Setup:
    """vertex-leg axis map"""
    UAX = {0: 0, 2: 2}   # slot -> u axis
    VAX = {1: 1, 3: 3}   # slot -> v axis

    def __init__(self, nu, nv, nx, seed, mixed=False, Cuv_scale=0.0):
        rng = np.random.default_rng(seed)
        self.nu, self.nv, self.nx, self.mixed = nu, nv, nx, mixed
        self.Bs = [rng.normal(size=(nu, nv)) for _ in range(nx)]
        self.Cu = spd(nu, rng)
        self.Cv = spd(nv, rng)
        self.Cuv = spd(nu, rng) * Cuv_scale if Cuv_scale else np.zeros((nu, nv))
        if mixed:
            self.F = [rng.normal(size=nu) for _ in range(2)]
            self.G = [rng.normal(size=nv) for _ in range(2)]
        else:
            self.F = [rng.normal(size=nu) for _ in range(4)]
            self.G = []
        nu_, nv_ = nu, nv
        self.CuF = [self.Cu @ f for f in self.F]      # <u(y)u(f)> as fn of y
        self.CuvFv = [self.Cuv.T @ f for f in self.F]  # <v(z)u(f)> as fn of z
        self.CvF = [self.Cv @ g for g in self.G]       # <v(z)v(g)> as fn of z
        self.CuvFu = [self.Cuv @ g for g in self.G]    # <u(y)v(g)> as fn of y
        self.CuFF = np.array([[self.F[i] @ self.Cu @ self.F[j] for j in range(len(self.F))]
                              for i in range(len(self.F))])
        self.CvGG = np.array([[self.G[i] @ self.Cv @ self.G[j] for j in range(len(self.G))]
                              for i in range(len(self.G))]) if self.G else np.zeros((1, 1))
        self.nu_ext = len(self.F)   # external legs 4..4+nu_ext-1 are u

    def isv(self, s):
        return s < 4

    def pair(self, p, q):
        """rank-4 factor tensor for the pair (p,q)"""
        nu, nv = self.nu, self.nv
        U, V = self.UAX, self.VAX
        pv, qv = self.isv(p), self.isv(q)
        if pv and qv:
            if p in U and q in U:
                return place(self.Cu, U[p], U[q], nu, nv)
            if p in V and q in V:
                return place(self.Cv, V[p], V[q], nu, nv)
            # u-v cross
            up = U.get(p, U.get(q)); vp = V.get(p, V.get(q))
            if U.get(p) is not None and V.get(q) is not None:
                return place(self.Cuv, U[p], V[q], nu, nv)
            else:
                return place(self.Cuv.T, V[p], U[q], nu, nv)
        if pv != qv:
            vslot, ext = (p, q) if pv else (q, p)
            if ext < 4 + self.nu_ext:      # external u leg f
                e = ext - 4
                if vslot in U:
                    return placev(self.CuF[e], U[vslot])
                else:
                    return placev(self.CuvFv[e], V[vslot])
            else:                           # external v leg g
                e = ext - 4 - self.nu_ext
                if vslot in V:
                    return placev(self.CvF[e], V[vslot])
                else:
                    return placev(self.CuvFu[e], U[vslot])
        # external-external
        ep, eq = p - 4, q - 4
        if ep < self.nu_ext and eq < self.nu_ext:
            return scalar(self.CuFF[ep, eq], nu, nv)
        if ep >= self.nu_ext and eq >= self.nu_ext:
            return scalar(self.CvGG[ep - self.nu_ext, eq - self.nu_ext], nu, nv)
        return scalar(0.0, nu, nv)   # u-v external pairing: vanishes when Cuv=0

    def vexp4(self):
        """<u(y)v(z)u(y2)v(z2)> tensor from the three Wick pairings"""
        nu, nv = self.nu, self.nv
        T = place(self.Cu, 0, 2, nu, nv) * place(self.Cv, 1, 3, nu, nv)
        T = T + place(self.Cuv, 0, 1, nu, nv) * place(self.Cuv, 2, 3, nu, nv)
        T = T + place(self.Cuv, 0, 3, nu, nv) * place(self.Cuv.T, 1, 2, nu, nv)
        return T

    def weight(self, T, x):
        B = self.Bs[x]
        return float((B[:, :, None, None] * T * B[None, None, :, :]).sum())

    def run(self):
        tot = conn = disc = vself = 0.0
        nconn = ndisc = 0
        T4 = self.vexp4()
        for x in range(self.nx):
            vself += self.weight(T4, x)
            for M in ALLM:
                T = np.ones((self.nu, self.nv, self.nu, self.nv))
                for p, q in M:
                    T = T * self.pair(p, q)
                val = self.weight(T, x)
                tot += val
                if any((p < 4) != (q < 4) for p, q in M):
                    conn += val; nconn += 1
                else:
                    disc += val; ndisc += 1
        return dict(tot=tot, conn=conn, disc=disc, vself=vself,
                    nconn=nconn, ndisc=ndisc)

    def OV(self):
        if self.mixed:
            return self.CuFF[0, 1] * self.CvGG[0, 1]
        return (self.CuFF[0, 1] * self.CuFF[2, 3] + self.CuFF[0, 2] * self.CuFF[1, 3]
                + self.CuFF[0, 3] * self.CuFF[1, 2])
