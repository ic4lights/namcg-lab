# scratch_derive_331.py  -- scratch derivation for item 331 (branch question)
# Verifies the two candidate density objects and their first-order eps coefficients.
import sympy as sp

y1,y2,y3,y4 = sp.symbols('y1 y2 y3 y4')
coords = [y1,y2,y3,y4]

# Darboux bivector theta0 (constant antisymmetric), standard (1,2),(3,4) pairing
theta0 = sp.zeros(4,4)
theta0[0,1] = 1; theta0[1,0] = -1
theta0[2,3] = 1; theta0[3,2] = -1

# Profile b = A - dG
A1 = sp.Function('A1')(*coords); A2 = sp.Function('A2')(*coords)
A3 = sp.Function('A3')(*coords); A4 = sp.Function('A4')(*coords)
G  = sp.Function('G')(*coords)
A = sp.Matrix([A1,A2,A3,A4])
dG = sp.Matrix([G.diff(c) for c in coords])
b = A - dG

# Curvature F_{ab} = d_a A_b - d_b A_a ;  theta0 F = theta0^{ab} F_{ab}
Fab = sp.zeros(4,4)
for a in range(4):
    for bb in range(4):
        Fab[a,bb] = A[bb].diff(coords[a]) - A[a].diff(coords[bb])
theta0F = sp.simplify(sum(theta0[a,bb]*Fab[a,bb] for a in range(4) for bb in range(4)))

# Flow zeta = theta0 b ; DT_eps = I + eps D(zeta)
eps = sp.symbols('eps', positive=True)
zeta = sp.Matrix([sum(theta0[a,bb]*b[bb] for bb in range(4)) for a in range(4)])
DT = sp.eye(4) + eps*sp.Matrix([[zeta[i].diff(coords[j]) for j in range(4)] for i in range(4)])
detDT = sp.simplify(DT.det())
detDT_lin = sp.expand(sp.series(detDT, eps, 0, 2).removeO())

div_zeta = sp.simplify(sum(zeta[a].diff(coords[a]) for a in range(4)))
print("[D-2] det(DT_eps) to O(eps):", detDT_lin)
print("[D-2] div(theta0 b) =", div_zeta)
print("[D-2] div(theta0 b) - (1/2) theta0 F =", sp.simplify(div_zeta - sp.Rational(1,2)*theta0F))
print("[D-2] first-order coeff of det(DT) - (1/2)theta0F*eps =",
      sp.simplify(sp.diff(detDT_lin, eps).subs(eps,0) - sp.Rational(1,2)*theta0F))

# ---- Dressed slice: graph of eta = -eps (theta0 b)_2 over Pi ----
eta = -eps * zeta[1]
grad_eta = sp.Matrix([eta.diff(y1), eta.diff(y3), eta.diff(y4)])
# Expand w^2 = 1 + |grad eta|^2 (polynomial in eps), then w = sqrt(w^2)
w2 = sp.expand(1 + grad_eta.dot(grad_eta))
w2_coeffs = [sp.simplify(w2.coeff(eps, k)) for k in range(3)]
print("\n[D-1] w^2 = 1 + |grad eta|^2 ; coeffs of eps^0,eps^1,eps^2:", w2_coeffs)

# w = sqrt(w^2). First-order coeff of w: use w = 1 + (1/2)(w^2 -1) - (1/8)(w^2-1)^2 + ...
# Since w^2 - 1 = O(eps^2), w = 1 + O(eps^2): first-order coeff of w is 0.
# Verify by differentiating sqrt(1 + s*eps^2) in eps at 0 for symbolic s:
s = sp.symbols('s', positive=True)
w_sym = sp.sqrt(1 + s*eps**2)
print("[D-1] d/deps sqrt(1+s eps^2) at eps=0 =", sp.simplify(sp.diff(w_sym, eps).subs(eps,0)))
print("[D-1] d2/deps2 sqrt(1+s eps^2) at eps=0 =", sp.simplify(sp.diff(w_sym, eps,2).subs(eps,0)))
print("[D-1] => first-order coeff of w is 0; second-order coeff is s/2 = (1/2)|grad(theta0 b)_2|^2")

# Orbit-dependence check: (D-1) w depends on eta which shifts under G -> G+lambda;
# (D-2) det(DT) first-order coeff (1/2)theta0F is gauge invariant (F = dA).
print("\n[orbit] F = dA is gauge invariant: d_a d_b chi - d_b d_a chi = 0 -> theta0F orbit-invariant")
print("[orbit] eta shifts under G->G+lambda by +eps (theta0 d lambda)_2 ; w is orbit-dependent in general")