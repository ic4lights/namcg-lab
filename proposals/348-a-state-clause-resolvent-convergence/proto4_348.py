import sympy as sp
eps = sp.symbols('eps')
k = sp.Matrix(sp.symbols('k0:4'))
th0 = sp.zeros(4,4); th0[0,1]=1; th0[1,0]=-1; th0[2,3]=1; th0[3,2]=-1
W = sp.diag(*[sp.symbols('w%d'%j, positive=True) for j in range(4)])
da = sp.Matrix([[sp.symbols('da%d%d'%(a,b)) for b in range(4)] for a in range(4)])
J = sp.eye(4) + eps*da
M = sp.expand(th0.T*J*W*J.T*th0)
L = (k.T*th0.T*W*th0*k)[0]
pi1 = sp.simplify(M.coeff(eps,1)); pi2 = sp.simplify(M.coeff(eps,2))
q0 = 1/L
qn = {0: q0}
for n in range(1,7):
    qn[n] = sp.simplify(-q0*(pi1*qn.get(n-1,0) + pi2*qn.get(n-2,0)))
full = 1/(L + eps*pi1 + eps**2*pi2)
ser = sp.series(full, eps, 0, 7).removeO()
ok = all(sp.simplify(ser.coeff(eps,n) - qn[n]) == 0 for n in range(1,7))
print('recursion q_n = Taylor coeffs of 1/(L+eps pi1+eps^2 pi2), n=1..6:', ok)
prod = sp.expand((L+eps*pi1+eps**2*pi2)*sum(eps**n*qn[n] for n in range(7)))
res = [sp.simplify(prod.coeff(eps,n)) for n in range(7)]
print('P_X Q_X residual coeffs eps^0..6 (want [1,0,0,0,0,0,0]):', res)
# Q_1 = -Q_0 P_1 Q_0 and Q_2 = Q_0P_1Q_0P_1Q_0 - Q_0P_2Q_0 (corpus L4222-4225)
q1_check = sp.simplify(qn[1] - (-q0*pi1*q0))
q2_check = sp.simplify(qn[2] - (q0*pi1*q0*pi1*q0 - q0*pi2*q0))
print('Q_1 = -Q_0 P_1 Q_0 ?', q1_check == 0, ' Q_2 formula ?', q2_check == 0)
