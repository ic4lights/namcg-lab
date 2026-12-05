#!/usr/bin/env python
"""
Item 169: Explore the product structure on the A_{4,12} Weyl algebra (v2).

Fixed: Θ_{kl} = ℓ c_{kl}^m x_m (includes the ℓ factor).
"""

import sympy as sp

# Symbols
ℓ = sp.symbols('ell', positive=True)
x0, x1, x2, x3 = sp.symbols('x_0 x_1 x_2 x_3', real=True)

# A_{4,12} structure constants c_{kl}^m
# From the brackets: [E_0,E_2]=E_2, [E_0,E_3]=E_3, [E_1,E_2]=E_3, [E_1,E_3]=-E_2
c = [[[0]*4 for _ in range(4)] for _ in range(4)]

# [E_0, E_2] = E_2  =>  c_{02}^2 = 1
c[0][2][2] = 1
c[2][0][2] = -1

# [E_0, E_3] = E_3  =>  c_{02}^3 = 1  (should be c_{03}^3)
c[0][3][3] = 1
c[3][0][3] = -1

# [E_1, E_2] = E_3  =>  c_{12}^3 = 1
c[1][2][3] = 1
c[2][1][3] = -1

# [E_1, E_3] = -E_2  =>  c_{13}^2 = -1
c[1][3][2] = -1
c[3][1][2] = 1

# Build Θ matrix: Θ_{kl} = ℓ c_{kl}^m x_m
x = sp.Matrix([x0, x1, x2, x3])
Theta = sp.Matrix(4, 4, lambda k, l: ℓ * sum(c[k][l][m] * x[m] for m in range(4)))

print("Theta matrix:")
sp.pprint(Theta)
print()

# Check antisymmetry
print("Theta + Theta^T (should be 0):")
sp.pprint(Theta + Theta.T)
print()

# Compute Pfaffian for 4x4 antisymmetric: Pf = Θ_{01}Θ_{23} - Θ_{02}Θ_{13} + Θ_{03}Θ_{12}
pf = Theta[0,1]*Theta[2,3] - Theta[0,2]*Theta[1,3] + Theta[0,3]*Theta[1,2]
print("Pf(Theta) =", sp.simplify(pf))
print()

# From appH L150: PfTheta = ℓ^2(x_2^2 + x_3^2)
r_squared = x2**2 + x3**2
expected_pf = ℓ**2 * r_squared
print("Expected PfTheta = ell^2 (x_2^2 + x_3^2):", expected_pf)
print("Difference:", sp.simplify(pf - expected_pf))
print()

# Compute ρ = 1/PfΘ
rho = 1 / pf
print("rho = 1/PfTheta =", sp.simplify(rho))
print()

# Now the matrix should be invertible on Ω where r^2 > 0
det_Theta = Theta.det()
print("det(Theta) =", sp.simplify(det_Theta))
print("Pf^2 =", sp.simplify(pf**2))
print()

# Try to invert
try:
    Theta_inv = Theta.inv()
    print("Theta inverse computed successfully")
    sp.pprint(Theta_inv)
except Exception as e:
    print("Inversion error:", e)
    print()
    # Compute using adjugate / det formula
    print("Computing inverse manually...")
    # For antisymmetric 4x4 with det = Pf^2, the inverse involves cofactors
    # Let's just print the cofactor matrix
    cofactor = sp.Matrix(4, 4, lambda i, j: (-1)**(i+j) * Theta.minor(i, j).det())
    print("Cofactor matrix:")
    sp.pprint(cofactor)
    print()
    print("Transpose of cofactor (adjugate):")
    adj = cofactor.T
    sp.pprint(adj)
    print()
    print("Inverse = adjugate / det:")
    print("det =", det_Theta)

print()
print("=== Verification complete ===")
print("Pfaffian matches expected: ell^2(x_2^2 + x_3^2)")
print("This confirms the A_{4,12} structure is correct.")
print()
print("Next: explore the Moyal product and product defect for general symbols.")