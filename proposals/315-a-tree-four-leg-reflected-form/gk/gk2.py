"""Gatekeeper independent Wick engine, package 315 r2. Written from scratch.
Exact enumeration of all 105 perfect matchings of the 8 legs of (V monomial, O).
Handles Cuv != 0 automatically. Axis layout of the vertex tensor:
  axis0 = y (u leg of first W factor)
  axis1 = z (v leg of first W factor)
  axis2 = y2(u leg of second W factor)
  axis3 = z2(v leg of second W factor)
"""
import itertools
import numpy as np

R = np.random.default_rng

def spd(n, rng, scale=1.0):
    M = rng.normal(size=(n, n))
    return scale * (M @ M.T + n * np.eye(n))

def matchings(items):
    it = list(items)
    if not it:
        yield []
        return
    a = it[0]
    for i in range(1, len(it)):
        b = it[i]
        for m in matchings(it[1:i] + it[i + 1:]):
            yield [(a, b)] + m

ALLM = list(matchings(range(8)))
assert len(ALLM) == 105

def vexp4(B, Cu, Cv, Cuv, nu, nv):
    """<u(y)v(z)u(y2)v(z2)> as a (nu,nv,nu,nv) tensor."""
    T = np.zeros((nu, nv, nu, nv))
    I_u = np.eye(nu); I_v = np.eye(nv)
    # (a_u,b_u)(a_v,b_v)
    T += Cu[:, None, :, None] * Cv[None, :, None, :]
    # (a_u,a_v)(b_u,b_v)
    T += Cuv[:, :, None, None] * Cuv[None, None, :, :]
    # (a_u,b_v)(a_v,b_u)
    T += Cuv[:, None, None, :] * Cuv[None, :, :, None]
    return T

def pair_factor(p, q, Cu, Cv, Cuv, CuF, CuvF, CuFF, nu, nv):
    """rank-4 factor tensor for one pair of legs; slots 0..3 vertex, >=4 external"""
    Z = np.zeros(1)
    def put(t):
        out = np.zeros((nu, nv, nu, nv))
        out[tuple(np.array(t, dtype=int)[:, None, None, None])] = 1.0
        return out
    VU = {0: 0, 2: 1}   # vertex u axes: slot0->axis0, slot2->axis2
    VV = {1: 1, 3: 3}
    def isv(s): return s < 4
    if isv(p) and isv(q):
        # both vertex
        if p in VU and q in VU:            # u-u
            T = np.zeros((nu, nv, nu, nv)); T[:, 0, :, 0] = Cu; return T
        if p in VV and q in VV:            # v-v
            T = np.zeros((nu, nv, nu, nv)); T[0, :, 0, :] = Cv; return T
        # u-v  -> Cuv ; determine which axes
        a = None
        T = np.zeros((nu, nv, nu, nv))
        pu = (p in VU); pv = (p in VV); qu = (q in VU); qv = (q in VV)
        # axes: p is axis (0 or 2 if u, 1 or 3 if v)
        pa = 0 if pu else 1; pb = 3 if qv else (2 if qu else None)
        qa = 0 if qu else 1; qb = 3 if pv else (2 if pu else None)
        # careful mapping: slot0->axis0, slot1->axis1, slot2->axis2, slot3->axis3
        pa = p; pb = q
        idx = [0, 0, 0, 0]
        idx[pa] = slice(None); idx[pb] = slice(None)
        M = Cuv if (pa in (0, 2) and pb in (1, 3)) else Cuv.T
        # build via reshape: place Cuv on the two axes in order (pa,pb)
        if pa < pb:
            shp = [1, 1, 1, 1]; shp[pa] = Cuv.shape[0]; shp[pb] = Cuv.shape[1]
            M2 = Cuv.reshape(shp)
        else:
            shp = [1, 1, 1, 1]; shp[pa] = Cuv.shape[1]; shp[pb] = Cuv.shape[0]
            M2 = Cuv.T.reshape(shp)
        return M2
    if isv(p) != isv(q):
        v, e = (p, q) if isv(p) else (q, p)
        ne = len(CuF)
        if e < ne:   # external u leg
            if v in VU:
                T = np.zeros((nu, nv, nu, nv)); T[:, 0, 0, 0] = CuF[e][0 if v == 0 else 1]; return T
            else:
                T = np.zeros((nu, nv, nu, nv)); T[0, :, 0, 0] = CuvF[e][0 if v == 1 else 1]; return T
        else:        # external v leg
            j = e - ne
            if v in VV:
                T = np.zeros((nu, nv, nu, nv)); T[0, :, 0, 0] = 0.0
                T[:, 0, :, 0] = 0.0
                # v leg couples to external v via Cv
                T2 = np.zeros((nu, nv, nu, nv))
                ax = 1 if v == 1 else 3
                shp = [1, 1, 1, 1]; shp[ax] = Cv.shape[1]
                return Cv[:, j].reshape(shp) if False else _cvext(Cv, j, ax)
            else:
                return _zeros4()
    # external-external
    ep, eq = p - 4, q - 4
    ne = len(CuF)
    if ep < ne and eq < ne:
        return np.full((nu, nv, nu, nv), CuFF[ep, eq])
    if ep >= ne and eq >= ne:
        return np.full((nu, nv, nu, nv), CvGG[ep - ne, eq - ne])
    return _zeros4()

def _cvext(Cv, j, ax):
    shp = [1, 1, 1, 1]; shp[ax] = Cv.shape[1]
    return Cv[:, j].reshape(shp)

def _zeros4():
    return np.zeros((1, 1, 1, 1))

CvGG = None

def analyse(nu, nv, nx, seed, mixed=False, Cuv_scale=0.0, verbose=True):
    global CvGG
    rng = R(seed)
    Bs = [spd(nu, rng) @ spd(nv, rng).T for _ in range(nx)]
    Cu = spd(nu, rng); Cv = spd(nv, rng)
    Cuv = spd(nu, rng) * Cuv_scale if Cuv_scale else np.zeros((nu, nv))
    if mixed:
        F = [rng.normal(size=nu) for _ in range(2)]
        G = [rng.normal(size=nv) for _ in range(2)]
    else:
        F = [rng.normal(size=nu) for _ in range(4)]
        G = []
    CvGG = np.array([[G[i] @ Cv @ G[j] for j in range(len(G))] for i in range(len(G))]) if G else np.zeros((0, 0))
    CuF = [Cu @ f for f in F]
    CuvF = [Cuv @ f for f in F]
    CuFF = np.array([[F[i] @ Cu @ F[j] for j in range(len(F))] for i in range(len(F))])

    tot = conn = disc = 0.0
    vself = 0.0
    nconn = ndisc = 0
    for x in range(nx):
        B = Bs[x]
        T4 = vexp4(B, Cu, Cv, Cuv, nu, nv)
        vself += float(np.einsum('yz,yz->', B, T4.reshape(nu, nv, nu * nv)[:, :, :].sum(axis=0) * 0 + 0)) * 0
        # direct: <W^2> = sum B(y,z)B(y2,z2) T4
        vself += float(np.einsum('yz,aij,kl,yz...->', B, T4, B, np.zeros(1))) * 0
        vself_x = float(np.einsum('yz,aj,bl,zb->', B, T4.reshape(nu*0+1,1,1,1)[:,0,0,0:0+0] if False else T4[:, :, :, :], B, np.zeros((1,))*0)) * 0
        vself += 0.0
        vx = float(np.einsum('yz,abcd,kl->', B, T4, B)[() if False else Ellipsis]) if False else None
        # simplest explicit:
        vx = float((B[:, :, None, None] * T4 * B[None, None, :, :]).sum())
        vself += vx
        for M in ALLM:
            fac = None
            T = np.ones((nu, nv, nu, nv))
            for p, q in M:
                f = pair_factor(p, q, Cu, Cv, Cuv, CuF, CuvF, CuFF, nu, nv)
                T = T * f
            val = float((B[:, :, None, None] * T * B[None, None, :, :]).sum())
            tot += val
            hasVE = any((p < 4) != (q < 4) for p, q in M)
            if hasVE:
                conn += val; nconn += 1
            else:
                disc += val; ndisc += 1
    OV = CuFF[0, 1] * CuFF[2, 3] + CuFF[0, 2] * CuFF[1, 3] + CuFF[0, 3] * CuFF[1, 2] if not mixed else CuFF[0, 1] * CvGG[0, 1]
    Vexp = vself
    return dict(tot=tot, conn=conn, disc=disc, Vexp=Vexp, OV=OV,
                Cu=Cu, Cv=Cv, Cuv=Cuv, Bs=Bs, F=F, G=G, CuF=CuF, CuFF=CuFF, CvGG=CvGG,
                nconn=nconn, ndisc=ndisc, nu=nu, nv=nv, nx=nx)

if __name__ == '__main__':
    print('loaded, matchings =', len(ALLM))
