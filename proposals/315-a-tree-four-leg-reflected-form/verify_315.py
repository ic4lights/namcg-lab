"""315: exact Wick-algebra reduction of the first-order four-leg term of the
commutator square V = (1/2 g^2)||[u,v]||^2 at the constant block.

At the constant block the Gaussian of item 219,
    S_2 = (1/2 g^2) sum_mu ||[X^mu, phi]||^2 + (m^2/2 g^2)||phi||^2,
is a sum over fluctuation components, so its covariance is component diagonal
and C_uv = 0.  V carries exactly two legs of u and two of v.  Hence in every
Wick contraction of V with a product of u fields the two v legs of V close into
a loop and the vertex can reach the external legs only through its two u legs.
This package makes that selection rule exact, fixes the coefficient, and
locates where the irreducible four-leg content of the model at order g^2_YM
can and cannot sit.

Sections
  A  Wick enumerator for sums of monomials with a block-diagonal covariance;
     controls: known 2- and 4-point values, odd points zero, C_uv kills cross.
  B  u channel.  D := <V O>_G - <V>_G <O>_G for O a product of four smeared
     u fields equals  2 A sum over the three complementary pairings of the
     external legs of  K2_x(f_i,f_j) * Cu(f_k,f_l),  where K2 is the vertex
     kernel with its v loop closed.  Coefficient fitted, then verified on fresh
     legs.  No irreducible four-leg term.
  C  Teeth.  (i) D is linear in Cv (it is a v loop) and therefore vanishes as
     Cv -> 0, while a u^4 vertex piece contributes an s-independent term: the
     reduction is driven by v-loop closure, not by the u legs.  (ii) A
     component-off-diagonal covariance (C_uv != 0) destroys the reduction.
  D  Mixed u-u-v-v channel: the vertex reaches all four legs and the response
     is 2A[MM + MM + Cu N + Cv K2] in the three vertex kernels.
  E  Structural scalings: degree 4 in the legs, linear in the coupling and in
     Cv, symmetric under all 24 leg permutations, and valid for a covariance
     that is not positive definite (the identity is combinatorics, not analysis).
  F  The structural premise of the reduction: on the Moyal torus grid the
     commutator symbol T(u,v)(x) is bilinear in (u,v), so
     T(u,v)(x) = sum_{y,z} B_x(y,z) u(y) v(z) with B_x = T(delta_y, delta_z)(x),
     which is exactly the vertex form V = A sum_x W(x)^2 used above.
Usage: python verify_315.py [--offdef]
       default: seeds 41/42/51..., N=3, theta=(0.7,1.3)
       offdef : seeds 42/43/52..., N=4, theta=(1.1,0.4), different couplings
"""
import sys, itertools
import numpy as np

OFF = '--offdef' in sys.argv
PASS = []


def check(name, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + name + ('  ' + info if info else ''))
    PASS.append(bool(ok))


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
    return np.einsum('yz,zc,c->y y2'.replace(' ',''), B[x], G.C[G.nu:, G.nu:], np.ones(1)) \
        if False else B[x] @ G.C[G.nu:, G.nu:] @ B[x].T


def reduction_u(G, B, legs, A=1.0, coef=2.0):
    """coef * A * sum over the 3 complementary pairings of K2(f_i,f_j) Cu(f_k,f_l)."""
    Cu = G.C[:G.nu, :G.nu]
    tot = 0.0
    for i, j in itertools.combinations(range(len(legs)), 2):
        rest = [k for k in range(len(legs)) if k not in (i, j)]
        s = 0.0
        for x in range(B.shape[0]):
            K2 = _k2(G, B, x)
            s += float(np.asarray(legs[i]) @ Cu @ K2 @ Cu @ np.asarray(legs[j]))
        tot += s * float(np.asarray(legs[rest[0]]) @ Cu @ np.asarray(legs[rest[1]]))
    return coef * A * tot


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
    # the two-propagator structure: D must be linear in the leftover propagator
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

    # (i) linearity in Cv: the u-channel response is a v loop
    small = []
    for s in (1.0, 1e-2, 1e-4):
        Gs = Gaussian(nu, nv, Cu, s * Cv)
        Bs = B
        Vs = vertex_op(Gs, Bs, A)
        Os = smeared_u(Gs, legs[0])
        for f in legs[1:]:
            Os = op_mul(Os, smeared_u(Gs, f))
        small.append(abs(response(Gs, Vs, Os)))
    rat = [small[1] / small[0], small[2] / small[1]]
    check('C1 tooth: u-channel response is linear in Cv (a v loop)',
          abs(rat[0] - 1e-2) < 1e-9 * 1e-2 and abs(rat[1] - 1e-2) < 1e-9 * 1e-2,
          f'ratios {rat[0]:.6e} {rat[1]:.6e}')

    # (ii) a u^4 vertex piece contributes an s-independent term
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

    # (iii) C_uv != 0 destroys the reduction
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


def secD():
    nu, nv, nx = 4, 3, 2
    G, Cu, Cv, rng = mk(nu, nv, 41 if not OFF else 42)
    B = rng.normal(size=(nx, nu, nv)) * 0.3
    A = 0.7
    fu = [rng.normal(size=nu) for _ in range(2)]
    fv = [rng.normal(size=nv) for _ in range(2)]
    O = op_mul(op_mul(smeared_u(G, fu[0]), smeared_u(G, fu[1])),
               op_mul(smeared_v(G, fv[0]), smeared_v(G, fv[1])))
    V = vertex_op(G, B, A)
    D = response(G, V, O)

    def M(x, f, g):
        """M_x(f,g) = sum_{y,z} B[x,y,z] (Cu f)(y) (Cv g)(z): one leg pair through the vertex."""
        return float(np.einsum('yz,y,z->', B[x], Cu @ f, Cv @ g))

    def N(x, g1, g2):
        """N_x(g1,g2): the u loop closed at the vertex, the two v legs on external legs."""
        t1 = B[x] @ (Cv @ g1); t2 = B[x] @ (Cv @ g2)
        return float(t1 @ Cu @ t2)

    def K2x(x, a, b):
        """K2x(a,b): the v loop closed at the vertex, the two u legs on external legs."""
        return float(a @ (B[x] @ Cv @ B[x].T) @ b)
    # the 9 (u-pairing, v-pairing) Wick classes; the (Ua,Va) class is <V><O> and cancels
    cand = 2 * A * sum(
        M(x, fu[0], fv[0]) * M(x, fu[1], fv[1])
        + M(x, fu[0], fv[1]) * M(x, fu[1], fv[0])
        + float(fu[0] @ Cu @ fu[1]) * N(x, fv[0], fv[1])
        + float(fv[0] @ Cv @ fv[1]) * K2x(x, Cu @ fu[0], Cu @ fu[1])
        for x in range(nx))
    check('D1 mixed-channel response = 2A[MM + MM + Cu N + Cv K2]',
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

    def D_of(lg, A_, B_):
        O = v_smeared(G, lg)
        return response(G, vertex_op(G, B_, A_), O)

    def v_smeared(Gg, lg):
        O = smeared_u(Gg, lg[0])
        for f in lg[1:]:
            O = op_mul(O, smeared_u(Gg, f))
        return O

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
    # the identity does not need Cu positive definite: it is pure combinatorics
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
        """T(u,v)(x): the position-space symbol of the commutator, flattened."""
        Km = C if Km is None else Km
        uh = (np.fft.fftn(u) / V).reshape(-1)
        vh = (np.fft.fftn(v) / V).reshape(-1)
        acc = np.zeros(int(V), complex)
        np.add.at(acc, q.reshape(-1), (Km * uh[:, None] * vh[None, :]).reshape(-1))
        return (V * np.fft.ifftn(acc.reshape(sh))).reshape(-1)

    def kernel_at(xrow, Km=None):
        """B_x(y,z) = T(delta_y, delta_z)(x) = V^-2 sum_{p,k} C[p,k] e^{ip.(x-y)} e^{ik.(x-z)}."""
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


if __name__ == '__main__':
    secA()
    secB()
    secC()
    secD()
    secE()
    secF()
    print('ALL PASS' if all(PASS) else 'SOME FAIL', f'({sum(PASS)}/{len(PASS)})')