"""Item 221 r2: independent licensing check of the four clauses of the payload's structural chain
(gatekeeper review-r1 Finding 1 revision; dispatch step 4).  NEW file: metric_pde_tie.py is left
byte-stable; pstar_nullspace.py carries only the Finding-2 control replacement.

The payload sentences 4-5 (the review-r1 corrected snippet) assert the chain

  (1) the P_* coupling forces d_beta A = 0 and 2 d_s B_beta = d_beta C;
  (2) the cross-derivative symmetry of C then gives d_s (delta omega_34) = 0;
  (3) differentiating delta rho = 0 then forces d_s^2 (r^2 A) = 0;
  (4) r^2 A is affine and A is constant by regularity at r = 0.

Clause (1) is licensed by N2(c) of pstar_nullspace.py (the P_*-coupling generator extraction at the
five theta pairs contains the reduced conditions d_3 A, d_4 A, 2 d_S B_3 - d_3 C, 2 d_S B_4 - d_4 C
as theta-multiples; r1 gatekeeper-verified, claim-table row 7) and by the recorded appH L2706
sentence "The coupling {Theta^{nu mu}, .} of the connection operator is P-invariant only if, in
addition, d_beta A = 0 and d_s(d_3 B_4 - d_4 B_3) = 0".

Clauses (2)-(4) are re-derived here as FULL implications with general (non-truncated) profiles.
The r1 package checked them only in hand-substituted fragments: N2(a) checked the substituted
commutator d_3(d_4 C/2) - d_4(d_3 C/2) = 0 and N2(b) checked the product rule d_S(S A) = S d_S A + A;
no r1 check covered the delta-rho differentiation step.  This script closes that gap by proving two
exact identities, imposing the C-conditions on their solution set, and adding a positive control
showing clause (3) genuinely depends on clause (1).  Exact sympy arithmetic; no CLI arguments.

Run from the repository root:
    python proposals/221-b-pstar-linear-solution-space/licensing_r2.py
"""
import sympy as sp

S, x3, x4 = sp.symbols('S x3 x4', real=True)
# theta_1, theta_2 are nonzero: appH L2691 writes omega = Theta^{-1}, so the constant block
# Theta-bar (Theta-bar^{12} = theta_1, Theta-bar^{34} = theta_2) must be invertible.  The package
# scripts mirror this (metric_pde_tie.py declares t1, t2 nonzero; pstar_nullspace.py samples five
# pairs, all with theta_1 != 0).
t1, t2 = sp.symbols('t1 t2', nonzero=True)

A = sp.Function('A')(S)              # clause (1) gives d_3 A = d_4 A = 0, hence A = A(r^2)
B3 = sp.Function('B3')(S, x3, x4)
B4 = sp.Function('B4')(S, x3, x4)
C = sp.Function('C')(S, x3, x4)
al, be = sp.symbols('alpha beta', constant=True)

ok = True


def report(name, cond):
    global ok
    print(('PASS ' if cond else 'FAIL ') + name, flush=True)
    ok = ok and bool(cond)


# ---- recorded forms (appH L2697, L2699; review-r1 X1 verifies the scripts' d(varpi) against these)
domega12 = 2 * sp.diff(S * A, S)                       # delta omega_12 = 2 d_s (r^2 A)
domega34 = sp.diff(B4, x3) - sp.diff(B3, x4)           # delta omega_34 = d_3 B_4 - d_4 B_3
drho = t1 * domega12 + t2 * domega34                   # delta rho = 0  <=>  drho = 0 (review-r1 IN6)
Ccond3 = 2 * sp.diff(B3, S) - sp.diff(C, x3)           # 2 d_s B_3 = d_3 C
Ccond4 = 2 * sp.diff(B4, S) - sp.diff(C, x4)           # 2 d_s B_4 = d_4 C
# the C-conditions imposed: solved forms of d_S B_3, d_S B_4 on their solution set
SOL = {sp.diff(B3, S): sp.diff(C, x3) / 2, sp.diff(B4, S): sp.diff(C, x4) / 2}

print('=== clause (1): recorded licensing ===', flush=True)
report('L1 SOL is exactly the solution set of the two C-conditions (both vanish on it, and '
       'Ccond3 does not vanish off it): the conditions used in clauses (2)-(4) are literally the '
       'reduced conditions 2 d_S B_3 - d_3 C and 2 d_S B_4 - d_4 C of N2(c), which the P_*-coupling '
       'generator extraction supplies at the five theta pairs (appH L2706 records the same step for P)',
       sp.simplify(Ccond3.subs(SOL)) == 0 and sp.simplify(Ccond4.subs(SOL)) == 0
       and sp.simplify(Ccond3.subs({sp.diff(B3, S): sp.diff(C, x3) / 2 + x4})) != 0)

print('=== clause (2): cross-derivative symmetry of C ===', flush=True)
# exact identity d_S(delta omega_34) = (1/2)(d_3 Ccond4 - d_4 Ccond3): the cross-derivative terms
# cancel by symmetry of second derivatives of C, so what survives is exactly the two C-conditions.
id2 = sp.diff(domega34, S) - (sp.diff(Ccond4, x3) - sp.diff(Ccond3, x4)) / 2
report('L2 identity d_S(delta omega_34) = (1/2)(d_3 Ccond4 - d_4 Ccond3)  [exact, general C]',
       sp.simplify(id2) == 0)
report('L2 consequence imposed on the solution set: Ccond3 = Ccond4 = 0  =>  '
       'd_S(delta omega_34) = 0  (N2(a) checked only the substituted fragment '
       'd_3(d_4 C/2) - d_4(d_3 C/2) = 0)',
       sp.simplify(sp.diff(domega34, S).subs(SOL)) == 0)

print('=== clause (3): differentiating delta rho = 0 ===', flush=True)
# exact identity d_S(delta rho) = 2 theta_1 d_S^2(r^2 A) + (theta_2/2)(d_3 Ccond4 - d_4 Ccond3)
id3 = sp.diff(drho, S) - (2 * t1 * sp.diff(S * A, S, 2)
                          + t2 * (sp.diff(Ccond4, x3) - sp.diff(Ccond3, x4)) / 2)
report('L3 identity d_S(delta rho) = 2 theta_1 d_S^2(r^2 A) + (theta_2/2)(d_3 Ccond4 - d_4 Ccond3)'
       '  [exact, general profiles]', sp.simplify(id3) == 0)
# on the C-condition solution set the theta_2 term is exactly absent, so d_S(delta rho) reduces to
# 2 theta_1 d_S^2(r^2 A); delta rho = 0 identically makes its d_S vanish, and theta_1 != 0 gives
# d_S^2(r^2 A) = 0.  This is the step no r1 check covered.
report('L3 consequence imposed on the solution set: d_S(delta rho) = 2 theta_1 d_S^2(r^2 A) exactly, '
       'so delta rho = 0 and theta_1 != 0 force d_S^2(r^2 A) = 0',
       sp.simplify(sp.diff(drho, S).subs(SOL) - 2 * t1 * sp.diff(S * A, S, 2)) == 0)
# positive control (must FIRE): a NON-constant violation of the C-conditions leaves a theta_2 term.
# (A constant offset is invisible here: it is annihilated by the subsequent d_3, d_4.)
ctrl = sp.diff(drho, S).subs({sp.diff(B3, S): sp.diff(C, x3) / 2 + x4,
                              sp.diff(B4, S): sp.diff(C, x4) / 2})
report('CTRL clause (3) has teeth: violating Ccond3 by 2 x4 (i.e. d_S B_3 = d_3 C/2 + x4) leaves the '
       'residual exactly -theta_2, so d_S^2(r^2 A) = 0 is NOT forced by delta rho = 0 alone and '
       'clause (3) genuinely depends on clause (1)',
       sp.simplify(ctrl - 2 * t1 * sp.diff(S * A, S, 2) + t2) == 0
       and sp.simplify(ctrl - 2 * t1 * sp.diff(S * A, S, 2)) != 0)

print('=== clause (4): regularity at r = 0 ===', flush=True)
# d_S^2(r^2 A) = 0 => r^2 A affine in S => A = alpha/S + beta on S > 0 (alpha, beta constant since
# A = A(S)); regularity at S = 0 (r = 0) forces alpha = 0, so A is constant.
gen = al / S + be
report('L4 the general solution A = alpha/S + beta of d_S^2(r^2 A) = 0 satisfies it identically',
       sp.simplify(sp.diff(S * gen, S, 2)) == 0)
report('L4 the alpha/S branch is singular at S = 0 from both sides (so regularity, not the ODE, '
       'forces alpha = 0)',
       sp.limit(1 / S, S, 0, '+') is sp.oo and sp.limit(1 / S, S, 0, '-') is -sp.oo)
report('L4 with alpha = 0: A = beta is constant (d_S A = 0) and d_S(r^2 A) = beta is constant, '
       'matching the recorded appH L2706 conclusion "regularity at r=0 makes A constant"',
       sp.simplify(sp.diff(be, S)) == 0 and sp.simplify(sp.diff(S * be, S) - be) == 0)
# the recorded separation-of-variables form of the same step (appH L2706): with d_3 A = d_4 A = 0
# the left side 2 theta_1 d_s(r^2 A) depends on r^2 alone and the right side -theta_2 delta omega_34
# on x^3, x^4 alone (clause (2)), so delta rho = 0 equates two constants.
report('L4 recorded separation form: with A = A(S) and d_S(delta omega_34) = 0, the (x3,x4)-'
       'dependence of 2 theta_1 d_S(r^2 A) and the S-dependence of -theta_2 delta omega_34 both '
       'vanish, so delta rho = 0 equates two constants',
       sp.simplify(sp.diff(2 * t1 * domega12, x3)) == 0
       and sp.simplify(sp.diff(2 * t1 * domega12, x4)) == 0
       and sp.simplify(sp.diff(-t2 * domega34, S).subs(SOL)) == 0)

print('ALL PASS' if ok else 'SOME FAIL')