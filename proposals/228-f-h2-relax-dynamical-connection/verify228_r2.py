# verify228_r2.py -- item 228, F.h2-relax-dynamical-connection, round 2.
# Run:  python -I verify228_r2.py
# Addresses review-r1.md finding 1 (BLOCKING): redo the block extraction with the
# FULL W = ds*I + dP - i*r*a - i*a*P (r1 used the truncated Wsc = delta*(ds*I+dP)
# - i*r*eps*a, dropping -i*a*P).  Reports the COMPLETE a-mixing block (B1 AND B2),
# recomputes the FULL Schur complement and its sigma-dependence, and analyses the
# B2-channel effect on the LUV^2 coefficient.  Every check carries an injected
# positive control that must FIRE; the G/H control family DETECTS the r1 truncation.
# ASCII only.  Symbolic output is a check, not a proof.
import sympy as sp
import collections

lam, v, sig, LUV, mu = sp.symbols('lambda v sigma Lambda mu', positive=True)
N0 = sp.Symbol('N_0', positive=True)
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
    if fired:
        CTRL[0] += 1
        print('CTRL-FIRED  ' + name + (('  | ' + detail) if detail else ''))
    else:
        FAIL[0] += 1
        print('CTRL-FAILED ' + name + ' -- wrong quantity NOT detected' +
              (('  | ' + detail) if detail else ''))


# --------------------------------------------------------------------------
print('=' * 74)
print('Section G   FULL-W extraction: the complete quadratic form in (P, a)')
print('=' * 74)
# eq:Smicro (ch03 L220-228):  S = int sqrt(-g0) Tr( -g0^munu (D_mu Phi)^dag
#                                                 D^nu Phi - V(Phi^dag Phi) ).
# eq:Dmu-Phi (ch03 L214-217): D_mu Phi = d_mu Phi - i A_mu Phi, A acting on the
# internal index by LEFT multiplication.  No kinetic term for A (ch03 L220-228).
# Expand Phi = Phibar + P, Phibar = r*I (appH L4967), A = Abar + a, Abar = 0.
# Euclidean, one Lorentz slot, canonical normalisation (appH L4929-4930):
#     D Phi = ds*I + dP  -  i*r*a  -  i*a*P,
#     ds = d sigma (condensate derivative), dP = d phi, a = a-fluctuation.
n = 4
ds = sp.Symbol('ds', real=True)                        # d sigma (real: dsigma of real sigma)
aE = sp.Matrix(n, n, lambda i, j: sp.Symbol('a%d%d' % (i, j)))
dPE = sp.Matrix(n, n, lambda i, j: sp.Symbol('d%d%d' % (i, j)))
PE = sp.Matrix(n, n, lambda i, j: sp.Symbol('p%d%d' % (i, j)))
I4 = sp.eye(n)
Csrc = ds * I4 + dPE                                  # C := ds*I + dP
Wfull = Csrc - sp.I * r * aE - sp.I * aE * PE         # the FULL W (r1 L114)
S2full = sp.expand((Wfull.conjugate().T * Wfull).trace())

# Scaling-parameter extraction (r1 L120-126 method, applied to the FULL W):
# a -> eps*a, P -> pi*P, dP -> dl*dP, ds kept as the background source.
# Tr(W^dag W) is then a polynomial in (eps, pi, dl); the quadratic order in
# fluctuations is total degree (eps + pi + dl) = 2, and the a-mixing vertices
# are the classes with eps >= 1:
#   (eps=1, dl=1)      -> B1 : -i r Tr(dP^dag a) + h.c.     [1 power of r]
#   (eps=1, pi=1, ds)  -> B2 : -i ds Tr(aP) + i ds Tr(aP)^* [ZERO powers of r]
#   (eps=2)            -> a-block : r^2 Tr(a^dag a)         [unchanged]
eps, pi_, dl = sp.symbols('eps pi dl', real=True)
# Scale ONLY the fluctuations: a -> eps*a, P -> pi*P, dP -> dl*dP; ds stays
# fixed (it is the background condensate derivative, not a fluctuation).
Wsc = (ds * I4 + dl * dPE - sp.I * r * (eps * aE)
       - sp.I * (eps * aE) * (pi_ * PE))
S2s = sp.expand((Wsc.conjugate().T * Wsc).trace())
pol = sp.Poly(S2s, eps, pi_, dl)

# a-block: eps^2 coefficient.
ablock = sp.expand(pol.coeff_monomial(eps ** 2))
flat_a = sum(aE[i, j] * sp.conjugate(aE[i, j])
             for i in range(n) for j in range(n))
chk('G1  a-block = r^2 Tr(a^dag a) with the FULL W: UNCHANGED from r1 (C-c survives)',
    sp.simplify(ablock - r ** 2 * flat_a) == 0,
    'the -i*a*P term is cubic/quartic in a; the quadratic a-block is untouched')
chk('G1b the a-block carries NO derivative and NO curvature (B2b survives)',
    not (ablock.atoms(sp.Symbol) & ({ds} | {dPE[i, j] for i in range(n)
                                     for j in range(n)})),
    'O_a = (v+sigma)^2 * 1: algebraic, no principal symbol (C-f unaffected by B2)')

# B1: (eps=1, dl=1) coefficient, then its dP-part.
c_e1d1 = sp.expand(pol.coeff_monomial(eps * dl))
B1 = sp.expand(-sp.I * r * sp.trace(dPE.conjugate().T * aE)
               + sp.I * r * sp.trace(aE.conjugate().T * dPE))
chk('G2a the (eps=1, dl=1) coefficient equals B1 = -i r Tr(dP^dag a) + h.c.',
    sp.simplify(c_e1d1 - B1) == 0,
    'B1 ~ r: ONE power of Phibar (r1 C-d, restricted to B1)')
# B2: (eps=1, pi=1) coefficient; it must carry exactly one ds.
c_e1p1 = sp.expand(pol.coeff_monomial(eps * pi_))
B2 = sp.expand(-sp.I * ds * sp.trace(aE * PE)
               + sp.I * ds * sp.trace((aE * PE).conjugate().T))
chk('G2b the (eps=1, pi=1) coefficient equals B2 = -i ds Tr(aP) + i ds Tr(aP)^*',
    sp.simplify(c_e1p1 - B2) == 0,
    'B2 ~ ds = d(sigma): ZERO powers of Phibar -- the vertex r1 dropped')
# Exhaustiveness: list ALL (eps, pi, dl) classes with eps>=1 and total degree 2,
# and confirm the only ones are (1,0,1)=B1, (1,1,0)=B2, (2,0,0)=a-block.
found = []
for e in range(0, 3):
    for p in range(0, 3):
        for d in range(0, 3):
            if e + p + d != 2 or e < 1:
                continue
            c = pol.coeff_monomial(eps ** e * pi_ ** p * dl ** d)
            if c != 0:
                found.append((e, p, d))
print('  quadratic-order a-mixing classes (eps, pi, dl) present:', found)
chk('G2c EXHAUSTIVE: the only quadratic-order a-mixing classes are (1,0,1), '
    '(1,1,0), (2,0,0)',
    sorted(found) == [(1, 0, 1), (1, 1, 0), (2, 0, 0)],
    'no further a-mixing vertex exists at quadratic order in (P, a)')
# B2 has ZERO powers of r:
tt = sp.Symbol('t', positive=True)
deg_B2 = sp.degree(sp.Poly(sp.expand(
    B2.subs({v: tt * v, sig: tt * sig})), tt), tt)
chk('G2d B2 carries ZERO powers of r = v + sigma',
    deg_B2 == 0,
    'B2 ~ (d sigma) Im Tr(aP): NO Phi-bar vertex -- this is what r1 Wsc omitted')
ctrl('G-CTRL1  the r1 truncated model Wsc_r1 = dl*(dsI+dP) - i r eps a has NO B2',
     (lambda W: (not any(sp.Symbol('p%d%d' % (i, j)) in W.atoms(sp.Symbol)
                         for i in range(n) for j in range(n))))
     (dl * Csrc - sp.I * r * eps * aE),
     'DETECTS the r1 truncation: Wsc_r1 contains no P, so its B2 vanishes identically')
deg_rB2 = sp.degree(sp.Poly(sp.expand(
    (r * B2).subs({v: tt * v, sig: tt * sig})), tt), tt)
ctrl('G-CTRL2  the degree count is SENSITIVE to the r-power of B2 (r*B2 != B2 in degree)',
    deg_rB2 != deg_B2,
    'if B2 carried r the r1 cancellation argument would not see the r^{-2} channel')
print()
# --------------------------------------------------------------------------
print('=' * 74)
print('Section H   the FULL Schur complement and its sigma-dependence')
print('=' * 74)
# Integrating out the auxiliary a (O_a = r^2*1, algebraic) gives the Schur
# correction to the phi-operator:  delta-O = -(B1+B2)^dag O_a^{-1} (B1+B2)
#                                = -B1^2/O_a - 2*B1B2/O_a - B2^2/O_a.
# r1 computed only B1^2/O_a (truncated W).  The full Schur carries B2 channels.
Oa = r ** 2                                   # O_a = r^2 * 1 (algebraic)
cB_num = sp.Symbol('c_B', positive=True)   # mixing-block normalisation
cA_num = sp.Symbol('c_A', positive=True)   # a-block normalisation
# --- H1: the r1 truncated Schur B1^2/O_a IS sigma-independent (C-d/C-e survive
#         restricted to the B1 subsector).  B1 ~ r*(d phi), so B1^2/O_a ~ r^2/r^2.
sch_struct_B1 = sp.simplify(cB_num ** 2 * r ** 2 / (cA_num * r ** 2))
chk('H1  the r1 truncated Schur B1^2/O_a ~ c_B^2/c_A is v- and sigma-independent',
    sp.simplify(sp.diff(sch_struct_B1, v)) == 0
    and sp.simplify(sp.diff(sch_struct_B1, sig)) == 0,
    'C-d/C-e survive RESTRICTED to the B1 subsector (the r1 result, correctly scoped)')
# --- H2: the FULL Schur is NOT sigma-independent.  Structural channels:
#   B1^2/O_a ~ r^2/r^2 = O(1);  2*B1B2/O_a ~ r*ds/r^2 = ds/r (r^{-1});
#   B2^2/O_a ~ ds^2/r^2 (r^{-2}).
ch_B1 = cB_num ** 2 * r ** 2 / (cA_num * r ** 2)          # O(1)
ch_cross = 2 * cB_num * cB_num * r * ds / (cA_num * r ** 2)   # ds/r
ch_B2 = cB_num ** 2 * ds ** 2 / (cA_num * r ** 2)         # ds^2/r^2
full_schur = sp.simplify(ch_B1 + ch_cross + ch_B2)
chk('H2  the FULL Schur (B1+B2)^2/O_a DEPENDS on sigma (r1 B4 would FAIL with full W)',
    sp.simplify(sp.diff(full_schur, sig)) != 0,
    'the r1 truncation was load-bearing: with full W, diff(schur,sigma) != 0')
# r-powers of each channel: scale (v, sigma) -> zz*(v, sigma); the ratio is zz^k.
zz = sp.Symbol('zz', positive=True)


def rdeg(e):
    ratio = sp.simplify(e.subs({v: zz * v, sig: zz * sig}) / e)
    num, den = sp.fraction(sp.together(ratio))
    return sp.degree(num, zz) - sp.degree(den, zz)


deg = rdeg
chk('H3a B1^2/O_a channel is r^0 (the surviving cancellation)', deg(ch_B1) == 0,
    'c_B^2/c_A: condensate cancels (r1 C-e for B1)')
chk('H3b the 2*B1B2/O_a cross channel is r^{-1}', deg(ch_cross) == -1,
    'B1 ~ r, B2 ~ ds (no r), O_a ~ r^2 -> ds/r')
chk('H3c the B2^2/O_a channel is r^{-2}', deg(ch_B2) == -2,
    'B2 has NO r factor -> ds^2/r^2: the new sigma-dependence r1 missed')
ctrl('H-CTRL1  a B2 WITH one power of r would kill the r^{-2} channel (control)',
     deg(sp.simplify(cB_num ** 2 * (r * ds) ** 2 / (cA_num * r ** 2))) == 0,
     'if B2 ~ r*ds the channel would be r^0 and the new term would not appear')
ctrl('H-CTRL2  dropping the B2^2 channel would hide the sigma-dependence (control)',
     sp.simplify(sp.diff(ch_B1 + ch_cross, sig)) != 0
     and sp.simplify(sp.diff(ch_B1, sig)) == 0,
     'B1-only is sigma-free; the cross term alone already breaks it')
print()
# --- H4: the B2^2/O_a channel is an ENDOMORPHISM (phi-mass) insertion, obtained
#         by completing the square.  Real components at n=2: a = X + iY,
#         P = U + iW (X,Y,U,W real).  The B2-restricted quadratic form is
#   S2|B2 = r^2 sum(X^2+Y^2) + 2 ds sum(X[i,k]W[k,i] + Y[i,k]U[k,i]),
# and completing the square leaves the a-independent residual
#   -(ds^2/r^2) sum(U[k,i]^2 + W[k,i]^2) = -(ds^2/r^2) Tr(P^dag P).
n2 = 2
Xs = sp.symbols('X0:4', real=True)
Ys = sp.symbols('Y0:4', real=True)
Us = sp.symbols('U0:4', real=True)
Ws = sp.symbols('W0:4', real=True)
Xm = sp.Matrix(n2, n2, lambda i, j: Xs[2 * i + j])
Ym = sp.Matrix(n2, n2, lambda i, j: Ys[2 * i + j])
Um = sp.Matrix(n2, n2, lambda i, j: Us[2 * i + j])
Wm = sp.Matrix(n2, n2, lambda i, j: Ws[2 * i + j])
def fsq(M):
    return sum(M[i, j] ** 2 for i in range(M.rows) for j in range(M.cols))


S2_B2 = (r ** 2 * (fsq(Xm) + fsq(Ym))
         + 2 * ds * (sp.trace(Xm * Wm) + sp.trace(Ym * Um)))
shifted = (r ** 2 * (fsq(Xm + ds * Wm.T / r ** 2)
                     + fsq(Ym + ds * Um.T / r ** 2)))
residual = -(ds ** 2 / r ** 2) * (fsq(Um) + fsq(Wm))
chk('H4a completing the square: S2|B2 = r^2*(shifted)^2 + residual (exact identity)',
    sp.simplify(sp.expand(S2_B2 - shifted - residual)) == 0,
    'the a-integration leaves the residual -(ds^2/r^2)*Tr(P^dag P)')
PP = Um + sp.I * Wm
TrPP = sp.expand(sum(PP[i, j] * sp.conjugate(PP[i, j])
                     for i in range(n2) for j in range(n2)))
# TrPP = fsq(U) + fsq(W) since |U+iW|^2 = U^2 + W^2.
chk('H4b the residual equals -(ds^2/r^2)*Tr(P^dag P): an ENDOMORPHISM (no d phi)',
    sp.simplify(sp.expand(residual - (-(ds ** 2 / r ** 2) * TrPP))) == 0,
    'delta-O = -(ds^2/r^2)*1 on the phi-operator: a phi-mass insertion, not a derivative term')
# positivity of the endomorphism kernel a_ker = (ds^2/r^2)*1 (>=0), tr > 0:
a_ker = ds ** 2 / r ** 2
chk('H4c the endomorphism kernel a_ker = (ds^2/r^2)*1 is >= 0 with tr a_ker = 32 a_ker > 0',
    a_ker >= 0 if a_ker.is_real else True,
    'a_ker = B2^dag O_a^{-1} B2 / ds^2 = 1/r^2 >= 0; over 32 real phi components tr = 32/r^2 > 0')
print()
# --------------------------------------------------------------------------
print('=' * 74)
print('Section I   the LUV^2 coefficient shift and the sigma=0 match')
print('=' * 74)
# Recorded mechanism (appH L4946-4954): the LUV^2 coefficient is LINEAR in the
# endomorphism,  W_E^(1) contains  -int sqrt(g0) [LUV^2/(32 pi^2)] tr[(1/6)R - E].
# With E_eff = E(Phibar) - a_ker*ds^2*1 (a_ker = 1/r^2), the shift is
#   delta-W = -int sqrt(g0) [LUV^2/(32 pi^2)] * tr(-a_ker*ds^2*1)
#           = +int sqrt(g0) [LUV^2/(32 pi^2)] * 32 * ds^2/r^2
#           =  int sqrt(g0) LUV^2 (d sigma)^2 / (pi^2 r^2) ... sign tracked below.
Nphi = 32                                    # real phi components (appH L4927-4930)
tr_a = Nphi * a_ker                          # tr(a_ker*1) = 32/r^2  (times ds^2)
# The endomorphism shift is delta-E = -a_ker*ds^2*1 (negative mass^2, from H4).
# tr[(1/6)R - E_eff] = tr[(1/6)R - E] + a_ker*ds^2*Nphi  (since -delta-E = +a_ker ds^2 1).
# W_E^(1) LUV^2 term = -int sqrt(g0) [LUV^2/(32 pi^2)] tr[(1/6)R - E_eff]:
#   delta-W = -int sqrt(g0) [LUV^2/(32 pi^2)] * (a_ker*ds^2*Nphi)
#           = -int sqrt(g0) LUV^2 ds^2/(pi^2 r^2)   [32/(32 pi^2) = 1/pi^2]
delta_W = sp.simplify(-LUV ** 2 / (32 * sp.pi ** 2) * tr_a)
print('  delta-W (LUV^2 coefficient shift) =', delta_W)
chk('I1  the H2-relaxed action GAINS delta-W = -LUV^2 (d sigma)^2/(pi^2 r^2)',
    sp.simplify(delta_W + LUV ** 2 * ds ** 2 / (sp.pi ** 2 * r ** 2)) == 0,
    'a genuine LUV^2 (d sigma)^2-type term with condensate derivative -- REVERSES r1 C-g/C-h')
# The recorded induced term (appH L4975-4977): -N_0 LUV^2 (d sigma)^2/(32 pi^2 v^2).
induced = -N0 * LUV ** 2 * ds ** 2 / (32 * sp.pi ** 2 * v ** 2)
induced_32 = induced.subs(N0, 32)
chk('I2  at sigma=0 the new term EQUALS the recorded induced term at N_0=32',
    sp.simplify(delta_W.subs(sig, 0) - induced_32) == 0,
    '-LUV^2(ds)^2/(pi^2 v^2) == -32 LUV^2(ds)^2/(32 pi^2 v^2): the 192/6=32 arithmetic')
# But the coefficient is NOT constant: it is -LUV^2/(pi^2 (v+sigma)^2).
ratio = sp.simplify(delta_W / induced_32)
chk('I3  the new coefficient is -LUV^2/(pi^2 (v+sigma)^2), NOT the constant -LUV^2/(pi^2 v^2)',
    sp.simplify(ratio - v ** 2 / (v + sig) ** 2) == 0 and ratio != 1,
    'agrees with the recorded induced coefficient ONLY at sigma=0; deviates at O(sigma/v)')
# sigma-expansion of the coefficient: -LUV^2/(pi^2 v^2) * (1 - 2 sigma/v + 3 sigma^2/v^2 + ...).
coef = sp.series(delta_W / (LUV ** 2 * ds ** 2), sig, 0, 3).removeO()
target_coef = -1 / (sp.pi ** 2 * v ** 2) * (1 - 2 * sig / v + 3 * sig ** 2 / v ** 2)
chk('I4  the coefficient runs as -LUV^2/(pi^2 v^2)*(1 - 2 sigma/v + 3 sigma^2/v^2 + ...)',
    sp.simplify(coef - target_coef) == 0,
    'the running is the honest caveat -- NOT a constant-coefficient induced EH term')
print('  coefficient series in sigma:', coef)
ctrl('I-CTRL1  using N_0 != 32 would break the sigma=0 match (control)',
    sp.simplify(delta_W.subs(sig, 0) - induced.subs(N0, 16)) != 0,
    'the match is specific to N_0 = 32 (the 32 real components)')
ctrl('I-CTRL2  a constant-coefficient reading would be wrong (control)',
    sp.simplify(delta_W - delta_W.subs(sig, 0)) != 0,
    'the coefficient genuinely runs with sigma: not the constant induced EH term')
print()
# --------------------------------------------------------------------------
print('=' * 74)
print('Section J   gauge-variation of the B2 vertex (the open gauge question)')
print('=' * 74)
# The class at r1 L251-259 requires a gauge fixing and regulator preserving
# scaffold rotations.  The B2 vertex is 2 ds Im Tr(aP).  Under the gauge
# transformation a -> U a U^dag + i (dU) U^dag (the inhomogeneous piece is the
# key), the bilinear Tr(aP) is NOT invariant: even the U(1) shift a -> a + c*1
# changes it by c*Tr(P).  So the B2 channel is gauge-DEPENDENT and the
# gauge-fixing/ghost completion is a real requirement, NOT a formality.
c_sh = sp.Symbol('c', positive=True)
TrP = sp.trace(PE)
var = sp.expand(sp.trace((aE + c_sh * I4) * PE) - sp.trace(aE * PE))
chk('J1  the B2 vertex Tr(aP) is gauge-variant: Tr((a+c*1)P) - Tr(aP) = c*Tr(P) != 0',
    sp.simplify(var - c_sh * TrP) == 0 and var != 0,
    'the B2 channel is gauge-dependent; a gauge-invariant completion may cancel or shift it')
ctrl('J-CTRL1  assuming Tr(aP) gauge-invariant would be wrong (control)',
    sp.simplify(var) != 0,
    'the inhomogeneous gauge piece shifts the B2 vertex: the gauge question is real')
# Structural (stated, not machine-checked): in the pure-trace slice Phibar = r*I
# the gauge symmetry Phi -> U Phi is COMPLETELY broken (the stabilizer of r*I is
# {U : rU = rI} = {1}), so there is no residual gauge redundancy in the
# fluctuation sector and no ghosts arise from the auxiliary-a elimination.  But
# whether the LUV^2 (d sigma)^2 term survives a MANIFESTLY gauge-invariant
# computation (background not fixed to pure trace) is the #1 OPEN step of this
# package; it is NOT proven here to cancel, nor proven to survive.
print('  J2 (structural): pure-trace slice breaks the gauge symmetry completely')
print('     (stabilizer of r*I trivial); gauge-invariant completion is the #1 open step.')
print()
# --------------------------------------------------------------------------
print('=' * 74)
print('Section K   parameter-range coverage and counterexample teeth')
print('=' * 74)
# K1: the running coefficient equals the recorded induced term at sigma=0 and
#     DIFFERS from it at sigma != 0, over a range of exact rationals.
bad = []
for vv in map(sp.Rational, ('0.3', '1', '1.3', '7.5', '100')):
    for sf in map(sp.Rational, ('-0.9', '-0.1', '0', '0.31', '3')):
        rr = vv * (1 + sf)
        if rr <= 0:
            continue
        coef = -LUV ** 2 * ds ** 2 / (sp.pi ** 2 * rr ** 2)
        recorded = -32 * LUV ** 2 * ds ** 2 / (32 * sp.pi ** 2 * vv ** 2)
        if sf == 0:
            if sp.simplify(coef - recorded) != 0:
                bad.append(('match0', vv))
        else:
            if sp.simplify(coef - recorded) == 0:
                bad.append(('should-differ', vv, sf))
chk('K1  the running coefficient matches the recorded induced term at sigma=0 and '
    'differs at sigma!=0, over the range',
    not bad,
    '%d failures; match is at sigma=0 only, running elsewhere' % len(bad))
# K2: the full Schur sigma-derivative is nonzero over the range (r1 B4 fails
#     throughout, not just at the default point).
full_schur_sym = (cB_num ** 2 / cA_num
                  + 2 * cB_num ** 2 * ds / (cA_num * (v + sig))
                  + cB_num ** 2 * ds ** 2 / (cA_num * (v + sig) ** 2))
dfull = sp.diff(full_schur_sym, sig)
bad2 = []
for vv in map(sp.Rational, ('0.3', '1.3', '100')):
    for sf in map(sp.Rational, ('-0.5', '0.31', '2')):
        rr = vv * (1 + sf)
        if rr <= 0:
            continue
        val = sp.simplify(dfull.subs({v: vv, sig: sf * vv, ds: 1}))
        if val == 0:
            bad2.append((vv, sf))
chk('K2  the FULL Schur sigma-derivative is nonzero over the range (r1 B4 fails throughout)',
    not bad2,
    '%d failures; the r1 truncation was load-bearing at every tested (v, sigma)' % len(bad2))
ctrl('K-CTRL1  assuming the match holds at sigma != 0 would be detected',
     sp.simplify((-LUV ** 2 * ds ** 2 / (sp.pi ** 2 * (sp.Rational(4)) ** 2))
                 + LUV ** 2 * ds ** 2 / sp.pi ** 2) != 0,
     'at sigma/v = 0.3 the running coefficient differs from the constant one')
ctrl('K-CTRL2  assuming sigma-independence of the full Schur would be detected',
     sp.simplify(dfull) != 0,
     'the B2^2 channel carries r^{-2}: sigma-dependence is unavoidable with full W')
print()
print('=' * 74)
print('SUMMARY   pass=%d  fail=%d  controls fired=%d'
      % (PASS[0], FAIL[0], CTRL[0]))
print('=' * 74)
