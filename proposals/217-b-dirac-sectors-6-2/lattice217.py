"""Item 217: lattice check of the doubled-data lemma for a first-order Dirac kernel (numpy, exact linear algebra).

Fermion bilinear psibar K psi on columns x1 in Z+1/2 (|x1| < L), rows x2 in {-J..J}, fibre C^4 (Euclidean gamma^1..4).
Background kernel: the Poisson-limit Dirac kernel rho gamma^mu Theta^{mu nu} d_nu of a radial block in the (x1,x2)
plane, Theta^12 = 1/F(r^2), central differences, plus the (x3,x4) block at fixed momentum k as the on-site term
i theta' (k4 gamma^3 - k3 gamma^4), plus a small generic Clifford-odd term symmetrised over the group.  The kernel
is Clifford-odd.  Group actions on kernel blocks: (g.K)[(a,b)] = sigma S K[(g a, g b)] S^-1.
  P*  : (x1,x2) -> (x1,-x2) with the lift of the matrix-index reflection X_1 -> -X_1: S = gamma5 gamma^1 (sigma=+1)
        or S = gamma^1 (sigma=-1);
  P   : recorded reflection of chart and matrix index, S = gamma5 gamma^2 (sigma=+1);
  R_pi: (x1,x2) -> (-x1,-x2), S = gamma^1 gamma^2 (sigma=+1).
Replica: n sheets glued at the cut A (row 0, x1 > 0) as in lattice216.py, with a scalar monodromy eta on the
wrap from sheet n-1 to sheet 0 (psi gets eta, psibar eta^-1); eta = (-1)^(n+1) is the antiperiodic polar frame,
eta = +1 the periodic gluing.  R_n[dK] = Tr(K_n^-1 dK_n) - n Tr(K_1^-1 dK_1) (n = 1 untwisted).
Claims (n = 2, 3; eta = +1, -1):
 L0 the two lifts of P* give identical doubled data (Clifford-odd kernel) and identical R_n;
 L1 R_n[dbl(dK)] = R_n[dK] when the (-,-) component vanishes;  L2 the difference is carried by the (-,-) part;
 L3 background = mean of the states prepared by H_- and H_+;  L4 background sees only (+,+);  L5 (-,-) teeth.
Controls (must fire): T1 a mass-type (Clifford-even) direction has lift-dependent doubled data (T1b: its
 first-order datum vanishes on the Clifford-odd background, so the dependence first enters at second order); T2 monodromy eta = i breaks L1;
 T3 the recorded P does not preserve the background kernel (doubled zeroth-order data differ, R_n changes);
 T4 a background breaking R_pi breaks L1 for a (-,+) direction.
Run: python proposals/217-b-dirac-sectors-6-2/lattice217.py [seed]
"""
import sys
import numpy as np

SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 217
L, J = 5, 5
PASS, FAIL = [], []


def check(name, cond, extra=''):
    (PASS if cond else FAIL).append(name)
    print(('PASS ' if cond else 'FAIL ') + name + (('  ' + extra) if extra else ''))


s1 = np.array([[0, 1], [1, 0]], complex); s2 = np.array([[0, -1j], [1j, 0]]); s3 = np.diag([1, -1]).astype(complex)
Z, E2 = np.zeros((2, 2)), np.eye(2)
g = [np.block([[Z, -1j * s], [1j * s, Z]]) for s in (s1, s2, s3)] + [np.block([[Z, E2], [E2, Z]]).astype(complex)]
g5 = g[0] @ g[1] @ g[2] @ g[3]
for a in range(4):
    for b in range(4):
        assert np.allclose(g[a] @ g[b] + g[b] @ g[a], 2 * (a == b) * np.eye(4))
ODD = [g[a] for a in range(4)] + [g[a] @ g[b] @ g[c] for a in range(4) for b in range(a + 1, 4) for c in range(b + 1, 4)]
LIFTS = {'P*+': (g5 @ g[0], 1), 'P*-': (g[0], -1), 'P': (g5 @ g[1], 1), 'R': (g[0] @ g[1], 1)}
MAPS = {'P*+': lambda p: (p[0], -p[1]), 'P*-': lambda p: (p[0], -p[1]), 'P': lambda p: (p[0], -p[1]),
        'R': lambda p: (-p[0], -p[1])}
for k, (S, sg) in LIFTS.items():
    Lm = {'P*+': [-1, 1, 1, 1], 'P*-': [-1, 1, 1, 1], 'P': [1, -1, 1, 1], 'R': [-1, -1, 1, 1]}[k]
    for m in range(4):
        assert np.allclose(np.linalg.inv(S) @ g[m] @ S, sg * Lm[m] * g[m]), k


class Lat:
    def __init__(self):
        self.xs = [i + 0.5 for i in range(-L, L)]
        self.sites = [(x, y) for y in range(-J, J + 1) for x in self.xs]
        self.idx = {p: k for k, p in enumerate(self.sites)}
        pairs = [(p, p) for p in self.sites]
        for (x, y) in self.sites:
            for q in ((x + 1, y), (x, y + 1)):
                if q in self.idx:
                    pairs += [((x, y), q), (q, (x, y))]
        self.pairs = pairs

    def zero(self):
        return {pq: np.zeros((4, 4), complex) for pq in self.pairs}

    def act(self, key, K):
        S, sg = LIFTS[key]
        Si, mp = np.linalg.inv(S), MAPS[key]
        return {(a, b): sg * S @ K[(mp(a), mp(b))] @ Si for (a, b) in self.pairs}

    def proj(self, K, sp_, sr, pk='P*+'):
        Pk, Rk = self.act(pk, K), self.act('R', K)
        PR = self.act(pk, Rk)
        return {k: 0.25 * (K[k] + sp_ * Pk[k] + sr * Rk[k] + sp_ * sr * PR[k]) for k in K}

    def doubled(self, K, side=-1, pk='P*+'):
        PK = self.act(pk, K)
        out = {}
        for (a, b) in self.pairs:
            ya, yb = a[1], b[1]
            if ya == 0 and yb == 0:
                out[(a, b)] = 0.5 * (K[(a, b)] + PK[(a, b)])
            elif max(ya, yb) <= 0:
                out[(a, b)] = K[(a, b)] if side == -1 else PK[(a, b)]
            else:
                out[(a, b)] = PK[(a, b)] if side == -1 else K[(a, b)]
        return out

    def replica(self, K, n, eta=1.0):
        cut = [p for p in self.sites if p[1] == 0 and p[0] > 0]
        cs = set(cut)
        rest = [p for p in self.sites if p not in cs]
        var, k = {}, 0
        for s in range(n):
            for p in rest:
                var[(s, p)] = k; k += 1
        for s in range(n):
            for p in cut:
                var[('c', s, p)] = k; k += 1

        def v(s, p, part):
            if p in cs:
                if part == 'low':
                    return var[('c', s, p)], 1.0, 1.0
                wrap = (s == n - 1) and n > 1
                return var[('c', (s + 1) % n, p)], (eta if wrap else 1.0), ((1.0 / eta) if wrap else 1.0)
            return var[(s, p)], 1.0, 1.0
        A = np.zeros((4 * k, 4 * k), complex)
        for (a, b), blk in K.items():
            ya, yb = a[1], b[1]
            if ya == 0 and yb == 0:
                parts = (('low', 0.5), ('up', 0.5))
            elif max(ya, yb) <= 0:
                parts = (('low', 1.0),)
            else:
                parts = (('up', 1.0),)
            for s in range(n):
                for part, w in parts:
                    i, _, pb = v(s, a, part)
                    j, ph, _ = v(s, b, part)
                    A[4 * i:4 * i + 4, 4 * j:4 * j + 4] += w * pb * ph * blk
        return A


def add(K1, K2, c=1.0):
    return {k: K1[k] + c * K2[k] for k in K1}


def maxdiff(K1, K2):
    return max(np.abs(K1[k] - K2[k]).max() for k in K1)


def background(lat, rng, eps_r=0.0):
    th3, kk = 1.0 / 1.3, (0.7, 0.4)
    K = lat.zero()
    F = lambda x, y: 1.0 + 0.4 * np.exp(-(x * x + y * y) / 6.0)
    for (a, b) in lat.pairs:
        if a == b:
            K[(a, b)] = 1j * th3 * (kk[1] * g[2] - kk[0] * g[3]) + eps_r * a[0] * np.exp(-(a[0] ** 2 + a[1] ** 2) / 5) * g[2]
        else:
            mx, my = 0.5 * (a[0] + b[0]), 0.5 * (a[1] + b[1])
            t12, rho = 1.0 / F(mx, my), F(mx, my) * 1.3
            d = (b[0] - a[0], b[1] - a[1])
            c = (-g[1] * t12) if d[1] == 0 else (g[0] * t12)
            sgn = d[0] + d[1]
            K[(a, b)] = 0.5 * sgn * rho * c
    extra = lat.zero()
    for (a, b) in lat.pairs:
        mx, my = 0.5 * (a[0] + b[0]), 0.5 * (a[1] + b[1])
        coef = rng.normal(size=len(ODD)) + 1j * rng.normal(size=len(ODD))
        extra[(a, b)] = 0.05 * np.exp(-(mx * mx + my * my) / 6) * sum(c_ * O for c_, O in zip(coef, ODD))
    extra = lat.proj(extra, 1, 1)
    return add(K, extra)


def random_dir(lat, rng, basis=None):
    basis = ODD if basis is None else basis
    K = lat.zero()
    for (a, b) in lat.pairs:
        mx, my = 0.5 * (a[0] + b[0]), 0.5 * (a[1] + b[1])
        coef = rng.normal(size=len(basis)) + 1j * rng.normal(size=len(basis))
        K[(a, b)] = np.exp(-(mx * mx + my * my) / 8) * sum(c_ * O for c_, O in zip(coef, basis))
    return K


class Rn:
    def __init__(self, lat, K0, n, eta, dbl0=None):
        self.lat, self.n, self.eta = lat, n, eta
        base = K0 if dbl0 is None else lat.doubled(K0, pk=dbl0)
        An, A1 = lat.replica(base, n, eta), lat.replica(base, 1)
        sv = min(np.linalg.svd(An, compute_uv=False).min(), np.linalg.svd(A1, compute_uv=False).min())
        assert sv > 1e-3, 'replica operator nearly singular (%g)' % sv
        self.inv_n, self.inv_1 = np.linalg.inv(An), np.linalg.inv(A1)

    def __call__(self, dK):
        dn, d1 = self.lat.replica(dK, self.n, self.eta), self.lat.replica(dK, 1)
        return np.sum(self.inv_n * dn.T) - self.n * np.sum(self.inv_1 * d1.T)


def run(lat, n, eta, rng):
    K0 = background(lat, rng)
    for key in ('P*+', 'P*-', 'R'):
        assert maxdiff(lat.act(key, K0), K0) < 1e-13, 'background not %s-invariant' % key
    tag = '[n=%d eta=%+d]' % (n, eta)
    Rf = Rn(lat, K0, n, eta)
    dK = random_dir(lat, rng)
    mm, pp = lat.proj(dK, -1, -1), lat.proj(dK, 1, 1)
    nomm = add(dK, mm, -1.0)
    scale = abs(Rf(pp)) + 1e-300
    dd = maxdiff(lat.doubled(dK, pk='P*+'), lat.doubled(dK, pk='P*-'))
    check('L0 %s the two lifts of P* give identical doubled data' % tag, dd < 1e-14, 'max block diff %.1e' % dd)
    bg, tr = Rf(nomm), Rf(lat.doubled(nomm))
    check('L1 %s doubled = background without the (-,-) part' % tag, abs(bg - tr) < 1e-10 * scale,
          'bg %.6e%+.6ej diff %.1e' % (bg.real, bg.imag, abs(bg - tr)))
    diff = Rf(lat.doubled(dK)) - Rf(dK)
    diffmm = Rf(lat.doubled(mm)) - Rf(mm)
    check('L2 %s difference carried by the (-,-) part only' % tag, abs(diff - diffmm) < 1e-10 * scale)
    avg = 0.5 * (Rf(lat.doubled(dK, -1)) + Rf(lat.doubled(dK, 1)))
    check('L3 %s background = mean of the states prepared by H_- and H_+' % tag, abs(avg - Rf(dK)) < 1e-10 * scale)
    check('L4 %s background sees only the (+,+) part' % tag, abs(Rf(dK) - Rf(pp)) < 1e-10 * scale)
    pb = max(np.abs(lat.proj(dK, -1, 1)[k]).max() for k in dK)
    check('L1b %s direction breaks P* (nonzero (-,+) part)' % tag, pb > 1e-3)
    check('L5 %s teeth: (-,-) part changes the doubled datum' % tag, abs(diffmm) > 1e-6 * scale,
          '|diff(--)| %.3e vs scale %.3e' % (abs(diffmm), scale))
    EVEN = [np.eye(4, dtype=complex), g5]
    dm = random_dir(lat, rng, EVEN)
    t1 = maxdiff(lat.doubled(dm, pk='P*+'), lat.doubled(dm, pk='P*-'))
    check('T1 %s control fires: mass-type (Clifford-even) direction has lift-dependent doubled data' % tag, t1 > 1e-3,
          'max block diff %.3e' % t1)
    e1 = max(abs(Rf(lat.doubled(dm, pk=k_))) for k_ in ('P*+', 'P*-'))
    check('T1b %s a Clifford-even direction has zero first-order datum on the Clifford-odd background (both lifts)' % tag,
          e1 < 1e-10 * scale, '%.1e' % e1)
    Ri = Rn(lat, K0, n, 1j)
    t2 = abs(Ri(nomm) - Ri(lat.doubled(nomm)))
    check('T2 %s control fires: monodromy eta = i breaks L1' % tag, t2 > 1e-6 * scale, '%.3e' % t2)
    t3a = maxdiff(lat.act('P', K0), K0)
    R3 = Rn(lat, K0, n, eta, dbl0='P')
    t3 = abs(R3(lat.doubled(nomm, pk='P')) - Rf(nomm))
    check('T3 %s control fires: recorded P does not preserve the background kernel' % tag, t3a > 1e-3 and t3 > 1e-6 * scale,
          'max |P.K0 - K0| %.3f, R_n change %.3e' % (t3a, t3))
    K4 = background(lat, np.random.default_rng(SEED + 7), eps_r=0.6)
    assert maxdiff(lat.act('P*+', K4), K4) < 1e-13
    R4 = Rn(lat, K4, n, eta)
    mp = lat.proj(dK, -1, 1)
    t4 = abs(R4(lat.doubled(mp)) - R4(mp))
    check('T4 %s control fires: R_pi-breaking background, (-,+) direction' % tag, t4 > 1e-6 * scale, '%.3e' % t4)


lat = Lat()
rng = np.random.default_rng(SEED)
for n in (2, 3):
    for eta in (1, -1):
        run(lat, n, eta, rng)
print('LATTICE217 seed %d %s %d/%d' % (SEED, 'PASS' if not FAIL else 'FAIL', len(PASS), len(PASS) + len(FAIL)))
sys.exit(0 if not FAIL else 1)
