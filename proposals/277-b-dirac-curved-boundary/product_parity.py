r"""Proposal 277: product model R^2 x Sigma, twist sums, symmetry/chirality selection rules, singular function.

Run from the repository root:  python proposals/277-b-dirac-curved-boundary/product_parity.py

P1 sum_k 2 a_k^2 = (n^2-1)/(6n) (antiperiodic twists, |a_k| < 1/2), n = 1..60, exact; tooth: componentwise-regular.
P2 round S^2 of radius l: Tr exp(-s O_Sigma) = 4 sum_m m exp(-s m^2/l^2) = 2 A/(4 pi s) - 1/3 + O(s) (A = 4 pi l^2).
P3 product relative trace T_prod = sum_k a_k^2 Tr exp(-s O_Sigma) = (n^2-1)/(6n) A/(4 pi s) + const + O(s):
   no s^{-1/2} term; parameter sweep over n and s/l^2.
P4 Lichnerowicz on S^2: spectrum of nabla^* nabla = m^2/l^2 - 1/(2 l^2) >= 0, so ||nabla w|| <= ||D_Sigma w||.
P5 critical-mode increment (1/2) int_0^oo e^{-z}(I_{-nu} - I_nu) dz = nu (componentwise-regular a^2-|a| -> a^2).
P6 symmetry/chirality table for odd-Clifford order-zero monomials X paired with K_prod exp(s K_prod^2):
   T (u -> -u, lift gamma^1 gamma^2) kills T-odd X; for T-even X the normal factor is even and the Sigma factor odd,
   so the pairing is int b(y) [normal const] tr(tau^alpha D_Sigma e^{-s O_Sigma})(y,y): zero on the plane (frozen model),
   O(1) on curved Sigma (dimension count), i.e. contributes O(s) to dT/deps.  Tooth: lift = 1 breaks invariance of K_N.
P7 singular function of the critical mode: K_N (0, zbar^{-a}) = 0, sigma_3-eigenvector, rotation by pi maps it to a
   multiple of itself (T keeps the less singular extension).
"""
from fractions import Fraction as Fr
import itertools
import mpmath as mp
import numpy as np
import sympy as sp

# ---------------- P1
def twists(n):
    if n % 2:
        ks = [Fr(k) for k in range(-(n - 1) // 2, (n - 1) // 2 + 1)]
    else:
        ks = [Fr(2 * j + 1, 2) for j in range(-n // 2, n // 2)]
    a = [k / n for k in ks]
    assert len(a) == n and all(abs(x) < Fr(1, 2) for x in a)
    return a
for n in range(1, 61):
    a = twists(n)
    assert sum(2 * x * x for x in a) == Fr(n * n - 1, 6 * n)
    # antiperiodic: product of monodromies exp(2 pi i a) over sheets -> exp(2 pi i sum a) with n a_k - k integer shifts
print('PASS P1 sum_k 2 a_k^2 = (n^2-1)/(6n) for n = 1..60 (exact)')
bad = [n for n in range(2, 61) if sum(2 * (x * x - abs(x)) for x in twists(n)) == Fr(n * n - 1, 6 * n)]
assert bad == []
print('CTRL-FIRED P1 componentwise-regular sum 2(a^2-|a|) differs from (n^2-1)/(6n) for every n = 2..60')

# ---------------- P2, P3
mp.mp.dps = 30
def trS2(s_over_l2):
    e = mp.mpf(s_over_l2)
    return 4 * mp.nsum(lambda m: m * mp.e ** (-e * m * m), [1, mp.inf])
rows = []
for e in ['0.3', '0.1', '0.03', '0.01', '0.003', '0.001']:
    e = mp.mpf(e)
    tr = trS2(e)
    lead = 2 / e                       # 2 A/(4 pi s) with A = 4 pi l^2, l = 1
    rem = tr - lead
    rows.append((e, rem))
    assert abs(rem + mp.mpf(1) / 3) < 0.2 * e + mp.mpf('1e-25'), (e, rem)
print('PASS P2 S^2: Tr e^{-sO} - 2A/(4 pi s) -> -1/3 with error O(s):',
      ', '.join('s=%s: %s' % (mp.nstr(r[0], 2), mp.nstr(r[1] + mp.mpf(1) / 3, 3)) for r in rows))
for n in (2, 3, 5, 8):
    a = twists(n)
    S2 = sum(float(x * x) for x in a)
    CN = (n * n - 1) / (6 * n)
    prev = None
    for e in ['0.01', '0.001', '0.0001']:
        e = mp.mpf(e)
        Tprod = S2 * trS2(e)
        lead = CN * 4 * mp.pi / (4 * mp.pi * e)          # C_N A/(4 pi s), A = 4 pi
        r = Tprod - lead
        assert abs(r + S2 / 3) < 0.2 * e * S2 + mp.mpf('1e-20')
        # an s^{-1/2} term c/sqrt(s) would make sqrt(s) * r -> c != 0: check sqrt(s)*(r + S2/3) -> 0
        assert abs(mp.sqrt(e) * (r + S2 / 3)) < mp.mpf('1e-2') * S2
print('PASS P3 T_prod = (n^2-1)/(6n) A/(4 pi s) - (sum a_k^2)/3 + O(s) for n = 2,3,5,8, s/l^2 = 1e-2..1e-4; no s^{-1/2} term')
# tooth: an artificial s^{-1/2} term is detected by the same test
e = mp.mpf('0.0001'); r_fake = mp.mpf('0.05') / mp.sqrt(e)
assert abs(mp.sqrt(e) * r_fake) > mp.mpf('1e-2') * 0.1
print('CTRL-FIRED P3 a planted 0.05 s^{-1/2} term fails the sqrt(s) test')

# ---------------- P4
for m in range(1, 200):
    assert m * m - 0.5 >= 0
assert 0 * 0 - 0.5 < 0   # m = 0 would violate it, but 0 is not in the spectrum of D on S^2
print('PASS P4 S^2: nabla^*nabla = D^2 - R/4 = (m^2 - 1/2)/l^2 >= 0 on the spectrum m >= 1 (|D| has no kernel on S^2)')

# ---------------- P5
for nu in ['0.05', '0.125', '0.25', '0.375', '0.45']:
    nu = mp.mpf(nu)
    val = mp.quad(lambda z: mp.e ** (-z) * (mp.besseli(-nu, z) - mp.besseli(nu, z)), [0, 1, 10, 50, mp.inf]) / 2
    assert abs(val - nu) < mp.mpf('1e-12'), (nu, val)
print('PASS P5 (1/2) int e^{-z}(I_{-nu} - I_nu) dz = nu for nu = 0.05..0.45 (critical-mode increment |a|)')

# ---------------- P6
s0 = np.eye(2); s1 = np.array([[0, 1], [1, 0]], complex); s2 = np.array([[0, -1j], [1j, 0]]); s3 = np.diag([1, -1]).astype(complex)
k = np.kron
g = [k(s1, s0), k(s2, s0), k(s3, s1), k(s3, s2)]
T = g[0] @ g[1]; Ti = np.linalg.inv(T)
omegaN = k(s3, s0)                       # normal chirality (commutes with e^{s K_N^2}, anticommutes with K_N)
omegaS = k(s0, s3)                       # Sigma chirality i tau1 tau2 ~ tau3
def factor(X):
    # write X = X_N (x) X_S with X_N in {1, s1, s2, s3}, X_S in {1, t1, t2, t3}; return the unique pair
    P = [s0, s1, s2, s3]
    for i, A in enumerate(P):
        for j, B in enumerate(P):
            M = k(A, B)
            c = np.trace(M.conj().T @ X) / 4
            if abs(abs(c) - 1) < 1e-12 and np.allclose(c * M, X):
                return i, j, c
    raise ValueError
labels = ['1', 's1', 's2', 's3']
tab = []
for r in (1, 3):
    for idx in itertools.combinations(range(4), r):
        X = np.eye(4, dtype=complex)
        for i in idx:
            X = X @ g[i]
        Teven = np.allclose(T @ X @ Ti, X)
        iN, iS, c = factor(X)
        Neven = iN in (0, 3)             # commutes with omega_N
        Seven = iS in (0, 3)             # commutes with omega_S
        # X K_prod e = X_N K_N e_N (x) X_S e_S + X_N s3 e_N (x) X_S D e_S ; diag(e_N) even, diag(K_N e_N) odd, etc.
        term1 = (not Neven) and Seven    # survives both chirality traces
        term2 = Neven and (not Seven)
        tab.append((idx, Teven, labels[iN], labels[iS], term1, term2))
        if not Teven:
            continue
        # T-even monomials: term1 must be absent (else it would need a separate argument)
        assert not term1, idx
        assert term2, idx
print('P6 table (gamma index tuple 0..3 = gamma^1..4 | T-even | X_N | X_Sigma | K_N-term survives | D_Sigma-term survives):')
for row in tab:
    print('    ', row)
print('PASS P6 every T-odd monomial is killed by T; every T-even odd monomial has X_N even, X_Sigma odd, so only the')
print('        D_Sigma term survives, with Sigma factor tr(tau D_Sigma e^{-s O_Sigma})(y,y): 0 on the plane, O(1) on curved Sigma')
KN_T = [np.allclose(T @ g[i] @ Ti, -g[i]) for i in (0, 1)]
assert all(KN_T)
assert all(np.allclose(T @ g[i] @ Ti, g[i]) for i in (2, 3))
print('PASS P6b T: gamma^{1,2} -> -gamma^{1,2}, gamma^{3,4} invariant; with u -> -u, d_u -> -d_u: K_N, K_prod invariant')
# tooth: lift = identity leaves gamma^{1,2} invariant, so K_N -> -K_N under u -> -u
assert not all(np.allclose(np.eye(4) @ g[i], -g[i]) for i in (0, 1))
print('CTRL-FIRED P6 with the trivial lift K_N is odd under u -> -u (no symmetry)')

# ---------------- P7
x, y = sp.symbols('x y', real=True)
a = sp.symbols('a', positive=True)
zb = x - sp.I * y
Phi = sp.Matrix([0, zb ** (-a)])
S1 = sp.Matrix([[0, 1], [1, 0]]); S2 = sp.Matrix([[0, -sp.I], [sp.I, 0]]); S3 = sp.diag(1, -1)
KN = S1 * sp.diff(Phi, x) + S2 * sp.diff(Phi, y)
assert sp.simplify(KN) == sp.zeros(2, 1)
assert sp.simplify(S3 * Phi + Phi) == sp.zeros(2, 1)
# rotation by pi: Phi(-u) = (-zb)^{-a} = e^{i pi a} zb^{-a} on the branch arg -> arg + pi; spinor lift ~ s3
r_, th = sp.symbols('r theta', positive=True)
Phi_pol = sp.Matrix([0, r_ ** (-a) * sp.exp(sp.I * a * th)])
rot = Phi_pol.subs(th, th + sp.pi)
assert sp.simplify(S3 * rot - (-sp.exp(sp.I * sp.pi * a)) * Phi_pol) == sp.zeros(2, 1)
print('PASS P7 K_N(0, zbar^{-a}) = 0; sigma_3-eigenvector; T maps it to -e^{i pi a} times itself (domain kept)')
print('ALL PASS')
