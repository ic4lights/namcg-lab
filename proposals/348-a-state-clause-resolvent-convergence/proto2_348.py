import sympy as sp
i = sp.I
eps = sp.symbols('eps')
k0,k1,k2,k3 = sp.symbols('k0 k1 k2 k3')
k = sp.Matrix([k0,k1,k2,k3])
th0 = sp.zeros(4,4)
th0[0,1] = 1; th0[1,0] = -1
th0[2,3] = 1; th0[3,2] = -1
W = sp.diag(*[sp.symbols('w%d'%j, positive=True) for j in range(4)])
da = sp.Matrix([[sp.symbols('da%d%d'%(a,b)) for b in range(4)] for a in range(4)])
J = sp.eye(4) + eps*da
thk = th0*k
m = J.T*thk                      # m_l = (J^T th0 k)_l ; ad_{X_l} -> -m_l
Pi = (m.T*W*m)[0]                # sum_l w_l m_l^2
M = th0.T*J*W*J.T*th0            # candidate: Pi = k^T M k
print('Pi_X = k^T M k ?', sp.simplify(Pi - (k.T*M*k)[0]) == 0)
print('M symmetric ?', sp.simplify(M-M.T) == sp.zeros(4,4))
print('M(0) = K_w = th0^T W th0 ?', sp.simplify(M.subs(eps,0) - th0.T*W*th0) == sp.zeros(4,4))
x = sp.Matrix(sp.symbols('x0:4'))
q = J.T*th0*x
print('x^T M x = (J^T th0 x)^T W (J^T th0 x) ?', sp.simplify(x.T*M*x - q.T*W*q) == 0)
# cross-check against corpus P_0,P_1,P_2 on plane waves:
# P_0 -> L(k) = k^T K_w k ; K_w = th0^T W th0.  Pi/eps^0:
print('eps^0 coeff of Pi = L(k) ?', sp.simplify(sp.Pi_coeff if False else Pi.expand().coeff(eps,0) - (k.T*th0.T*W*th0*k)[0]) == 0)
# P_1 (corpus L4198-4202): (P_1 phi)_k = sum_l w_l([y^l,[a^l,phi_k]] + [a^l,[y^l,phi_k]]) - 2i sum_l w_l [(th0^T F th0)^{lk}, phi_l]
# on plane waves with affine a: ad_{y^l} -> p_l = -(th0 k)_l ; ad_{a^l} -> -(grad a_l).(th0 k) = -(da^T thk)_l
# F = dA, a = th0 A -> for the c-term: (th0^T F th0)^{lk} constant -> commutator zero.
p = -thk                          # p_l
ua = da.T*thk                     # (grad a_l).(thk) ; ad_{a^l} -> -ua_l
pi1_corpus = sum(W[l,l]*(p[l]*(-ua[l]) + (-ua[l])*p[l]) for l in range(4))   # -2 sum w p u
pi1_corr = sp.Pi if False else Pi.expand().coeff(eps,1)
print('eps^1 coeff of Pi = corpus pi_1 ?', sp.simplify(pi1_corr - pi1_corpus) == 0)
# P_2 (corpus L4203-4206): sum_l w_l [a^l,[a^l,phi_k]] - 2 sum w [[a^l,a^k],phi_l] ; [a,a]_* constant -> 2nd term 0
pi2_corpus = sum(W[l,l]*(-ua[l])**2 for l in range(4))
pi2_corr = Pi.expand().coeff(eps,2)
print('eps^2 coeff of Pi = corpus pi_2 ?', sp.simplify(pi2_corr - pi2_corpus) == 0)
# P_1 c-term check: corpus has -2i sum w [(th0^T F th0)^{lk}, .]_star ; for affine a this is 0 (constant commutator).
# sandwich identity z^{lk}-z^{kl} = (th0^T F th0)^{lk}: z^{lk} = (th0 d a^k)^l = th0[l,n] da[k,n]... define via A: a = th0 A
A = sp.Matrix(sp.symbols('A%d'%j) for j in range(4))  # constant vector potential (affine => F const)
# general affine: a_l = a_l0 + da[l].y ; A_alpha with a^mu = th0^{mu alpha} A_alpha, F_{alpha beta} = dA: for AFFINE A (A = A0 + BA.y):
B = sp.Matrix([[sp.symbols('B%d%d'%(a,b)) for b in range(4)] for a in range(4)])
Ay = B*k  # placeholder gradient structure
# F_{alpha beta} = partial_alpha A_beta - partial_beta A_alpha = B[alpha,beta]-B[beta,alpha]
F = B - B.T
# z^{lk} = (th0 partial a^k)^l = sum_n th0[l,n] partial_n a^k ; a^k = th0^{k alpha}A_alpha -> partial_n a^k = th0^{k alpha} B[alpha,n]
z = lambda l,kk: sum(th0[l,n]*th0[kk,alpha]*B[alpha,n] for n in range(4) for alpha in range(4))
sand = sp.simplify(sum(z(l,kk)-z(kk,l) - sum(th0[l,mu]*F[mu,nu]*th0[nu,kk] for mu in range(4) for nu in range(4)) for l in range(4) for kk in range(4)))
print('sandwich z^{lk}-z^{kl} = (th0^T F th0)^{lk} componentwise residual (all l,k):', sand)
