"""Proposal 287 r1: independent check of the linearised functional of verify_287.py, part D.
Instead of the linearised formula, evaluate X[E](p) = nabla^i nabla^j E_ij - (1/3) Ric^ij E_ij directly from truncated
jets in (eps, y0, y2, y3) (eps-degree <= 1, y-degree <= 2) of omega(y) = omega0 + eps * delta omega(y) on the slice
x^1 = 0, with E = W(n, ., n, .) built by the same definition of W+-, and h, Gamma, Ric computed from the jets.
Compares the eps-coefficient with the column 'f+' / 'f-' / 'dRPi' of verify_287.py on admissible basis vectors and
on one non-admissible vector (tooth: the columns are linear functionals on all two-jets, so they must agree there too).
Usage: python check_direct_287.py [seed] [n_vectors]
"""
import sys, random, time
from fractions import Fraction as Fr
import verify_287 as V

T0 = time.time()
VARS = 4   # eps, y0, y2, y3


def tdeg(m):
    return sum(m[1:])


class J:
    __slots__ = ('t',)
    def __init__(s, a=0, b=None):
        if isinstance(a, dict):
            s.t = {k: v for k, v in a.items() if v != 0}
        else:
            s.t = {(0, 0, 0, 0): Fr(a)} if a != 0 else {}
            if b is not None and b != 0:      # dual-compatible constructor: b along eps
                s.t[(1, 0, 0, 0)] = Fr(b)
    @property
    def a(s):
        return s.t.get((0, 0, 0, 0), Fr(0))
    @property
    def b(s):
        return 1 if any(k != (0, 0, 0, 0) for k in s.t) else 0
    def __add__(s, o):
        o = o if isinstance(o, J) else J(o); r = dict(s.t)
        for k, v in o.t.items():
            r[k] = r.get(k, 0) + v
        return J(r)
    __radd__ = __add__
    def __neg__(s):
        return J({k: -v for k, v in s.t.items()})
    def __sub__(s, o):
        return s + (-(o if isinstance(o, J) else J(o)))
    def __rsub__(s, o):
        return J(o) - s
    def __mul__(s, o):
        if not isinstance(o, J):
            o = Fr(o); return J({k: v * o for k, v in s.t.items()})
        r = {}
        for k1, v1 in s.t.items():
            for k2, v2 in o.t.items():
                k = (k1[0] + k2[0], k1[1] + k2[1], k1[2] + k2[2], k1[3] + k2[3])
                if k[0] > 1 or tdeg(k) > 2:
                    continue
                r[k] = r.get(k, 0) + v1 * v2
        return J(r)
    __rmul__ = __mul__
    def inv(s):
        a0 = s.a
        u = J({k: v / a0 for k, v in s.t.items() if k != (0, 0, 0, 0)})
        r = J(1); p = J(1)
        for _ in range(4):
            p = p * (-u); r = r + p
        return r * Fr(1, 1) * (1 / a0)
    def __truediv__(s, o):
        if not isinstance(o, J):
            return s * (1 / Fr(o))
        return s * o.inv()
    def d(s, k):   # derivative along y_k, k in 1..3
        r = {}
        for m, v in s.t.items():
            if m[k] > 0:
                m2 = list(m); m2[k] -= 1
                r[tuple(m2)] = r.get(tuple(m2), 0) + v * m[k]
        return J(r)
    def at0eps(s):
        return s.t.get((1, 0, 0, 0), Fr(0))


V.D = J   # the tensor code of verify_287 constructs constants through D


def omega_jet(w0, params):
    """omega(y) = omega0 + eps * delta omega restricted to x^1 = 0, y = (x0, x2, x3)."""
    w = [[J(w0[m][n]) for n in V.R4] for m in V.R4]
    for A, (m, n) in enumerate(V.PAIRS):
        poly = V.DW[A]
        tj = {}
        for e, vec in poly.items():
            if e[1] != 0 or sum(e) > 2:
                continue
            c = sum((Fr(v) * params[p] for p, v in vec.items()), Fr(0))
            if c != 0:
                tj[(1, e[0], e[2], e[3])] = c
        dj = J(tj)
        w[m][n] = w[m][n] + dj; w[n][m] = w[n][m] - dj
    return w


def X_direct(w):
    G, Gi, rho, Wp, Wm = V.tensor_from_w(w)
    S = V.S; R3 = range(3)
    h = [[G[S[i]][S[j]] for j in R3] for i in R3]
    hi = V.matinv(h)
    dh = [[[h[i][j].d(k + 1) for k in R3] for j in R3] for i in R3]
    Gam = [[[sum((hi[m][q] * (dh[q][i][l] + dh[q][l][i] - dh[l][i][q]) for q in R3), J(0)) * Fr(1, 2)
             for i in R3] for l in R3] for m in R3]          # Gam[m][l][i] = Gamma^m_{li}
    Ric = [[sum((Gam[m][i][j].d(m + 1) - Gam[m][i][m].d(j + 1) for m in R3), J(0))
            + sum((Gam[m][m][n] * Gam[n][i][j] - Gam[m][j][n] * Gam[n][i][m] for m in R3 for n in R3), J(0))
            for j in R3] for i in R3]
    Rs = sum((hi[i][j] * Ric[i][j] for i in R3 for j in R3), J(0))
    out = {}
    for sign, W in (('+', Wp), ('-', Wm)):
        E = V.electric(W, Gi)
        DE = [[[E[i][j].d(l + 1) - sum((Gam[m][l][i] * E[m][j] + Gam[m][l][j] * E[i][m] for m in R3), J(0))
                for l in R3] for j in R3] for i in R3]      # DE[i][j][l] = nabla_l E_ij
        tot = J(0)
        for i in R3:
            for j in R3:
                for k in R3:
                    for l in R3:
                        c = hi[i][k] * hi[j][l]
                        dd = DE[i][j][l].d(k + 1) - sum((Gam[m][k][l] * DE[i][j][m] + Gam[m][k][i] * DE[m][j][l]
                                                         + Gam[m][k][j] * DE[i][m][l] for m in R3), J(0))
                        tot = tot + c * dd
        RE = sum((hi[i][a] * hi[j][b] * Ric[a][b] * E[i][j] for i in R3 for j in R3 for a in R3 for b in R3), J(0))
        out['f' + sign] = (tot - RE * Fr(1, 3)).at0eps()
    out['dRPi'] = Rs.at0eps()
    return out


if __name__ == '__main__':
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    nvec = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    rng = random.Random(seed)
    w0 = V.random_omega(rng)
    V.D = V.__dict__['D']
    import importlib
    Vd = importlib.reload(V)          # fresh module with dual numbers for the linearised columns
    bg = Vd.background(w0)
    cols = Vd.functionals(bg)[0]
    basis = Vd.admissible(bg)
    Vd.D = J
    globals()['V'] = Vd
    rngv = random.Random(seed + 99)
    tests = [('admissible basis %d' % i, [Fr(int(x.p), int(x.q)) for x in basis[i]]) for i in range(nvec)]
    cf = [Fr(rngv.randint(-3, 3)) for _ in range(len(basis))]
    comb = [sum((cf[i] * Fr(int(basis[i][p].p), int(basis[i][p].q)) for i in range(len(basis))), Fr(0))
            for p in range(V.NPAR)]
    tests.append(('random admissible combination', comb))
    tests.append(('random NON-admissible two-jet (tooth)', [Fr(rngv.randint(-2, 2), rngv.randint(1, 3))
                                                           for _ in range(V.NPAR)]))
    for name, pv in tests:
        direct = X_direct(omega_jet(w0, pv))
        lin = {k: sum((Fr(v) * pv[p] for p, v in cols[k].items()), Fr(0)) for k in ('f+', 'f-', 'dRPi')}
        ok = all(direct[k] == lin[k] for k in lin)
        print(f'seed {seed} {name}: direct f+={direct["f+"]} f-={direct["f-"]} dR={direct["dRPi"]} | '
              f'linearised f+={lin["f+"]} f-={lin["f-"]} dR={lin["dRPi"]} | AGREE={ok} [{time.time()-T0:.0f}s]')
