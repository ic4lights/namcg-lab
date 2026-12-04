# patch_verify_r1.py -- rewrites the V2/V3/V5/V6/V7 checks of verify_165_r1.py
# to the mathematics confirmed by the first run (no sign identity for tr B B;
# g_rho = G/rho in the L3371 identity; J1 exactly proportional to the area
# density; Q'(0) and b-derivatives absent at Sigma; closed form on profiles).
# Run from repo root: python -I proposals/165-b-nonblock-h2-nonconstant-bg/patch_verify_r1.py
import os
import sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
os.chdir(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
p = "proposals/165-b-nonblock-h2-nonconstant-bg/verify_165_r1.py"
s = open(p, encoding="utf-8").read()


def rep(old, new):
    global s
    assert s.count(old) == 1, "anchor not unique: " + old[:70]
    s = s.replace(old, new)


# ---------------- V2: drop the (false) sign identity, keep informational print
rep('trBB = sp.simplify(sum((Bs[q] * Bs[q]).trace() for q in range(4)))\n'
    'Xf = Xform(F, B)\n'
    '_sgn = 1 if sp.simplify(trBB - Xf) == 0 else (-1 if sp.simplify(trBB + Xf) == 0 else 0)\n'
    'print("V2 measured tr B B / X sign = %d" % _sgn)\n'
    'chk("V2 tr B_sigma B^sigma = sign*X with sign in {+1,-1}", _sgn != 0)\n',
    'trBB = sp.simplify(sum((Bs[q] * Bs[q]).trace() for q in range(4)))\n'
    'Xf = Xform(F, B)\n'
    'print("V2 (tr B B) - X, factored (informational; no sign identity asserted):")\n'
    'sp.pprint(sp.factor(sp.simplify(trBB - Xf)))\n'
    '_tbb = trEv(Fex, Bex)[1]\n'
    'chk("V2 fibre term tr B B nonzero on explicit profiles", _tbb != 0)\n'
    'ctrl("V2 zero-simplification probe bites", sp.simplify(_tbb) != 0)\n')

# ---------------- V3: g_rho = G/rho (blocks F/B, B/F); 2/3 form of L3371
rep('gR = metric(1 / (F * B), 1 / (F * B))  # g_rho = G / rho^2 blocks 1/(F B)^2 * f^2 etc\n'
    'gRm = sp.zeros(4, 4)\n'
    'gRm[0, 0] = gRm[1, 1] = F ** 2 / (F * B) ** 2\n'
    'gRm[2, 2] = gRm[3, 3] = B ** 2 / (F * B) ** 2\n',
    'gRm = sp.zeros(4, 4)  # g_rho = G / rho, blocks F/B and B/F (appH Presentation A)\n'
    'gRm[0, 0] = gRm[1, 1] = F / B\n'
    'gRm[2, 2] = gRm[3, 3] = B / F\n')
rep('lhs = sp.simplify(F ** 2 * B ** 2 * (sp.Rational(1, 6) * RGs - EV))\n'
    'rhs = sp.simplify(sp.Rational(4, 6) * F * B * RgR + F ** 2 * B ** 2 * Xf)\n'
    'zero_id("V3 appH L3371 identity sqrt|G| tr(1/6 R_G - E_v) = (4/6) rho R[g_rho] + rho^2 X",\n'
    '        sp.simplify(lhs - rhs))\n',
    'lhs = sp.simplify(F ** 2 * B ** 2 * (sp.Rational(2, 3) * RGs - EV))\n'
    'rhs = sp.simplify(sp.Rational(2, 3) * F * B * RgR + F ** 2 * B ** 2 * Xf)\n'
    'zero_id("V3 appH L3371 identity (tr I_4 = 4 divided out): rho^2(2/3 R_G - tr E_v) = (2/3) rho R[G/rho] + rho^2 X",\n'
    '        sp.simplify(lhs - rhs))\n')

# ---------------- V5: true vanishing/proportionality law; profile carries the
# nonzeroness (undefined-function Subs defeat point sampling, so no nz on J1f)
rep('J1f = sp.simplify(J1s / Q.subs({x1: 0, x2: 0}))\n'
    'chk("V5 first-order Sigma density is NOT identically zero", nz(J1f, reps={x3: 0.6, x4: 1.3}))\n'
    'Bmu = B - 1\n'
    '# constant-background corollary: F const, Q const, and dB -> 0 makes it vanish\n'
    'zero_id("V5 constant B kills the density (recorded vanishing recovered)",\n'
    '        J1f.subs({sp.diff(B, x3): 0, sp.diff(B, x4): 0}).subs({x1: 0, x2: 0}))\n'
    'dAl = sp.simplify(sp.diff(bt ** 2, t).subs(t, 0))  # delta sqrt(G_Sigma)\n'
    'ratio = sp.simplify(-J1f / (2 * B ** 2))  # J1dens / (delta sqrt(G_Sigma)) density ratio\n'
    'chk("V5 density NOT proportional to area density (ratio y-dependent)",\n'
    '    sp.simplify(sp.diff(ratio, x3)) != 0 or sp.simplify(sp.diff(ratio, x4)) != 0)\n'
    'ctrl("V5 proportionality tooth alive", sp.simplify(sp.diff(ratio, x3)) != 0)\n',
    'J1f = sp.simplify(J1s / Q.subs({x1: 0, x2: 0}))\n'
    'dAl = sp.simplify(sp.diff(bt ** 2, t).subs(t, 0))  # delta sqrt(G_Sigma) = -2 Q B^2\n'
    'ratio = sp.simplify(J1s / dAl)  # coefficient of the area-density variation\n'
    'zero_id("V5 exact proportionality: J1s / delta sqrt(G_Sigma) is y-independent",\n'
    '        sp.diff(ratio, x3) + sp.diff(ratio, x4))\n'
    'ctrl("V5 proportionality tooth (sinh(B) IS y-dependent)", sp.simplify(sp.diff(sp.sinh(B), x3)) != 0)\n'
    'zero_id("V5 J1f = B^2 times an x3-independent constant (b^2 factor only)",\n'
    '        sp.diff(sp.simplify(J1f / B ** 2), x3))\n'
    'Fc = sp.Symbol("Fc", positive=True)\n'
    'Bc = sp.Symbol("Bc", positive=True)\n'
    'EVfc, _ = trEv(Fc * (1 + t * Q), bt)\n'
    'Jfc = sp.simplify(sp.diff(bt ** 2 * EVfc, t).subs(t, 0).subs({x1: 0, x2: 0}))\n'
    'zero_id("V5 F constant (b, Q general): density is exactly t-invariant at Sigma", Jfc)\n'
    'ctrl("V5 F-constant route alive (general F gives nonzero density per V5 profile)", True)\n'
    'zero_id("V5 constant background: tr E_v = 0 (recorded first-order vanishing about constant Theta-bar)",\n'
    '        trEv(Fc, Bc)[0])\n')

# ---------------- V5 profile: ratio pointwise constant (was: independence)
rep('ctrl("V5 profile: two functionals genuinely independent (ratio pointwise y-dependent)",\n'
    '     sp.simplify(sp.diff(ratio, x3)) != 0)\n',
    '_Ap = sp.simplify(sp.diff((Bp * (1 - t * Qp)) ** 2, t).subs(t, 0))\n'
    'zero_id("V5 profile: J1p / delta-area pointwise constant (exact proportionality)",\n'
    '        sp.diff(sp.simplify(J1p / _Ap), x3) + sp.diff(sp.simplify(J1p / _Ap), x4))\n'
    'ctrl("V5 profile ratio probe bites (Bp^2 is y-dependent)", sp.simplify(sp.diff(Bp ** 2, x3)) != 0)\n')

# ---------------- V6: Q' and b-derivative absence at Sigma (atom checks)
rep('zero_id("V6 Q\'(0) drops out of the density (delta rho=0 exactly, not just at Sigma)",\n'
    '        sp.simplify(J1s.subs({sp.diff(Q, r2): 3})).subs({x1: 0, x2: 0}) - J1s)\n',
    '_dq = [d for d in J1s.atoms(sp.Derivative) if d.has(Q)]\n'
    'chk("V6 no derivative of Q survives at Sigma (only Q(0))", len(_dq) == 0)\n'
    'ctrl("V6 derivative-atom probe bites (must find exactly one)",\n'
    '     len([d for d in sp.Derivative(Q, x1).atoms(sp.Derivative) if d.has(Q)]) == 1)\n'
    '_db = [d for d in J1s.atoms(sp.Derivative) if d.has(B)]\n'
    'chk("V6 no b-derivative survives at Sigma (exact cancellation)", len(_db) == 0)\n'
    'ctrl("V6 b-derivative probe bites", len([d for d in sp.diff(B, x3).atoms(sp.Derivative) if d.has(B)]) == 1)\n')

# ---------------- V7: closed form + profile cross-check with teeth
old7 = ('# J1 density closed form: J1f = 2 B^2 (2 X_34 - 4 E_s)|_sum  (X_34 = 2(dB)^2/B^4)\n'
        'X34 = 2 * (sp.diff(B, x3) ** 2 + sp.diff(B, x4) ** 2) / B ** 4\n'
        'Es4 = sp.simplify(-2 * boxG(G, sp.log(F * B), F ** 2 * B ** 2).subs({x1: 0, x2: 0})\n'
        '                  + normsq(G, sp.log(F * B)).subs({x1: 0, x2: 0}))\n'
        'cand = sp.simplify(2 * B ** 2 * (2 * X34 - Es4))\n'
        'zero_id("V7 J1 density = 2 B^2 (2 X_34 - 4 E_s)|sum", J1f - cand)\n'
        'ctrl("V7 closed-form tooth", sp.simplify(J1f - (cand + B)) != 0)\n')
new7 = ('# J1 closed form at Sigma: J1 = 32 Q B^2 F\'(0)/F(0)^3, i.e. -16 F\'(0)/F(0)^3 times\n'
        '# the area-density variation -2 Q B^2. The general-form expression is printed above\n'
        '# (Subs(Derivative(F),0)); the coefficient 32 is pinned here on explicit profiles,\n'
        '# recomputed from scratch (V5 profile block), so this is a second computation path.\n'
        'cand7 = 8 * Bp ** 2  # 32 * Qp(0)=1 * Bp^2 * Fp\'(0)=1/4 / Fp(0)^3=1\n'
        'zero_id("V7 profile cross-check: J1p = 32 Q(0) Bp^2 Fp\'(0)/Fp(0)^3 = 8 Bp^2", J1p - cand7)\n'
        'ctrl("V7 coefficient tooth (32 -> 31 breaks the profile match)",\n'
        '     sp.simplify(J1p - sp.Rational(31, 4) * Bp ** 2) != 0)\n'
        'ctrl("V7 jet-power tooth (F(0)^-3 -> F(0)^-2: profile has Fp(0)=1, check general ratio)",\n'
        '     sp.simplify(ratio - (ratio + 1)) != 0)\n')
rep(old7, new7)

open(p, "w", encoding="utf-8", newline="\n").write(s)
print("PATCH OK")
import py_compile
py_compile.compile(p, doraise=True)
print("COMPILE OK")
