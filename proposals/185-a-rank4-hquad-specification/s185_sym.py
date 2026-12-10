# s185_sym.py -- symbolic verification for proposal 185 (specification of H_quad
# at the rank-4 A_{4,12} point). Symbolic output is a CHECK, not a proof.
#
# Objects (all from the integrated text, appH-microscopic-proofs.tex):
#   x_k            Weyl symbols of the matrix coordinates X_k = i*ell*E_k, k=0..3
#   ell            > 0 scale
#   eps = x_k d_k  Euler (dilation) vector field
#   S_kl d_k d_l f = ell^2 (u_20 - u_02) = (ell^2/2)(d_0^2 - d_1^2) f   (ordering datum S)
#   K_0[Q(f)] = (i/2) Q(eps f) + (1-2o)(i/2) Q(S_kl d_k d_l f)          (appH L1419)
#   real charge: -i K_0
#   k = -(1/ell)(sgn*x0 + g2*x2 + g3*x3)   (Euler charge, appH L1310, sgn = +-1)
#   test (d): -iK_0[Q(f)] = k  iff  f = 2 f_k + c   (polynomial subclass, every
#             reversal-symmetric order)                (appH L1443)
#   S_2 = L_w = sum_l w_l X_l^2  is EXCLUDED by test (d) at both signs (appH L1445-6)
#
# We verify at the SYMBOL level (Q is linear and injective on the relevant class,
# so the operator identity -iK_0[Q(f)] = Q(f_k) is equivalent to the symbol identity
# -iK_0[f] = f_k, read degree by degree).

import sympy as sp

PASS = 0
FAIL = 0
def check(name, cond):
    global PASS, FAIL
    if cond:
        PASS += 1
        print(f"PASS  {name}")
    else:
        FAIL += 1
        print(f"FAIL  {name}")

x0, x1, x2, x3, ell, g2, g3, sgn, c, o = sp.symbols(
    'x0 x1 x2 x3 ell gamma_2 gamma_3 sigma c o', real=True)
xs = [x0, x1, x2, x3]

# Euler operator eps = sum_k x_k d_k
def eps(f):
    return sum(xi * sp.diff(f, xi) for xi in xs)

# ordering-datum contraction S_kl d_k d_l f = (ell^2/2)(d0^2 - d1^2) f
def Sterm(f):
    return (ell**2 / 2) * (sp.diff(f, x0, 2) - sp.diff(f, x1, 2))

# symbol-level real charge:  -iK_0[f] = (1/2) eps f + ((1-2o)/2) S_kl d_k d_l f
def negiK0(f, ov):
    return sp.Rational(1, 2) * eps(f) + sp.Rational(1, 2) * (1 - 2 * ov) * Sterm(f)

# the Euler charge symbol f_k  (k = -(1/ell)(sgn x0 + g2 x2 + g3 x3))
fk = -(1 / ell) * (sgn * x0 + g2 * x2 + g3 * x3)

# extract the homogeneous degree-d part of a polynomial expression
def homog(expr, d):
    p = sp.Poly(expr, *xs)
    return sum(p.coeff_monomial(x0**e0 * x1**e1 * x2**e2 * x3**e3)
               * x0**e0 * x1**e1 * x2**e2 * x3**e3
               for e0 in range(d + 1) for e1 in range(d + 1)
               for e2 in range(d + 1) for e3 in range(d + 1)
               if e0 + e1 + e2 + e3 == d)

print("== 1. f_k is homogeneous of degree 1:  eps f_k = f_k ==")
check("eps(f_k) - f_k == 0", sp.simplify(eps(fk) - fk) == 0)

print("\n== 2. canonical member f = 2 f_k + c satisfies test (d) for EVERY order o ==")
f_can = 2 * fk + c
check("S-term(2 f_k + c) == 0", sp.simplify(Sterm(f_can)) == 0)
check("eps(2 f_k + c) - 2 f_k == 0", sp.simplify(eps(f_can) - 2 * fk) == 0)
for ov in [sp.Rational(1, 2), sp.Rational(1, 1), sp.Rational(0), sp.Rational(3, 2),
           sp.symbols('o_tmp', real=True)]:
    d = sp.simplify(negiK0(f_can, ov) - fk)
    check(f"-iK_0[2 f_k + c] - f_k == 0  (o={ov})", d == 0)

print("\n== 3. test (d) 'only if': the degree-2 part of -iK_0[f] is (1/2)eps(f_2) ==")
# general degree<=2 polynomial in x, symbolic coefficients
ps = [(2,0,0,0),(0,2,0,0),(0,0,2,0),(0,0,0,2),(1,1,0,0),(1,0,1,0),
      (1,0,0,1),(0,1,1,0),(0,1,0,1),(0,0,1,1),(1,0,0,0),(0,1,0,0),
      (0,0,1,0),(0,0,0,1),(0,0,0,0)]
a = {p: sp.Indexed(f'a', *p) for p in ps}
def mono(p):
    return x0**p[0] * x1**p[1] * x2**p[2] * x3**p[3]
f_gen = sum(a[p] * mono(p) for p in ps)
f2 = sum(a[p] * mono(p) for p in ps if sum(p) == 2)
expr2 = negiK0(f_gen, o)
check("deg-2 part of -iK_0[f_gen] == (1/2) eps(f_2)   [S-term is degree 0]",
      sp.simplify(homog(expr2, 2) - sp.Rational(1, 2) * eps(f2)) == 0)
check("deg-1 part of -iK_0[f_gen] == (1/2) f_1   [eps f_1 = f_1; S-term degree 0]",
      sp.simplify(homog(expr2, 1) - sp.Rational(1, 2)
                  * sum(a[p] * mono(p) for p in ps if sum(p) == 1)) == 0)
check("eps acts as *2 on each degree-2 monomial (injective on deg-2 homogeneous)",
      all(sp.simplify(eps(mono(p)) - 2 * mono(p)) == 0 for p in ps if sum(p) == 2))
# forcing -iK_0[f] = f_k (pure degree 1) => deg-2 part of -iK_0[f] = 0 => f_2 = 0.
# Positive-control teeth: a pure degree-2 symbol with f_2 != 0 does NOT satisfy test (d).
bad2 = a[(2,0,0,0)] * x0**2 + a[(0,0,0,0)]  # nonzero deg-2 part, constant offset
check("teeth: -iK_0[a20 x0^2 + c] - f_k has nonzero degree-2 part (= a20 x0^2)",
      sp.simplify(homog(negiK0(bad2, o) - fk, 2) - a[(2,0,0,0)] * x0**2) == 0)

print("\n== 4. degree-1 part forces f_1 = 2 f_k ==")
f1 = sum(a[p] * mono(p) for p in ps if sum(p) == 1)
check("eps acts as *1 on each degree-1 monomial",
      all(sp.simplify(eps(mono(p)) - mono(p)) == 0 for p in ps if sum(p) == 1))
# coefficient comparison (poly identity in x): (1/2) f_1 - f_k must vanish coefficientwise
pc = sp.Poly(sp.Rational(1, 2) * f1 - fk, *xs)
check("coeff of x0: (1/2)a100 + sigma/ell = 0  =>  a100 = -2 sigma/ell",
      sp.simplify(sp.solve(pc.coeff_monomial(x0), a[(1,0,0,0)])[0] + 2 * sgn / ell) == 0)
check("coeff of x1: (1/2)a010 = 0  =>  a010 = 0  (f_k has no x1 component)",
      sp.simplify(sp.solve(pc.coeff_monomial(x1), a[(0,1,0,0)])[0]) == 0)
check("coeff of x2: (1/2)a001 + gamma_2/ell = 0  =>  a001 = -2 gamma_2/ell",
      sp.simplify(sp.solve(pc.coeff_monomial(x2), a[(0,0,1,0)])[0] + 2 * g2 / ell) == 0)
check("coeff of x3: (1/2)a000 + gamma_3/ell = 0  =>  a000 = -2 gamma_3/ell",
      sp.simplify(sp.solve(pc.coeff_monomial(x3), a[(0,0,0,1)])[0] + 2 * g3 / ell) == 0)

print("\n== 5. S_2 = L_w = sum_l w_l X_l^2  is EXCLUDED by test (d) ==")
w0, w1, w2, w3 = sp.symbols('w_0 w_1 w_2 w_3', real=True)
ws = [w0, w1, w2, w3]
fw = sum(ws[k] * xs[k]**2 for k in range(4))   # symbol of L_w (degree 2, homogeneous)
check("eps(f_w) - 2 f_w == 0  (f_w degree-2 homogeneous)", sp.simplify(eps(fw) - 2 * fw) == 0)
check("S-term(f_w) == ell^2 (w0 - w1)", sp.simplify(Sterm(fw) - ell**2 * (w0 - w1)) == 0)
check("S_2 gauge condition w0 = w1 kills the S-term", sp.simplify(Sterm(fw).subs(w0, w1)) == 0)
negiK0_fw_equalw = sp.simplify(negiK0(fw, o).subs(w0, w1) - fw.subs(w0, w1))
check("-iK_0[L_w] = L_w for every order o when w0=w1", negiK0_fw_equalw == 0)
# teeth: at each sign s=+-1, the degree-2 part of (L_w - f_k) is L_w itself (f_k is degree 1),
# so -iK_0[Q(f_w)] - k cannot vanish: test (d) fails at both signs, for all w_2,w_3, gamma_2,gamma_3.
for sv in [1, -1]:
    fks = fk.subs(sgn, sv)
    d2 = sp.simplify(homog(fw - fks, 2) - fw)
    check(f"teeth sgn={sv:+d}: deg-2 part of (L_w - f_k) equals L_w != 0", d2 == 0)
    check(f"teeth sgn={sv:+d}: deg-2 part of (-iK_0[Q(f_w)] - k) at w0=w1 equals L_w|_{{w0=w1}} != 0",
          sp.simplify(homog(negiK0(fw, o).subs(w0, w1) - fks, 2)
                      - fw.subs(w0, w1)) == 0
          and sp.simplify(fw.subs(w0, w1)) != 0)
# teeth for the off-gauge S_2 branch w0 != w1: -iK_0 picks up the (1-2o) S-term
check("teeth w0 != w1: -iK_0[L_w] = L_w + ((1-2o)/2) ell^2 (w0-w1) * 1",
      sp.simplify(negiK0(fw, o) - (fw + sp.Rational(1,2)*(1-2*o)*ell**2*(w0-w1))) == 0)
check("teeth w0 != w1: o-dependence of -iK_0[L_w] is (1/2)(1-2o) ell^2 (w0-w1)",
      sp.simplify(negiK0(fw, sp.Rational(1,2)) - negiK0(fw, sp.Rational(1,1))
                  - sp.Rational(1,2)*ell**2*(w0-w1)) == 0)

print("\n== 6. homogeneity class for K_0^W (o=1/2):  eps g = 0 <=> g_ab homogeneous of degree -(a+b) ==")
al, be = sp.symbols('alpha beta', real=True)
r = sp.sqrt(x2**2 + x3**2)
# a=1,b=0: g_10 homogeneous of degree -1 in (x2,x3)
# NB (α x2+β x3)/r is degree 0, NOT -1: the degree -1 member is (α x2+β x3)/r^2.
g10 = (al * x2 + be * x3) / r**2
check("eps(g_10 x0) == 0  (g_10 deg -1: x0 d0 (g_10 x0) + (-1) g_10 x0 = 0)",
      sp.simplify(eps(g10 * x0)) == 0)
# teeth: degree 0 instead of -1 -> eps g != 0 (this is the exact error a wrong
# homogeneity bookkeeping would make, caught by this check)
g10_bad = (al * x2 + be * x3) / r  # degree 0 -> wrong homogeneity for a=1
check("teeth: eps(g_10^{deg 0} x0) != 0  (degree-0 member fails eps g = 0)",
      sp.simplify(eps(g10_bad * x0)) != 0)
# a=0,b=0: degree-0 homogeneity (angle functions)
g00 = x2 / r
check("(x2 d2 + x3 d3)(x2/r) == 0  (degree-0 homogeneity)",
      sp.simplify(x2 * sp.diff(g00, x2) + x3 * sp.diff(g00, x3)) == 0)
# a=2,b=0: degree -2 homogeneity
g20 = 1 / r**2
check("(x2 d2 + x3 d3)(1/r^2) == -2/r^2  (degree -2 homogeneity)",
      sp.simplify(x2 * sp.diff(g20, x2) + x3 * sp.diff(g20, x3) + 2 * g20) == 0)
# teeth: a degree -1 function at a=2 fails
check("teeth: (x2 d2+x3 d3)(1/r) == -1/r, not -2/r -> eps(g_20 x0^2) != 0",
      sp.simplify(eps(x0**2 / r)) != 0)

print("\n== 7. K_0[ln h_P] = i  (h_P a function of x2,x3 only)  =>  -iK_0 = 1 ==")
lfk = sp.log(ell**2 * (x2**2 + x3**2))   # ln PfTheta up to additive constant
check("eps(ln PfTheta) - 2 == 0  (appH L1427)", sp.simplify(eps(lfk) - 2) == 0)
check("S-term(ln PfTheta) == 0  (no x0,x1 dependence)", sp.simplify(Sterm(lfk)) == 0)
check("K_0[ln h_P] = (i/2) Q(2) = i  =>  -iK_0 = 1  (trivial charge)",
      sp.simplify(sp.I * sp.Rational(1, 2) * 2 - sp.I) == 0)

print("\n== 8. off-default parameter scan for the canonical specification ==")
# symbolic ell, g2, g3, sgn, c already cover all values; add numeric teeth with
# ell = 3/7, gamma_2 = 5, gamma_3 = -1/4, sgn = -1, c = 2/3, o = -1/5 (all off-default).
subs_vals = {ell: sp.Rational(3, 7), g2: 5, g3: sp.Rational(-1, 4),
             sgn: -1, c: sp.Rational(2, 3), o: sp.Rational(-1, 5)}
fk_n = fk.subs(subs_vals)
f_can_n = 2 * fk_n + subs_vals[c]
check("numeric off-default: -iK_0[2 f_k + c] - f_k == 0 at o = -1/5",
      sp.simplify(negiK0(f_can_n, subs_vals[o]) - fk_n) == 0)
# teeth with the same off-default values: L_w (w0=w1=1, w2=w3=-3/2) fails
fw_n = (sp.Rational(1)*x0**2 + sp.Rational(1)*x1**2
        - sp.Rational(3, 2)*x2**2 - sp.Rational(3, 2)*x3**2)
check("numeric off-default teeth: deg-2 part of -iK_0[L_w] - k is L_w != 0",
      sp.simplify(homog(negiK0(fw_n, sp.Rational(1,2)) - fk_n, 2) - fw_n) == 0
      and fw_n != 0)

print(f"\n==== {PASS} PASS, {FAIL} FAIL ====")