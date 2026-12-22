"""Item 256 (proposal-only observation, not in the payload): with G^{-1} = Theta Theta^T exactly (no rho prefactor),
Ric1 = 1/2 dd tau - sym(wbar grad J). In Fourier, Ric1(k) = 0 for k != 0 forces tau(k) = 0 AND J(k) = 0, because
u = wbar k is nonzero and orthogonal (with delta) to k. Run: python check_C3.py"""
import sympy as sp, random
th1, th2 = sp.Rational(2, 3), sp.Rational(5, 2)
wb = sp.zeros(4, 4); wb[0, 1], wb[1, 0], wb[2, 3], wb[3, 2] = -1/th1, 1/th1, -1/th2, 1/th2
tau = sp.Symbol('tau'); J = sp.symbols('J1:5')
random.seed(1)
for trial in range(6):
    k = sp.Matrix([sp.Rational(random.randint(-7, 7), random.randint(1, 4)) for _ in range(4)])
    if k == sp.zeros(4, 1):
        continue
    u = wb*k
    assert (u.T*k)[0, 0] == 0 and u != sp.zeros(4, 1)
    # Fourier symbol of Ric1 (tau, J complex amplitudes): -1/2 k k tau - (i/2)(u J + J u) = 0
    M = -sp.Rational(1, 2)*k*k.T*tau - sp.I/2*(u*sp.Matrix(J).T + sp.Matrix(J)*u.T)
    sol = sp.solve(list(M), [tau, *J], dict=True)
    assert sol == [{tau: 0, **{j: 0 for j in J}}], sol
    print('PASS k=%s: Ric1(k)=0 forces tau=0 and J=0' % list(k))
# control: if the J-term had the same phase as the tau-term, kk tau = uJ+Ju would still force both to zero only
# because k, u are independent; with u parallel to k it would not -> check the independence is what matters
k = sp.Matrix([1, 0, 0, 0]); u = k
M = -sp.Rational(1, 2)*k*k.T*tau - sp.I/2*(u*sp.Matrix(J).T + sp.Matrix(J)*u.T)
sol = sp.solve(list(M), [tau, *J], dict=True)
assert sol != [{tau: 0, **{j: 0 for j in J}}]
print('CTRL with u parallel to k the system has nonzero solutions (%s): independence of u = wbar k from k is used' % sol)
print('ALL PASS')
