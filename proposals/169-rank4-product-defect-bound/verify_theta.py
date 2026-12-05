#!/usr/bin/env python
"""
Item 169: Verify the Theta structure on A_{4,12}.

From appH L150: Theta_{kl} = ell c_{kl}^m x_m
where the structure constants come from [E_k, E_l] = c_{kl}^m E_m.

Given brackets:
[E_0, E_2] = E_2
[E_0, E_3] = E_3
[E_1, E_2] = E_3
[E_1, E_3] = -E_2
"""

import sympy as sp

# Use explicit numeric coefficients
ℓ_val = 1  # Set ell = 1 for verification
x0, x1, x2, x3 = sp.symbols('x_0 x_1 x_2 x_3', real=True)

# Structure constants (from the brackets above)
# c_{kl}^m where [E_k, E_l] = c_{kl}^m E_m
# [E_0, E_2] = E_2  =>  c_{02}^2 = 1
# [E_0, E_3] = E_3  =>  c_{03}^3 = 1
# [E_1, E_2] = E_3  =>  c_{12}^3 = 1
# [E_1, E_3] = -E_2  =>  c_{13}^2 = -1

# Build Theta matrix directly
x = sp.Matrix([x0, x1, x2, x3])

# Theta_{kl} = ell * sum_m c_{kl}^m x_m
# With ell = 1:

Theta = sp.Matrix([
    [0,       0,       x2,      x3     ],  # k=0
    [0,       0,       x3,     -x2     ],  # k=1
    [-x2,    -x3,      0,       0      ],  # k=2
    [-x3,     x2,      0,       0      ]   # k=3
])

print("Theta matrix (with ell=1):")
sp.pprint(Theta)
print()

# Check antisymmetry
print("Theta^T + Theta (should be 0):")
sp.pprint(Theta.T + Theta)
print()

# Compute Pfaffian
pf = Theta[0,1]*Theta[2,3] - Theta[0,2]*Theta[1,3] + Theta[0,3]*Theta[1,2]
print("Pf(Theta) =", sp.simplify(pf))
print()

# From appH L150: PfTheta = ell^2(x_2^2 + x_3^2)
# With ell=1: should be x_2^2 + x_3^2
expected = x2**2 + x3**2
print("Expected (ell=1): x_2^2 + x_3^2 =", expected)
print("Computed:", sp.simplify(pf))
print("Match?", sp.simplify(pf - expected) == 0)
print()

# Now compute with general ell
ℓ = sp.symbols('ell', positive=True)
Theta_gen = sp.Matrix([
    [0,       0,       ℓ*x2,      ℓ*x3     ],
    [0,       0,       ℓ*x3,     -ℓ*x2     ],
    [-ℓ*x2,  -ℓ*x3,      0,       0        ],
    [-ℓ*x3,   ℓ*x2,      0,       0        ]
])

print("\nTheta matrix (general ell):")
sp.pprint(Theta_gen)
print()

pf_gen = Theta_gen[0,1]*Theta_gen[2,3] - Theta_gen[0,2]*Theta_gen[1,3] + Theta_gen[0,3]*Theta_gen[1,2]
print("Pf(Theta) =", sp.simplify(pf_gen))
expected_gen = ℓ**2 * (x2**2 + x3**2)
print("Expected: ell^2(x_2^2 + x_3^2) =", expected_gen)
print("Match?", sp.simplify(pf_gen - expected_gen) == 0)