#!/usr/bin/env python
"""
Item 169: Explore the product structure on the A_{4,12} Weyl algebra.

Goal: Understand the first-order product defect Q(f)Q(g) - Q(f⋆g) for smooth symbols
on the A_{4,12} stationary background, where the dictionary commutator identity holds exactly.

Key facts from appH:
- L146-162: A_{4,12} algebra with brackets [E_0,E_2]=E_2, [E_0,E_3]=E_3, [E_1,E_2]=E_3, [E_1,E_3]=-E_2
- L150: X_k = iℓE_k; Θ_{kl} = ℓ c_{kl}^m x_m (linear in x)
- L176-182: Trace formula Tr(Q(f)^dagger Q(g)) = (2π)^{-2} ∫_Ω ρ f̄g d^4x with ρ = 1/PfΘ = ℓ^{-2}r^{-2}
- L210-218: Exact commutator identity [X_k, Q(f)] = iQ(Θ_{kl}∂_l f) for smooth f with polynomial growth

The Moyal product expansion:
f ⋆ g = fg + (i/2)Θ^{ab}∂_a f ∂_b g + O(Θ^2)

For the A_{4,12} background, Θ is linear: Θ_{kl}(x) = ℓ c_{kl}^m x_m.
"""

import sympy as sp

# Symbols
ℓ, x0, x1, x2, x3 = sp.symbols('ell x_0 x_1 x_2 x_3', real=True)
f, g = sp.symbols('f g', cls=sp.Function)

# A_{4,12} structure constants c_{kl}^m
# From the brackets: [E_0,E_2]=E_2, [E_0,E_3]=E_3, [E_1,E_2]=E_3, [E_1,E_3]=-E_2
# All other brackets zero (including [E_0,E_1]=0, [E_2,E_3]=0)
# Using the convention [E_k, E_l] = i c_{kl}^m E_m (but appH uses real structure)
# Actually from L150: [X_k, X_l] = iℓ c_{kl}^m X_m where X_k = iℓ E_k
# So [iℓE_k, iℓE_l] = iℓ c_{kl}^m (iℓ E_m)
# -ℓ^2 [E_k, E_l] = iℓ c_{kl}^m (iℓ E_m) = -ℓ^2 c_{kl}^m E_m
# Therefore [E_k, E_l] = c_{kl}^m E_m (real structure constants)

# From the brackets given:
# [E_0, E_2] = E_2  =>  c_{02}^2 = 1
# [E_0, E_3] = E_3  =>  c_{02}^3 = 1
# [E_1, E_2] = E_3  =>  c_{12}^3 = 1
# [E_1, E_3] = -E_2  =>  c_{13}^2 = -1
# All others: c_{kl}^m = 0 for the listed pairs

# Antisymmetry: c_{kl}^m = -c_{lk}^m
# So: c_{20}^2 = -1, c_{30}^3 = -1, c_{21}^3 = -1, c_{31}^2 = 1

# Θ_{kl} = ℓ c_{kl}^m x_m
# With x = (x_0, x_1, x_2, x_3)

# Define the structure constant matrix
# c[k][l][m] where k,l,m in {0,1,2,3}
c = [[[0]*4 for _ in range(4)] for _ in range(4)]

# [E_0, E_2] = E_2
c[0][2][2] = 1
c[2][0][2] = -1

# [E_0, E_3] = E_3
c[0][3][3] = 1
c[3][0][3] = -1

# [E_1, E_2] = E_3
c[1][2][3] = 1
c[2][1][3] = -1

# [E_1, E_3] = -E_2
c[1][3][2] = -1
c[3][1][2] = 1

# Build Θ matrix
x = sp.Matrix([x0, x1, x2, x3])
Theta = sp.Matrix(4, 4, lambda k, l: ℓ * sum(c[k][l][m] * x[m] for m in range(4)))

print("Theta matrix:")
sp.pprint(Theta)
print()

# Compute Pfaffian
# For a 4x4 antisymmetric matrix, Pf(Θ) = Θ_{01}Θ_{23} - Θ_{02}Θ_{13} + Θ_{03}Θ_{12}
# But we need to check the antisymmetry
print("Checking antisymmetry Theta^T = -Theta:")
print(Theta.T + Theta)
print()

# Compute Θ_{kl} explicitly
for k in range(4):
    for l in range(4):
        if k < l:
            print(f"Theta_{k}{l} = {Theta[k,l]}")

print()

# Compute Pfaffian
pf = Theta[0,1]*Theta[2,3] - Theta[0,2]*Theta[1,3] + Theta[0,3]*Theta[1,2]
print("Pf(Theta) =", sp.simplify(pf))
print()

# Compute ρ = 1/PfΘ
rho = 1 / pf
print("rho = 1/PfTheta =", sp.simplify(rho))
print()

# The bivector should have rank 4 on Ω where r^2 = x_2^2 + x_3^2 > 0
# From L150: PfTheta = ℓ^2(x_2^2 + x_3^2)
# Let's verify
r_squared = x2**2 + x3**2
expected_pf = ℓ**2 * r_squared
print("Expected PfTheta = ell^2 (x_2^2 + x_3^2):", expected_pf)
print("Computed PfTheta:", sp.simplify(pf))
print("Difference:", sp.simplify(pf - expected_pf))
print()

# Now explore the Moyal product first order
# f ⋆ g = fg + (i/2)Θ^{ab}∂_a f ∂_b g + O(Θ^2)
# We need Θ^{ab} (inverse matrix)

# Check if Θ is invertible (on Ω)
det_Theta = Theta.det()
print("det(Theta) =", sp.simplify(det_Theta))
print()

# For antisymmetric 4x4, det = Pf^2
print("Pf^2 =", sp.simplify(pf**2))
print("det - Pf^2 =", sp.simplify(det_Theta - pf**2))
print()

# Compute inverse
Theta_inv = Theta.inv()
print("Theta inverse (first few entries):")
sp.pprint(Theta_inv[:2, :2])
print()

# First-order Moyal term: (i/2)Θ^{ab}∂_a f ∂_b g
# Define partial derivatives
diff_ops = [sp.diff, sp.diff, sp.diff, sp.diff]
# Actually, we need to be careful with the variable names
# Let's use a function approach

# For now, let's just compute the structure
# The first-order product defect would be:
# D_1(f,g) = Q(f)Q(g) - Q(fg + (i/2)Θ^{ab}∂_a f ∂_b g)
# But this requires understanding how Q acts on products

print("=== First-order structure exploration ===")
print()
print("The Moyal product to first order:")
print("f ⋆ g = fg + (i/2)Θ^{ab}∂_a f ∂_b g")
print()
print("On the A_{4,12} background:")
print("- Θ is linear in x: Θ_{kl} = ℓ c_{kl}^m x_m")
print("- The dictionary identity [X_k, Q(f)] = iQ(Θ_{kl}∂_l f) holds exactly")
print("- The trace formula gives HS norms via integration against ρ = 1/PfΘ")
print()
print("The product defect Q(f)Q(g) - Q(f⋆g) at first order would involve:")
print("1. The noncommutativity of Q(f) and Q(g)")
print("2. The difference between the operator product and the Weyl-quantized Moyal product")
print()

# Let's compute a simple example: f = x_0, g = x_0
# From L162: x_k ⋆ x_l = x_k x_l + (i/2)Θ_{kl} + S_{kl}
# where S = ℓ^2 diag(1/2, -1/2, 0, 0)

print("=== Example: product of coordinate symbols ===")
print()
print("From appH L162: x_k ⋆ x_l = x_k x_l + (i/2)Θ_{kl} + S_{kl}")
print("where S = ell^2 diag(1/2, -1/2, 0, 0)")
print()

# Compute x_0 ⋆ x_0
# x_0 ⋆ x_0 = x_0^2 + (i/2)Θ_{00} + S_{00}
# But Θ_{00} = 0 (antisymmetry), so:
# x_0 ⋆ x_0 = x_0^2 + S_{00} = x_0^2 + ℓ^2/2

S = sp.diag(sp.Rational(1,2), sp.Rational(-1,2), 0, 0) * ℓ**2
print("S matrix:")
sp.pprint(S)
print()

# So for k=l=0:
x0_star_x0 = x0**2 + S[0,0]
print("x_0 ⋆ x_0 =", x0_star_x0)
print()

# The product defect for coordinate symbols is what items 166-168 computed
# For general symbols, we need a different approach

print("=== Next steps ===")
print("1. Understand how Q acts on products of general symbols")
print("2. Use the trace formula to compute HS norms of the defect")
print("3. Derive an explicit bound in terms of symbol derivatives and Θ")