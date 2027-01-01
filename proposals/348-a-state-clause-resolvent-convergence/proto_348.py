import sympy as sp

# --- setup: constant theta_0 (4d, theta^{01}=theta^{23}=1 per appH L2318 convention)
# Moyal star product on symbols over R^4: f*g = f exp( (i/2) theta^{mu nu} d_mu d'_nu ) g |_{y=y'}
# plane wave e^{i k.y}: use Fourier/symbolic check on polynomials via the differential operator form.
i = sp.I
y0,y1,y2,y3, eps = sp.symbols('y0 y1 y2 y3 eps')
k0,k1,k2,k3 = sp.symbols('k0 k1 k2 k3')
y = sp.Matrix([y0,y1,y2,y3]); k = sp.Matrix([k0,k1,k2,k3])

th0 = sp.zeros(4,4)
th0[0,1] = 1; th0[1,0] = -1
th0[2,3] = 1; th0[3,2] = -1
W = sp.diag(*[sp.symbols('w%d'%j, positive=True) for j in range(4)])

# affine dressing a_l = a_l0 + (da_l) . y  (da constant)
da = sp.Matrix(sp.randMatrix(4,4))  # placeholder; will substitute
# Jacobian J = I + eps*da
J = sp.eye(4) + eps*da

# Claim: ad_{X_l} acting on e^{ik.y} has multiplier  -(J^T th0 k)_l  (X_l = y_l + eps a_l)
# and Pi_X(k) = sum_l w_l (J^T th0 k)_l^2 = k^T th0^T J^T W J th0 k.
# Verify via explicit Moyal computation for l=0 on a generic affine a_0, test function f = e^{ik.y}
# Use the exact star-product shift formulas:
#   g * e^{ik.y} = e^{ik.y} g(y - th0 k / 2)   for g affine   (exact: Moyal series terminates)
#   e^{ik.y} * g = e^{ik.y} g(y + th0 k / 2)
# so [g, e^{ik.y}]_* = e^{ik.y} ( g(y - th0 k/2) - g(y + th0 k/2) ) = -e^{ik.y} (th0 k).grad g   (affine g)

thk = th0*k   # (th0 k)_mu = th0^{mu nu} k_nu
# check on g = y_0 (l=0): [y_0, e^{ik.y}] = e^{ik.y}( (y - thk/2)_0 - (y + thk/2)_0 ) = -e^{ik.y} thk_0
g = y[0]
lhs = (g.subs({y[0]: y[0]-thk[0]/2, y[1]: y[1]-thk[1]/2, y[2]: y[2]-thk[2]/2, y[3]: y[3]-thk[3]/2})
      - (g.subs({y[0]: y[0]+thk[0]/2, y[1]: y[1]+thk[1]/2, y[2]: y[2]+thk[2]/2, y[3]: y[3]+thk[3]/2})))
print('check [y0, e^iky] multiplier = -thk_0 :', sp.simplify(lhs - (-thk[0])) == 0)

# Now verify the Moyal series itself gives the same: [g,f]_* = 2*sum_{n odd} (i/2)^n/n! th^{(n)} d^n g d^n f
# for g affine only n=1: i th^{mu nu} d_mu g d_nu f -> on e^{ik.y}: i th^{mu nu} (dg)_mu (i k_nu) = -th^{mu nu} k_nu (dg)_mu = -(th k).grad g  ... wait sign
# i * i = -1:  i th^{mu nu} (dg)_mu (ik_nu) = - th^{mu nu} (dg)_mu k_nu = - (th k)_mu (dg)_mu   [relabel: th^{mu nu} k_nu = -(th k)^mu? ]
# careful: (th k)_mu := th0_{mu nu} k^nu -> th^{mu nu} k_nu vs th^{nu mu} k_nu: th^{mu nu} k_nu = -th^{nu mu} k_nu. Define t_mu = th0^{nu mu}... let's just numerically confirm with the shift formula result: multiplier = -(th0 k).grad g where (th0 k)_mu = th0[mu,nu] k[nu].
# For g=y_0: grad g = e_0 -> multiplier = -th0[0,nu]k[nu] = -thk[0]  ✓ matches shift formula above.

# Full P_X multiplier via corpus formula P_X a_k = sum_l w_l ([X_l,[X_l,a_k]] - 2[c^{lk},a_l]):
# ad_{X_l} on plane waves: m_l = -(J^T th0 k)_l  (Claim). Verify by composing two ad's via the affine rule:
# X_l = y_l + eps a_l affine -> ad_{X_l} f = [X_l, f]_* = -e^{iky}(th0 k).grad X_l  => multiplier -(grad X_l).(th0 k) = -(J^T th0 k)_l ✓ (grad X_l = l-th column of J).
# So ad^2_{X_l} -> m_l^2. c^{lk} constant -> [c^{lk}, .]_* = 0 (constants central).
# Pi_X(k) = sum_l w_l m_l^2.
m = J.T*thk   # m_l = (J^T th0 k)_l
Pi = sum(W[l,l]*m[l]**2 for l in range(4))
M = th0.T*J.T*W*J*th0
print('Pi_X = k^T M k ? :', sp.simplify(Pi - (k.T*M*k)[0]) == 0)
print('M symmetric ? :', sp.simplify(M - M.T) == sp.zeros(4,4))
# M(0) = th0^T W th0 = K_w
print('M(eps=0) = K_w ? :', sp.simplify(M.subs(eps,0) - th0.T*W*th0) == sp.zeros(4,4))
# positivity: x^T M x = (J th0 x)^T W (J th0 x)
x = sp.Matrix(sp.symbols('x0:4'))
q = (J*th0*x)
print('quadratic form identity :', sp.simplify(x.T*M*x - q.T*W*q) == sp.zeros(1,1))
