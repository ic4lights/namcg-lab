"""Item 146 r1: lattice replica checks of the first-order entropy lemma (numpy, double precision; ~1 min).
Run from the repo root:  python proposals/146-b-h4-psi-dtn/lattice_replica_r1.py

Transverse plane only (the (x1,x2) plane of the wedge), square lattice of sites (i+1/2, j+1/2), i,j in [-L, L-1],
Dirichlet outside the box, entangling point Sigma at the origin, slice x2 = 0 between rows j=-1 and j=0, wedge = the
cut bonds with i >= 0.  The n-sheeted cover joins row -1 of sheet k to row 0 of sheet k+1 across the cut, with a
fibre gluing matrix g (identity: fixed-state replica).  Z_n = det(A_n)^(-1/2); first order
d ln Z_n = -1/2 Tr(A_n^{-1} dA_n),  dS_n = (d ln Z_n - n d ln Z_1)/(1-n).
Checks (n = 2, 3; three masses; three box sizes; random draws):
 L1  connection coupling sum_b a_u^T N_b(u) a_v, N antisymmetric (the coupling of the connection operator at first
     order about constant Theta-bar): dS_n = 0 for identity gluing and for the gluing by the fibre reflection
     F = diag(1,-1).  Teeth: gluing by a fibre rotation of angle 0.7 (a holonomy); a zeroth-order operator that is not
     fibre-diagonal kernel (a zeroth-order fibre connection on x1-bonds, the analogue of a nonconstant background):
     dS_n != 0.  (A symmetric fibre anisotropy is not teeth: it keeps the kernel fibre-symmetric.)
 L2  connection sector = fibre-scalar part: dS_n[dG x 1 + coupling] = 2 dS_n^scalar[dG] (two fibre components).
 L3  doubling and rotation average (scalar): for a perturbation dX invariant under the lattice rotation R by pi/2
     but not under P (j -> -1-j), the doubled perturbation (dX below the slice, P dX P above, its P-even part on bonds
     crossing the slice) has the same dS_n as the P-even part (dX + P dX P)/2.  Only the half-turn R^2 is needed:
     anisotropic hopping (1 along x1, 1.7 along x2) keeps the equality.  Teeth: a potential 0.5 on x1 > 0
     (P-invariant, breaks the half-turn) breaks it; a dX that is not R-invariant breaks it.
"""
import numpy as np, itertools, sys
rng = np.random.default_rng(146)
ok = True


def report(name, cond):
    global ok
    print(('PASS ' if cond else 'FAIL ') + name, flush=True)
    ok = ok and bool(cond)


def sites(L):
    S = [(i, j) for i in range(-L, L) for j in range(-L, L)]
    return S, {s: k for k, s in enumerate(S)}


def bonds(L):
    out = []
    for i in range(-L, L):
        for j in range(-L, L):
            if i + 1 < L: out.append(((i, j), (i + 1, j), 0))
            if j + 1 < L: out.append(((i, j), (i, j + 1), 1))
    return out


def is_cut(u, v):
    # vertical bond between rows -1 and 0 at i >= 0 (u is the row -1 end)
    return u[0] == v[0] and u[0] >= 0 and {u[1], v[1]} == {-1, 0}


def assemble(L, n, onsite, bondblk, d, g=None):
    """onsite[s] (d x d), bondblk[(u,v)] (d x d, coefficient of a_u^T B a_v, with the transpose on (v,u)).
    Returns the n-cover matrix (symmetric)."""
    S, idx = sites(L); N = len(S)
    if g is None: g = np.eye(d)
    M = np.zeros((n * N * d, n * N * d))

    def blk(k, s):
        o = (k * N + idx[s]) * d
        return slice(o, o + d)
    for k in range(n):
        for s, B in onsite.items():
            M[blk(k, s), blk(k, s)] += B
        for (u, v), B in bondblk.items():
            if is_cut(u, v):
                lo, hi = (u, v) if u[1] == -1 else (v, u)
                Bl = B if u[1] == -1 else B.T            # coefficient of a_lo^T Bl a_hi
                k2 = (k + 1) % n
                Blg = Bl @ g                              # a_hi on sheet k+1 enters through the gluing g
                M[blk(k, lo), blk(k2, hi)] += Blg
                M[blk(k2, hi), blk(k, lo)] += Blg.T
            else:
                M[blk(k, u), blk(k, v)] += B
                M[blk(k, v), blk(k, u)] += B.T
    return M


def zeroth(L, d, mass, hx=1.0, hy=1.0, conn=0.0, vhalf=0.0):
    # conn: zeroth-order fibre connection on x1-bonds (hopping -I + conn J); vhalf: potential on sites with x1 > 0
    on, bb = {}, {}
    S, _ = sites(L)
    J = np.array([[0.0, 1.0], [-1.0, 0.0]])
    for s in S:
        on[s] = (2 * hx + 2 * hy + mass ** 2 + (vhalf if s[0] >= 0 else 0.0)) * np.eye(d)
    for u, v, dirn in bonds(L):
        h = hx if dirn == 0 else hy
        B = -h * np.eye(d)
        if conn and dirn == 0:
            B = B + conn * J
        bb[(u, v)] = B
    return on, bb


def dlnZ(L, n, z, p, d, g=None):
    A = assemble(L, n, *z, d, g); dA = assemble(L, n, *p, d, g)
    return -0.5 * np.trace(np.linalg.solve(A, dA))


def dS(L, n, z, p, d, g=None):
    return (dlnZ(L, n, z, p, d, g) - n * dlnZ(L, 1, z, p, d, g)) / (1 - n)


def coupling(L):
    J = np.array([[0.0, 1.0], [-1.0, 0.0]])
    bb = {}
    for u, v, dirn in bonds(L):
        bb[(u, v)] = rng.normal() * J
    return {}, bb


def scalar_pert(L, d=1):
    S, _ = sites(L)
    on = {s: rng.normal() * np.eye(d) for s in S}
    bb = {(u, v): rng.normal() * np.eye(d) for u, v, _ in bonds(L)}
    return on, bb


def scale(p, c):
    return {k: c * v for k, v in p[0].items()}, {k: c * v for k, v in p[1].items()}


def add(p, q):
    on = dict(p[0]); bb = dict(p[1])
    for k, v in q[0].items(): on[k] = on.get(k, 0) + v
    for k, v in q[1].items(): bb[k] = bb.get(k, 0) + v
    return on, bb


def kron(p, d):
    return {k: np.kron(v, np.eye(d)) for k, v in p[0].items()}, {k: np.kron(v, np.eye(d)) for k, v in p[1].items()}


# lattice maps
def Rs(s):            # rotation by pi/2 about the origin: (x, y) -> (-y, x)
    i, j = s; return (-j - 1, i)


def Ps(s):            # reflection x2 -> -x2
    i, j = s; return (i, -1 - j)


def transform(p, f):
    on = {f(s): v for s, v in p[0].items()}
    bb = {}
    for (u, v), B in p[1].items():
        fu, fv = f(u), f(v)
        key, val = ((fu, fv), B) if (fu, fv) in BKEYS else ((fv, fu), B.T)
        bb[key] = val
    return on, bb


def Rinv(p):
    acc = p
    q = p
    for _ in range(3):
        q = transform(q, Rs); acc = add(acc, q)
    return scale(acc, 0.25)


def doubled(p):
    pP = transform(p, Ps)
    even = scale(add(p, pP), 0.5)
    on = {s: (p[0][s] if s[1] <= -1 else pP[0][s]) for s in p[0]}
    bb = {}
    for (u, v) in p[1]:
        if u[1] <= -1 and v[1] <= -1: bb[(u, v)] = p[1][(u, v)]
        elif u[1] >= 0 and v[1] >= 0: bb[(u, v)] = pP[1][(u, v)]
        else: bb[(u, v)] = even[1][(u, v)]
    return (on, bb), even


F = np.diag([1.0, -1.0])
c7, s7 = np.cos(0.7), np.sin(0.7)
Rot = np.array([[c7, -s7], [s7, c7]])
for L in (3, 4, 5):
    BKEYS = set((u, v) for u, v, _ in bonds(L))
    for mass in (0.3, 0.8, 1.5):
        z2 = zeroth(L, 2, mass)
        cp = coupling(L)
        for n in (2, 3):
            v_id = dS(L, n, z2, cp, 2); v_F = dS(L, n, z2, cp, 2, F); v_R = dS(L, n, z2, cp, 2, Rot)
            za = zeroth(L, 2, mass, conn=0.4)
            v_an = dS(L, n, za, cp, 2)
            tag = 'L=%d m=%.1f n=%d' % (L, mass, n)
            report('L1 %s coupling dS_n = 0, identity gluing (%.1e) and F gluing (%.1e)' % (tag, v_id, v_F),
                   abs(v_id) < 1e-11 and abs(v_F) < 1e-11)
            report('L1 teeth %s holonomy gluing (%.2e) and non-fibre-diagonal zeroth order (%.2e) give dS_n != 0'
                   % (tag, v_R, v_an), abs(v_R) > 1e-6 and abs(v_an) > 1e-6)
            dGs = scalar_pert(L)
            z1 = zeroth(L, 1, mass)
            lhs = dS(L, n, z2, add(kron(dGs, 2), cp), 2); rhs = 2 * dS(L, n, z1, dGs, 1)
            report('L2 %s connection = 2 x scalar (%.6f vs %.6f)' % (tag, lhs, rhs), abs(lhs - rhs) < 1e-10 * max(1, abs(rhs)))
            X = Rinv(scalar_pert(L))
            Xd, Xe = doubled(X)
            a = dS(L, n, z1, Xd, 1); b = dS(L, n, z1, Xe, 1)
            Xodd = scale(add(X, scale(transform(X, Ps), -1.0)), 0.5)
            podd = max(abs(v) for v in list(Xodd[0].values()) + list(Xodd[1].values())).item()
            report('L3 %s doubled = P-even part (%.8f vs %.8f), P-odd part of dX nonzero (%.2f)' % (tag, a, b, podd),
                   abs(a - b) < 1e-10 * max(1, abs(b)) and podd > 1e-3)
            zan = zeroth(L, 1, mass, hx=1.0, hy=1.7)
            a1 = dS(L, n, zan, Xd, 1); b1 = dS(L, n, zan, Xe, 1)
            report('L3 %s half-turn suffices: anisotropic hopping (R_pi-invariant, not R-invariant) keeps it (%.1e)'
                   % (tag, abs(a1 - b1)), abs(a1 - b1) < 1e-10 * max(1, abs(b1)))
            zh = zeroth(L, 1, mass, vhalf=0.5)
            a2 = dS(L, n, zh, Xd, 1); b2 = dS(L, n, zh, Xe, 1)
            Y = scalar_pert(L); Yd, Ye = doubled(Y)
            a3 = dS(L, n, z1, Yd, 1); b3 = dS(L, n, z1, Ye, 1)
            report('L3 teeth %s zeroth order breaking the half-turn (%.2e) and non-R-invariant dX (%.2e) break it'
                   % (tag, abs(a2 - b2), abs(a3 - b3)), abs(a2 - b2) > 1e-8 and abs(a3 - b3) > 1e-8)
print('ALL PASS' if ok else 'SOME FAIL')
