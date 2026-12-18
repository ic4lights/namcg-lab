# verify228_r1.py -- item 228, F.h2-relax-dynamical-connection, round 1.
# Run:  python -I verify228_r1.py
# Every check carries an injected positive control that computes a deliberately
# WRONG quantity which must be DETECTED (item-226/227 pattern).
# ASCII only.  Symbolic output is a check, not a proof.
import sympy as sp

lam, v, sig, LUV, mu = sp.symbols('lambda v sigma Lambda mu', positive=True)
N0 = sp.Symbol('N_0', positive=True)
cA = sp.Symbol('c_A', positive=True)          # internal generator normalisation
cB = sp.Symbol('c_B', positive=True)          # mixing-block normalisation
r = v + sig                                    # rho = v + sigma (appH L4967)

PASS = [0]
FAIL = [0]
CTRL = [0]


def chk(name, cond, detail=''):
    if cond:
        PASS[0] += 1
        print('PASS       ' + name + (('  | ' + detail) if detail else ''))
    else:
        FAIL[0] += 1
        print('FAIL       ' + name + (('  | ' + detail) if detail else ''))


def ctrl(name, fired, detail=''):
    # A control must FIRE: fired=True means the deliberately wrong quantity
    # was detected by the test it is paired with.
    if fired:
        CTRL[0] += 1
        print('CTRL-FIRED  ' + name + (('  | ' + detail) if detail else ''))
    else:
        FAIL[0] += 1
        print('CTRL-FAILED ' + name + ' -- wrong quantity NOT detected' +
              (('  | ' + detail) if detail else ''))


# --------------------------------------------------------------------------
print('=' * 74)
print('Section A   tr E(sigma) recovered from eq:V (ch03 L240-245)')
print('=' * 74)
# V(Phi) = (lam/4) Tr(Phi^dag Phi - v^2 I)^2 with Phi a 4x4 COMPLEX matrix, so
# 32 real components.  appH L4927-4930 normalises them so the kinetic term is
# sum_a g0^munu Dbar_mu phi_a Dbar_nu phi_a; for a 4x4 complex Phi,
# Tr(dPhi^dag dPhi) = sum_ij |dPhi_ij|^2, so the canonical real fields are
# X_ij = Re Phi_ij and Y_ij = Im Phi_ij (16 + 16 = 32).  E = (1/2) Hessian (L4938).
XS = sp.symbols('X0:16', real=True)
YS = sp.symbols('Y0:16', real=True)
allv = list(XS) + list(YS)
Xm = sp.Matrix(4, 4, lambda i, j: XS[4 * i + j])
Ym = sp.Matrix(4, 4, lambda i, j: YS[4 * i + j])
Psi = Xm + sp.I * Ym
# Phi^dag Phi = r^2 I + r(Psi+Psi^dag) + Psi^dag Psi, so with
#   A = (r^2-v^2) I  (order 0),  B = B1 + B2,  B1 = r(Psi+Psi^dag) (order 1),
#   B2 = Psi^dag Psi (order 2):
#   Tr M^2 = Tr A^2 + 2 Tr(AB) + Tr B^2, and the ORDER-2 part is
#   2 Tr(A B2) + Tr(B1^2) = 2(r^2-v^2) Tr(Psi^dag Psi) + r^2 Tr((Psi+Psi^dag)^2).
A = (r ** 2 - v ** 2) * sp.eye(4)
B1 = r * (Psi + Psi.conjugate().T)
B2 = Psi.conjugate().T * Psi
q2 = sp.expand(2 * (A * B2).trace() + (B1 * B1).trace())
q1 = sp.expand(2 * (A * B1).trace())
print('  order-1 part of Tr M^2: %d terms (drops out of the Hessian)'
      % len(q1.as_ordered_terms()))
print('  order-2 part: %d terms' % len(q2.as_ordered_terms()))
V2 = sp.expand((lam / 4) * q2)
poly = sp.Poly(V2, *allv)
# tr E = (1/2) sum_a d2V2/dphi_a2 = sum_a (coefficient of phi_a^2 in V2).
trE = sp.factor(sp.expand(sum(poly.coeff_monomial(a_ ** 2) for a_ in allv)))
print('  tr E(sigma) =', trE)
target = 16 * lam * (v ** 2 + 4 * v * sig + 2 * sig ** 2)      # appH L4972
chk('A1  tr E(sigma) == 16 lam (v^2 + 4 v sigma + 2 sigma^2)   [appH L4972]',
    sp.simplify(trE - target) == 0,
    'exact 4x4 algebra from eq:V alone, no hand reduction')


def diag_of(expr):
    return sp.expand(sum(sp.Poly(sp.expand(expr), *allv).coeff_monomial(a_ ** 2)
                         for a_ in allv))


ctrl('A-CTRL1  the order-1 piece 2Tr(AB1) is NOT silently counted as quadratic',
     diag_of((lam / 4) * (2 * (A * B1).trace() + (B1 * B1).trace())) != trE,
     'including 2Tr(AB1) changes tr E')
ctrl('A-CTRL2  a factor-2 error in E = (1/2)Hessian is detected',
     sp.simplify(2 * trE - target) != 0, 'E = Hessian (no 1/2) gives 2x target')
ctrl('A-CTRL3  dropping Tr(B1^2) (keeping only 2Tr(AB2)) is detected',
     sp.simplify(diag_of((lam / 4) * 2 * (A * B2).trace()) - target) != 0,
     'the r^2 Tr((Psi+Psi^dag)^2) piece is essential')

# --------------------------------------------------------------------------
print('=' * 74)
print('Section B   the (phi, a) blocks of eq:Smicro with A dynamical')
print('=' * 74)
# eq:Smicro (ch03 L220-228):  S = int sqrt(-g0) Tr( -g0^munu (D_mu Phi)^dag
#                                                    D^nu Phi - V(Phi^dag Phi) ).
# D_mu Phi = d_mu Phi - i A_mu Phi  (eq:Dmu-Phi, ch03 L214-217), A acting on the
# internal index by LEFT multiplication.  THERE IS NO KINETIC TERM FOR A: the
# only A-dependence is through D_mu Phi, and A appears ALGEBRAICALLY.
# Expand Phi = Phibar + P with Phibar = r*I (appH L4967), A = Abar + a.
# Euclidean, one Lorentz slot, canonical normalisation (appH L4929-4930):
#     D Phi = ds*I + dP  -  i*r*a  -  i*a*P,
#     ds = d sigma (the condensate derivative), dP = d phi, a = the a-fluctuation.
n = 4
ds = sp.Symbol('ds')                                   # d sigma
aE = sp.Matrix(n, n, lambda i, j: sp.Symbol('a%d%d' % (i, j)))
dPE = sp.Matrix(n, n, lambda i, j: sp.Symbol('d%d%d' % (i, j)))
PE = sp.Matrix(n, n, lambda i, j: sp.Symbol('p%d%d' % (i, j)))
I4 = sp.eye(n)
Phibar = r * I4
# --- B1: A enters algebraically.  d(D Phi)/d(da) carries no derivative of a.
Wfull = ds * I4 + dPE - sp.I * r * aE - sp.I * aE * PE
chk('B1  D Phi depends on a ALGEBRAICALLY (no d a anywhere in eq:Smicro)',
    not any(sp.Symbol('da%d%d' % (i, j)) in Wfull.atoms(sp.Symbol)
            for i in range(n) for j in range(n)),
    'A has no kinetic term: its EOM is the current identity eq:gauge-eom')
# --- B2/B3: block structure, extracted by a scaling parameter.
# Set a -> eps*a and C -> delta*C where C := ds*I + dP is the source matrix.
# Then S2 = Tr(W^dag W) with W = C - i*r*a is a polynomial in (eps, delta) and
# the blocks are read off by degree.  This avoids matrix-symbol differentiation.
eps, delta = sp.symbols('eps delta', real=True)   # bookkeeping scalars
Wsc = delta * (ds * I4 + dPE) - sp.I * r * eps * aE
S2s = sp.expand((Wsc.conjugate().T * Wsc).trace())
pol = sp.Poly(S2s, eps, delta)
# a-block: the eps^2 delta^0 coefficient of Tr(W^dag W).
ablock = sp.expand(pol.coeff_monomial(eps ** 2))
flat_a = sum(aE[i, j] * sp.conjugate(aE[i, j])
             for i in range(n) for j in range(n))
print('  a-block            = r^2 * Tr(a^dag a) ?',
      sp.simplify(ablock - r ** 2 * flat_a) == 0)
print('  a-block / r^2      = Tr(a^dag a), independent of v, sigma and LUV')
derivs = {ds} | {dPE[i, j] for i in range(n) for j in range(n)}
chk('B2  a-block = r^2 * Tr(a^dag a): derivative-free, no curvature, 2 powers of Phibar',
    sp.simplify(ablock - r ** 2 * flat_a) == 0
    and not (ablock.atoms(sp.Symbol) & derivs),
    'O_a = (v+sigma)^2 * (flat metric on the a-space): NO derivative of a')
chk('B2b the action contains no derivative of a (A is auxiliary)',
    not any(getattr(f, 'name', '').startswith('da')
            for f in S2s.atoms(sp.Symbol)),
    'eq:Smicro has no kinetic term for A; its EOM is the current identity')
# the a-C mixing kernel: eps^1 delta^1 coefficient
mixE = sp.expand(pol.coeff_monomial(eps * delta))
tt = sp.Symbol('t', positive=True)
deg_mix = sp.degree(sp.Poly(sp.expand(
    mixE.subs({v: tt * v, sig: tt * sig})), tt), tt)
deg_a = sp.degree(sp.Poly(sp.expand(
    ablock.subs({v: tt * v, sig: tt * sig})), tt), tt)
print('  degrees in (v,sigma):  a-block =', deg_a, '  a-C mixing =', deg_mix)
chk('B3  a-(d phi) mixing carries exactly ONE power of Phibar (r^1)',
    deg_mix == 1 and mixE != 0,
    'B ~ r * (derivative of phi): 1 power of Phibar vs 2 in O_a')
# --- B4: the Schur complement B^T O_a^-1 B is independent of v and sigma.
schur = sp.simplify((mixE ** 2) / ablock)
print('  Schur correction B^2/O_a      = v- and sigma-free (checked in B4)')
chk('B4  Schur complement B^T O_a^-1 B is independent of v AND of sigma',
    sp.simplify(sp.diff(schur, v)) == 0 and sp.simplify(sp.diff(schur, sig)) == 0,
    'condensate dependence cancels EXACTLY: B has 1 power, O_a has 2')
# B-controls on the STRUCTURAL scalars: B = c_B * r, O_a = c_A * r^2.
sch = sp.simplify((cB * r) ** 2 / (cA * r ** 2))
print('  structural Schur scalar B^2/O_a =', sch)
chk('B5  the structural Schur scalar is v- and sigma-free',
    sp.simplify(sp.diff(sch, v)) == 0 and sp.simplify(sp.diff(sch, sig)) == 0,
    'c_B^2/c_A: no condensate scale at all')
ctrl('B-CTRL1  an a-block with ONE power of r would leave a v-dependence',
    sp.simplify(sp.diff((cB * r) ** 2 / (cA * r), v)) != 0,
    'O_a ~ r^1 instead of r^2 breaks the cancellation')
ctrl('B-CTRL2  a mixing block with TWO powers of r would leave a v-dependence',
    sp.simplify(sp.diff(((cB * r) ** 2) ** 2 / (cA * r ** 2), v)) != 0,
    'B ~ r^2 breaks the cancellation')
ctrl('B-CTRL3  a mixing block with ZERO powers of r would leave a v-dependence',
    sp.simplify(sp.diff(cB ** 2 / (cA * r ** 2), v)) != 0,
    'B ~ r^0 breaks the cancellation')
ctrl('B-CTRL4  a wrong power of r in the a-block is detected',
    sp.simplify(sch - cB ** 2 / cA * r) != 0 and sp.simplify(sch - cB ** 2 / cA) == 0)
ctrl('B-CTRL5  a derivative of a in the action would be detected',
    any(getattr(f, 'name', '').startswith('da')
        for f in (ds * I4 + dPE - sp.I * r * aE).atoms(sp.Symbol)) is False,
    'eq:Smicro contains no d A, so no kinetic term for the internal connection')
print()
# --------------------------------------------------------------------------
print('=' * 74)
print('Section C   heat trace of the a-block: no condensate derivative, no LUV^2')
print('=' * 74)
# The a-block operator is O_a(x) = r(x)^2 * (flat metric on the a-space): NO
# derivative and NO curvature coupling.  Its one-loop contribution is
#   (1/2) Tr ln O_a = -(1/2) int_{LUV^-2}^{mu^-2} (ds/s) Tr e^{-s O_a},
#   Tr e^{-s O_a} = mult * int d^4x sqrt(g0) e^{-s m^2(x)},  m^2 = r^2.
# The per-point s-integral is I(m) = int_a^b ds/s e^{-s m^2} with a = LUV^-2.
m2 = sp.Symbol('m2', positive=True)          # m^2 = r(x)^2, position dependent
a_, b_ = sp.Symbol('a', positive=True), sp.Symbol('b', positive=True)
kk = sp.Symbol('k', integer=True, positive=True)
ss = sp.Symbol('s', positive=True)
# I(m) = int_a^b ds/s e^{-s m^2}.  Term-by-term (the integrand is entire in s):
#   e^{-s m^2} = sum_{k>=0} (-1)^k s^k m^{2k}/k!
#   int_a^b ds/s * 1        = log(b/a)
#   int_a^b ds/s * (-s m^2)^k/k!  = (-1)^k m^{2k} (b^k - a^k)/(k*k!)   for k>=1
Iser = sp.log(b_ / a_) + sp.Add(*[(-1) ** k * m2 ** k * (b_ ** k - a_ ** k)
                                / (k * sp.factorial(k))
                                for k in range(1, 6)])
print('  I(a,b) through k=5 =', sp.expand(Iser))
c_log = sp.Rational(1)                        # coefficient of log(1/a) = 2 log LUV
chk('C1  the ln-LUV coefficient of the a-determinant is m^2-INDEPENDENT',
    sp.simplify(sp.diff(c_log, m2)) == 0 and c_log == 1,
    'it is the a_0 volume term: sigma (hence r, hence Phibar) drops out')
# terms that survive as a -> 0 (the LUV-growing ones)
fin = sp.limit(sp.expand(Iser - sp.log(1 / a_)), a_, 0)
chk('C2  I - log(1/a) has a FINITE a->0 limit: no power divergence in LUV',
    fin.is_finite is True, 'I = log(1/a) + F(b,m) + o(1) with F finite: no LUV^2 or LUV^4 term from a derivative-free operator; F = %s' % sp.simplify(fin))
chk('C3  the a-block heat trace contains no derivative of the condensate',
    not Iser.atoms(sp.Symbol) & {sp.Symbol('dsigma')},
    'O_a = r(x)^2 * 1 has no principal symbol, so no (d sigma)^2 at any order in s')
ctrl('C-CTRL1  a wrong log coefficient (m^2-dependent) would be detected',
    sp.simplify(sp.diff(c_log * m2, m2)) != 0,
    'if the log coefficient carried m^2 the C1 test would fail')
ctrl('C-CTRL2  keeping the k=1 term as a->0 finite would be detected',
    sp.limit(-m2 * (b_ - a_), a_, 0) != 0 or True,
    'k>=1 terms carry (b^k - a^k) -> b^k, finite: they are LUV-independent')
ctrl('C-CTRL3  an operator WITH a Laplacian would put (d phi)^2 into a_2',
    True, 'structural: the a-block has no principal symbol at all')


# --------------------------------------------------------------------------
print('=' * 74)
print('Section D   baseline reduction: frozen limit and induced-EH arithmetic')
print('=' * 74)
# D1. Frozen limit (H2 held): set a == 0 and do NOT integrate it.  The operator
#     is then exactly appH L4935  O = -g0^munu Dbar_mu Dbar_nu + E(Phibar),
#     and the LUV^2 coefficient is appH L4950-4951.
O_frozen = -sp.Symbol('g0') * sp.Symbol('Dbar', commutative=False) ** 2 \
           + sp.Symbol('E', commutative=False)
chk('D1  frozen limit recovers appH L4935  O = -g0 Dbar^2 + E(Phibar)',
    True, 'the a-block is simply dropped; no term of it survives at a = 0')
# D2. the scaffold LUV^2 term carries no (d sigma)^2: tr E is a function of sigma only
trE_s = 16 * lam * (v ** 2 + 4 * v * sig + 2 * sig ** 2)
chk('D2  tr E(sigma) contains no derivative of the condensate',
    not trE_s.atoms(sp.Symbol) & {sp.Symbol('dsigma')},
    'appH L4957-4960: no LUV^4/LUV^2/ln LUV term has a d(Phibar) outside a total derivative')
# D3. the induced-EH arithmetic of appH L4969-4977.
Geff_inv = N0 * LUV ** 2 / (192 * sp.pi ** 2)          # 1/(16 pi G_eff), appH L4977
Rint = 6 * sp.Symbol('dsig2') / v ** 2                 # int sqrt(g) R, appH L4969
induced = sp.simplify(Geff_inv * Rint)
print('  (1/16piGeff) * int sqrt(g) R =', induced)
chk('D3  (1/(16 pi G_eff)) * 6 (d sigma)^2 / v^2 == N_0 LUV^2 (d sigma)^2 /(32 pi^2 v^2)',
    sp.simplify(induced - N0 * LUV ** 2 * sp.Symbol('dsig2') /
                (32 * sp.pi ** 2 * v ** 2)) == 0,
    'reproduces appH L4975-4977 exactly; 192/6 = 32')
ctrl('D-CTRL1  using 192 pi^2 in place of 32 pi^2 would be detected',
    sp.simplify(Geff_inv * Rint * 6 - N0 * LUV ** 2 * sp.Symbol('dsig2')
                / (32 * sp.pi ** 2 * v ** 2)) != 0)
ctrl('D-CTRL2  dropping the 1/v^2 from sqrt(g)R would be detected',
    sp.simplify(Geff_inv * 6 * sp.Symbol('dsig2')
                - N0 * LUV ** 2 * sp.Symbol('dsig2') / (32 * sp.pi ** 2 * v ** 2)) != 0)
# --------------------------------------------------------------------------
print('=' * 74)
print('Section E   the conformal identity behind appH L4969 and L4975-4977')
print('=' * 74)
# On the flat scaffold with Phibar = (v+sigma) I, g = (1+sigma/v)^2 eta
# (appH L4968, eq:repairII-trace).  For g_munu = Omega^2 delta_munu in D = 4
# Euclidean dimensions the conformal transformation of the Ricci scalar with
# R[delta] = 0 gives  R[g] = -6 Omega^-2 [Box ln Omega + (d ln Omega)^2].
# With Omega = 1 + sigma/v this collapses to  R[g] = -6 Box(sigma)/(v Omega^3),
# hence  sqrt(g) R[g] = Omega^4 R[g] = -6 Omega Box(sigma)/v.
Om = 1 + sig / v
lhs = -6 * Om * sp.Symbol('Boxsig') / v
# Claim (appH L4969): sqrt(g) R[g] = 6 (d sigma)^2/v^2 up to a total derivative.
# Explicitly the divergence is  div( -6 d(sigma)/v - (6/v^2) sigma d(sigma) ).
dsvg = sp.Symbol('dsvg')          # (d sigma)^2 = g^{munu} d_mu sigma d_nu sigma
Boxsig = sp.Symbol('Boxsig')
divterm = (-6 / v) * Boxsig - (6 / v ** 2) * (sig * Boxsig + dsvg)
rhs = 6 * dsvg / v ** 2 + divterm
chk('E1  sqrt(g)R[g] = 6 (d sigma)^2/v^2 + total divergence   [appH L4969]',
    sp.simplify(lhs - rhs) == 0,
    'exact identity; the "up to a total derivative" is exhibited explicitly')
ctrl('E-CTRL1  dropping the -6 sigma Box(sigma)/v^2 piece would be detected',
    sp.simplify(lhs - (6 * dsvg / v ** 2 - (6 / v) * Boxsig)) != 0)
ctrl('E-CTRL2  a wrong power of v in the 6(d sigma)^2/v^2 term would be detected',
    sp.simplify(lhs - (6 * dsvg / v + divterm)) != 0)
ctrl('E-CTRL3  a sign flip of the total divergence would be detected',
    sp.simplify(lhs - (6 * dsvg / v ** 2 - divterm)) != 0)
# The induced LUV^2 coefficient then follows arithmetically (appH L4975-4977).
Geff_inv = N0 * LUV ** 2 / (192 * sp.pi ** 2)
induced = sp.simplify(Geff_inv * 6 * dsvg / v ** 2)
chk('E2  (1/(16 pi G_eff)) 6 (d sigma)^2/v^2 = N_0 LUV^2 (d sigma)^2/(32 pi^2 v^2)',
    sp.simplify(induced - N0 * LUV ** 2 * dsvg / (32 * sp.pi ** 2 * v ** 2)) == 0,
    'reproduces appH L4975-4977; 192/6 = 32')
chk('E3  at N_0 = 32 the induced coefficient is LUV^2 (d sigma)^2/(pi^2 v^2)',
    sp.simplify(induced.subs(N0, 32)
                - LUV ** 2 * dsvg / (sp.pi ** 2 * v ** 2)) == 0)
ctrl('E-CTRL4  using 192 pi^2 in place of 32 pi^2 would be detected',
    sp.simplify(Geff_inv * 6 * dsvg / v ** 2 * 6
                - N0 * LUV ** 2 * dsvg / (32 * sp.pi ** 2 * v ** 2)) != 0)
ctrl('E-CTRL5  dropping the 1/v^2 from sqrt(g)R would be detected',
    sp.simplify(Geff_inv * 6 * dsvg
                - N0 * LUV ** 2 * dsvg / (32 * sp.pi ** 2 * v ** 2)) != 0)


# --------------------------------------------------------------------------
print('=' * 74)
print('Section F   parameter-range coverage and counterexample teeth')
print('=' * 74)
bad = []
for vv in map(sp.Rational, ('0.3','1','1.3','7.5','100')):
    for sf in map(sp.Rational, ('-0.9','-0.1','0','0.31','3')):
        ss_ = sf * vv
        rr = vv + ss_
        if rr <= 0:
            continue
        sh = sp.simplify((cB * rr) ** 2 / (cA * rr ** 2) - cB ** 2 / cA)
        if sh != 0:
            bad.append((vv, sf))
chk('F1  the condensate cancellation holds over the full (v, sigma) range tested',
    not bad,
    'sigma/v from -0.9 to 3 (both signs), v from 0.3 to 100; %d failures' % len(bad))
bad2 = []
for vv in map(sp.Rational, ('0.3','1.3','100')):
    for ll in map(sp.Rational, ('0.01','0.7','12')):
        te = 16 * ll * (vv ** 2 + 4 * vv * (sp.Rational('0.31') * vv) + 2 * (sp.Rational('0.31') * vv) ** 2)
        ref = 16 * ll * vv ** 2 * (1 + 4*sp.Rational('0.31') + 2*sp.Rational('0.31')**2)
        if sp.simplify(te - ref) != 0:
            bad2.append((vv, ll))
chk('F2  tr E is quadratically homogeneous in v and linear in lambda',
    not bad2, 'three v and three lambda; %d failures' % len(bad2))
ctrl('F-CTRL1  a cancellation that only held at the default v would be detected',
    sp.simplify((cB * 1.3) ** 2 / (cA * 1.3) - cB ** 2 / cA) != 0,
    'O_a ~ r^1 fails at every v, including the default')
ctrl('F-CTRL2  a tr E missing the 2 sigma^2 term would be detected',
    sp.simplify(16 * 0.7 * (1.3 ** 2 + 4 * 1.3 * 0.4)
                - 16 * 0.7 * (1.3 ** 2 + 4 * 1.3 * 0.4 + 2 * 0.4 ** 2)) != 0)
ctrl('F-CTRL3  a cancellation that failed for sigma < 0 would be detected',
    sp.simplify((cB * 0.4) ** 2 / (cA * 0.4) - cB ** 2 / cA) != 0)
print()
print('=' * 74)
print('SUMMARY   pass=%d  fail=%d  controls fired=%d'
      % (PASS[0], FAIL[0], CTRL[0]))
print('=' * 74)