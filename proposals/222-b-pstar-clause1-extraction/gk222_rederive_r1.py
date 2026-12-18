"""GATEKEEPER independent re-derivation, item 222 r1. Does NOT import verify_clause1.py.
Rebuilds the setting from the recorded forms (appH L2691-2699, L2726-2730) and re-derives the
clause-(1) forcing identities in exact arithmetic, including five hand-computed entries with
printed intermediates, then all ten table entries programmatically, the lambda set, the zero
loci, and the recorded-form agreement of the Method-B dal with appH L2697."""
import sympy as sp

x1, x2, x3, x4, S = sp.symbols('x1 x2 x3 x4 S', real=True)
X = [x1, x2, x3, x4]
t1, t2 = sp.symbols('t1 t2', nonzero=True)
P4 = [1, -1, 1, 1]   # chart Jacobian, appH L2726-2730 / item-220 record
L4 = [-1, 1, 1, 1]   # L_* index map, appH L2726
ok = True
def report(name, cond):
    global ok
    print(('PASS ' if cond else 'FAIL ') + name, flush=True)
    ok = ok and bool(cond)

# ---- the recorded constant block (appH L2691: Theta-bar^12 = theta_1, Theta-bar^34 = theta_2) ----
Thb = sp.zeros(4)
Thb[0, 1] = t1; Thb[1, 0] = -t1; Thb[2, 3] = t2; Thb[3, 2] = -t2
report('det Theta-bar = t1^2 t2^2 (invertibility excluded locus)', sp.expand(Thb.det() - t1**2 * t2**2) == 0)

# ---- Method-B S-aware total derivative (the recorded extraction, items 144/220/221) ----
def Dx(e, i):
    out = sp.diff(e, X[i])
    if i < 2:
        out += 2 * X[i] * sp.diff(e, S)
    return sp.expand(out)

# ---- the recorded rotation-invariant ansatz (appH L2693), general formal profiles ----
A = sp.Function('A')(S, x3, x4); C = sp.Function('C')(S, x3, x4)
B3 = sp.Function('B3')(S, x3, x4); B4 = sp.Function('B4')(S, x3, x4)
varpi = [-A * x2 + C * x1, A * x1 + C * x2, B3, B4]
dal = sp.Matrix(4, 4, lambda i, j: sp.expand(Dx(varpi[j], i) - Dx(varpi[i], j)))

# ---- CHECK 1: the Method-B dal reproduces the recorded forms appH L2697 ----
As, Cs, B3s, B4s = sp.symbols('As Cs B3s B4s')  # placeholder jets for the recorded-form check
dA_S = sp.diff(A, S); dC_3 = sp.diff(C, x3); dC_4 = sp.diff(C, x4)
dB3_S = sp.diff(B3, S); dB4_S = sp.diff(B4, S)
dA_3 = sp.diff(A, x3); dA_4 = sp.diff(A, x4)
rec = {
    (0, 1): 2 * A + 2 * x1**2 * dA_S + 2 * x2**2 * dA_S,          # dw_12 = 2 d_s(r^2 A), S formal
    (2, 3): sp.diff(B4, x3) - sp.diff(B3, x4),                     # dw_34 = d_3 B4 - d_4 B3
    (0, 2): x1 * (2 * dB3_S - dC_3) + x2 * dA_3,                   # dw_{i beta}, i=0 (x^1), beta=2 (x^3)
    (1, 2): x2 * (2 * dB3_S - dC_3) - x1 * dA_3,                   # i=1 (x^2), beta=2
    (0, 3): x1 * (2 * dB4_S - dC_4) + x2 * dA_4,                   # i=0, beta=3 (x^4)
    (1, 3): x2 * (2 * dB4_S - dC_4) - x1 * dA_4,                   # i=1, beta=3
}
rec_ok = all(sp.expand(dal[i, j] - rec[(i, j)]) == 0 for (i, j) in rec)
report('CHECK 1: Method-B dal components == recorded appH L2697 forms (all six independent pairs)', rec_ok)
# and the antisymmetric partners
antisym_ok = all(sp.expand(dal[j, i] + dal[i, j]) == 0 for i in range(4) for j in range(i + 1, 4))
report('CHECK 1b: dal antisymmetric', antisym_ok)

# ---- CHECK 2: delta-Theta = -Theta-bar (d varpi) Theta-bar (appH L2733) ----
Th1 = (-(Thb * dal * Thb)).applyfunc(sp.expand)
report('CHECK 2: delta-Theta_01 = t1^2 * dal_01 = 2 t1^2 (A + x1^2 d_S A + x2^2 d_S A)',
       sp.expand(Th1[0, 1] - t1**2 * (2 * A + 2 * x1**2 * dA_S + 2 * x2**2 * dA_S)) == 0)
report('CHECK 2b: delta-Theta_03 = -t1 t2 dal_12 = t1 t2 (x1 d_3 A + x2 d_3 C - 2 x2 d_S B3)',
       sp.expand(Th1[0, 3] - t1 * t2 * (x1 * dA_3 + x2 * dC_3 - 2 * x2 * dB3_S)) == 0)
report('CHECK 2c: delta-Theta_02 = +t1 t2 dal_13 = t1 t2 (2 x2 d_S B4 - x1 d_4 A - x2 d_4 C)',
       sp.expand(Th1[0, 2] - t1 * t2 * (2 * x2 * dB4_S - x1 * dA_4 - x2 * dC_4)) == 0)

# ---- the coupling residuals (appH L2726-2730; item-221 code path) ----
def Nmat(c, n, m):
    return sp.expand(sum(Thb[a, c] * Dx(Th1[n, m], a) for a in range(4)))
def resid(c, n, m):
    e = Nmat(c, n, m)
    return sp.expand(e - sp.Integer(P4[c] * L4[n] * L4[m]) * e.subs(x2, -x2))
def cc(e):
    d = dict(sp.Poly(e, x1, x2).terms())
    return sp.expand(d.get((sp.Integer(0), sp.Integer(0)), sp.Integer(0)))

R = {'R1': sp.diff(A, x3), 'R2': sp.diff(A, x4),
     'R3': 2 * sp.diff(B3, S) - sp.diff(C, x3), 'R4': 2 * sp.diff(B4, S) - sp.diff(C, x4)}

# ---- CHECK 3: the five hand-derived entries, printed step by step ----
print('--- hand-derivation intermediates ---', flush=True)
d01 = dal[0, 1]
print('dal_01 =', d01, '| const coeff:', cc(d01), flush=True)
print('Th1_01 =', sp.factor(Th1[0, 1]), '| const coeff:', sp.factor(cc(Th1[0, 1])), flush=True)
n301 = Nmat(3, 0, 1)
print('N^3_01 =', sp.factor(n301), '| const coeff:', sp.factor(cc(n301)), flush=True)
r301 = resid(3, 0, 1)
print('Res(3,0,1) const coeff =', sp.factor(cc(r301)), flush=True)
report('HAND (3,0,1): const coeff == +4 t1^2 t2 d_3 A', sp.expand(cc(r301) - 4 * t1**2 * t2 * R['R1']) == 0)
n201 = Nmat(2, 0, 1)
print('N^2_01 =', sp.factor(n201), '| const coeff:', sp.factor(cc(n201)), flush=True)
r201 = resid(2, 0, 1)
print('Res(2,0,1) const coeff =', sp.factor(cc(r201)), flush=True)
report('HAND (2,0,1): const coeff == -4 t1^2 t2 d_4 A', sp.expand(cc(r201) + 4 * t1**2 * t2 * R['R2']) == 0)
n003 = Nmat(0, 0, 3)
print('N^0_03 =', sp.factor(n003), '| const coeff:', sp.factor(cc(n003)), flush=True)
r003 = resid(0, 0, 3)
print('Res(0,0,3) const coeff =', sp.factor(cc(r003)), flush=True)
report('HAND (0,0,3): const coeff == +2 t1^2 t2 (2 d_S B3 - d_3 C)', sp.expand(cc(r003) - 2 * t1**2 * t2 * R['R3']) == 0)
n002 = Nmat(0, 0, 2)
r002 = resid(0, 0, 2)
print('Res(0,0,2) const coeff =', sp.factor(cc(r002)), flush=True)
report('HAND (0,0,2): const coeff == -2 t1^2 t2 (2 d_S B4 - d_4 C)', sp.expand(cc(r002) + 2 * t1**2 * t2 * R['R4']) == 0)
n310 = Nmat(3, 1, 0)
r310 = resid(3, 1, 0)
print('Res(3,1,0) const coeff =', sp.factor(cc(r310)), flush=True)
report('HAND (3,1,0): const coeff == -4 t1^2 t2 d_3 A', sp.expand(cc(r310) + 4 * t1**2 * t2 * R['R1']) == 0)

# ---- CHECK 4: all ten table entries of proposal-r1.md, independent construction ----
FORCING = {
    'R1': [((3, 0, 1), 4 * t1**2 * t2), ((3, 1, 0), -4 * t1**2 * t2)],
    'R2': [((2, 0, 1), -4 * t1**2 * t2), ((2, 1, 0), 4 * t1**2 * t2)],
    'R3': [((0, 0, 3), 2 * t1**2 * t2), ((0, 3, 0), -2 * t1**2 * t2),
           ((1, 1, 3), 2 * t1**2 * t2), ((1, 3, 1), -2 * t1**2 * t2)],
    'R4': [((0, 0, 2), -2 * t1**2 * t2), ((0, 2, 0), 2 * t1**2 * t2),
           ((1, 1, 2), -2 * t1**2 * t2), ((1, 2, 1), 2 * t1**2 * t2)],
}
all_ok = True
lams = set()
for rn, entries in FORCING.items():
    for (c, n, m), lam in entries:
        cf = cc(resid(c, n, m))
        ident = sp.expand(cf - lam * R[rn])
        good = (ident == 0) and (cf != 0) and (lam != 0)
        all_ok = all_ok and good
        lams.add(sp.factor(lam))
        if not good:
            print('   MISMATCH', rn, (c, n, m), 'ident', ident, flush=True)
report('CHECK 4: all 10 table entries: const_coeff(Res) == lambda * R exactly, c != 0, lambda != 0 (symbolic theta, general formal profiles)', all_ok)
report('CHECK 4b: the lambda set is exactly {+-2 t1^2 t2, +-4 t1^2 t2}',
       lams == {2 * t1**2 * t2, -2 * t1**2 * t2, 4 * t1**2 * t2, -4 * t1**2 * t2})

# ---- CHECK 5: zero loci ----
zl_ok = True
for lam in lams:
    zl_ok = zl_ok and set(lam.atoms(sp.Symbol)) <= {t1, t2}
    zl_ok = zl_ok and sp.expand(lam.subs({t1: 0, t2: 7})) == 0
    zl_ok = zl_ok and sp.expand(lam.subs({t1: 5, t2: 0})) == 0
    zl_ok = zl_ok and sp.expand(lam.subs({t1: 5, t2: 7})) != 0
    zl_ok = zl_ok and sp.expand(lam.subs({t1: -3, t2: sp.Rational(2, 5)})) != 0
report('CHECK 5: each lambda vanishes exactly on {t1=0} u {t2=0} (off-axis samples nonzero)', zl_ok)

# ---- CHECK 6: the forcing is sensitive (teeth): A = x3 profile ----
prof = {A: x3, C: sp.Integer(0), B3: sp.Integer(0), B4: sp.Integer(0)}
teeth_ok = True
for (a, b) in [(sp.Rational(-7), sp.Rational(-2, 3)), (sp.Rational(4), sp.Rational(-6))]:
    sub = dict(prof); sub.update({t1: a, t2: b})
    c1 = cc(sp.expand(resid(3, 0, 1)).subs(sub).doit())
    r1v = sp.expand(R['R1'].subs(sub).doit())
    teeth_ok = teeth_ok and (c1 == 4 * a**2 * b) and (r1v == 1)
    # and the other reduced conditions' forcing coefficients vanish for this profile
    for rn in ('R2', 'R3', 'R4'):
        for (c, n, m), lam in FORCING[rn]:
            cf = cc(sp.expand(resid(c, n, m)).subs(sub).doit())
            teeth_ok = teeth_ok and (cf == 0)
report('CHECK 6 (teeth): profile A = x3 (d_3 A = 1) leaves the R1 forcing coefficients exactly 4 t1^2 t2 != 0 and the R2/R3/R4 forcing coefficients 0', teeth_ok)

# ---- CHECK 7: residual count and the 64-coupling layout ----
cnt = sum(1 for c in range(4) for n in range(4) for m in range(4) if sp.expand(resid(c, n, m)) != 0)
print('nonzero coupling residuals among the 64:', cnt, flush=True)
report('CHECK 7: the coupling system has 64 residual components (4x4x4), %d nonzero' % cnt, cnt <= 64 and cnt > 0)

print('ALL PASS' if ok else 'SOME FAIL')
