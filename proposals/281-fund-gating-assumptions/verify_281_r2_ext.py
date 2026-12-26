"""Package 281 r2 - extension of verify_281.py (executed inside it; shares check, sp, rng, eta, ...).

Checks algebra only; symbolic output is a check, not a proof.

T5  Off-shell independence used in R2-e: on traceless symmetric T, the map from the second-derivative jet
    at p to E[T](p) (ch07 eq:einstein-op) has rank 10 (onto all symmetric tensors, trace included), and it
    does not involve T(p); so T(p) and E[T](p) are independent for compactly supported deformations.
T6  The new witness of prop:mT-onshell (R2-d): eps(k) = R(k) eps0 R(k)^T, R the rotation taking z to k in
    their plane, eps0_12 = eps0_21 = 1.  For random rational spatial k: eps spatial, symmetric, traceless,
    k^i eps_ij = 0; the plane wave eps cos(k.x - w t) with w^2 = |k|^2 + m^2 (m^2 symbolic) has
    d^mu T_{mu nu} = 0 and E[T] - m^2 T = 0 exactly.  Numeric: eps_12 > 1/2 on the ball |k - q z| <= 0.3 q.
    Teeth: a wrong frequency (w^2 = |k|^2) leaves E - m^2 T != 0; eps0 not rotated fails transversality.
T7  Spatial TT decoupling used in lem:arbitrary (R2-c): for a generic traceless symmetric T (plane wave,
    symbolic amplitudes, random rational spatial k), the spatial TT projection of E[T] - m^2 T - f eta equals
    (w^2 - |k|^2 - m^2) times the TT projection of T, i.e. (box - m^2) T^TT, with no other components.
    Teeth: the unprojected spatial block does involve the other components.
T8  Tachyonic branch (R2-c caveat): for m^2 < 0 the TT modes with |k| < |m| have w^2 < 0 (exponential growth),
    and the witness support |k| >= q - 0.3 q with q chosen so that (0.7 q)^2 + m^2 > 0 keeps w real.
T9  appH normalisation re-scoping (R2-j): on-shell (E = m^2 T + f eta) at m^2 = 0 the residual of the tensor
    equation, (lam + k) E - lam m^2 T, is a multiple of eta for symbolic lam, k (no condition G_T = G_A).
"""
import math as _m

# ---------------- T5 -----------------------------------------------------------------------
_x = sp.symbols("x0:4", real=True)
_tc = {}
_Tsym = sp.zeros(4, 4)
for _i in range(4):
    for _j in range(_i, 4):
        if (_i, _j) == (0, 0):
            continue
        _tc[(_i, _j)] = sp.Function("t%d%d" % (_i, _j))(*_x)
        _Tsym[_i, _j] = _Tsym[_j, _i] = _tc[(_i, _j)]
# traceless w.r.t. eta: -T00 + T11 + T22 + T33 = 0
_Tsym[0, 0] = _Tsym[1, 1] + _Tsym[2, 2] + _Tsym[3, 3]
_einv = eta  # eta^{-1} = eta


def _up(i):
    return _einv[i, i]


def _E(T):
    """ch07 eq:einstein-op with indices: box T_mn - d_m d^r T_rn - d_n d^r T_rm + eta_mn d^r d^s T_rs."""
    box = lambda f: sum(_up(r) * sp.diff(f, _x[r], 2) for r in range(4))
    divT = [sum(_up(r) * sp.diff(T[r, n], _x[r]) for r in range(4)) for n in range(4)]
    ddT = sum(_up(r) * sp.diff(divT[r], _x[r]) for r in range(4))
    E = sp.zeros(4, 4)
    for m_ in range(4):
        for n in range(4):
            E[m_, n] = box(T[m_, n]) - sp.diff(divT[n], _x[m_]) - sp.diff(divT[m_], _x[n]) + eta[m_, n] * ddT
    return E


_E5 = _E(_Tsym)
_jet = sorted({d for e in _E5 for d in e.atoms(sp.Derivative)}, key=str)
_rows = []
for _i in range(4):
    for _j in range(_i, 4):
        _rows.append([sp.diff(sp.expand(_E5[_i, _j]), d) for d in _jet])
_rank = sp.Matrix(_rows).rank()
check("T5a E[T](p) jet map onto symmetric tensors (rank 10)", _rank == 10, "rank %d over %d jet variables" % (_rank, len(_jet)))
check("T5b E[T](p) has no undifferentiated T(p) term", all(sp.expand(e).subs({d: 0 for d in _jet}) == 0 for e in _E5))

# ---------------- T6 -----------------------------------------------------------------------
m2s = sp.symbols("m2s", real=True)
_ez = sp.Matrix([0, 0, 1])
_eps0 = sp.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, 0]])


def _rot_z_to(n):
    """Rotation taking e_z to the unit vector n in the plane of the two (Rodrigues; n != -e_z)."""
    v = _ez.cross(n)
    c = (_ez.T * n)[0, 0]
    vx = sp.Matrix([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]])
    return sp.eye(3) + vx + vx * vx / (1 + c)


def _eps_of(kv):
    n = kv / sp.sqrt((kv.T * kv)[0, 0])
    n = n.applyfunc(sp.nsimplify)
    R = _rot_z_to(n)
    assert sp.simplify(R * _ez - n) == sp.zeros(3, 1)
    assert sp.simplify(R.T * R - sp.eye(3)) == sp.zeros(3, 3)
    return sp.simplify(R * _eps0 * R.T)


_ok_alg, _ok_wave, _teeth_w, _teeth_t = True, True, True, True
for _ in range(3):
    # rational unit vector near e_z (inverse stereographic projection), so that |k| is rational and exact
    _a, _b = sp.Rational(rng.randint(-3, 3), 10), sp.Rational(rng.randint(-3, 3), 10)
    _n = sp.Matrix([2 * _a, 2 * _b, 1 - _a**2 - _b**2]) / (1 + _a**2 + _b**2)
    kv = sp.Rational(rng.randint(2, 6), 2) * _n
    ep = _eps_of(kv)
    _ok_alg &= sp.simplify(ep - ep.T) == sp.zeros(3, 3) and sp.simplify(ep.trace()) == 0
    _ok_alg &= sp.simplify(kv.T * ep) == sp.zeros(1, 3)
    E4 = sp.zeros(4, 4)
    for i in range(3):
        for j in range(3):
            E4[i + 1, j + 1] = ep[i, j]
    kk = (kv.T * kv)[0, 0]
    for w2, tag in ((kk + m2s, "on"), (kk, "wrong")):
        w = sp.sqrt(w2)
        ph = kv[0] * _x[1] + kv[1] * _x[2] + kv[2] * _x[3] - w * _x[0]
        T4 = E4 * sp.cos(ph)
        div = [sp.simplify(sum(_up(r) * sp.diff(T4[r, n], _x[r]) for r in range(4))) for n in range(4)]
        res = sp.simplify(_E(T4) - m2s * T4)
        if tag == "on":
            _ok_wave &= all(d == 0 for d in div) and res == sp.zeros(4, 4)
        else:
            _teeth_w &= res != sp.zeros(4, 4)
    _teeth_t &= sp.simplify(kv.T * _eps0) != sp.zeros(1, 3) or kv[0] == kv[1] == 0
check("T6a eps(k) spatial, symmetric, traceless, transverse (random rational k)", _ok_alg)
check("T6b plane wave: d^mu T = 0 and E[T] - m^2 T = 0 for symbolic m^2", _ok_wave)
check("T6c teeth: frequency w^2 = |k|^2 fails E - m^2 T = 0 for m^2 != 0", _teeth_w)
check("T6d teeth: unrotated eps0 is not transverse for tilted k", _teeth_t)
import random as _r
_rr = _r.Random(SEED + 1)
_mn = 1.0
for _ in range(4000):
    while True:
        d = [_rr.uniform(-0.3, 0.3) for _ in range(3)]
        if sum(t * t for t in d) <= 0.09:
            break
    kvn = [d[0], d[1], 1.0 + d[2]]
    nn = _m.sqrt(sum(t * t for t in kvn))
    n = [t / nn for t in kvn]
    v = [-n[1], n[0], 0.0]  # e_z x n
    c = n[2]
    vx = [[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]
    vx2 = [[sum(vx[i][k] * vx[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    R = [[(1.0 if i == j else 0.0) + vx[i][j] + vx2[i][j] / (1 + c) for j in range(3)] for i in range(3)]
    e12 = R[0][0] * R[1][1] + R[0][1] * R[1][0]  # (R eps0 R^T)_{12}
    _mn = min(_mn, e12)
check("T6e numeric: eps_12(k) > 1/2 on the ball |k - q z| <= 0.3 q (4000 samples)", _mn > 0.5, "min %.4f" % _mn)

# ---------------- T7 -----------------------------------------------------------------------
_A = sp.zeros(4, 4)
_asym = {}
for i in range(4):
    for j in range(i, 4):
        if (i, j) == (0, 0):
            continue
        _asym[(i, j)] = sp.Symbol("a%d%d" % (i, j))
        _A[i, j] = _A[j, i] = _asym[(i, j)]
_A[0, 0] = _A[1, 1] + _A[2, 2] + _A[3, 3]
w7, f7 = sp.symbols("w7 f7")
kv = sp.Matrix([sp.Rational(rng.randint(-3, 3), 2), sp.Rational(rng.randint(-3, 3), 2), sp.Rational(rng.randint(1, 4), 2)])
ph = kv[0] * _x[1] + kv[1] * _x[2] + kv[2] * _x[3] - w7 * _x[0]
T7 = _A * sp.exp(sp.I * ph)
R7 = (_E(T7) - m2s * T7 - f7 * eta * sp.exp(sp.I * ph)) * sp.exp(-sp.I * ph)
R7 = R7.applyfunc(sp.simplify)
kk = (kv.T * kv)[0, 0]
P = sp.eye(3) - kv * kv.T / kk


def _tt(M3):
    return sp.simplify(P * M3 * P - P * (P * M3).trace() / 2)


lhs = _tt(R7[1:, 1:])
rhs = (w7**2 - kk - m2s) * _tt(_A[1:, 1:])
check("T7a TT projection of E - m^2 T - f eta = (box - m^2) T^TT, decoupled", sp.simplify(lhs - rhs) == sp.zeros(3, 3))
others = set()
for e in R7[1:, 1:]:
    others |= {s for s in e.free_symbols if s in (_asym.get((0, 1)), _asym.get((0, 2)), _asym.get((0, 3)))}
check("T7b teeth: the unprojected spatial block involves the T_{0i} components", len(others) > 0, str(others))

# ---------------- T8 -----------------------------------------------------------------------
mneg = -sp.Rational(rng.randint(1, 9), 4)
kslow = sp.sqrt(-mneg) / 2
check("T8a m^2 < 0: a TT mode with |k| < |m| has w^2 < 0", (kslow**2 + mneg) < 0)
q = 2 * sp.sqrt(-mneg)  # (0.7 q)^2 + m^2 = 0.96 |m^2| > 0
check("T8b witness support |k| >= 0.7 q keeps w^2 > 0 for q = 2|m|", (sp.Rational(7, 10) * q) ** 2 + mneg > 0)

# ---------------- T9 -----------------------------------------------------------------------
lam9, k9, f9 = sp.symbols("lam9 k9 f9", real=True)
ok9 = True
for _ in range(3):
    Tp = rand_sym(rng, traceless=True)
    Ep = f9 * eta  # on-shell at m^2 = 0
    resid = (lam9 + k9) * Ep - lam9 * 0 * Tp
    ok9 &= all(e == 0 for e in axis_independent(lambda u: uu(resid, u), us))
check("T9 on-shell at m^2 = 0: tensor-equation residual is a multiple of eta for every lam, k", ok9)
