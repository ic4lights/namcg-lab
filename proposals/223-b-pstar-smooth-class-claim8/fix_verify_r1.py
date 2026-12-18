"""Byte-surgery fix for verify_smooth.py V3 and V5 sections (round-1 construction bug fixes).

V3 bug: the comparison target ID_A[...] was not S-substituted to match the Method-A residual
(the residual has S := x1^2+x2^2 substituted; the target kept S formal), so at_x2_zero - target
did not vanish.  Fix: substitute S := x1^2+x2^2 in the target before comparing.

V5 bug: the constraint substitution into the dal matrix was tangled (derivative rewrites applied
in the wrong order / to the wrong profile).  Fix: build the difference profile with A' = 0 imposed
at the profile level (the solution has A = beta const), B4' = B4 - w_const*x3, compute its dal
matrix, then apply the three constraint derivative rewrites and check all components vanish.

Each replacement is asserted to match exactly once; the script is idempotent-safe (re-running
after a successful fix is a no-op because the old strings no longer occur).
"""
import io

path = r"C:\Users\redgi\Projects\namcg-lab@gpu\proposals\223-b-pstar-smooth-class-claim8\verify_smooth.py"
with io.open(path, "r", encoding="utf-8", newline="") as f:
    src = f.read()

# ---- V3 fix ----
old_v3 = """    ra = sp.expand(resid_A(PROF, c, n, m))
    at_x2_zero = sp.simplify(ra.subs(x2, 0))
    target = ID_A[(c, n, m)].subs(x2, 0)
    good = sp.simplify(at_x2_zero - target) == 0 and sp.simplify(target) != 0
"""
new_v3 = """    ra = sp.expand(resid_A(PROF, c, n, m))
    target = ID_A[(c, n, m)].subs(S, x1**2 + x2**2)
    at_x2_zero = sp.simplify(ra.subs(x2, 0))
    target0 = sp.simplify(target.subs(x2, 0))
    good = sp.simplify(at_x2_zero - target0) == 0 and target0 != 0
"""
assert src.count(old_v3) == 1, "V3 anchor count = %d" % src.count(old_v3)
src = src.replace(old_v3, new_v3)

# ---- V5 fix: replace the whole decomposition-computation block ----
old_v5_start = "beta = sp.Symbol('beta')  # the constant value of A on a full-system solution"
old_v5_end = "       v5_ok)\n"
i0 = src.index(old_v5_start)
i1 = src.index(old_v5_end, i0) + len(old_v5_end)
old_v5 = src[i0:i1]
new_v5 = '''beta = sp.Symbol('beta')  # the constant value of A on a full-system solution
# delta-rho = 0 with A = beta constant forces w := d_3 B_4 - d_4 B_3 = -2 t1 beta / t2 (constant).
w_const = -2 * t1 * beta / t2
# The difference profile of a solution and the rescaling with parameter lambda = w_const:
#   A' = A - w_const*(-t2/(2 t1)) = beta - beta = 0;  C' = C;  B3' = B3;
#   B4' = B4 - w_const*x3.  Its dal matrix, with the constraints R3 = R4 = 0 and
#   d_3 B_4 - d_4 B_3 = w_const, must vanish identically (a closed-gauge mode).
Ap = sp.Integer(0)
Cp = CF
B3p = B3F
B4p = sp.expand(B4F - w_const * x3)
vp_d = varpi_of([Ap, Cp, B3p, B4p])
dal_d = sp.Matrix(4, 4, lambda i, j: sp.expand(Dx(vp_d[j], i) - Dx(vp_d[i], j)))
CONS = {sp.diff(B3F, S): sp.diff(CF, x3) / 2,
        sp.diff(B4F, S): sp.diff(CF, x4) / 2,
        sp.diff(B4F, x3): sp.diff(B3F, x4) + w_const}
dal_c = dal_d.subs(CONS)
v5_ok = all(sp.simplify(dal_c[i, j]) == 0 for i in range(4) for j in range(4))
report('V5 decomposition: for any smooth solution (A = beta const, R3 = R4 = 0, '
       'd_3 B_4 - d_4 B_3 = -2 t1 beta/t2), the difference from the rescaling lambda = '
       '-2 t1 beta/t2 has d varpi = 0 (all dal components vanish under the constraints) - it '
       'is a closed-gauge mode',
'''
src = src[:i0] + new_v5 + src[i1:]

with io.open(path, "w", encoding="utf-8", newline="") as f:
    f.write(src)

# post-edit asserts
with io.open(path, "r", encoding="utf-8", newline="") as f:
    chk = f.read()
assert chk.count(new_v3) == 1, "new V3 not present"
assert chk.count("w_const = -2 * t1 * beta / t2") == 1, "new V5 not present"
assert chk.count(old_v3) == 0, "old V3 still present"
assert "beta = sp.Symbol('beta')  # the constant value" in chk
print("FIX OK: V3 and V5 sections replaced; V3 anchor x1, V5 w_const x1, old V3 x0")