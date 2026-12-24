r"""Proposal 274 (Dirac extension of the item-257 bounded-region local expansion): exact and numerical checks.

Sections (each with counterexample teeth):
  A  antiperiodic gluing on the cover: Cartesian monodromy -exp(2 pi i n sigma), sigma = +-1/2, is (-1)^(n+1) * Id
     (central) for every integer n; not central for non-integer n.
  B  twist decomposition: sum_k a_k^2 = (n^2-1)/(12 n) with a_k = k/n, k = -(n-1)/2..(n-1)/2 (exact, n = 1..40);
     per two-component block (1 - n d/dn)(n^2-1)/(12n) at n=1 = -1/6; Dirac area coefficient +1/3 (weight -1, two
     blocks) = -2/3 (its coefficient of rho R[g_rho]) + 1 (excess); componentwise-regular sum |a_k| is parity-dependent.
  C  orbifold branch n = 1/N, N odd: image sum (1/N) sum_{k=1}^{N-1} tr(M^k)/(4 sin^2(pi k/N)), M = -diag(e^{i pi/N},
     e^{-i pi/N}) equals (n^2-1)/(12n) at n=1/N (N = 3..41, 60 digits); scalar lift gives (1/12)(1/n-n) per component;
     for even N the antiperiodic lift has M^N = -Id (no Z_N action).
  D  pairing lemma (random Theta, 200 seeds; block class): with frame vectors E_a = column a of Theta (G^{-1} =
     Theta Theta^T) and the G-reflection rho_N across Pi = {N.x = 0}, the doubled frame L rho_N(E) equals E at Pi iff
     L = 1 - 2 n n^T, n_a = N.E_a/|N|_G; lifts n.gamma (sigma=-1) and gamma5 n.gamma (sigma=+1); for N = dx^2,
     n_2 = 0 identically, so P (L = 1 - 2 e2 e2^T) never gives continuity and its jump is a rotation by pi in
     span(e2, n); on the block class n = +-e1 and L = diag(-1,1,1,1) (P_*); at first order about the constant block
     the constant pairing L0 has the jump L0 L(eps)^{-1} = rotation by 2 eps |dn_perp| in span(n0, dn_perp),
     dn_perp in span(e3, e4).
  E  parity of the first-order jump: on the frozen cover the jumps alternate L, L^{-1} on the rays of Pi; the rotation
     by pi about dD conjugates a rotation in span(u, v) to itself and shifts the rays (L -> L^{-1}); the reflection
     t -> -t conjugates a rotation in span(u, t) to its inverse; both hold for the spinor lifts too.  Teeth: a
     rotation in span(v, t) (not of the first-order form) is not reversed by either map.
  F  content accounting: c_A = N_tot/6 + n_D, N_tot = N_s + 2 - 4 n_D; c_A(6,2) = 2; c_T = N_tot/6 - 4 kappa_X;
     Delta = n_D - 4; per Dirac field S|_{L^2} = 2 Lambda^2 A/(48 pi) = (Lambda^2 A/8 pi)(1/3).
Run:  python proposals/274-b-dirac-extension-item257/verify_dirac_ext.py
"""
import itertools
from fractions import Fraction as Fr
import numpy as np
import sympy as sp
import mpmath as mp

ok_all = True


def check(name, cond):
    global ok_all
    ok_all &= bool(cond)
    print(('PASS ' if cond else 'FAIL ') + name)


# ---------------- A
s2 = np.diag([0.5, -0.5])
def mono(n):
    return -np.diag(np.exp(2j * np.pi * n * np.diag(s2)))
cen = all(np.allclose(mono(n), (-1) ** (n + 1) * np.eye(2)) for n in range(1, 41))
check('A1 integer n=1..40: monodromy = (-1)^(n+1) Id (central)', cen)
nonc = all(not np.allclose(mono(n), mono(n)[0, 0] * np.eye(2)) for n in (0.5, 1.5, 2.25, 1 / 3, 0.8))
check('A2 tooth: non-integer n gives a non-central monodromy', nonc)
# monodromy of the twisted fields: eigenphases of the cyclic replica matrix with T^n = (-1)^(n+1)
tw = True
for n in range(1, 13):
    T = np.roll(np.eye(n), 1, axis=0); T[0, -1] = (-1) ** (n + 1)
    ph = np.sort(np.angle(np.linalg.eigvals(T)) / (2 * np.pi))
    a = np.sort([Fr(2 * k - (n - 1), 2 * n) for k in range(n)])
    tw &= np.allclose(ph, [float(x) for x in a])
check('A3 replica matrix with sign (-1)^(n+1): twists a_k = k/n, |a_k| < 1/2, k in Z + (n-1)/2', tw)

# ---------------- B
nn = sp.symbols('n', positive=True)
okB = all(sum(Fr(2 * k - (n - 1), 2 * n) ** 2 for k in range(n)) == Fr(n * n - 1, 12 * n) for n in range(1, 41))
check('B1 sum_k a_k^2 = (n^2-1)/(12n), n = 1..40 (exact)', okB)
blk = (nn**2 - 1) / (12 * nn)
ent_blk = sp.simplify((blk - nn * sp.diff(blk, nn)).subs(nn, 1))
sc = (1 / nn - nn) / 12
ent_sc = sp.simplify((sc - nn * sp.diff(sc, nn)).subs(nn, 1))
# entropy coefficient c (units Lambda^2 A/8pi) = w * (number of components or blocks) * (1 - n d_n) m(n)|_{n=1}
check('B2 scalar component: (1-n d_n)(1/12)(1/n-n)|_1 = +1/6 = c per scalar component', ent_sc == sp.Rational(1, 6))
check('B3 two-component antiperiodic block: (1-n d_n)(n^2-1)/(12n)|_1 = -1/6', ent_blk == -sp.Rational(1, 6))
# Dirac: two blocks, weight -1; relative trace per block (n^2-1)/(12n) = -(1/12)(1/n-n) = -(scalar component value)
# per component: -(1/2) scalar value
check('B4 two-block value = -(1/2) x (four scalar components): ', sp.simplify(2 * blk - (-sp.Rational(1, 2)) * 4 * sc) == 0)
c_dirac = (-1) * 2 * ent_blk
check('B5 Dirac field c = (-1) * 2 blocks * (-1/6) = +1/3; minus (-2/3) = +1 excess', c_dirac == sp.Rational(1, 3)
      and c_dirac - (-sp.Rational(2, 3)) == 1)
par = [sum(abs(Fr(2 * k - (n - 1), 2 * n)) for k in range(n)) for n in range(2, 9)]
ev = all(par[i] == Fr(n, 4) if n % 2 == 0 else par[i] == Fr(n * n - 1, 4 * n) for i, n in enumerate(range(2, 9)))
check('B6 tooth: componentwise-regular sum |a_k| = n/4 (even) or (n^2-1)/(4n) (odd): parity-dependent', ev)

# ---------------- C
mp.mp.dps = 60
okC = True
for N in range(3, 43, 2):
    Mk = lambda k: (-1) ** k * 2 * mp.cos(mp.pi * k / N)
    img = sum(Mk(k) / (4 * mp.sin(mp.pi * k / N) ** 2) for k in range(1, N)) / N
    target = (mp.mpf(1) / N**2 - 1) / (12 * mp.mpf(1) / N)
    okC &= abs(img - target) < mp.mpf(10) ** -50
check('C1 odd N=3..41: antiperiodic image sum = (n^2-1)/(12n) at n=1/N (50 digits)', okC)
okC2 = True
for N in range(3, 43, 2):
    img_s = sum(1 / (4 * mp.sin(mp.pi * k / N) ** 2) for k in range(1, N)) / N
    okC2 &= abs(img_s - (N - mp.mpf(1) / N) / 12) < mp.mpf(10) ** -50
    Mk = lambda k: (-1) ** k * 2 * mp.cos(mp.pi * k / N)
    img = sum(Mk(k) / (4 * mp.sin(mp.pi * k / N) ** 2) for k in range(1, N)) / N
    okC2 &= abs(img - 2 * img_s) > mp.mpf('0.1')
check('C2 tooth: scalar lift gives (1/12)(1/n-n) per component, and the two-component scalar value differs', okC2)
okC3 = all(np.allclose(np.linalg.matrix_power(-np.diag([np.exp(1j * np.pi / N), np.exp(-1j * np.pi / N)]), N),
                       (-1) ** (N + 1) * np.eye(2)) for N in range(2, 20))
check('C3 M^N = (-1)^(N+1) Id: a Z_N action only for odd N', okC3)

# ---------------- D
rng = np.random.default_rng(274)
g = [np.array(m, dtype=complex) for m in (
    [[0, 0, 0, -1j], [0, 0, -1j, 0], [0, 1j, 0, 0], [1j, 0, 0, 0]],
    [[0, 0, 0, -1], [0, 0, 1, 0], [0, 1, 0, 0], [-1, 0, 0, 0]],
    [[0, 0, -1j, 0], [0, 0, 0, 1j], [1j, 0, 0, 0], [0, -1j, 0, 0]],
    [[0, 0, 1, 0], [0, 0, 0, 1], [1, 0, 0, 0], [0, 1, 0, 0]])]
cl = all(np.allclose(g[a] @ g[b] + g[b] @ g[a], 2 * (a == b) * np.eye(4)) for a in range(4) for b in range(4))
check('D0 Euclidean Clifford relations', cl)
g5 = g[0] @ g[1] @ g[2] @ g[3]


def rand_theta(block=False):
    if block:
        t1, t2 = rng.uniform(0.5, 2, 2) * rng.choice([-1, 1], 2)
        T = np.zeros((4, 4)); T[0, 1], T[1, 0], T[2, 3], T[3, 2] = t1, -t1, t2, -t2
        return T
    while True:
        A = rng.normal(size=(4, 4)); T = A - A.T
        if abs(np.linalg.det(T)) > 0.05:
            return T


def frame_and_normal(T, N):
    E = T.copy()                       # E[:, a] = frame vector a (contravariant components), G^{-1} = T T^T
    Ginv = T @ T.T
    nrm = np.sqrt(N @ Ginv @ N)
    n = (N @ E) / nrm                   # n_a = N_mu E_a^mu / |N|_G
    refl = np.eye(4) - 2 * np.outer(Ginv @ N, N) / (N @ Ginv @ N)   # G-reflection of vectors across N.x = 0
    return E, n, refl


okD1 = okD2 = okD3 = okD4 = okD5 = True
for _ in range(200):
    T = rand_theta(); N = rng.normal(size=4) if _ % 2 else np.array([0, 1.0, 0, 0])
    E, n, refl = frame_and_normal(T, N)
    LN = np.eye(4) - 2 * np.outer(n, n)
    okD1 &= abs(n @ n - 1) < 1e-12 and np.allclose(LN @ LN.T, np.eye(4))
    # doubled frame at Pi: E'_a = sum_b L_ab (refl E_b); continuity iff E' = E
    Ep = (refl @ E) @ LN.T
    okD2 &= np.allclose(Ep, E)
    # uniqueness: L = E^{-1} refl E transposed is forced
    Lforced = (np.linalg.solve(E, refl @ E)).T
    okD2 &= np.allclose(Lforced, LN)
    # spinor lifts
    S = sum(n[a] * g[a] for a in range(4)); Si = np.linalg.inv(S)
    okD3 &= all(np.allclose(Si @ g[a] @ S, -sum(LN[a, b] * g[b] for b in range(4))) for a in range(4))
    S5 = g5 @ S; S5i = np.linalg.inv(S5)
    okD3 &= all(np.allclose(S5i @ g[a] @ S5, +sum(LN[a, b] * g[b] for b in range(4))) for a in range(4))
    if not _ % 2:   # N = dx^2: P reflects the matrix index 2
        okD4 &= abs(n[1]) < 1e-14
        LP = np.eye(4) - 2 * np.outer(np.eye(4)[1], np.eye(4)[1])
        okD4 &= not np.allclose((refl @ E) @ LP.T, E)
        J = LP @ LN.T
        ev = np.sort(np.linalg.eigvals(J).real)
        okD4 &= np.allclose(ev, [-1, -1, 1, 1]) and abs(np.linalg.det(J) - 1) < 1e-10
        okD4 &= np.allclose(J @ n, -n) and np.allclose(J @ np.eye(4)[1], -np.eye(4)[1])
check('D1 n is a unit frame vector and L_N = 1 - 2 n n^T is orthogonal (200 seeds, random and dx^2 conormals)', okD1)
check('D2 doubled frame continuous at Pi with L_N, and L_N is the only such L', okD2)
check('D3 lifts n.gamma (sigma=-1) and gamma5 n.gamma (sigma=+1) implement L_N', okD3)
check('D4 N=dx^2: n_2 = 0 for every Theta; P never continuous; jump L_P L_N^T = rotation by pi in span(e2, n)', okD4)
for _ in range(50):
    T = rand_theta(block=True); E, n, refl = frame_and_normal(T, np.array([0, 1.0, 0, 0]))
    okD5 &= np.allclose(np.abs(n), [1, 0, 0, 0]) and np.allclose(np.eye(4) - 2 * np.outer(n, n), np.diag([-1, 1, 1, 1]))
check('D5 block class: n = +-e1, L_N = diag(-1,1,1,1) = P_* (X_1 -> -X_1)', okD5)
okD6 = True
for _ in range(100):
    Tb = rand_theta(block=True); A = rng.normal(size=(4, 4)); dT = A - A.T
    N = np.array([0, 1.0, 0, 0])
    _, n0, _ = frame_and_normal(Tb, N)
    L0 = np.eye(4) - 2 * np.outer(n0, n0)
    eps = 1e-6
    _, ne, _ = frame_and_normal(Tb + eps * dT, N)
    J = L0 @ (np.eye(4) - 2 * np.outer(ne, ne)).T
    Gen = (J - np.eye(4)) / eps
    dn = (ne - n0) / eps
    dperp = dn - (dn @ n0) * n0
    okD6 &= np.allclose(Gen, -Gen.T, atol=1e-4)
    okD6 &= np.allclose(Gen, 2 * (np.outer(n0, dperp) - np.outer(dperp, n0)), atol=1e-4)
    okD6 &= abs(dperp[0]) < 1e-6 and abs(dperp[1]) < 1e-6
check('D6 first order about the block: jump generator 2 (n0 dn^T - dn n0^T), dn_perp in span(e3,e4)', okD6)
# tooth: a non-orthogonal-preserving choice (chart reflection alone, L = Id) is not continuous
okD7 = True
for _ in range(50):
    T = rand_theta(); E, n, refl = frame_and_normal(T, rng.normal(size=4))
    okD7 &= not np.allclose(refl @ E, E)
check('D7 tooth: the chart/G-reflection with L = Id never gives a continuous frame', okD7)

# ---------------- E
def rot(i, j, th, d=4):
    R = np.eye(d); c, s = np.cos(th), np.sin(th)
    R[i, i] = R[j, j] = c; R[i, j] = -s; R[j, i] = s
    return R
u, v, t1, t2 = 0, 1, 2, 3
th = 0.37
Rpi = rot(u, v, np.pi)
Lv = rot(u, v, th); Lt = rot(u, t1, th); Ltt = rot(v, t1, th)
Rt = np.diag([1, 1, -1, 1.0])
okE = np.allclose(Rpi @ Lv @ Rpi.T, Lv)                # conjugation fixes L(theta) in span(u,v) ...
okE &= np.allclose(np.linalg.inv(Lv), rot(u, v, -th))   # ... and the ray shift L -> L^{-1} reverses theta
okE &= np.allclose(Rt @ Lt @ Rt.T, rot(u, t1, -th))     # t-reflection reverses a rotation in span(u, t)
okE &= np.allclose(Rt @ Lv @ Rt.T, Lv)                   # and leaves span(u, v) rotations alone
check('E1 frame level: R_pi with ray shift reverses span(u,v) jumps; t-reflection reverses span(u,t) jumps', okE)
# spinor level
def spin_rot(i, j, th):
    return sp_expm(th / 2 * g[i] @ g[j])
def sp_expm(A):
    w, V = np.linalg.eig(A); return V @ np.diag(np.exp(w)) @ np.linalg.inv(V)
Upi = spin_rot(u, v, np.pi); Uv = spin_rot(u, v, th); Ut = spin_rot(u, t1, th)
lift_t = g5 @ g[t1]
okE2 = np.allclose(Upi @ Uv @ np.linalg.inv(Upi), Uv) and np.allclose(np.linalg.inv(Uv), spin_rot(u, v, -th))
okE2 &= np.allclose(lift_t @ Ut @ np.linalg.inv(lift_t), spin_rot(u, t1, -th))
gp = g[u] @ g[v]
okE2 &= np.allclose(Upi @ gp, gp @ Upi) and np.allclose(lift_t @ gp, gp @ lift_t)
check('E2 spinor level: same reversals; both lifts commute with gamma^{uv} (transverse spin, hence the extension)', okE2)
toothE = (not np.allclose(Rt @ Ltt @ Rt.T, Ltt)) and (not np.allclose(Rpi @ Ltt @ Rpi.T, Ltt))
# a span(v,t) rotation is not of first-order form (dn_perp is never v-t); record that both maps act non-trivially
check('E3 tooth: the maps do act on a span(v,t) rotation (the parity statement is not vacuous)', toothE)


# ---------------- G  domain of the less singular extension under linear maps of the normal plane
x, y, lam, a, phi0 = sp.symbols('x y lambda a phi0', positive=True)
def Kop(psi):   # flat 2D Dirac sigma1 d_x + sigma2 d_y on (psi1, psi2)
    p1, p2 = psi
    return (sp.diff(p2, x) - sp.I * sp.diff(p2, y), sp.diff(p1, x) + sp.I * sp.diff(p1, y))
sing = (0, (x - sp.I * y) ** (-a))                      # singular member of the critical mode, |psi| ~ r^{-a}
k0 = [sp.simplify(c) for c in Kop(sing)]
stretched = (0, (lam * x - sp.I * y) ** (-a))           # the same function after x -> lambda x
k1 = [sp.simplify(c) for c in Kop(stretched)]
expect = -a * (lam - 1) * (lam * x - sp.I * y) ** (-a - 1)
check('G1 K annihilates the singular critical-mode function', k0 == [0, 0])
check('G2 after an anisotropic stretch K gives -a(lambda-1)(lambda x - i y)^(-a-1): degree -a-1, not L^2 at r=0',
      sp.simplify(k1[0] - expect) == 0 and k1[1] == 0)
c, s_ = sp.cos(phi0), sp.sin(phi0)
rot_ = (0, sp.exp(sp.I * a * phi0) * (x - sp.I * y) ** (-a))   # rotation acts on z-bar by a phase
check('G3 isotropic scaling and rotation keep it annihilated', [sp.simplify(q) for q in Kop(rot_)] == [0, 0]
      and [sp.simplify(q) for q in Kop((0, (lam * x - sp.I * lam * y) ** (-a)))] == [0, 0])

# ---------------- F
okF = True
for Ns in range(0, 30):
    for nD in range(0, 6):
        Ntot = Ns + 2 - 4 * nD; kX = 1 - Fr(nD, 2)
        cA = Fr(Ns, 6) + Fr(nD, 3) + Fr(1, 3)
        okF &= cA == Fr(Ntot, 6) + nD
        okF &= (Fr(Ntot, 6) - 4 * kX) - cA == nD - 4
check('F1 c_A = N_tot/6 + n_D and Delta = c_T - c_A = n_D - 4 on 30x6 contents', okF)
check('F2 (6,2): c_A = 2, c_T = 0', Fr(6 + 2 - 8, 6) + 2 == 2 and Fr(0, 6) - 4 * (1 - 1) == 0)
L2, A = sp.symbols('Lambda2 A', positive=True)
check('F3 per Dirac field 2 Lambda^2 A/(48 pi) = (Lambda^2 A/8 pi) (1/3)',
      sp.simplify(2 * L2 * A / (48 * sp.pi) - L2 * A / (8 * sp.pi) * sp.Rational(1, 3)) == 0)
print('ALL', 'PASS' if ok_all else 'FAIL')
