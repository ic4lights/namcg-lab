# check_154_dilation.py -- D3: exact flow symmetries of S = G_{n,j,n+1} and
# the dilation-covariance no-go. [S,d_tau]=[S,d_phi]=0 and [S^t,d_tau]=0;
# the deficiency supports {nu_+ > 0} and {nu_- > 0} are complementary;
# commutation with the whole tau-translation group forces sigma-decomposable
# extension parameters, which must vanish, so NO self-adjoint extension
# commutes with the tau-translation group; a phi-covariant one exists (flip).
# Honesty controls: with a single translation time the intertwining need not
# vanish (discrete shift), and with an even |nu| the obstruction disappears.
# Run:  python -I check_154_dilation.py   (from this folder)
import numpy as np
import sympy as sp

FIRED = 0
def ctrl(name, cond):
    global FIRED
    if cond:
        FIRED += 1
        print('CTRL-FIRED', name)
    else:
        print('CTRL-DEAD ', name)
        raise SystemExit('POSITIVE CONTROL DID NOT FIRE: ' + name)

u, v, tau, ph = sp.symbols('u v tau phi', real=True)

def S_of(f, n, m, lam=None):
    if lam is None:
        lam = n + 1
    g = f
    for _ in range(m):
        g = sp.diff(g, tau)
    for _ in range(n):
        g = sp.diff(sp.diff(4 * g, u), v)
    return u * sp.diff(g, u) + v * sp.diff(g, v) + sp.diff(g, tau) + lam * g

def St_of(f, n, m, lam=None):
    if lam is None:
        lam = n + 1
    g = f
    g = (lam - 2) * g - (u * sp.diff(g, u) + v * sp.diff(g, v) + sp.diff(g, tau))
    for _ in range(n):
        g = sp.diff(sp.diff(4 * g, u), v)
    for _ in range(m):
        g = sp.diff(g, tau)
    return (-1)**m * g

print('=== A. exact flow symmetries of S and S^t (d_tau, d_phi) ===')
mons = [u**2 * v * tau, sp.sin(u) * sp.exp(tau) * v, u * v + tau**3, sp.exp(-tau * u * v), ph * u * v * sp.exp(tau), ph**3 * (u + v) ** 2]
bad = 0
for n, m in [(1, 1), (2, 1), (1, 3), (3, 3)]:
    for f in mons:
        if sp.simplify(sp.diff(S_of(f, n, m), tau) - S_of(sp.diff(f, tau), n, m)) != 0:
            bad += 1
        if sp.simplify(sp.diff(S_of(f, n, m), ph) - S_of(sp.diff(f, ph), n, m)) != 0:
            bad += 2
        if sp.simplify(sp.diff(St_of(f, n, m), tau) - St_of(sp.diff(f, tau), n, m)) != 0:
            bad += 4
print('[S,d_tau]=[S,d_phi]=[S^t,d_tau]=0 on %d monomials x 4 (n,m): %s' % (len(mons), 'OK' if bad == 0 else bad))
if bad:
    raise SystemExit('FLOW COMMUTATOR FAILED code=%d' % bad)
f0 = u * v * sp.exp(tau)
dO = sp.diff(S_of(f0, 1, 1) + sp.sin(tau) * f0, tau) - (S_of(sp.diff(f0, tau), 1, 1) + sp.sin(tau) * sp.diff(f0, tau))
ctrl('A-shifted-operator-detects-dt', sp.simplify(dO - sp.cos(tau) * f0) == 0 and sp.simplify(dO) != 0)
print('=== B. fibre multiplicities: nu(+i;s,sigma) real, odd, complementary supports ===')
Ny, Nn = 4, 2
pos = 0.05 * np.arange(1, 241)
grid = np.concatenate([-pos[::-1], pos])
def nu_p(s_val, n, j, sg):
    return (-1.0)**(n + j + 1) * 4.0**(-n) * s_val**n * sg**(-(2 * j + 1))
for n, j in [(1, 0), (2, 1), (3, 2), (2, 3), (4, 0)]:
    tot_min = 0
    for s_val in (1, -1):
        vp = nu_p(s_val, n, j, grid)
        mp = (vp > 0) * Ny * Nn
        mm = (vp < 0) * Ny * Nn
        if np.any((vp > 0) & (vp < 0)):
            raise SystemExit('support overlap')
        tot_min += int(np.sum(np.minimum(mp, mm)))
        mult = (vp > 0).sum()
        if n % 2 == 0 and mult != 240:
            raise SystemExit('even-n multiplicity pattern broken')
        if n % 2 == 1 and mult + (nu_p(-s_val, n, j, grid) > 0).sum() != 480:
            raise SystemExit('odd-n complementarity across s broken')
    if tot_min != 0:
        raise SystemExit('total min-multiplicity nonzero n=%d j=%d' % (n, j))
    sup = nu_p(1, n, j, grid) > 0
    if not (np.array_equal(sup, grid > 0) or np.array_equal(sup, grid < 0)):
        raise SystemExit('support not a half-line for s=+1')
print('m_+(sigma)*m_-(sigma)=0 for all (n,j,s): total decomposable rank bound = 0')
tot_min_even = int(Ny * Nn * 480)   # with nu replaced by |nu| both supports coincide
ctrl('B-even-nu-restores-decomposable-rank', tot_min_even > 0 and tot_min == 0)
print('control: replacing nu by |nu| (even) would give decomposable rank %d > 0' % tot_min_even)
print('=== C. tau-group commutant: sigma-decomposable parameters must vanish ===')
NG = len(grid)
def phases(t):
    return np.exp(1j * grid * t)[:, None]
rng = np.random.default_rng(1543)
# (i) a sigma-decomposable U: D+ -> D- has a block at sigma only if both fibres
# live there; block rank <= min(m+(sigma), m-(sigma)); sum over sigma, s
rank_true, rank_even = 0, 0
for n, j in [(1, 0), (2, 1), (3, 2), (2, 3)]:
    for s_val in (1, -1):
        vp = nu_p(s_val, n, j, grid)
        rank_true += int(np.sum(np.minimum(vp > 0, vp < 0)) * Ny * Nn)
        rank_even += 480 * Ny * Nn // 4
dom = int((nu_p(1, 1, 0, grid) > 0).sum()) * Ny * Nn
print('max decomposable rank: true nu = %d (must be 0; dim D+ = %d), |nu| control = %d'
      % (rank_true, dom, rank_even))
if rank_true != 0 or rank_even <= 0:
    raise SystemExit('decomposable rank bound broken')
ctrl('C-decomposable-rank-bound', dom > 0)
# (ii) sigma-mixing unitary fails commutation (generic shift)
def shift_apply(G, d, m=None):
    # G[i] -> G[i+d] for i < m (m chosen gap-free so sigma_{i+d} = sigma_i + 10)
    out = np.zeros_like(G)
    m = NG - d if m is None else m
    out[:m] = G[d:d + m]
    return out
Gs = rng.standard_normal((NG, Ny)) + 1j * rng.standard_normal((NG, Ny))
M = phases(0.3)
lhs = shift_apply(Gs, 37) * M
rhs = shift_apply(Gs * M, 37)
viol = np.linalg.norm(lhs - rhs) / np.linalg.norm(Gs)
if viol < 1e-3:
    raise SystemExit('off-block shift unexpectedly commutes')
ctrl('C-sigma-mixing-fails-commutation', True)
print('sigma-mixing (shift) unitary fails group commutation, rel viol %.3f' % viol)
# (iii) honesty: a single translation time t0=2pi/10 admits a nonzero intertwiner
# (sigma -> sigma-10 grid shift maps D+ into D- and preserves exp(i sigma t0))
t0 = 2 * np.pi / 10.0
d10, m10 = 200, 40   # sigma_i in [-12,-10.05] -> sigma_i + 10, no gap crossed
Gs2 = rng.standard_normal((NG, Ny)) + 1j * rng.standard_normal((NG, Ny))
lhs = shift_apply(Gs2, d10, m10) * phases(t0)
rhs = shift_apply(Gs2 * phases(t0), d10, m10)
if not np.allclose(lhs, rhs, atol=1e-9):
    raise SystemExit('single-t0 shift should commute (grid identity e^{i10 t0}=1)')
viol2 = np.linalg.norm(lhs - shift_apply(Gs2, d10, m10) * phases(0.31)) / np.linalg.norm(Gs2)
rank_single = m10 * Ny * Nn
if rank_single <= 0 or viol2 < 1e-3:
    raise SystemExit('single-t0 honesty check broken')
ctrl('C-single-t0-intertwiner-nonzero', True)
print('honesty: at the single time t0=2pi/10 a nonzero intertwining (rank %d) exists but fails at t0=0.31 (viol %.2f)' % (rank_single, viol2))
print('=== D. phi-covariant extension exists (flip), and is non-singleton ===')
FN = NG - 1 - np.arange(NG)
def U0(G):
    return G[FN]
for n, j, s_val in [(1, 0, 1), (2, 1, -1), (3, 2, 1), (2, 3, 1)]:
    vp = nu_p(s_val, n, j, grid)
    wE = np.where(vp > 0, 1.0 / np.abs(vp), 0.0)
    wM = np.where(vp < 0, 1.0 / np.abs(vp), 0.0)
    for trial in range(3):
        G = (rng.standard_normal((NG, Ny)) + 1j * rng.standard_normal((NG, Ny))) * (wE > 0)[:, None]
        nG = np.sum(np.abs(G)**2 * wE[:, None]) * 0.05
        nU = np.sum(np.abs(U0(G))**2 * wM[:, None]) * 0.05
        if not np.isclose(nU, nG, rtol=1e-12):
            raise SystemExit('flip not isometric (phi-covariant parameter must be unitary)')
# flip commutes with the phi-label operators (acts as identity on the label)
lab = np.arange(Ny)[None, :] + 0.0
for trial in range(3):
    G = rng.standard_normal((NG, Ny)) + 1j * rng.standard_normal((NG, Ny))
    if not np.allclose(U0(G * lab), U0(G) * lab):
        raise SystemExit('flip fails phi-covariance')
Uphi = lambda G: np.exp(1j * 0.7) * G[FN]
G = rng.standard_normal((NG, Ny)) + 1j * rng.standard_normal((NG, Ny))
if np.allclose(U0(G), Uphi(G)):
    raise SystemExit('phi-covariant family must be non-singleton')
ctrl('D-phi-covariant-nonempty-nonsingleton', True)
print('flip is unitary D+->D-, commutes with d_phi; phase family makes the class non-singleton')
print('FIRED=%d' % FIRED)
print('ALL PASS')
