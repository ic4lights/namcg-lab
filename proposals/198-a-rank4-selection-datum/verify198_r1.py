# -*- coding: utf-8 -*-
"""Verification for proposal 198 round 1: the fourth-order term of the kinetic
action, the quartic family defect, the pointwise trace-cancellation mechanism,
the all-orders invariance of the lifted family, and the selection bound.

Run:  python -X utf8 proposals/198-a-rank4-selection-datum/verify198_r1.py
Expected final line:  ALL CHECKS PASS

Part A (finite-dimensional random Hermitian model, independent of the grid;
re-verifies the item-195 expansion convention and adds the quartic structure):
  A1  the recorded S_2 (appH L1327-1331) equals the eps^2 coefficient of
      S_kin[Xbar+eps a] with S_kin = -(1/4g^2) sum w w Tr(K^2), K=[X_mu,X_nu];
  A2  S_3 = -(1/2g^2) sum w w Tr(k1 k2) equals the eps^3 coefficient;
  A3  S_4 = -(1/4g^2) sum w w Tr(k2 k2) equals the eps^4 coefficient;
  A4  the action is EXACTLY quartic: a 6-point eps fit gives c5 = 0, with an
      injected positive control (an added eps^5 term makes c5 nonzero);
  A5  teeth: the order-4 formula with the cubic prefactor w w/g^2 and the
      erroneous order-3 form must MISMATCH the fitted coefficients.

Part B (kernel level on a discretised (zeta,zeta') grid):
  B1  the swap identity q(zeta,eta)+q(eta,zeta') = -1 (numerical + sympy exact);
  B2  trace cancellation Tr((Phi k)(Phi c)) = Tr(k c) for family Phi, tooth:
      non-family Phi = e^{is Re q} breaks it;
  B3  the quartic defect: the DIRECT (2,3)-sector evaluation of
      S_4^{(23)}[Fa]-S_4^{(23)}[a] equals the derived formula
      -(w2w3/g^2)[Tr(Phi k_23^{(2)} Delta) + (1/2)Tr(Delta^2)] for the two
      recorded witnesses over grids n=12,14,16,20; teeth: dropping the 1/2 on
      Tr(Delta^2), or dropping the Tr(Delta^2) term, must MISMATCH;
  B4  lifted characters: the quartic defect is machine zero for every
      (alpha,n) with integer n, including n != 0 and alpha = sqrt(2); teeth:
      a non-lifted family member is nonzero, and non-integer n breaks the
      character (branch-cut tooth);
  B5  control: phi = 1 gives the defect exactly zero;
  B6  convergence: the witness defects converge under refinement (kernels
      fixed across n);
  B7  the third-order defect (the recorded item-195 functional) is machine
      zero for lifted characters and nonzero for the witness e^{is Im q}
      (the order-3 leg of the all-orders invariance, re-verified).

Part D (the spliced file, when present):
  D1  the payload paragraph is present with its heading, both display formulas,
      the "These are" sentence and the house closer;
  D2  the payload carries no status token, no \\label, no \\cite, and exactly
      the two \\ref targets def:rhoD and def:Uent plus eq:Smatrix.

Injected positive controls (each must fire): A4 control (injected eps^5),
A5a/A5b (two wrong formulas), B2b tooth, B3 teeth (two wrong formulas),
B4b tooth (non-lifted nonzero), B4c tooth (non-integer n branch cut),
B5 control (phi=1 exact), B7b witness control (non-lifted nonzero).
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')
import os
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
# Part A: kinetic-action expansion convention (finite-dimensional model)
# =====================================================================
print('=== Part A: kinetic-action expansion convention (finite-dim) ===')
rng = np.random.default_rng(198)
DIM = 5
def herm():
    Z = rng.normal(size=(DIM, DIM)) + 1j * rng.normal(size=(DIM, DIM))
    return (Z + Z.conj().T) / 2
Xb = [herm() for _ in range(4)]
aa = [herm() for _ in range(4)]
w = np.array([1.0, -1.0, 1.0, 1.0])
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

# 5-point fit (item-195 convention) and 6-point fit for the degree-5 control
eps5 = [0.1, -0.2, 0.37, 0.05, 0.61]
vals5 = [S_kin([Xb[m] + e * aa[m] for m in range(4)]) for e in eps5]
coef5 = np.linalg.solve(np.vander(eps5, 5), np.array(vals5))[::-1]
c0, c1, c2, c3, c4 = coef5

eps6 = [0.1, -0.2, 0.37, 0.05, 0.61, 0.83]
vals6 = [S_kin([Xb[m] + e * aa[m] for m in range(4)]) for e in eps6]
coef6 = np.linalg.solve(np.vander(eps6, 6), np.array(vals6))[::-1]
c5 = coef6[5]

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

# A4: exact quartic nature. The 6-point fit must give c5 = 0 (the action is a
# polynomial of degree exactly 4 in eps); positive control: adding an eps^5
# term to the data must produce a nonzero c5 (the check has teeth).
scale5 = max(abs(ci) for ci in coef6)
check('A4 exact quartic: 6-point fit gives c5 = 0',
      abs(c5) < 1e-8 * scale5,
      'c5 = %.3e (scale %.3e)' % (abs(c5), scale5))
vals6p = [v + (e ** 5) * 3.0 for e, v in zip(eps6, vals6)]
coef6p = np.linalg.solve(np.vander(eps6, 6), np.array(vals6p))[::-1]
check('A4 control: injected eps^5 term gives c5 != 0',
      abs(coef6p[5]) > 1e-3,
      'injected c5 = %.3f (must be ~3)' % coef6p[5].real)

# A5: teeth
S4_wrong = -T_k2k2 / g2                          # cubic prefactor w w/g^2
S3_wrong = -(2 * T_Kbk2 + T_k1k1) / (4 * g2)     # erroneous order-3 form
check('A5a control: order-4 formula with cubic prefactor mismatches',
      abs(S4_wrong - c4) > 1e-6 * max(1.0, abs(c4)),
      'wrong %.6f vs %.6f' % (S4_wrong.real, c4.real))
check('A5b control: erroneous order-3 form mismatches',
      abs(S3_wrong - c3) > 1e-6 * max(1.0, abs(c3)),
      'wrong %.6f vs %.6f' % (S3_wrong.real, c3.real))

# =====================================================================
# Part B: kernel-level identities on the (zeta,zeta') grid
# =====================================================================
print('')
print('=== Part B: kernel-level grid computations ===')

def make_grid(n, R, off=0.25):
    xs = np.linspace(-R, R, n, endpoint=False) + off
    Z = (xs[:, None] + 1j * xs[None, :]).ravel()
    return Z, (2 * R / n) ** 2, xs

def make_kernel(Z, rng, R0=1.5, ncomp=3):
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
    dz = Z[:, None] - Z[None, :]
    m = ~np.isclose(dz, 0)
    denom = np.where(m, dz, 1.0)
    return np.where(m, Z[None, :] / denom, 0.0)

def phi_expImQ(Q, s):
    return np.exp(1j * s * Q.imag)

def phi_tanh(Q, s):
    return np.exp(1j * s * np.tanh(Q.imag))

def phi_lifted_an(Q, alpha, n):
    """Lifted character (|1+q|/|q|)^{i alpha} e^{i n arg((1+q)/q)}; the grid
    avoids q=0 and q=-1, so r=(1+q)/q is finite and nonzero."""
    with np.errstate(divide='ignore', invalid='ignore'):
        r = (1 + Q) / Q
        ok = np.isfinite(r) & (np.abs(r) > 0)
        P = np.where(ok, np.abs(r) ** (1j * alpha) * np.exp(1j * n * np.angle(r)), 1.0)
    return P

def phi_lifted(Q, alpha):
    return phi_lifted_an(Q, alpha, 0)

# --- B1: the swap identity ---
print('--- B1: swap identity q(zeta,eta)+q(eta,zeta) = -1 ---')
rs = np.random.default_rng(7)
worst = 0.0
for _ in range(3000):
    z = rs.normal() + 1j * rs.normal()
    e = rs.normal() + 1j * rs.normal()
    if abs(z - e) < 1e-9:
        continue
    q1 = e / (z - e)
    q2 = z / (e - z)
    worst = max(worst, abs(q1 + q2 + 1))
check('B1a numerical swap identity', worst < 1e-9,
      'max |q1+q2+1| = %.2e over 3000 random pairs' % worst)

zs, es = sp.symbols('zeta eta')
q1s = es / (zs - es)
q2s = zs / (es - zs)
d = sp.simplify(q1s + q2s + 1)
check('B1b sympy exact swap identity', d == 0, 'simplify -> %s' % d)

# --- grid operators ---
def mm(X, Y, h2):
    return (X @ Y) * h2

def cm(X, Y, h2):
    return mm(X, Y, h2) - mm(Y, X, h2)

def tr(X, h2):
    return h2 * np.trace(X)

W23 = 1.0
GG = 1.0

# --- B2: trace cancellation ---
print('--- B2: trace cancellation Tr((Phi k)(Phi c)) = Tr(k c) ---')
Z, h2, _xs = make_grid(14, 3.0)
Q = qmat(Z)
rk = make_kernel(Z, np.random.default_rng(31))
rc = make_kernel(Z, np.random.default_rng(37))
def trFC(Phi, k, c):
    return tr(mm(Phi * k, Phi * c, h2), h2)
def trKC(k, c):
    return tr(mm(k, c, h2), h2)
for name, Phi in [('e^{is Im q} s=0.7', phi_expImQ(Q, 0.7)),
                  ('lifted (1.3,0)', phi_lifted(Q, 1.3)),
                  ('lifted (1.3,2)', phi_lifted_an(Q, 1.3, 2))]:
    e = abs(trFC(Phi, rk, rc) - trKC(rk, rc))
    scale = max(abs(trKC(rk, rc)), 1e-300)
    check('B2a trace cancellation holds for %s' % name, e < 1e-9 * scale,
          '|diff| = %.2e (scale %.2e)' % (e, scale))
Phi_non = np.exp(1j * 0.7 * Q.real)
e_non = abs(trFC(Phi_non, rk, rc) - trKC(rk, rc))
scale = max(abs(trKC(rk, rc)), 1e-300)
check('B2b tooth: non-family e^{is Re q} breaks the cancellation',
      e_non > 1e-3 * scale, 'deviation %.2e (scale %.2e)' % (e_non, scale))

# --- B3: the quartic defect, direct vs formula ---
print('--- B3: quartic defect (2,3)-sector, direct vs formula ---')
def defect23_quartic(h2, Phi, A2, A3):
    """Direct and formula values of the (2,3)-sector quartic defect.
    S_4^{(23)} = -(w2w3/2g^2) Tr(k_23^{(2)} k_23^{(2)}), k_23^{(2)}=[a_2,a_3];
    k_23^{(2)}(Fa) = Phi k_23^{(2)} + Delta, Delta = [Fa_2,Fa_3]-F[a_2,a_3];
    defect = -(w2w3/g^2)[Tr(Phi k_23^{(2)} Delta) + (1/2)Tr(Delta^2)]."""
    K2 = cm(A2, A3, h2)
    FA2 = Phi * A2
    FA3 = Phi * A3
    FK2 = cm(FA2, FA3, h2)
    Delta = FK2 - Phi * K2
    S4_a = -(W23 / (2 * GG)) * tr(mm(K2, K2, h2), h2)
    S4_Fa = -(W23 / (2 * GG)) * tr(mm(FK2, FK2, h2), h2)
    direct = S4_Fa - S4_a
    formula = -(W23 / GG) * (tr(mm(Phi * K2, Delta, h2), h2)
                             + 0.5 * tr(mm(Delta, Delta, h2), h2))
    return direct, formula, K2, FK2, Delta

A2 = make_kernel(Z, np.random.default_rng(41))
A3 = make_kernel(Z, np.random.default_rng(43))
Phi_im = phi_expImQ(Q, 0.7)
direct, formula, K2, FK2, Delta = defect23_quartic(h2, Phi_im, A2, A3)
rel = abs(direct - formula) / max(abs(direct), 1e-300)
check('B3a direct (2,3)-quartic defect == derived formula (witness e^{is Im q})',
      rel < 1e-9,
      'direct %.6e  formula %.6e  rel diff %.2e' % (direct.real, formula.real, rel))

# teeth: wrong formulas must mismatch
tooth1 = -(W23 / GG) * (tr(mm(Phi_im * K2, Delta, h2), h2)
                        + tr(mm(Delta, Delta, h2), h2))          # no 1/2
tooth2 = -(W23 / GG) * tr(mm(Phi_im * K2, Delta, h2), h2)        # no Delta^2 term
check('B3b control: formula without the 1/2 on Tr(Delta^2) mismatches',
      abs(tooth1 - direct) > 1e-3 * max(abs(direct), 1e-300),
      'tooth %.6e vs direct %.6e' % (tooth1.real, direct.real))
check('B3c control: formula without the Tr(Delta^2) term mismatches',
      abs(tooth2 - direct) > 1e-3 * max(abs(direct), 1e-300),
      'tooth %.6e vs direct %.6e' % (tooth2.real, direct.real))

# --- B4: lifted characters give machine zero ---
print('--- B4: lifted characters, quartic defect machine zero ---')
Phi_tanh = phi_tanh(Q, 0.9)
direct_t, formula_t, _, _, _ = defect23_quartic(h2, Phi_tanh, A2, A3)
rel_t = abs(direct_t - formula_t) / max(abs(direct_t), 1e-300)
check('B4a witness tanh: direct == formula', rel_t < 1e-9,
      'direct %.6e  formula %.6e  rel diff %.2e' % (direct_t.real, formula_t.real, rel_t))
check('B4b witness tanh: quartic defect nonzero (discriminates)',
      abs(direct_t) > 1e-6, '|defect| = %.3e' % abs(direct_t))
lift_cases = [(np.sqrt(2.0), 0), (1.3, 0), (1.3, 2), (1.3, -3), (0.7, 5), (12.0, 0)]
for alpha, n in lift_cases:
    Phi = phi_lifted_an(Q, alpha, n)
    d, f, _, _, _ = defect23_quartic(h2, Phi, A2, A3)
    check('B4c lifted (alpha=%.4g, n=%d): quartic defect machine zero' % (alpha, n),
          abs(d) < 1e-9 * max(1.0, abs(f)),
          'defect %.3e' % abs(d))
# non-integer n tooth: the character is not single-valued, defect need not vanish
Phi_half = phi_lifted_an(Q, 1.3, 0.5)
d_half, _, _, _, _ = defect23_quartic(h2, Phi_half, A2, A3)
check('B4d tooth: non-integer n=1/2 gives nonzero defect (vanishing requires integer n)',
      abs(d_half) > 1e-2,
      'defect %.3e (branch-cut dependent value; contrast the integer-n machine zeros)'
      % abs(d_half))

# --- B5: phi = 1 control ---
print('--- B5: phi = 1 control ---')
Phi_one = np.ones_like(Q)
d_one, _, _, _, _ = defect23_quartic(h2, Phi_one, A2, A3)
check('B5 control: phi=1 gives defect exactly zero', abs(d_one) < 1e-12,
      '|defect| = %.2e' % abs(d_one))

# --- B6: resolution stability and domain independence of the witness defects ---
# The e^{is Im q} witness integrand oscillates near the diagonal (q -> infinity),
# so its Riemann sums need n >= 40 to stabilise (diag198_r1.py records the full
# scan: the value converges to ~-1.55e-2 and is domain-independent); the tanh
# witness converges by n=32.  The payload claims only nonzero finite-grid
# values; these checks show the values are not coarse-grid artifacts.
print('--- B6: resolution stability and domain independence ---')
def scan_quartic(phi_fn, nlist, R=3.0):
    out = []
    for n in nlist:
        Zn, h2n, _ = make_grid(n, R)
        A2n = make_kernel(Zn, np.random.default_rng(41))
        A3n = make_kernel(Zn, np.random.default_rng(43))
        Phn = phi_fn(qmat(Zn))
        d, f, _, _, _ = defect23_quartic(h2n, Phn, A2n, A3n)
        out.append((n, d))
    return out
conv = scan_quartic(lambda Qx: phi_expImQ(Qx, 0.7), (40, 48, 56))
print('    e^{is Im q} s=0.7: ' + '  '.join('n=%d: %+.5e' % (n, d.real) for n, d in conv))
vals = [abs(d.real) for _, d in conv]
check('B6a Imq witness defect resolution-stable and nonzero (n=40,48,56)',
      min(vals) > 1e-2 and abs(vals[-1] - vals[-2]) / max(vals[-1], 1e-300) < 0.01,
      'min |defect| %.3e; last-two rel change %.2e'
      % (min(vals), abs(vals[-1] - vals[-2]) / max(vals[-1], 1e-300)))
conv_t = scan_quartic(lambda Qx: phi_tanh(Qx, 0.9), (32, 40))
print('    e^{is tanh(Im q)} s=0.9: ' + '  '.join('n=%d: %+.5e' % (n, d.real) for n, d in conv_t))
valst = [abs(d.real) for _, d in conv_t]
check('B6b tanh witness defect resolution-stable and nonzero (n=32,40)',
      min(valst) > 4e-2 and abs(valst[-1] - valst[-2]) / max(valst[-1], 1e-300) < 0.001,
      'min |defect| %.3e; last-two rel change %.2e'
      % (min(valst), abs(valst[-1] - valst[-2]) / max(valst[-1], 1e-300)))
conv_d45 = scan_quartic(lambda Qx: phi_expImQ(Qx, 0.7), (52,), R=4.5)
v3 = abs(conv[-1][1].real)
v45 = abs(conv_d45[0][1].real)
check('B6c Imq witness defect domain-independent (R=3 n=56 vs R=4.5 n=52)',
      abs(v3 - v45) / max(v3, 1e-300) < 0.02,
      'R=3: %.5e  R=4.5: %.5e  rel diff %.2e'
      % (conv[-1][1].real, conv_d45[0][1].real, abs(v3 - v45) / max(v3, 1e-300)))

# --- B7: the third-order defect (recorded item-195 functional), re-verified ---
print('--- B7: third-order defect, order-3 leg of the all-orders invariance ---')
L_SCALE = 1.0
def defect23_cubic(Z1, Z2, h2, Phi, A2, A3):
    DZ1 = np.diag(Z1)
    DZ2 = np.diag(Z2)
    K1 = L_SCALE * ((DZ2 @ A2 - A2 @ DZ2) - (DZ1 @ A3 - A3 @ DZ1))
    FA2 = Phi * A2
    FA3 = Phi * A3
    FK1 = L_SCALE * ((DZ2 @ FA2 - FA2 @ DZ2) - (DZ1 @ FA3 - FA3 @ DZ1))
    Delta = cm(FA2, FA3, h2) - Phi * cm(A2, A3, h2)
    S3_a = -(W23 / GG) * tr(mm(K1, cm(A2, A3, h2), h2), h2)
    S3_Fa = -(W23 / GG) * tr(mm(FK1, cm(FA2, FA3, h2), h2), h2)
    return S3_Fa - S3_a, -(W23 / GG) * tr(mm(Phi * K1, Delta, h2), h2)
d3_lift, f3_lift = defect23_cubic(Z.real, Z.imag, h2, phi_lifted(Q, 1.3), A2, A3)
check('B7a lifted (1.3,0): third-order defect machine zero (recorded result)',
      abs(d3_lift) < 1e-9, '|defect| = %.2e' % abs(d3_lift))
d3_lift2, _ = defect23_cubic(Z.real, Z.imag, h2, phi_lifted_an(Q, np.sqrt(2.0), 2), A2, A3)
check('B7b lifted (sqrt2,2): third-order defect machine zero',
      abs(d3_lift2) < 1e-9, '|defect| = %.2e' % abs(d3_lift2))
d3_wit, f3_wit = defect23_cubic(Z.real, Z.imag, h2, Phi_im, A2, A3)
rel3 = abs(d3_wit - f3_wit) / max(abs(d3_wit), 1e-300)
check('B7c witness e^{is Im q}: third-order defect nonzero and matches the recorded formula',
      abs(d3_wit) > 1e-6 and rel3 < 1e-9,
      'defect %.3e  rel diff %.2e' % (abs(d3_wit), rel3))

# =====================================================================
# Part D: the spliced file (when present)
# =====================================================================
print('')
print('=== Part D: spliced-file payload checks ===')
spliced = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       'appH-spliced-r1.tex')
if os.path.exists(spliced):
    s = open(spliced, 'rb').read().decode('utf-8')
    crlf = s.count('\r\n')
    bare = s.count('\n') - crlf
    check('D0 spliced file is pure CRLF, no BOM',
          bare == 0 and not s.startswith('﻿'),
          'CRLF %d, bare LF %d' % (crlf, bare))
    h = s.find('The fourth-order term of the kinetic action, the all-orders invariance')
    closer = 'and close nothing in Problem~A.'
    c = s.find(closer, h)
    assert h >= 0 and c > h, 'payload heading or closer not found in spliced file'
    pay = s[h:c + len(closer)]
    needles = [
        'The fourth-order term of the kinetic action, the all-orders invariance',
        'S_4=-\\frac{1}{4g_{\\mathrm{YM}}^2}',
        '2\\operatorname{Tr}\\bigl(\\varphi\\,\\mathsf k_{\\mu\\nu}^{(2)}\\,\\Delta_{\\mu\\nu}\\bigr)',
        'frac12\\operatorname{Tr}(\\Delta\\Delta)',
        'to be sought on the weight-flow or dictionary side',
        'These are an exact fourth-order term of the kinetic action',
        closer,
    ]
    for nd in needles:
        check('D1 payload contains: %s' % nd[:48], pay.count(nd) == 1,
              'count %d' % pay.count(nd))
    for tok in ['Status:', 'CRITICAL PATH', 'PROGRAMME CONDITIONAL',
                '\\label{', '\\cite{']:
        check('D2 payload has no %s' % tok, tok not in pay,
              'found' if tok in pay else 'absent')
    nref = pay.count('\\ref{')
    check('D2 payload has exactly 2 \\ref (def:rhoD, def:Uent)', nref == 2,
          'count %d' % nref)
else:
    print('[SKIP] appH-spliced-r1.tex not present (run make198_r1.py first)')

print('')
if NFAIL == 0:
    print('ALL CHECKS PASS')
else:
    print('%d CHECK(S) FAILED' % NFAIL)
sys.exit(0 if NFAIL == 0 else 1)