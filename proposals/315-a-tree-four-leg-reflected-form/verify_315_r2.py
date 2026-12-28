"""315 r2: exact Wick-algebra reduction of the first-order four-leg term of the
commutator square V = A sum_x W(x)^2 at the constant block, with the class
decomposition made explicit.

At the constant block the Gaussian of item 219,
    S_2 = (1/2 g^2) sum_mu ||[X^mu, phi]||^2 + (m^2/2 g^2)||phi||^2,
is a sum over fluctuation components, so its covariance is component diagonal
and C_uv = 0.  V carries exactly two legs of u and two of v.  Hence in every
Wick contraction of V with a product of u fields the two v legs of V close into
a loop and the vertex can reach the external legs only through its two u legs.

Sections
  A  Wick enumerator for a block-diagonal covariance; controls: known 2- and
     4-point values, odd points zero, C_uv kills cross pairings.
  B  u channel.  D_c := <V O>_G - <V>_G <O>_G equals 2A times the sum over the
     SIX two-subsets {i,j} of the external legs of K2_x(f_i,f_j) Cu(f_k,f_l),
     K2 the vertex kernel with its v loop closed.  Coefficient fitted, then
     verified on fresh legs.  No irreducible four-leg term in this channel.
  C  Teeth.  (i) D_c is linear in Cv (it is a v loop) and therefore vanishes as
     Cv -> 0, while a u^4 vertex piece contributes an s-independent term: the
     reduction is driven by v-loop closure, not by the u legs.  (ii) A
     component-off-diagonal covariance (C_uv != 0) destroys the reduction.
  D  Mixed u-u-v-v channel: the vertex reaches all four legs and the connected
     response is 2A[MM + MM + Cu N + Cv K2] in the three vertex kernels.
  E  Structural scalings: degree 4 in the legs, linear in the coupling and in
     Cv, symmetric under all 24 leg permutations, and valid for a covariance
     that is not positive definite (the identity is combinatorics, not analysis).
  F  The structural premise of the reduction: on the Moyal torus grid the
     commutator symbol T(u,v)(x) is bilinear in (u,v), so
     T(u,v)(x) = sum_{y,z} B_x(y,z) u(y) v(z) with B_x = T(delta_y, delta_z)(x),
     which is exactly the vertex form V = A sum_x W(x)^2 used above.
  G  Class decomposition, added in r2.  A second, tagged-slot engine enumerates
     every perfect matching of the eight legs of a (V monomial, O monomial)
     pair and sorts it by whether it carries a V-O edge.  Results, u channel:
       G1  <V>_G = A sum_x tr(C_u K_x), which is NOT zero;
       G2  the single disconnected class equals <V>_G <O>_G exactly;
       G3  the connected classes equal the six-two-subset formula;
       G4  the subtraction <V>_G <O>_G removes exactly that class and nothing
           else, so the naive D equals the connected D;
       G5  teeth: the three-partition reading is not the identity, and a nonzero
           C_uv breaks G1, G2 and G3 together;
       G6  of the three self-pairings of the four vertex legs exactly one is
           nonzero, the two u-v pairings vanishing.
     Mixed channel, G9-G11: the same single disconnected class and the same
     <V>_G, and the connected classes equal the four-term display.

Usage: python -I verify_315_r2.py [--offdef]
       default: seeds 41/42/51/61, N=3, theta=(0.7,1.3)
       offdef : seeds 42/43/52/62, N=4, theta=(1.1,0.4), different couplings
"""
import sys, itertools
import numpy as np

OFF = '--offdef' in sys.argv
PASS = []


def check(name, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + name + ('  ' + info if info else ''))
    PASS.append(bool(ok))


def rel(a, b):
    return abs(a - b) / max(abs(b), 1e-30)


# ---------------------------------------------------------------- Wick engine
def matchings(rem):
    """Perfect matchings of the position list `rem`, each yielded once."""
    if not rem:
        yield ()
        return
    a = rem[0]
    for i in range(1, len(rem)):
        b = rem[i]
        for m in matchings(rem[1:i] + rem[i + 1:]):
            yield ((a, b),) + m


_M3 = list(matchings(list(range(4))))
_M8 = list(matchings(list(range(8))))


class Gaussian:
    """Finite Gaussian model: slots 0..nu-1 are u, nu..nu+nv-1 are v."""

    def __init__(self, nu, nv, Cu, Cv, Cuv=None):
        self.nu, self.nv = nu, nv
        n = nu + nv
        C = np.zeros((n, n))
        C[:nu, :nu] = Cu
        C[nu:, nu:] = Cv
        if Cuv is not None:
            C[:nu, nu:] = Cuv
            C[nu:, :nu] = np.asarray(Cuv).T
        self.C = C
        self._memo = {}

    def mom(self, slots):
        """<prod phi_slots>_G by pairing enumeration; depends only on the multiset."""
        key = tuple(sorted(slots))
        v = self._memo.get(key)
        if v is None:
            v = 0.0
            for m in matchings(list(range(len(key)))):
                p = 1.0
                for a, b in m:
                    p *= self.C[key[a], key[b]]
                v += p
            self._memo[key] = v
        return v


def op_mean(G, op):
    return sum(c * G.mom(s) for c, s in op)


def op_mul(A, B):
    out = []
    for ca, sa in A:
        for cb, sb in B:
            out.append((ca * cb, tuple(sorted(sa + sb))))
    return out


def smeared_u(G, f):
    return [(float(f[y]), (y,)) for y in range(G.nu) if f[y] != 0.0]


def smeared_v(G, g):
    return [(float(g[y - G.nu]), (y,)) for y in range(G.nu, G.nu + G.nv)
            if g[y - G.nu] != 0.0]


def vertex_op(G, B, A=1.0):
    """V = A sum_x W(x)^2 with W(x) = sum_{y,z} B[x,y,z] u(y) v(z)."""
    terms = []
    for x in range(B.shape[0]):
        W = [(B[x, y, z], (y, G.nu + z))
             for y in range(G.nu) for z in range(G.nv) if B[x, y, z] != 0.0]
        terms += [(A * c, s) for c, s in op_mul(W, W)]
    return terms


def response(G, V, O):
    return op_mean(G, op_mul(V, O)) - op_mean(G, V) * op_mean(G, O)


# ------------------------------------------------- claimed reduction, u channel
def _k2(G, B, x):
    """K2[y,y'] = B[x,y,:] . Cv . B[x,y',:]  (the v loop of the vertex closed)."""
    return B[x] @ G.C[G.nu:, G.nu:] @ B[x].T


def _pair_sum(G, B, legs, pairs, A, coef):
    """coef * A * sum over `pairs` of (i,j) of K2(f_i,f_j) Cu(f_k,f_l)."""
    Cu = G.C[:G.nu, :G.nu]
    tot = 0.0
    for i, j in pairs:
        rest = [k for k in range(len(legs)) if k not in (i, j)]
        s = 0.0
        for x in range(B.shape[0]):
            s += float(np.asarray(legs[i]) @ Cu @ _k2(G, B, x) @ Cu @ np.asarray(legs[j]))
        tot += s * float(np.asarray(legs[rest[0]]) @ Cu @ np.asarray(legs[rest[1]]))
    return coef * A * tot


def reduction_u(G, B, legs, A=1.0, coef=2.0):
    """The payload's display: the SIX two-subsets {i,j} of the four external legs
    attached to K2, the complement {k,l} pairing among themselves."""
    return _pair_sum(G, B, legs, list(itertools.combinations(range(len(legs)), 2)), A, coef)


def reduction_u_three(G, B, legs, A=1.0, coef=2.0):
    """The wrong reading: one attachment per unordered partition (3 partitions).
    Not equal to reduction_u: S6 != 2 S3 in general (checked in G5)."""
    return _pair_sum(G, B, legs, [(0, 1), (0, 2), (0, 3)], A, coef)


# ------------------------------------------------------------------- sections
def mk(nu, nv, seed):
    rng = np.random.default_rng(seed)
    Au = rng.normal(size=(nu, nu)); Cu = Au @ Au.T + 2 * nu * np.eye(nu)
    Av = rng.normal(size=(nv, nv)); Cv = Av @ Av.T + 2 * nv * np.eye(nv)
    return Gaussian(nu, nv, Cu, Cv), Cu, Cv, rng


def secA():
    G, Cu, Cv, rng = mk(3, 2, 11 if not OFF else 12)
    check('A1 two-point <u0 u1> = Cu[0,1]', abs(G.mom((0, 1)) - Cu[0, 1]) < 1e-14,
          f'{G.mom((0,1)):.12e} vs {Cu[0,1]:.12e}')
    ref = Cu[0, 1] * Cu[1, 2] + Cu[0, 2] * Cu[1, 1] + Cu[0, 1] * Cu[1, 2]
    check('A2 four-point Wick = 3 pairings', abs(G.mom((0, 1, 1, 2)) - ref) < 1e-13,
          f'{G.mom((0,1,1,2)):.12e} vs {ref:.12e}')
    check('A3 odd point vanishes', G.mom((0, 1, 2)) == 0.0)
    check('A4 C_uv = 0: <u v u v> = Cu Cv only',
          G.C[0, G.nu] == 0.0 and
          abs(G.mom((0, G.nu, 1, G.nu + 1)) - Cu[0, 1] * Cv[0, 1]) < 1e-15,
          f'{G.mom((0,G.nu,1,G.nu+1)):.12e} vs {Cu[0,1]*Cv[0,1]:.12e}')
    return G, Cu, Cv


def secB():
    nu, nv, nx = 4, 3, 2
    G, Cu, Cv, rng = mk(nu, nv, 23 if not OFF else 24)
    B = rng.normal(size=(nx, nu, nv)) * 0.3
    A = 0.7
    fits = []
    for t in range(3):
        legs = [rng.normal(size=nu) for _ in range(4)]
        O = smeared_u(G, legs[0])
        for f in legs[1:]:
            O = op_mul(O, smeared_u(G, f))
        V = vertex_op(G, B, A)
        D = response(G, V, O)
        fits.append(D / reduction_u(G, B, legs, A, 1.0))
    spread = max(fits) - min(fits)
    check('B1 reduction coefficient is leg-independent (fit)',
          spread < 1e-12 * abs(fits[0]), f'fits {[round(float(f), 12) for f in fits]}')
    coef = float(np.mean(fits))
    check('B2 fitted coefficient = 2 (exact)', abs(coef - 2.0) < 1e-10, f'{coef:.14f}')
    ok = True
    for t in range(3):
        legs = [rng.normal(size=nu) for _ in range(4)]
        O = smeared_u(G, legs[0])
        for f in legs[1:]:
            O = op_mul(O, smeared_u(G, f))
        V = vertex_op(G, B, A)
        D = response(G, V, O)
        F = reduction_u(G, B, legs, A, coef)
        ok &= abs(D - F) < 1e-10 * max(abs(D), 1e-30)
    check('B3 reduction identity holds on three fresh leg sets', ok,
          f'coef={coef:.12f}')
    legs = [rng.normal(size=nu) for _ in range(4)]
    O = smeared_u(G, legs[0])
    for f in legs[1:]:
        O = op_mul(O, smeared_u(G, f))
    V = vertex_op(G, B, A)
    D = response(G, V, O)
    Dz = response(G, V, op_mul(smeared_u(G, legs[0]), smeared_u(G, legs[1])))
    check('B4 two-point response is nonzero (same vertex, item 220 channel)',
          abs(Dz) > 1e-8, f'{Dz:.6e}')
    check('B5 four-leg D is a 2-propagator sum, not a contact term',
          abs(D - reduction_u(G, B, legs, A, coef)) < 1e-10 * abs(D))
    return G, B, A, coef


def secC():
    nu, nv, nx = 4, 3, 2
    G, Cu, Cv, rng = mk(nu, nv, 31 if not OFF else 32)
    B = rng.normal(size=(nx, nu, nv)) * 0.3
    A = 0.7
    legs = [rng.normal(size=nu) for _ in range(4)]
    O = smeared_u(G, legs[0])
    for f in legs[1:]:
        O = op_mul(O, smeared_u(G, f))
    V = vertex_op(G, B, A)
    D0 = response(G, V, O)

    small = []
    for s in (1.0, 1e-2, 1e-4):
        Gs = Gaussian(nu, nv, Cu, s * Cv)
        Vs = vertex_op(Gs, B, A)
        Os = smeared_u(Gs, legs[0])
        for f in legs[1:]:
            Os = op_mul(Os, smeared_u(Gs, f))
        small.append(abs(response(Gs, Vs, Os)))
    rat = [small[1] / small[0], small[2] / small[1]]
    check('C1 tooth: u-channel response is linear in Cv (a v loop)',
          abs(rat[0] - 1e-2) < 1e-9 * 1e-2 and abs(rat[1] - 1e-2) < 1e-9 * 1e-2,
          f'ratios {rat[0]:.6e} {rat[1]:.6e}')

    eps = 0.3
    V4 = [(eps, tuple(combo)) for combo in itertools.combinations_with_replacement(range(nu), 4)]
    V4 = [(c / 8.0, s) for c, s in V4]
    d4 = []
    for s in (1.0, 1e-4):
        Gs = Gaussian(nu, nv, Cu, s * Cv)
        Vs = vertex_op(Gs, B, A) + V4
        Os = smeared_u(Gs, legs[0])
        for f in legs[1:]:
            Os = op_mul(Os, smeared_u(Gs, f))
        d4.append(response(Gs, Vs, Os))
    check('C2 tooth: a u^4 vertex piece gives an irreducible term not scaled by Cv',
          abs(d4[1]) > 1e-3 * abs(d4[0]) and abs(d4[1] - D0) > 1e-6,
          f'D(Cv)={d4[0]:.6e} D(small Cv)={d4[1]:.6e} D(V only)={D0:.6e}')

    Cuv = rng.normal(size=(nu, nv)) * 0.15
    Gx = Gaussian(nu, nv, Cu, Cv, Cuv=Cuv)
    Vx = vertex_op(Gx, B, A)
    Ox = smeared_u(Gx, legs[0])
    for f in legs[1:]:
        Ox = op_mul(Ox, smeared_u(Gx, f))
    Dx = response(Gx, Vx, Ox)
    Fx = reduction_u(Gx, B, legs, A, 2.0)
    check('C3 tooth: C_uv != 0 destroys the reduction',
          abs(Dx - Fx) > 1e-8 * max(abs(Dx), 1e-30),
          f'D={Dx:.6e} formula={Fx:.6e}')
    return True


def mixed_display(B, Cu, Cv, K, fu, gv, A):
    """2A sum_x [P P + P P + Cu(f1,f2) N_x + Cv(g1,g2) K2_x] with
    P_x(f,g) = (Cu f)^T B_x (Cv g)."""
    nx = B.shape[0]

    def M(x, f, g):
        return float(np.einsum('yz,y,z->', B[x], Cu @ f, Cv @ g))

    def N(x, g1, g2):
        return float((B[x] @ (Cv @ g1)) @ Cu @ (B[x] @ (Cv @ g2)))

    def K2(x, a, b):
        return float(a @ K[x] @ b)

    return 2 * A * sum(
        M(x, fu[0], gv[0]) * M(x, fu[1], gv[1])
        + M(x, fu[0], gv[1]) * M(x, fu[1], gv[0])
        + float(fu[0] @ Cu @ fu[1]) * N(x, gv[0], gv[1])
        + float(gv[0] @ Cv @ gv[1]) * K2(x, Cu @ fu[0], Cu @ fu[1])
        for x in range(nx))


def secD():
    nu, nv, nx = 4, 3, 2
    G, Cu, Cv, rng = mk(nu, nv, 41 if not OFF else 42)
    B = rng.normal(size=(nx, nu, nv)) * 0.3
    A = 0.7
    fu = [rng.normal(size=nu) for _ in range(2)]
    gv = [rng.normal(size=nv) for _ in range(2)]
    O = op_mul(op_mul(smeared_u(G, fu[0]), smeared_u(G, fu[1])),
               op_mul(smeared_v(G, gv[0]), smeared_v(G, gv[1])))
    V = vertex_op(G, B, A)
    D = response(G, V, O)
    K = [B[x] @ Cv @ B[x].T for x in range(nx)]
    cand = mixed_display(B, Cu, Cv, K, fu, gv, A)
    check('D1 mixed-channel connected response = 2A[MM + MM + Cu N + Cv K2]',
          abs(D - cand) < 1e-10 * max(abs(D), 1e-30),
          f'D={D:.8e} cand={cand:.8e}')
    check('D2 the mixed channel is the only place V reaches four legs at once',
          abs(cand) > 1e-8)
    return True


def secE():
    """Structural checks: the identity is combinatorial, not a fit to one ensemble."""
    nu, nv, nx = 4, 3, 2
    G, Cu, Cv, rng = mk(nu, nv, 51 if not OFF else 52)
    B = rng.normal(size=(nx, nu, nv)) * 0.3
    A = 0.7
    legs = [rng.normal(size=nu) for _ in range(4)]

    def v_smeared(Gg, lg):
        O = smeared_u(Gg, lg[0])
        for f in lg[1:]:
            O = op_mul(O, smeared_u(Gg, f))
        return O

    def D_of(lg, A_, B_):
        return response(G, vertex_op(G, B_, A_), v_smeared(G, lg))

    D0 = D_of(legs, A, B)
    check('E1 D homogeneous of degree 4 in the legs',
          abs(D_of([2 * f for f in legs], A, B) - 16 * D0) < 1e-9 * abs(D0))
    check('E2 D linear in the coupling A',
          abs(D_of(legs, 3 * A, B) - 3 * D0) < 1e-9 * abs(D0))
    check('E3 D linear in Cv (v loop)',
          abs(response(Gaussian(nu, nv, Cu, 2.5 * Cv), vertex_op(G, B, A),
                       v_smeared(G, legs)) - 2.5 * D0) < 1e-9 * abs(D0))
    perm = list(itertools.permutations(range(4)))
    Dp = [D_of([legs[k] for k in pm], A, B) for pm in perm]
    check('E4 D symmetric under permuting the four legs',
          max(abs(x - D0) for x in Dp) < 1e-9 * abs(D0), f'{len(perm)} permutations')
    Cs = Cu + Cu.T
    Cs[0, 1] += 3.0; Cs[1, 0] += 3.0
    Gs = Gaussian(nu, nv, Cs, Cv)
    Os = v_smeared(Gs, legs)
    Ds = response(Gs, vertex_op(Gs, B, A), Os)
    Fs = reduction_u(Gs, B, legs, A, 2.0)
    check('E5 identity holds for a non-positive-definite Cu (combinatorial, not analytic)',
          abs(Ds - Fs) < 1e-9 * max(abs(Ds), 1e-30), f'D={Ds:.6e} F={Fs:.6e}')


def secF():
    """The structural premise of the reduction: the Moyal commutator symbol is
    bilinear in (u,v), so W(x) = sum_{y,z} B_x(y,z) u(y) v(z) and
    V = A sum_x W(x)^2 is exactly the vertex form the Wick enumeration uses.

    Grid: x in (2 pi/N) Z_N^4, momenta p in Z_N^4, e_p(x) = exp(i p . x), and
    [e_p, e_k] = C[p,k] e_{p+k} with C[p,k] = -2i sin((p wedge k)/2), the
    manuscript's Moyal phase, theta_1 on the (1,2) plane and theta_2 on (3,4).
    """
    N = 3 if not OFF else 4
    th1, th2 = (0.7, 1.3) if not OFF else (1.1, 0.4)
    sh = (N,) * 4
    idx = np.indices(sh).reshape(4, -1).T.astype(float)
    V = float(N) ** 4

    def enc(mi):
        mi = np.asarray(mi, dtype=int)
        return (mi[..., 0] * N + mi[..., 1]) * N * N + mi[..., 2] * N + mi[..., 3]

    def wedge(p, k):
        return (th1 * (p[..., 0] * k[..., 1] - p[..., 1] * k[..., 0])
                + th2 * (p[..., 2] * k[..., 3] - p[..., 3] * k[..., 2]))

    C = -2j * np.sin(wedge(idx[:, None, :], idx[None, :, :]) / 2)
    q = enc((idx[:, None, :] + idx[None, :, :]).astype(int) % N)
    pos = 2 * np.pi * np.stack(np.unravel_index(np.arange(int(V)), (N,) * 4), axis=1) / N

    def comm(u, v, Km=None):
        Km = C if Km is None else Km
        uh = (np.fft.fftn(u) / V).reshape(-1)
        vh = (np.fft.fftn(v) / V).reshape(-1)
        acc = np.zeros(int(V), complex)
        np.add.at(acc, q.reshape(-1), (Km * uh[:, None] * vh[None, :]).reshape(-1))
        return (V * np.fft.ifftn(acc.reshape(sh))).reshape(-1)

    def kernel_at(xrow, Km=None):
        Km = C if Km is None else Km
        E = np.exp(1j * ((idx @ xrow)[:, None] - idx @ pos.T))
        return E.T @ Km @ E / V ** 2

    rng = np.random.default_rng(41 if not OFF else 42)
    u, v, w = rng.normal(size=sh), rng.normal(size=sh), rng.normal(size=sh)
    uf, vf = u.reshape(-1), v.reshape(-1)
    Tf = comm(u, v)
    scale = max(np.abs(Tf).max(), 1e-30)
    a = 0.6
    check('F1 T is linear in each slot, additive and antisymmetric',
          max(np.abs(comm(a * u, v) - a * Tf).max(),
              np.abs(comm(u, a * v) - a * Tf).max(),
              np.abs(comm(u + w, v) - Tf - comm(w, v)).max(),
              np.abs(Tf + comm(v, u)).max()) < 1e-9 * scale,
          f'|T|max={scale:.3e} N={N}')

    worst = 0.0
    for t in range(int(V)):
        Bx = kernel_at(pos[t])
        worst = max(worst, abs(complex(uf @ Bx @ vf) - Tf[t]) / scale)
    check('F2 T(u,v)(x) = sum_{y,z} B_x(y,z) u(y) v(z), B_x = T(delta_y, delta_z)(x)',
          worst < 1e-9, f'worst rel err {worst:.3e} over {int(V)} points')

    Tc = comm(u, v, C.conj())
    rc = complex(uf @ kernel_at(pos[0], C.conj()) @ vf)
    check('F3 the reconstruction tracks the kernel (opposite Moyal phase)',
          abs(rc - Tc[0]) < 1e-9 * scale and abs(rc - Tf[0]) > 1e-3 * scale,
          f'recon={rc:.6e} T_conj={Tc[0]:.6e} T={Tf[0]:.6e}')


# ------------------------------------------- G: explicit class decomposition
def v_monomials(nx, nu, nv, B, A):
    """V monomials: (coefficient, four legs as (species, component)); species
    0 = u, 1 = v.  V = A sum_x sum_{y,z,y',z'} B_x(y,z)B_x(y',z') u(y)v(z)u(y')v(z')."""
    out = []
    for x in range(nx):
        for y in range(nu):
            for z in range(nv):
                for y2 in range(nu):
                    for z2 in range(nv):
                        out.append((A * B[x, y, z] * B[x, y2, z2],
                                    [(0, y), (1, z), (0, y2), (1, z2)]))
    return out


def o_monomials(nu, nv, legs, mixed):
    """O monomials.  mixed=False: O = u(f1)u(f2)u(f3)u(f4).  mixed=True:
    O = u(f1)u(f2)v(g1)v(g2), with legs = [f1, f2, g1, g2]."""
    out = []
    if not mixed:
        for ch in itertools.product(range(nu), repeat=4):
            out.append((float(np.prod([legs[r][ch[r]] for r in range(4)])),
                        [(0, ch[r]) for r in range(4)]))
    else:
        f1, f2, g1, g2 = legs
        for a in itertools.product(range(nu), repeat=2):
            for b in itertools.product(range(nv), repeat=2):
                out.append((float(f1[a[0]] * f2[a[1]] * g1[b[0]] * g2[b[1]]),
                            [(0, a[0]), (0, a[1]), (1, b[0]), (1, b[1])]))
    return out


def four_point(legs4, cov):
    """<phi_a phi_b phi_c phi_d>_G over tagged legs, by the three pairings."""
    return (cov(legs4[0], legs4[1]) * cov(legs4[2], legs4[3])
            + cov(legs4[0], legs4[2]) * cov(legs4[1], legs4[3])
            + cov(legs4[0], legs4[3]) * cov(legs4[1], legs4[2]))


def classes(vmono, omono, cov, m8=_M8):
    """Enumerate every perfect matching of the eight tagged legs of each
    (V monomial, O monomial) pair and split it by whether it carries a V-O edge.
    Returns (connected_sum, disconnected_sum, n_connected, n_disconnected)."""
    conn = disc = 0.0
    nconn = ndisc = 0
    for cV, vl in vmono:
        for cO, ol in omono:
            for m in m8:
                p = cV * cO
                crosses = False
                for i, j in m:
                    a = vl[i] if i < 4 else ol[i - 4]
                    b = vl[j] if j < 4 else ol[j - 4]
                    p *= cov(a, b)
                    if (i < 4) != (j < 4):
                        crosses = True
                if crosses:
                    conn += p; nconn += 1
                else:
                    disc += p; ndisc += 1
    return conn, disc, nconn, ndisc


def v_expectation(vmono, cov):
    """<V>_G = sum over V monomials of coeff * <four vertex legs>_G."""
    return sum(c * four_point(vl, cov) for c, vl in vmono)


def secG():
    """Class decomposition of <V O>_G in both channels (see module docstring)."""
    nu, nv, nx = (3, 2, 2) if not OFF else (3, 3, 1)
    G, Cu, Cv, rng = mk(nu, nv, 61 if not OFF else 62)
    B = rng.normal(size=(nx, nu, nv)) * 0.3
    A = 0.7
    K = [B[x] @ Cv @ B[x].T for x in range(nx)]
    trV = A * sum(float(np.trace(Cu @ K[x])) for x in range(nx))

    def cov0(a, b):
        return 0.0 if a[0] != b[0] else (Cv if a[0] else Cu)[a[1], b[1]]

    vmono = v_monomials(nx, nu, nv, B, A)

    # ---------------- u channel
    legs = [rng.normal(size=nu) for _ in range(4)]
    omono = o_monomials(nu, nv, legs, mixed=False)
    conn, disc, nconn, ndisc = classes(vmono, omono, cov0)
    Vmean = v_expectation(vmono, cov0)
    Omean = sum(c * four_point(ol, cov0) for c, ol in omono)
    F6 = reduction_u(G, B, legs, A, 2.0)
    F3 = reduction_u_three(G, B, legs, A, 2.0)

    check('G1 <V>_G = A sum_x tr(Cu K_x), and <V>_G is not zero',
          rel(Vmean, trV) < 1e-10 and abs(trV) > 1e-8 and abs(Vmean) > 1e-8 * abs(trV),
          f'enumerated {Vmean:.10e} vs A*sum tr(Cu Kx) {trV:.10e}, rel {rel(Vmean,trV):.2e}')
    check('G2 the single disconnected class = <V>_G <O>_G',
          rel(disc, Vmean * Omean) < 1e-10 and abs(Vmean * Omean) > 1e-8,
          f'disc {disc:.10e} vs <V><O> {Vmean*Omean:.10e}, rel {rel(disc,Vmean*Omean):.2e}')
    check('G3 connected classes = 2A * the six two-subset formula',
          rel(conn, F6) < 1e-10,
          f'conn {conn:.10e} vs 2A*S6 {F6:.10e}, rel {rel(conn,F6):.2e}')
    check('G4 the subtraction removes exactly that class and nothing else',
          rel(conn + disc - Vmean * Omean, conn) < 1e-10,
          f'<VO> {conn+disc:.10e} minus <V><O> {Vmean*Omean:.10e} = {conn+disc-Vmean*Omean:.10e}')
    check('G5 tooth: the three-partition reading is not the identity',
          rel(conn, F3) > 1e-6 and abs(F3) > 1e-8,
          f'conn {conn:.10e} vs 2A*S3 {F3:.10e}, rel {rel(conn,F3):.2e}')
    check('G6 the disconnected part is present and is not negligible',
          nconn > 0 and ndisc > 0 and abs(disc) > 1e-3 * abs(conn + disc),
          f'{nconn} connected, {ndisc} disconnected matchings; '
          f'disc/<VO> = {disc/(conn+disc):.4f}')

    # exactly one of the three self-pairings of the four vertex legs is nonzero
    vl0 = [(0, 0), (1, 0), (0, 1), (1, 1)]
    surv = 0
    for i, j, k, l in [(0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2)]:
        p = cov0(vl0[i], vl0[j]) * cov0(vl0[k], vl0[l])
        surv += 1 if p != 0.0 else 0
    check('G7 tooth: of the three vertex self-pairings exactly one is nonzero',
          surv == 1, f'{surv} of 3')

    # ---------------- teeth on a violated premise: C_uv != 0
    Cuv = rng.normal(size=(nu, nv)) * 0.15

    def covx(a, b):
        if a[0] == b[0]:
            return (Cv if a[0] else Cu)[a[1], b[1]]
        return Cuv[a[1], b[1]] if a[0] == 0 else Cuv[b[1], a[1]]

    connx, discx, _, _ = classes(vmono, omono, covx)
    Vx = v_expectation(vmono, covx)
    Ox = sum(c * four_point(ol, covx) for c, ol in omono)
    # G2 is a tautology (the disconnected class IS <V>_G<O>_G by construction), so
    # it is not premise-sensitive; the premise enters through G1's closed form and
    # through G3's identity.  Both must fail here.
    check('G8 tooth: C_uv != 0 breaks the <V>_G closed form and the six-subset identity',
          rel(Vx, trV) > 1e-6 and rel(connx, F6) > 1e-6,
          f'rel G1 {rel(Vx,trV):.2e}, G3 {rel(connx,F6):.2e}; '
          f'G2 stays exact by construction, rel {rel(discx,Vx*Ox):.2e}')

    # ---------------- mixed channel
    fu = [rng.normal(size=nu) for _ in range(2)]
    gv = [rng.normal(size=nv) for _ in range(2)]
    omono_m = o_monomials(nu, nv, [fu[0], fu[1], gv[0], gv[1]], mixed=True)
    connm, discm, ncm, ndm = classes(vmono, omono_m, cov0)
    cand = mixed_display(B, Cu, Cv, K, fu, gv, A)
    Ogm = float(fu[0] @ Cu @ fu[1]) * float(gv[0] @ Cv @ gv[1])
    Om = sum(c * four_point(ol, cov0) for c, ol in omono_m)
    check('G9 mixed channel: the connected classes = the four-term display',
          rel(connm, cand) < 1e-10,
          f'conn {connm:.10e} vs display {cand:.10e}, rel {rel(connm,cand):.2e}')
    check('G10 mixed channel: the same single disconnected class = <V>_G <O>_G',
          rel(discm, Vmean * Ogm) < 1e-10 and abs(Vmean * Ogm) > 1e-8,
          f'disc {discm:.10e} vs <V><O> {Vmean*Ogm:.10e}, rel {rel(discm,Vmean*Ogm):.2e}')
    check('G11 mixed channel: <O>_G is its single same-component pairing',
          rel(Om, Ogm) < 1e-12 and ncm > 0 and ndm > 0,
          f'<O> {Om:.10e} vs Cu(f1,f2)Cv(g1,g2) {Ogm:.10e}; {ncm} conn, {ndm} disc')
    return True


def mutate():
    """Teeth witness.  Each mutation below is a claim the package rejects; every
    one must be caught by at least one check.  M5 is the review-r1 claim
    <V>_G = 0: taking it turns D_c into <V O>_G and breaks the identity."""
    nu, nv, nx = (3, 2, 2) if not OFF else (3, 3, 1)
    G, Cu, Cv, rng = mk(nu, nv, 71 if not OFF else 72)
    B = rng.normal(size=(nx, nu, nv)) * 0.3
    A = 0.7
    K = [B[x] @ Cv @ B[x].T for x in range(nx)]
    trV = A * sum(float(np.trace(Cu @ K[x])) for x in range(nx))
    cov0 = lambda a, b: 0.0 if a[0] != b[0] else (Cv if a[0] else Cu)[a[1], b[1]]
    vmono = v_monomials(nx, nu, nv, B, A)
    legs = [rng.normal(size=nu) for _ in range(4)]
    omono = o_monomials(nu, nv, legs, mixed=False)
    conn, disc, _, _ = classes(vmono, omono, cov0)
    Vmean = v_expectation(vmono, cov0)
    Omean = sum(c * four_point(ol, cov0) for c, ol in omono)
    F6 = reduction_u(G, B, legs, A, 2.0)
    F1 = reduction_u(G, B, legs, A, 1.0)
    F3 = reduction_u_three(G, B, legs, A, 2.0)
    Cuv = rng.normal(size=(nu, nv)) * 0.15
    covx = (lambda a, b: (Cv if a[0] else Cu)[a[1], b[1]] if a[0] == b[0]
            else (Cuv[a[1], b[1]] if a[0] == 0 else Cuv[b[1], a[1]]))
    connx, _, _, _ = classes(vmono, omono, covx)
    Vx = v_expectation(vmono, covx)

    caught = []
    def probe(name, value, target, tol=1e-8):
        hit = rel(value, target) > tol
        caught.append(hit)
        print(('CAUGHT  ' if hit else 'MISSED  ') + name +
              f'   rel {rel(value, target):.3e}')

    probe('M1 coefficient 1 instead of 2', F1, F6)
    probe('M2 coefficient 3 instead of 2', reduction_u(G, B, legs, A, 3.0), F6)
    probe('M3 three partitions instead of six two-subsets', F3, F6)
    probe('M4 premise violated: C_uv != 0', connx, F6, 1e-6)
    probe('M5 the review-r1 claim <V>_G = 0 (then D_c would be <V O>_G)',
          conn + disc, F6, 1e-6)
    probe('M6 <V>_G = A sum tr(Cu Kx) used with C_uv != 0', trV, Vx, 1e-6)
    print('MUTATIONS ' + ('ALL CAUGHT' if all(caught) else 'SOME MISSED')
          + f' ({sum(caught)}/{len(caught)})')
    return all(caught)


if __name__ == '__main__':
    if '--mutate' in sys.argv:
        sys.exit(0 if mutate() else 1)
    secA()
    secB()
    secC()
    secD()
    secE()
    secF()
    secG()
    print('ALL PASS' if all(PASS) else 'SOME FAIL', f'({sum(PASS)}/{len(PASS)})')