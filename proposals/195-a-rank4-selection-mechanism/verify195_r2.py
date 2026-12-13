# -*- coding: utf-8 -*-
"""Verification for proposal 195 round 1: the interacting-action mechanism that
breaks the rank-4 family degeneracy at cubic order and selects the flow.

Run:  python -X utf8 proposals/195-a-rank4-selection-mechanism/verify195_r1.py
Expected final line:  ALL CHECKS PASS

Part A (finite-dimensional random Hermitian model, independent of the grid):
  A1  the recorded S_2 (appH L1327-1331) equals the eps^2 coefficient of
      S_kin[Xbar+eps a] with S_kin = -(1/4g^2) sum_{mu nu} w_mu w_nu Tr(K_mu nu^2),
      K_mu nu = [X_mu, X_nu];
  A2  S_3 = -(1/2g^2) sum w_mu w_nu Tr(k1_mu nu k2_mu nu), with
      k1_mu nu = [Xbar_mu,a_nu]+[a_mu,Xbar_nu], k2_mu nu = [a_mu,a_nu], equals
      the eps^3 coefficient;
  A3  S_4 = -(1/4g^2) sum w_mu w_nu Tr(k2_mu nu k2_mu nu) equals the eps^4
      coefficient;
  A4  positive control (teeth): the order-2 formula missing its 2Tr(Kbar k2)
      term and the erroneous order-3 formula 2Tr(Kbar[a,a])+Tr(k1 k1) must
      MISMATCH the fitted coefficients.

Part B (kernel level on a discretised (zeta,zeta') grid; the (2,3)-sector
  a_0=a_1=0, where S_3 reduces exactly to the (2,3) pair):
  B1  q-composition q3 = q1 q2/(1+q1+q2), q(z,z') = z'/(z-z')  (numerical +
      sympy exact via u = q/(1+q), u3 = u1 u2);
  B2  family condition phi(q) phi(-1-q) = 1 for phi = e^{is Im q}, for the
      lifted phi_{alpha,0} = (|1+q|/|q|)^{i alpha}, and for the bounded-phase
      e^{is tanh(Im q)}; tooth: e^{is Re q} violates it;
  B3  cocycle defect D = phi(q1)phi(q2)-phi(q3) vanishes identically for the
      lifted family; teeth: e^{is Im q} and e^{is tanh(Im q)} have D != 0;
  B4  trace cancellation Tr((Phi o k)(Phi o c)) = Tr(k c) on the grid for a
      family phi; tooth: a non-family phi breaks it;
  B5  end-to-end (2,3)-pair cubic defect: the DIRECT evaluation of
      S_3^{(23)}[Fa] - S_3^{(23)}[a] equals the derived formula
      -(w2 w3/g^2) Tr((Phi o k1) Delta_23), Delta_23 = [Fa_2,Fa_3] - F[a_2,a_3];
      also the pointwise commutation k_23^{(1)}(Fa) = F k_23^{(1)}(a);
  B6  the witness: the defect is nonzero for phi = e^{is Im q} (the recorded
      appH L1374 example; several s, converging under refinement) and for the
      bounded-phase non-lifted phi = e^{is tanh(Im q)}, and is zero for phi = 1
      and for the lifted phi_{alpha,0};
  B7  the additive cocycle L(q1)+L(q2) = L(q3) holds for L = c L_P
      (L_P = 2 ln(|1+q|/|q|)) and fails for teeth L_P + Re q, L_P + |q|,
      L_P + Im q; the single-s multiplicative cocycle tooth for a non-L_P
      generator;
  B8  {c L_P > 0} = {L_P > 0} = {Re q > -1/2} for c > 0.

Injected positive controls (each must fire, i.e. the wrong variant must be
caught): A4a/A4b (two wrong formulas), B2c tooth, B3b/B3b2 teeth, B4b tooth,
B7b teeth, B7c tooth, B6b trivial-case control (phi=1 defect exactly zero),
B6c lifted control (defect zero for the lifted family).

Grid note: the grid is offset so that zeta = 0 and zeta' = 0 are not grid
points; q = -1 (zeta = 0) and q = 0 (zeta' = 0) are exactly the singular
points of the lifted multiplier, and avoiding them keeps every phi evaluated
on the grid finite and the lifted cocycle exact.
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')
import numpy as np
import sympy as sp

NFAIL = 0
def check(name, cond, detail=''):
    global NFAIL
    tag = 'PASS' if cond else 'FAIL'
    if not cond:
        NFAIL += 1
    print('[%s] %s%s' % (tag, name, ('  |  ' + detail) if detail else ''))

# =====================================================================
# Part A: expansion convention (finite-dimensional model)
# =====================================================================
print('=== Part A: kinetic-action expansion convention (finite-dim) ===')
rng = np.random.default_rng(195)
DIM = 5
def herm():
    Z = rng.normal(size=(DIM, DIM)) + 1j * rng.normal(size=(DIM, DIM))
    return (Z + Z.conj().T) / 2
Xb = [herm() for _ in range(4)]
aa = [herm() for _ in range(4)]
w = np.array([1.0, -1.0, 1.0, 1.0])   # w_0=w_1; sign pattern immaterial, w_2 w_3 != 0
g2 = 1.7

def comm(A, B):
    return A @ B - B @ A

def S_kin(Xs):
    tot = 0j
    for mu in range(4):
        for nu in range(4):
            K = comm(Xs[mu], Xs[nu])
            tot += w[mu] * w[nu] * np.trace(K @ K)
    return -tot / (4 * g2)

# 5-point fit of the quartic-in-eps polynomial S(Xbar+eps a)
eps5 = [0.1, -0.2, 0.37, 0.05, 0.61]
vals5 = [S_kin([Xb[m] + e * aa[m] for m in range(4)]) for e in eps5]
coef = np.linalg.solve(np.vander(eps5, 5), np.array(vals5))[::-1]  # [c0..c4]
c0, c1, c2, c3, c4 = coef

Kb = np.array([[comm(Xb[mu], Xb[nu]) for nu in range(4)] for mu in range(4)])
k1 = np.array([[comm(Xb[mu], aa[nu]) + comm(aa[mu], Xb[nu]) for nu in range(4)]
               for mu in range(4)])
k2 = np.array([[comm(aa[mu], aa[nu]) for nu in range(4)] for mu in range(4)])

def W(M):
    s = 0j
    for mu in range(4):
        for nu in range(4):
            s += w[mu] * w[nu] * np.trace(M[mu, nu])
    return s

def prod(P, Q):
    return np.array([[P[mu, nu] @ Q[mu, nu] for nu in range(4)] for mu in range(4)])

T_Kbk2 = W(prod(Kb, k2))
T_k1k1 = W(prod(k1, k1))
T_k1k2 = W(prod(k1, k2))
T_k2k2 = W(prod(k2, k2))

# recorded S_2 formula (appH L1327-1331), evaluated on the same data
S2_rec = 0j
for k in range(4):
    Da = 0j
    for l in range(4):
        Da = Da + w[l] * (comm(Xb[l], comm(Xb[l], aa[k]))
                          - comm(Xb[k], comm(Xb[l], aa[l]))
                          - 2 * comm(comm(Xb[l], Xb[k]), aa[l]))
    S2_rec = S2_rec + w[k] * np.trace(aa[k] @ Da)
S2_rec = S2_rec / (2 * g2)

check('A1 recorded S_2 == eps^2 coefficient',
      abs(S2_rec - c2) < 1e-8 * max(1.0, abs(c2)),
      'recorded %.10f  fitted %.10f  diff %.2e' % (S2_rec.real, c2.real, abs(S2_rec - c2)))
S3_form = -T_k1k2 / (2 * g2)
S4_form = -T_k2k2 / (4 * g2)
check('A2 S_3 = -(1/2g^2) sum w w Tr(k1 k2) == eps^3 coefficient',
      abs(S3_form - c3) < 1e-8 * max(1.0, abs(c3)),
      'formula %.10f  fitted %.10f  diff %.2e' % (S3_form.real, c3.real, abs(S3_form - c3)))
check('A3 S_4 = -(1/4g^2) sum w w Tr(k2 k2) == eps^4 coefficient',
      abs(S4_form - c4) < 1e-8 * max(1.0, abs(c4)),
      'formula %.10f  fitted %.10f  diff %.2e' % (S4_form.real, c4.real, abs(S4_form - c4)))

# A4 positive controls: wrong formulas must mismatch
S2_wrong = -(T_k1k1) / (4 * g2)                      # missing 2Tr(Kbar k2)
S3_wrong = -(2 * T_Kbk2 + T_k1k1) / (4 * g2)         # erroneous order-3 form
check('A4a control: order-2 formula without 2Tr(Kbar k2) mismatches',
      abs(S2_wrong - c2) > 1e-6 * max(1.0, abs(c2)),
      'wrong %.6f vs %.6f' % (S2_wrong.real, c2.real))
check('A4b control: erroneous order-3 form mismatches',
      abs(S3_wrong - c3) > 1e-6 * max(1.0, abs(c3)),
      'wrong %.6f vs %.6f' % (S3_wrong.real, c3.real))

# =====================================================================
# Part B: kernel-level identities on the (zeta,zeta') grid
# =====================================================================
print('')
print('=== Part B: kernel-level grid computations ===')

# --- B1: q-composition (numerical) and the u-substitution (sympy exact) ---
print('--- B1: q-composition ---')
rs = np.random.default_rng(11)
worst = 0.0
for _ in range(2000):
    z = rs.normal() + 1j * rs.normal()
    e = rs.normal() + 1j * rs.normal()
    zp = rs.normal() + 1j * rs.normal()
    if abs(z - e) < 1e-6 or abs(e - zp) < 1e-6 or abs(z - zp) < 1e-6:
        continue
    q1 = e / (z - e)
    q2 = zp / (e - zp)
    q3 = zp / (z - zp)
    q12 = q1 * q2 / (1 + q1 + q2)
    worst = max(worst, abs(q12 - q3))
check('B1 numerical q3 = q1 q2/(1+q1+q2)', worst < 1e-9,
      'max deviation %.2e over 2000 random triples' % worst)

zs, es, zps = sp.symbols('zeta eta zetap')
q1s = es / (zs - es)
q2s = zps / (es - zps)
q3s = zps / (zs - zps)
comp = sp.simplify(q1s * q2s / (1 + q1s + q2s) - q3s)
check('B1 sympy exact composition identity', comp == 0, 'simplify -> %s' % comp)
u1 = q1s / (1 + q1s)
u2 = q2s / (1 + q2s)
u3 = q3s / (1 + q3s)
du = sp.simplify(sp.factor(sp.together(u3 - u1 * u2)))
check('B1 sympy exact u3 = u1 u2 (u = q/(1+q))', du == 0, 'difference -> %s' % du)

# --- grid setup (offset so zeta=0, zeta'=0 are not grid points) ---
def make_grid(n, R, off=0.25):
    xs = np.linspace(-R, R, n, endpoint=False) + off
    Z = (xs[:, None] + 1j * xs[None, :]).ravel()
    return Z, (2 * R / n) ** 2, xs   # points, h^2 per cell, axis values

def make_kernel(Z, rng, R0=1.5, ncomp=3):
    """Hermitian Hilbert-Schmidt kernel a(z,z') = |z-z'|^2 exp(-|z-z'|^2/2)
    f(z) conj(f(z')) exp(-(|z|^2+|z'|^2)/(2 R0^2)), f a sum of Gaussian bumps.
    The |z-z'|^2 factor makes the kernel vanish on the diagonal (q -> infinity),
    and the exp(-|z-z'|^2/2) factor suppresses the near-diagonal region where
    q = z'/(z-z') varies fast."""
    f = np.zeros(len(Z), dtype=complex)
    for _ in range(ncomp):
        c = rng.normal() + 1j * rng.normal()
        m = (rng.normal() + 1j * rng.normal()) * 0.8
        s = 0.4 + 0.3 * rng.random()
        f = f + c * np.exp(-np.abs(Z - m) ** 2 / (2 * s * s))
    dz = Z[:, None] - Z[None, :]
    A = np.abs(dz) ** 2 * np.exp(-np.abs(dz) ** 2 / 2)
    A = A * f[:, None] * np.conj(f)[None, :]
    A = A * np.exp(-(np.abs(Z) ** 2)[:, None] / (2 * R0 * R0))
    A = A * np.exp(-(np.abs(Z) ** 2)[None, :] / (2 * R0 * R0))
    return A

def qmat(Z):
    """Q[i,j] = q(z_i, z_j') = z_j'/(z_i - z_j'); diagonal set to 0 (phi -> 1)."""
    dz = Z[:, None] - Z[None, :]
    m = ~np.isclose(dz, 0)
    denom = np.where(m, dz, 1.0)
    return np.where(m, Z[None, :] / denom, 0.0)

def phi_expImQ(Q, s):
    return np.exp(1j * s * Q.imag)

def phi_tanh(Q, s):
    """Bounded-phase non-lifted family member: e^{is tanh(Im q)}."""
    return np.exp(1j * s * np.tanh(Q.imag))

def phi_lifted(Q, alpha):
    """Lifted multiplier (|1+q|/|q|)^{i alpha}; the grid avoids q=0 and q=-1."""
    with np.errstate(divide='ignore', invalid='ignore'):
        r = np.abs(1 + Q) / np.abs(Q)
        P = np.where((r > 0) & np.isfinite(r), r ** (1j * alpha), 1.0)
    return P

# --- B2: family condition ---
print('--- B2: family condition phi(q) phi(-1-q) = 1 ---')
rs = np.random.default_rng(23)
qs = (rs.normal(size=5000) + 1j * rs.normal(size=5000))
def fam_viol(phi, qs):
    return np.max(np.abs(phi(qs) * phi(-1 - qs) - 1))
v1 = fam_viol(lambda q: phi_expImQ(q, 0.7), qs)
v2 = fam_viol(lambda q: phi_lifted(q, 1.3), qs)
v3 = fam_viol(lambda q: phi_tanh(q, 0.7), qs)
v4 = fam_viol(lambda q: np.exp(1j * 0.7 * q.real), qs)
check('B2a family condition holds for e^{is Im q}', v1 < 1e-12, 'max violation %.2e' % v1)
check('B2b family condition holds for lifted phi_{alpha,0}', v2 < 1e-12, 'max violation %.2e' % v2)
check('B2b2 family condition holds for e^{is tanh(Im q)}', v3 < 1e-12, 'max violation %.2e' % v3)
check('B2c tooth: e^{is Re q} violates the family condition', v4 > 1e-3,
      'max violation %.3f (must be large)' % v4)

# --- B3: cocycle defect ---
print('--- B3: cocycle defect D = phi(q1)phi(q2)-phi(q3) ---')
def cocycle_viol(phi, n=4000, seed=5):
    r = np.random.default_rng(seed)
    q1 = r.normal(size=n) + 1j * r.normal(size=n)
    q2 = r.normal(size=n) + 1j * r.normal(size=n)
    m = np.abs(1 + q1 + q2) > 1e-6
    q1, q2 = q1[m], q2[m]
    q3 = q1 * q2 / (1 + q1 + q2)
    return np.max(np.abs(phi(q1) * phi(q2) - phi(q3)))
d_lift = cocycle_viol(lambda q: phi_lifted(q, 1.3))
d_nonlift = cocycle_viol(lambda q: phi_expImQ(q, 0.7))
d_tanh = cocycle_viol(lambda q: phi_tanh(q, 0.7))
check('B3a lifted family satisfies the cocycle exactly', d_lift < 1e-11,
      'max |D| %.2e' % d_lift)
check('B3b tooth: e^{is Im q} has D != 0', d_nonlift > 1e-3,
      'max |D| %.3f (must be large)' % d_nonlift)
check('B3b2 tooth: e^{is tanh(Im q)} has D != 0', d_tanh > 1e-3,
      'max |D| %.3f (must be large)' % d_tanh)

# --- grid operators ---
def mm(X, Y, h2):
    return (X @ Y) * h2

def cm(X, Y, h2):
    return mm(X, Y, h2) - mm(Y, X, h2)

def tr(X, h2):
    return h2 * np.trace(X)

# --- B4: trace cancellation ---
print('--- B4: trace cancellation Tr((Phi o k)(Phi o c)) = Tr(k c) ---')
Z, h2, _xs = make_grid(14, 3.0)
Q = qmat(Z)
Phi_fam = phi_expImQ(Q, 0.7)
Phi_nonfam = np.exp(1j * 0.7 * Q.real)
rk = make_kernel(Z, np.random.default_rng(31))
rc = make_kernel(Z, np.random.default_rng(37))
def trFC(Phi, k, c):
    return tr(mm(Phi * k, Phi * c, h2), h2)
def trKC(k, c):
    return tr(mm(k, c, h2), h2)
e_fam = abs(trFC(Phi_fam, rk, rc) - trKC(rk, rc))
e_non = abs(trFC(Phi_nonfam, rk, rc) - trKC(rk, rc))
scale = max(abs(trKC(rk, rc)), 1e-300)
check('B4a trace cancellation holds for family phi', e_fam < 1e-9 * scale,
      '|Tr(Fk Fc)-Tr(kc)| = %.2e (scale %.2e)' % (e_fam, scale))
check('B4b tooth: non-family phi breaks the cancellation', e_non > 1e-3 * scale,
      'deviation %.2e (scale %.2e)' % (e_non, scale))

# --- B5/B6: the (2,3)-pair cubic defect ---
print('--- B5/B6: (2,3)-pair cubic defect, direct vs formula, and witness ---')
L_SCALE = 1.0          # ell = 1 (the defect scales linearly in ell)
W23 = 1.0              # w_2 w_3 = +1 (sign immaterial; defect scales by w_2 w_3)
GG = 1.0               # g^2 = 1 (overall scale)

def defect23_full(Z1, Z2, h2, Phi, A2, A3):
    """Direct and formula values of the (2,3)-pair cubic defect on the grid.

    k_23^{(1)}(z,eta) = ell[(z2-e2) a2(z,eta) - (z1-e1) a3(z,eta)]  (multiplication
    adjoints, so k_23^{(1)}(Fa) = F k_23^{(1)}(a) pointwise);
    Delta_23 = [Fa_2,Fa_3] - F[a_2,a_3];
    defect = -(w2 w3/g^2) Tr((Phi o k1) Delta_23).
    """
    DZ1 = np.diag(Z1)
    DZ2 = np.diag(Z2)
    K1 = L_SCALE * ((DZ2 @ A2 - A2 @ DZ2) - (DZ1 @ A3 - A3 @ DZ1))
    FA2 = Phi * A2
    FA3 = Phi * A3
    FK1 = L_SCALE * ((DZ2 @ FA2 - FA2 @ DZ2) - (DZ1 @ FA3 - FA3 @ DZ1))
    Delta = cm(FA2, FA3, h2) - Phi * cm(A2, A3, h2)
    S3_a = -(W23 / GG) * tr(mm(K1, cm(A2, A3, h2), h2), h2)
    S3_Fa = -(W23 / GG) * tr(mm(FK1, cm(FA2, FA3, h2), h2), h2)
    direct = S3_Fa - S3_a
    formula = -(W23 / GG) * tr(mm(Phi * K1, Delta, h2), h2)
    return direct, formula, K1, FK1, Delta

Z, h2, _ = make_grid(14, 3.0)
Q = qmat(Z)
A2 = make_kernel(Z, np.random.default_rng(41))
A3 = make_kernel(Z, np.random.default_rng(43))
Phi_im = phi_expImQ(Q, 0.7)
Phi_lift = phi_lifted(Q, 1.3)
Phi_one = np.ones_like(Q)

direct, formula, K1, FK1, Delta = defect23_full(Z.real, Z.imag, h2, Phi_im, A2, A3)
check('B5a pointwise commutation k_23^{(1)}(Fa) = F k_23^{(1)}(a)',
      np.max(np.abs(FK1 - Phi_im * K1)) < 1e-12,
      'max deviation %.2e' % np.max(np.abs(FK1 - Phi_im * K1)))
rel = abs(direct - formula) / max(abs(direct), 1e-300)
check('B5b direct (2,3)-defect == derived formula', rel < 1e-9,
      'direct %.6e  formula %.6e  rel diff %.2e' % (direct.real, formula.real, rel))

# witness: nonzero for non-lifted, zero for trivial and lifted
wits = []
for s in (0.3, 0.7, 1.3):
    Ph = phi_expImQ(Q, s)
    d, f, _, _, _ = defect23_full(Z.real, Z.imag, h2, Ph, A2, A3)
    wits.append((s, d, f))
d_tanh, _, _, _, _ = defect23_full(Z.real, Z.imag, h2, phi_tanh(Q, 0.9), A2, A3)
d_one, _, _, _, _ = defect23_full(Z.real, Z.imag, h2, Phi_one, A2, A3)
d_lift, _, _, _, _ = defect23_full(Z.real, Z.imag, h2, Phi_lift, A2, A3)
print('    witness defects (n=14, R=3): '
      + '  '.join('s=%.1f: %+.4e' % (s, d.real) for s, d, _ in wits)
      + '  tanh(0.9): %+.4e  phi=1: %.2e  lifted: %.2e'
      % (d_tanh.real, d_one.real, d_lift.real))
check('B6a witness: defect nonzero for e^{is Im q} (all three s)',
      all(abs(d) > 1e-6 for _, d, _ in wits),
      'values %s' % ['%.3e' % d.real for _, d, _ in wits])
check('B6a2 witness: defect nonzero for bounded-phase e^{is tanh(Im q)}',
      abs(d_tanh) > 1e-6, '%.3e' % d_tanh.real)
check('B6b control: defect exactly zero for phi=1', abs(d_one) < 1e-9,
      '|defect| %.2e' % abs(d_one))
check('B6c control: defect zero for lifted phi_{alpha,0}', abs(d_lift) < 1e-9,
      '|defect| %.2e' % abs(d_lift))

# grid-refinement convergence (off-default re-derivation path; kernels fixed
# across n so the underlying continuous integrand is the same)
print('--- B6d grid-refinement convergence ---')
def scan(s, phi_fn, nlist=(12, 16, 20)):
    out = []
    for n in nlist:
        Zn, h2n, _ = make_grid(n, 3.0)
        Qn = qmat(Zn)
        Phn = phi_fn(Qn, s)
        A2n = make_kernel(Zn, np.random.default_rng(41))
        A3n = make_kernel(Zn, np.random.default_rng(43))
        d, f, _, _, _ = defect23_full(Zn.real, Zn.imag, h2n, Phn, A2n, A3n)
        out.append((n, d))
    return out
for s in (0.5, 1.5):
    conv = scan(s, lambda Qx, sx: phi_expImQ(Qx, sx))
    print('    e^{is Im q}, s=%.1f: ' % s
          + '  '.join('n=%d: %+.5f' % (n, d.real) for n, d in conv))
    vals = [abs(d.real) for _, d in conv]
    check('B6d defect converges under refinement (e^{is Im q}, s=%.1f)' % s,
          abs(vals[-1] - vals[-2]) / max(vals[-1], 1e-300) < 0.05,
          'last-two relative change %.2e' % (abs(vals[-1] - vals[-2]) / max(vals[-1], 1e-300)))
conv = scan(0.9, lambda Qx, sx: phi_tanh(Qx, sx))
print('    e^{is tanh(Im q)}, s=0.9: '
      + '  '.join('n=%d: %+.5f' % (n, d.real) for n, d in conv))
vals = [abs(d.real) for _, d in conv]
check('B6d2 defect converges under refinement (tanh, s=0.9)',
      abs(vals[-1] - vals[-2]) / max(vals[-1], 1e-300) < 0.02,
      'last-two relative change %.2e' % (abs(vals[-1] - vals[-2]) / max(vals[-1], 1e-300)))

# --- B7: the additive cocycle and the L proportional to L_P classification ---
print('--- B7: additive cocycle L(q1)+L(q2)=L(q3) ---')
rs = np.random.default_rng(53)
n = 4000
q1 = rs.normal(size=n) + 1j * rs.normal(size=n)
q2 = rs.normal(size=n) + 1j * rs.normal(size=n)
m = np.abs(1 + q1 + q2) > 1e-6
q1, q2 = q1[m], q2[m]
q3 = q1 * q2 / (1 + q1 + q2)
def LP(q):
    return 2 * np.log(np.abs(1 + q) / np.abs(q))
for c in (-2.0, -0.5, 1.0, 3.7):
    L = lambda q, c=c: c * LP(q)
    lam = L(q1) + L(q2) - L(q3)
    check('B7a additive cocycle holds for L = c L_P (c=%.1f)' % c,
          np.max(np.abs(lam)) < 1e-10, 'max |Lambda| %.2e' % np.max(np.abs(lam)))
# teeth
for name, L in (('L_P + Re q', lambda q: LP(q) + q.real),
                ('L_P + |q|', lambda q: LP(q) + np.abs(q)),
                ('L_P + Im q', lambda q: LP(q) + q.imag)):
    lam = L(q1) + L(q2) - L(q3)
    check('B7b tooth: %s fails the additive cocycle' % name,
          np.max(np.abs(lam)) > 1e-3, 'max |Lambda| %.3f' % np.max(np.abs(lam)))
# single-s multiplicative cocycle tooth: e^{is Lambda} = 1 must fail for a
# non-L_P generator at a generic s
lam_tooth = (LP(q1) + q1.real) + (LP(q2) + q2.real) - (LP(q3) + q3.real)
check('B7c tooth: e^{isL} cocycle fails for L = L_P + Re q at s=0.9',
      np.max(np.abs(np.exp(0.9j * lam_tooth) - 1)) > 1e-3,
      'max |e^{isLambda}-1| %.3f' % np.max(np.abs(np.exp(0.9j * lam_tooth) - 1)))

# --- B8: positive-set identity ---
print('--- B8: {c L_P > 0} = {L_P > 0} = {Re q > -1/2} ---')
rs = np.random.default_rng(61)
n = 200000
qq = rs.normal(size=n) + 1j * rs.normal(size=n)
lp = LP(qq)
pos_lp = lp > 0
pos_half = qq.real > -0.5
pos_c = (2.5 * lp) > 0
check('B8a {L_P>0} = {Re q > -1/2}', np.array_equal(pos_lp, pos_half),
      'mismatches %d' % int(np.sum(pos_lp != pos_half)))
check('B8b {c L_P>0} = {L_P>0} for c>0', np.array_equal(pos_c, pos_lp),
      'mismatches %d' % int(np.sum(pos_c != pos_lp)))
neg_c = (-1.3 * lp) > 0
check('B8c {c L_P>0} = {L_P<0} for c<0 (adjoint image)',
      np.array_equal(neg_c, ~pos_lp), 'mismatches %d' % int(np.sum(neg_c != ~pos_lp)))

print('')
if NFAIL == 0:
    print('ALL CHECKS PASS')
else:
    print('%d CHECK(S) FAILED' % NFAIL)
sys.exit(0 if NFAIL == 0 else 1)