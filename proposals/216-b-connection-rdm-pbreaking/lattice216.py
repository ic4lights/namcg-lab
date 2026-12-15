"""Item 216: lattice check of the first-order doubled-data lemma (numpy, exact linear algebra).

Gaussian lattice field with a fibre of dimension NF (1 or 2) on columns x1 in Z+1/2 (|x1| < L) and rows
x2 in {-J..J}; Sigma is the point (0,0) between the two central columns, the slice is the row x2 = 0, the region
A is the part x1 > 0 of that row, H_- the rows x2 < 0.  Action S = 1/2 phi^T M phi with M a sum of site blocks
and nearest-neighbour blocks.  P: x2 -> -x2 with fibre matrix diag(1,-1); R_pi: (x1,x2) -> (-x1,-x2) with fibre
matrix -1 (the fibre is the normal plane).  The background M0 is P- and R_pi-invariant (radial hopping, site term
m^2 + mu(r) xhat xhat^T).
Replica: n sheets; the row-0 sites of A carry one variable per cut, the lower copy of sheet s equal to the upper
copy of sheet s-1; entries of M between rows <= 0 (not both 0) are 'lower', between rows >= 0 (not both 0)
'upper', on row 0 split in halves.  For a first-order perturbation dM the replica datum is
  R_n[dM] = d ln Z_n - n d ln Z_1 = -1/2 [Tr(M_n^-1 dM_n) - n Tr(M_1^-1 dM_1)].
Background integral: dM on both sides.  Reduced density matrix of the state prepared by H_- (doubled data):
dM on the lower side, P.dM on the upper side, (dM + P.dM)/2 on row 0; state prepared by H_+: the mirror.
Claims tested (n = 2, 3; NF = 1, 2; several seeds):
 L1 R_n[dbl_-(dM)] = R_n[dM] when the (-,-) component of dM vanishes (dM random otherwise, P-breaking);
 L2 R_n[dbl_-(dM)] - R_n[dM] = R_n[dbl_-(dM_--)] (only the (-,-) component enters the difference);
 L3 R_n[dM] = (R_n[dbl_-(dM)] + R_n[dbl_+(dM)])/2 for every dM;
 L4 R_n[dM] = R_n[dM_++] (the background integral sees only the (+,+) component);
 L5 teeth: R_n[dbl_-(dM_--)] != 0;
 L6 the difference is odd under R_pi (in the reduced plane the inversion I acts as R_pi);
 C1 control: a background that is P-invariant but not R_pi-invariant makes L1 fail for a (-,+) direction;
 C2 control: a background that is not P-invariant makes L1 fail.
Run: python proposals/216-b-connection-rdm-pbreaking/lattice216.py [seed]
"""
import sys
import numpy as np

SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 216
L, J, MASS = 6, 6, 0.5
PASS, FAIL = [], []


def check(name, cond, extra=''):
    (PASS if cond else FAIL).append(name)
    print(('PASS ' if cond else 'FAIL ') + name + (('  ' + extra) if extra else ''))


class Lat:
    def __init__(self, nf):
        self.nf = nf
        self.xs = [i + 0.5 for i in range(-L, L)]
        self.rows = list(range(-J, J + 1))
        self.sites = [(x, y) for y in self.rows for x in self.xs]
        self.idx = {p: k for k, p in enumerate(self.sites)}
        pairs = [(p, p) for p in self.sites]
        for (x, y) in self.sites:
            for q in ((x + 1, y), (x, y + 1)):
                if q in self.idx:
                    pairs.append(((x, y), q))
        self.pairs = pairs
        self.Pf = np.diag([1.0, -1.0])[:nf, :nf] if nf == 2 else np.eye(1)
        self.Rf = -np.eye(nf) if nf == 2 else np.eye(1)

    def zero(self):
        return {pq: np.zeros((self.nf, self.nf)) for pq in self.pairs}

    def act(self, g, M):
        """(g.M)[(a,b)] = gf M[(g a, g b)] gf^T for the involutions g = 'P', 'R'."""
        if g == 'P':
            mp, gf = (lambda p: (p[0], -p[1])), self.Pf
        else:
            mp, gf = (lambda p: (-p[0], -p[1])), self.Rf
        out = {}
        for (a, b) in self.pairs:
            ga, gb = mp(a), mp(b)
            if (ga, gb) in M:
                blk = M[(ga, gb)]
            else:
                blk = M[(gb, ga)].T
            out[(a, b)] = gf @ blk @ gf.T
        return out

    def proj(self, M, sp_, sr):
        P, R = self.act('P', M), self.act('R', M)
        PR = self.act('P', R)
        return {k: 0.25 * (M[k] + sp_ * P[k] + sr * R[k] + sp_ * sr * PR[k]) for k in M}

    def doubled(self, M, side=-1):
        """data of the state prepared by H_side: M on that side, P.M on the other, half/half on row 0."""
        PM = self.act('P', M)
        out = {}
        for (a, b) in self.pairs:
            ya, yb = a[1], b[1]
            if ya == 0 and yb == 0:
                out[(a, b)] = 0.5 * (M[(a, b)] + PM[(a, b)])
            elif max(ya, yb) <= 0:
                out[(a, b)] = M[(a, b)] if side == -1 else PM[(a, b)]
            else:
                out[(a, b)] = PM[(a, b)] if side == -1 else M[(a, b)]
        return out

    def replica(self, M, n):
        nf = self.nf
        cut = [p for p in self.sites if p[1] == 0 and p[0] > 0]
        rest = [p for p in self.sites if p not in set(cut)]
        var = {}
        k = 0
        for s in range(n):
            for p in rest:
                var[(s, p)] = k
                k += 1
        for s in range(n):
            for p in cut:
                var[('c', s, p)] = k
                k += 1
        cutset = set(cut)

        def v(s, p, part):
            if p in cutset:
                return var[('c', (s if part == 'low' else (s + 1) % n), p)]
            return var[(s, p)]
        A = np.zeros((k * nf, k * nf))
        for (a, b), blk in M.items():
            ya, yb = a[1], b[1]
            if ya == 0 and yb == 0:
                parts = (('low', 0.5), ('up', 0.5))
            elif max(ya, yb) <= 0:
                parts = (('low', 1.0),)
            else:
                parts = (('up', 1.0),)
            for s in range(n):
                for part, wgt in parts:
                    i, j = v(s, a, part), v(s, b, part)
                    A[i * nf:(i + 1) * nf, j * nf:(j + 1) * nf] += wgt * blk
                    if (a, b) != (b, a) and a != b:
                        A[j * nf:(j + 1) * nf, i * nf:(i + 1) * nf] += wgt * blk.T
        return A

    def as_link(self, M):
        """convert site-pair coefficient data to a symmetric quadratic form (diagonal blocks symmetrised)."""
        out = {}
        for k, blk in M.items():
            out[k] = 0.5 * (blk + blk.T) if k[0] == k[1] else blk
        return out


def background(lat, eps_r=0.0, eps_p=0.0):
    M = lat.zero()
    for (a, b) in lat.pairs:
        if a == b:
            x, y = a
            r2 = x * x + y * y
            xh = np.array([x, y]) / np.sqrt(r2)
            blk = (MASS**2 + 4.0) * np.eye(lat.nf)
            if lat.nf == 2:
                blk = blk + 0.7 * np.exp(-r2 / 6.0) * np.outer(xh, xh)
            blk = blk + 0.2 * np.exp(-r2 / 5.0) * np.eye(lat.nf)
            blk = blk + eps_r * x * np.exp(-r2 / 5.0) * np.eye(lat.nf)      # P-even, R_pi-odd (control C1)
            blk = blk + eps_p * y * np.exp(-r2 / 5.0) * np.eye(lat.nf)      # P-odd (control C2)
            M[(a, b)] = blk
        else:
            mx, my = 0.5 * (a[0] + b[0]), 0.5 * (a[1] + b[1])
            kap = 1.0 + 0.3 * np.exp(-(mx * mx + my * my) / 4.0)
            M[(a, b)] = -kap * np.eye(lat.nf)
    # Laplacian diagonal consistency: add the hopping weights to the diagonal
    for (a, b) in lat.pairs:
        if a != b:
            M[(a, a)] = M[(a, a)] - M[(a, b)] - np.eye(lat.nf) * 0.0
            M[(b, b)] = M[(b, b)] - M[(a, b)]
    for p in lat.sites:
        M[(p, p)] = M[(p, p)] - 4.0 * np.eye(lat.nf)
    return M


def random_dir(lat, rng):
    M = lat.zero()
    for (a, b) in lat.pairs:
        mx, my = 0.5 * (a[0] + b[0]), 0.5 * (a[1] + b[1])
        env = np.exp(-(mx * mx + my * my) / 8.0)
        blk = rng.normal(size=(lat.nf, lat.nf)) * env
        M[(a, b)] = 0.5 * (blk + blk.T) if a == b else blk
    return M


def add(M1, M2, c=1.0):
    return {k: M1[k] + c * M2[k] for k in M1}


class Rn:
    def __init__(self, lat, M0, n, dbl0=False):
        self.lat, self.n = lat, n
        base = lat.doubled(M0) if dbl0 else M0
        self.inv_n = np.linalg.inv(lat.replica(base, n))
        self.inv_1 = np.linalg.inv(lat.replica(base, 1))

    def __call__(self, dM):
        dn = self.lat.replica(dM, self.n)
        d1 = self.lat.replica(dM, 1)
        return -0.5 * (np.sum(self.inv_n * dn.T) - self.n * np.sum(self.inv_1 * d1.T))


def run(nf, n, rng):
    lat = Lat(nf)
    M0 = background(lat)
    for g in ('P', 'R'):
        gM = lat.act(g, M0)
        assert max(np.abs(gM[k] - M0[k]).max() for k in M0) < 1e-13, 'background not %s-invariant' % g
    Rf = Rn(lat, M0, n)
    dM = random_dir(lat, rng)
    mm = lat.proj(dM, -1, -1)
    pp = lat.proj(dM, 1, 1)
    nomm = add(dM, mm, -1.0)
    scale = abs(Rf(pp)) + 1e-300
    tag = '[NF=%d n=%d]' % (nf, n)
    bg, tr = Rf(nomm), Rf(lat.doubled(nomm))
    check('L1 %s doubled = background without the (-,-) part' % tag, abs(bg - tr) < 1e-10 * scale,
          'bg %.6e  dbl %.6e  diff %.1e' % (bg, tr, bg - tr))
    diff = Rf(lat.doubled(dM)) - Rf(dM)
    diffmm = Rf(lat.doubled(mm)) - Rf(mm)
    check('L2 %s difference carried by the (-,-) part only' % tag, abs(diff - diffmm) < 1e-10 * scale,
          'diff %.6e  diff(--) %.6e' % (diff, diffmm))
    check('L2b %s background integral blind to the (-,-) part' % tag, abs(Rf(mm)) < 1e-10 * scale)
    avg = 0.5 * (Rf(lat.doubled(dM, -1)) + Rf(lat.doubled(dM, +1)))
    check('L3 %s background = mean of the states prepared by H_- and H_+' % tag, abs(avg - Rf(dM)) < 1e-10 * scale,
          'bg %.6e  mean %.6e' % (Rf(dM), avg))
    check('L4 %s background sees only the (+,+) part' % tag, abs(Rf(dM) - Rf(pp)) < 1e-10 * scale)
    pbreak = max(np.abs(lat.proj(dM, -1, 1)[k]).max() for k in dM)
    check('L1b %s direction breaks P (nonzero (-,+) part)' % tag, pbreak > 1e-3)
    check('L5 %s teeth: (-,-) part changes the doubled datum' % tag, abs(diffmm) > 1e-6 * scale,
          'R_n[dbl(dM_--)] %.6e vs scale %.3e' % (Rf(lat.doubled(mm)), scale))
    rM = lat.act('R', dM)
    diffr = Rf(lat.doubled(rM)) - Rf(rM)
    check('L6 %s difference odd under R_pi (the inversion of the reduced plane)' % tag, abs(diffr + diff) < 1e-10 * scale,
          'diff %.6e  diff(R dM) %.6e' % (diff, diffr))
    # control C1: P-invariant, R_pi-breaking background; pure (-,+) direction
    M1 = background(lat, eps_r=0.6)
    gM = lat.act('P', M1)
    assert max(np.abs(gM[k] - M1[k]).max() for k in M1) < 1e-13
    R1 = Rn(lat, M1, n)
    mp = lat.proj(dM, -1, 1)
    d1 = R1(lat.doubled(mp)) - R1(mp)
    check('C1 %s control fires (R_pi-breaking background, (-,+) direction)' % tag, abs(d1) > 1e-6 * scale,
          'diff %.3e' % d1)
    # control C2: P-breaking background (zeroth-order doubled data differ from the background)
    M2 = background(lat, eps_p=0.6)
    R2b, R2d = Rn(lat, M2, n), Rn(lat, M2, n, dbl0=True)
    d2 = R2d(lat.doubled(nomm)) - R2b(nomm)
    check('C2 %s control fires (P-breaking background)' % tag, abs(d2) > 1e-6 * scale, 'diff %.3e' % d2)


rng = np.random.default_rng(SEED)
for nf in (1, 2):
    for n in (2, 3):
        run(nf, n, rng)
print('LATTICE216 seed %d %s %d/%d' % (SEED, 'PASS' if not FAIL else 'FAIL', len(PASS), len(PASS) + len(FAIL)))
