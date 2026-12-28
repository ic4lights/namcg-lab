"""Independent gatekeeper Wick engine for package 315 r2.

Written from scratch by the gatekeeper.  Does NOT import or reuse any
researcher code.  Discrete-site model, exact enumeration of all 105 perfect
matchings of the 8 legs of (V monomial, O monomial).

V = A sum_x W(x)^2 ,  W(x) = sum_{y,z} B_x(y,z) u(y) v(z)
so a V monomial at fixed x has 4 legs: slot a = (u at y, v at z) from the first
factor of W^2 and slot b = (u at y', v at z') from the second, carrying the
fixed kernel weights B_x(y,z) and B_x(y',z').
"""
import itertools, sys
import numpy as np

R = np.random.default_rng

def spd(n, rng):
    M = rng.normal(size=(n, n))
    return M @ M.T + n * np.eye(n) + 0.3 * np.abs(rng.normal(size=n))

def matchings(slots):
    """all perfect matchings of a tuple/list of slots"""
    s = list(slots)
    if not s:
        yield []
        return
    a = s[0]
    for i in range(1, len(s)):
        b = s[i]
        rest = s[1:i] + s[i + 1:]
        for m in matchings(rest):
            yield [(a, b)] + m

def run(nu, nv, nx, seed, mixed=False, Cuv_scale=0.0):
    rng = R(seed)
    Bs   = [spd(nu, rng) @ spd(nv, rng).T for _ in range(nx)]          # B_x(y,z)
    Cu   = spd(nu, rng); Cv = spd(nv, rng)
    Cuv  = (spd(nu, rng) * Cuv_scale) if Cuv_scale else np.zeros((nu, nv))
    if mixed:
        F = [rng.normal(size=nu) for _ in range(2)]
        G = [rng.normal(size=nv) for _ in range(2)]
    else:
        F = [rng.normal(size=nu) for _ in range(4)]
        G = []
    A = 1.0

    CuF = [Cu @ f for f in F]                     # (C_u f_i)(y)
    CvG = [Cv @ g for g in G]                     # (C_v g_j)(z)
    CuFF = np.array([[F[i] @ Cu @ F[j] for j in range(len(F))] for i in range(len(F))])
    CvGG = np.array([[G[i] @ Cv @ G[j] for j in range(len(G))] for i in range(len(G))])

    # ---- slot labels: 0=u_a, 1=v_a, 2=u_b, 3=v_b, 4..=externals ----------
    nslot = 4 + len(F) + len(G)
    allM = list(matchings(range(nslot)))

    tot = 0.0                 # <V O>_G
    disc = 0.0                # the class with NO vertex<->external edge
    conn = 0.0                # the rest
    vself = 0.0               # <W(x)^2>_G summed over x  (vertex-only expectation)
    nconn = 0; ndisc = 0

    for x in range(nx):
        B = Bs[x]; K = B @ Cv @ B.T
        # vertex-only: <W^2>
        vself += float(np.einsum('yz,ij,jk,zk->', B, Cu, Cv, B))

        for M in allM:
            # is there any edge between a V leg (0..3) and an external (>=4)?
            hasVE = any((p < 4) != (q < 4) for p, q in M)
            val = np.zeros((nu, nv, nu, nv))   # indices y, z, y', z'
            ok = True
            for p, q in M:
                fac = None
                # p,q in {0,1,2,3} -> vertex legs; >=4 -> external
                def idx(s):
                    return {0: ('u', 0), 1: ('v', 0), 2: ('u', 1), 3: ('v', 1)}.get(s)
                ip, iq = idx(p), idx(q)
                if ip and iq:                      # both vertex
                    (tp, sp), (tq, sq) = ip, iq
                    if tp == 'u' and tq == 'u':
                        a = Cu if sp == sq else Cu
                        fac = ('uu', sp, sq)
                    elif tp == 'v' and tq == 'v':
                        fac = ('vv', sp, sq)
                    else:
                        fac = ('uv', sp, sq)
                elif ip and not iq:                # vertex u  <-> external
                    e = q - 4
                    fac = ('uext', sp, e) if q < 4 + len(F) else ('vext', sp, e - len(F))
                elif iq and not ip:
                    e = p - 4
                    fac = ('uext', sq, e) if p < 4 + len(F) else ('vext', sq, e - len(F))
                else:                              # external <-> external
                    ep, eq = p - 4, q - 4
                    fac = ('ee_u', ep, eq) if (ep < len(F) and eq < len(F)) else ('ee_v', ep - len(F), eq - len(F))

                if fac[0] == 'uu':
                    val = val + 0  # handled below via full contraction
                # store the factor spec, contract at the end
                val = _apply(val, fac, B, Cu, Cv, Cuv, CuF, CvG, CuFF, CvGG, nu, nv)
            if not ok:
                pass
            tot += A * val.sum()
            if hasVE:
                conn += A * val.sum(); nconn += 1
            else:
                disc += A * val.sum(); ndisc += 1

    OV = float(np.prod(CuFF[:2, :2]) if False else 0.0)
    return dict(tot=tot, conn=conn, disc=disc, vself=A * vself,
                Cu=Cu, Cv=Cv, CuF=CuF, Ks=[B @ Cv @ B.T for B in Bs], Bs=Bs,
                CuFF=CuFF, CvGG=CvGG, F=F, G=G, Cuv=Cuv, nconn=nconn, ndisc=ndisc)

def _apply(val, fac, B, Cu, Cv, Cuv, CuF, CvG, CuFF, CvGG, nu, nv):
    """add one propagator factor to the (y,z,y',z') tensor"""
    kind = fac[0]
    if kind == 'uu':
        _, sp, sq = fac
        if sp == sq:   # u_a <-> u_b : C_u(y,y')
            val += Cu[:, None, :, None]
        else:
            val += Cu[None, None, :, :].reshape(1, 1, nu, nv)  # unreachable
    elif kind == 'vv':
        _, sp, sq = fac
        val += C_v_(val, sp, sq, Cv, nv)
    elif kind == 'uv':
        _, sp, sq = fac
        if sp == 0 and sq == 0:   val += Cuv[:, :, None, None]
        elif sp == 1 and sq == 1: val += Cuv[None, None, :, :]
        elif sp == 0 and sq == 1: val += Cuv[:, None, None, :]
        else:                     val += Cuv[None, :, :, None]
    elif kind == 'uext':
        _, sp, e = fac
        val += CuF[e][sp][:, None, None, None]
    elif kind == 'vext':
        _, sp, e = fac
        val += CvG[e][sp][None, :, None, None]
    elif kind == 'ee_u':
        _, ep, eq = fac
        val += CuFF[ep, eq]
    elif kind == 'ee_v':
        _, ep, eq = fac
        val += CvGG[ep, eq]
    return val

def C_v_(val, sp, sq, Cv, nv):
    if sp == 0 and sq == 0:   return val + Cv[None, :, None, :]
    if sp == 1 and sq == 1:   return val + Cv[None, :, :, None]
    if sp == 0 and sq == 1:   return val + Cv[:, None, None, :].reshape(1, nv, 1, nv)
    return val + Cv[None, None, :, :].reshape(1, 1, nv, nv)

if __name__ == '__main__':
    print("engine file loaded")
