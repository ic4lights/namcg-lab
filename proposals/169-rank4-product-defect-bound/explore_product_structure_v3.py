#!/usr/bin/env python
"""
Item 169: Explore the product structure on the A_{4,12} Weyl algebra (v3).

Careful reconstruction of the structure constants from appH L146-150.
"""

import sympy as sp

# Symbols
ℓ = sp.symbols('ell', positive=True)
x0, x1, x2, x3 = sp.symbols('x_0 x_1 x_2 x_3', real=True)

# From appH L146: the algebra A_{4,12} has brackets:
# [E_0, E_2] = E_2
# [E_0, E_3] = E_3
# [E_1, E_2] = E_3
# [E_1, E_3] = -E_2
# all other brackets zero

# From L150: X_k = iℓ E_k, and [X_k, X_l] = iℓ c_{kl}^m X_m
# So: [iℓE_k, iℓE_l] = iℓ c_{kl}^m (iℓ E_m)
# -ℓ^2 [E_k, E_l] = -ℓ^2 c_{kl}^m E_m
# Therefore: [E_k, E_l] = c_{kl}^m E_m

# From the given brackets, we read off the structure constants:
# [E_0, E_2] = E_2  =>  c_{02}^2 = 1
# [E_0, E_3] = E_3  =>  c_{03}^3 = 1
# [E_1, E_2] = E_3  =>  c_{12}^3 = 1
# [E_1, E_3] = -E_2  =>  c_{13}^2 = -1

# By antisymmetry of the bracket: c_{kl}^m = -c_{lk}^m
# So: c_{20}^2 = -1, c_{30}^3 = -1, c_{21}^3 = -1, c_{31}^2 = 1

# Now build the structure constant array
# c[k][l][m] = coefficient of E_m in [E_k, E_l]
c = [[[sp.Rational(0)]*4 for _ in range(4)] for _ in range(4)]

c[0][2][2] = 1   # [E_0, E_2] = E_2
c[2][0][2] = -1  # antisymmetry

c[0][3][3] = 1   # [E_0, E_3] = E_3
c[3][0][3] = -1  # antisymmetry

c[1][2][3] = 1   # [E_1, E_2] = E_3
c[2][1][3] = -1  # antisymmetry

c[1][3][2] = -1  # [E_1, E_3] = -E_2
c[3][1][2] = 1   # antisymmetry

# Build Θ matrix: Θ_{kl} = ℓ c_{kl}^m x_m
# where x = (x_0, x_1, x_2, x_3)
x = sp.Matrix([x0, x1, x2, x3])

Theta = sp.Matrix(4, 4, lambda k, l: ℓ * sum(c[k][l][m] * x[m] for m in range(4)))

print("Theta matrix:")
sp.pprint(Theta)
print()

# Check antisymmetry
diff = Theta + Theta.T
print("Theta + Theta^T (should be all zeros):")
sp.pprint(diff)
print()

# Compute Pfaffian for 4x4 antisymmetric: Pf = Θ_{01}Θ_{23} - Θ_{02}Θ_{13} + Θ_{03}Θ_{12}
pf = Theta[0,1]*Theta[2,3] - Theta[0,2]*Theta[1,3] + Theta[0,3]*Theta[1,2]
print("Pf(Theta) =", sp.simplify(pf))
print()

# From appH L150: "PfTheta = ℓ^2(x_2^2 + x_3^2)"
# Let's check
r_squared = x2**2 + x3**2
expected_pf = ℓ**2 * r_squared
print("Expected from appH L150: ell^2 (x_2^2 + x_3^2)")
print("Computed Pfaffian:", sp.simplify(pf))
print("Match?", sp.simplify(pf - expected_pf) == 0)
print()

if sp.simplify(pf - expected_pf) != 0:
    print("MISMATCH - structure constants may be wrong")
    print("Let me print the individual Theta entries:")
    for k in range(4):
        for l in range(k+1, 4):
            print(f"  Theta[{k}][{l}] = {Theta[k,l]}")
    print()

# Compute rho = 1/PfTheta
if sp.simplify(pf) != 0:
    rho = 1 / pf
    print("rho = 1/PfTheta =", sp.simplify(rho))
    print()

# Check if the matrix is invertible (det should be Pf^2 for antisymmetric 4x4)
det_Theta = Theta.det()
print("det(Theta) =", sp.simplify(det_Theta))
print("Pf^2 =", sp.simplify(pf**2))
print("det == Pf^2?", sp.simplify(det_Theta - pf**2) == 0)
print()

print("=== Structure verification complete ===")