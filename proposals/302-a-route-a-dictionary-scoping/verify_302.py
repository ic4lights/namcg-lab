"""Verification pack for proposal 302 (route-(a) scoping of Assumption ass:dictionary).

Checks (each prints PASS/FAIL; positive controls marked CTRL):
 S1  Jordan/adjoint algebra on the fluctuation space (exact, any matrices):
       [J_m, J_n] = (1/4) ad_{[X_m,X_n]},   [J_m, ad_n] = Jord_{[X_m,X_n]}.
 S2  Constant-Theta intertwining: the Moyal symbol of W_k phi W_k is e^{ik.x} sigma(phi)
       (plane waves, exact phases); so omega(J) = W_Theta M_omega W_Theta^{-1}.
 S3  Lorentzian ambient, real Theta: K(u,u) >= 0 for every eta-timelike covector u
       (single transfer), eta-trace(K) = 2(B^2-E^2), K^{00} = E^2.
 S4  Positive-mixture lemma: sum_i w_i K_i = c eta^{-1} with w_i > 0 forces all Theta_i = 0
       (algebraic proof checked symbolically; random LP search finds no solution).
 S4c CTRL: with mixed signs a solution exists (hypothesis w_i>0 is necessary).
 S5  Euclidean ambient: real (anti-)self-dual Theta gives K = theta^2 delta^{-1} exactly
       (the matching equation is solvable on real data in Euclidean signature).
 S6  Rank-4 A_{4,12} point: Euclidean sum K = Theta^T Theta = l^2 r^2 * 1 (recorded identity);
       Lorentzian contraction with the time label on E_2: K is not proportional to eta,
       and its time cone is reported.
Run: python verify_302.py   (pure sympy/numpy; < 1 min)
"""
import sys
import numpy as np
import sympy as sp

ok_all = True
def report(name, ok):
    global ok_all
    ok_all &= bool(ok)
    print(("PASS " if ok else "FAIL ") + name)

rng = np.random.default_rng(302)

# ---------- S1: Jordan / adjoint identities on HS(H) ----------
n = 5
X = [ (lambda A: (A + A.conj().T)/2)(rng.normal(size=(n,n)) + 1j*rng.normal(size=(n,n))) for _ in range(4)]
I = np.eye(n)
L = lambda A: np.kron(A, I)        # phi -> A phi  (row-major vec)
R = lambda A: np.kron(I, A.T)      # phi -> phi A
J = [ (L(x)+R(x))/2 for x in X ]
AD = [ L(x)-R(x) for x in X ]
ok = True
for m in range(4):
    for k in range(4):
        C = X[m]@X[k] - X[k]@X[m]
        lhs1 = J[m]@J[k]-J[k]@J[m]; rhs1 = (L(C)-R(C))/4
        lhs2 = J[m]@AD[k]-AD[k]@J[m]; rhs2 = (L(C)+R(C))/2
        ok &= np.allclose(lhs1, rhs1) and np.allclose(lhs2, rhs2)
# sanity of vec convention
phi = rng.normal(size=(n,n))
ok &= np.allclose((L(X[0])@phi.reshape(-1)).reshape(n,n), X[0]@phi)
ok &= np.allclose((R(X[0])@phi.reshape(-1)).reshape(n,n), phi@X[0])
report("S1 [J_m,J_n]=(1/4)ad_[Xm,Xn], [J_m,ad_n]=Jord_[Xm,Xn] (random Hermitian 5x5)", ok)
# CTRL: the factor 1/4 is not 1/2
C = X[0]@X[1]-X[1]@X[0]
report("S1c CTRL wrong factor 1/2 is rejected", not np.allclose(J[0]@J[1]-J[1]@J[0], (L(C)-R(C))/2))

# ---------- S2: constant-Theta intertwining via Moyal plane waves ----------
k = sp.symbols('k0:4', real=True); p = sp.symbols('p0:4', real=True)
th = sp.symbols('t01 t02 t03 t12 t13 t23', real=True)
T = sp.zeros(4,4)
idx = [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
for v,(a,b) in zip(th, idx):
    T[a,b] = v; T[b,a] = -v
kv = sp.Matrix(k); pv = sp.Matrix(p)
# e^{ia.x} * e^{ib.x} = exp(-(i/2) a^T Theta b) e^{i(a+b).x}
ph = lambda a,b: -sp.Rational(1,2)*(a.T*T*b)[0,0]
total = ph(kv/2, pv) + ph(kv/2+pv, kv/2)
report("S2 sigma(W_k phi W_k) = e^{ik.x} sigma(phi) exactly (phase = 0)", sp.simplify(total) == 0)
# CTRL: one-sided W_k phi has a nonzero phase
report("S2c CTRL one-sided product carries phase -(1/2)k^T Theta p", sp.simplify(ph(kv,pv)) != 0)

# ---------- S3/S4: Lorentzian ambient ----------
eta = sp.diag(-1,1,1,1)
E = sp.symbols('E1:4', real=True); B = sp.symbols('B1:4', real=True)
Th = sp.Matrix([[0, E[0], E[1], E[2]],
                [-E[0], 0, B[2], -B[1]],
                [-E[1], -B[2], 0, B[0]],
                [-E[2], B[1], -B[0], 0]])   # Theta^{0i}=E_i, Theta^{ij}=eps_{ijk}B_k
K = Th.T*eta*Th          # K^{mu nu} = Theta^{a mu} eta_ab Theta^{b nu}
E2 = sum(e**2 for e in E); B2 = sum(b**2 for b in B)
ok = sp.simplify(K[0,0]-E2)==0 and sp.simplify((eta*K).trace()-2*(B2-E2))==0
report("S3 K^{00}=|E|^2 and eta_{mu nu}K^{mu nu}=2(|B|^2-|E|^2)", ok)
# K(u,u) >= 0 for timelike covector u: v = Theta u satisfies u_a v^a = 0
u = sp.Matrix(sp.symbols('u0:4', real=True))
v = Th*u
report("S3 u_a (Theta u)^a = 0 identically (so Theta u is eta-orthogonal to u^#)", sp.expand((u.T*v)[0,0])==0)
# numeric: K(u,u) >= 0 on random timelike u
okn = True
for _ in range(2000):
    e_ = rng.normal(size=3); b_ = rng.normal(size=3)
    Kn = np.array(K.subs({**dict(zip(E,e_)), **dict(zip(B,b_))}).evalf(), dtype=float) if _ < 50 else None
    if Kn is None: break
    for __ in range(40):
        s = rng.normal(size=3); u0 = np.linalg.norm(s)*(1+abs(rng.normal()))
        uu = np.r_[u0, s]
        okn &= uu@Kn@uu >= -1e-9
report("S3 K(u,u)>=0 on 2000 random eta-timelike covectors (50 random Theta)", okn)
# S4 algebraic: sum w K_i = c eta^{-1}: take 00 and eta-trace components
# 00: sum w E_i^2 = c*(-1); trace: sum w 2(B^2-E^2) = 4c  ->  sum w (E^2 + B^2) = 0
c, W1, W2 = sp.symbols('c W1 W2', real=True)  # W1 = sum w E^2, W2 = sum w B^2
sol = sp.solve([sp.Eq(W1, -c), sp.Eq(2*(W2-W1), 4*c)], [c, W2], dict=True)[0]
report("S4 matching forces sum w(|E|^2+|B|^2)=0", sp.simplify(W1 + sol[W2]) == 0)
# numeric LP: minimise residual of sum w_i K_i - c eta^{-1}, w>=0, sum w = 1, over 200 random Theta
from itertools import product
Ks = []
for _ in range(200):
    e_ = rng.normal(size=3); b_ = rng.normal(size=3)
    Tn = np.array([[0,e_[0],e_[1],e_[2]],[-e_[0],0,b_[2],-b_[1]],[-e_[1],-b_[2],0,b_[0]],[-e_[2],b_[1],-b_[0],0]])
    Ks.append(Tn.T@np.diag([-1,1,1,1.])@Tn)
try:
    from scipy.optimize import linprog
    # variables w (200), c ; equality: sum w K_i - c eta = 0 (10 comps), sum w = 1
    iu = np.triu_indices(4)
    Aeq = np.array([[Ki[i,j] for Ki in Ks] + [-np.diag([-1,1,1,1.])[i,j]] for i,j in zip(*iu)])
    Aeq = np.vstack([Aeq, np.r_[np.ones(200), 0.]])
    beq = np.r_[np.zeros(len(iu[0])), 1.]
    res = linprog(np.zeros(201), A_eq=Aeq, b_eq=beq, bounds=[(0,None)]*200+[(None,None)], method='highs')
    report("S4 LP: no positive mixture of 200 random transfers equals c*eta^{-1} (infeasible)", res.status == 2)
    # CTRL S4c: mixed signs allowed -> feasible
    res2 = linprog(np.zeros(201), A_eq=np.vstack([Aeq[:-1], np.r_[np.ones(200),0.]*0 + np.r_[np.zeros(200),1.]]),
                   b_eq=np.r_[np.zeros(len(iu[0])), 1.], bounds=[(-10,10)]*200+[(None,None)], method='highs')
    report("S4c CTRL mixed-sign weights: a solution with c=1 exists (hypothesis w>0 is needed)", res2.status == 0)
except ImportError:
    print("SKIP S4 LP (scipy absent)")

# ---------- S5: Euclidean self-dual ----------
t = sp.symbols('theta', positive=True)
for sgn, name in [(1,'self-dual'),(-1,'anti-self-dual')]:
    Ts = sp.zeros(4,4)
    Ts[0,1]=t; Ts[1,0]=-t; Ts[2,3]=sgn*t; Ts[3,2]=-sgn*t
    Ke = Ts.T*Ts
    report(f"S5 Euclidean {name} Theta: K = theta^2 * 1 exactly", sp.simplify(Ke - t**2*sp.eye(4)) == sp.zeros(4,4))
# general self-dual triple
a1,a2,a3 = sp.symbols('a1:4', real=True)
Tsd = sp.Matrix([[0,a1,a2,a3],[-a1,0,a3,-a2],[-a2,-a3,0,a1],[-a3,a2,-a1,0]])
report("S5 general real self-dual Theta: Theta^T Theta = |a|^2 * 1", sp.simplify(Tsd.T*Tsd-(a1**2+a2**2+a3**2)*sp.eye(4))==sp.zeros(4,4))
# CTRL: same Theta, Lorentzian ambient: not proportional to eta
KL = Tsd.T*eta*Tsd
report("S5c CTRL self-dual Theta with eta: K not prop. to eta^{-1}", sp.simplify(KL - KL[1,1]*eta) != sp.zeros(4,4))

# ---------- S6: rank-4 A_{4,12} point ----------
l = sp.symbols('ell', positive=True)
x = sp.symbols('x0:4', real=True)
cst = {}  # c_{kl}^m from [E0,E2]=E2,[E0,E3]=E3,[E1,E2]=E3,[E1,E3]=-E2
def setc(k_,l_,m_,val):
    cst[(k_,l_,m_)] = val; cst[(l_,k_,m_)] = -val
setc(0,2,2,1); setc(0,3,3,1); setc(1,2,3,1); setc(1,3,2,-1)
Th4 = sp.zeros(4,4)
for (k_,l_,m_),val in cst.items():
    Th4[k_,l_] += l*val*x[m_]
Keu = sp.simplify(Th4.T*Th4)
report("S6 rank-4 point, Euclidean labels: Theta^T Theta = l^2 (x2^2+x3^2) * 1", sp.simplify(Keu - l**2*(x[2]**2+x[3]**2)*sp.eye(4))==sp.zeros(4,4))
etaL = sp.diag(1,1,-1,1)   # time label on E_2
KL4 = sp.simplify(Th4.T*etaL*Th4)
prop = sp.simplify(KL4 - KL4[0,0]*etaL.inv())
report("S6 rank-4 point, time on E_2: K not proportional to eta^{-1}", prop != sp.zeros(4,4))
print("    K(time on E_2) =", KL4.subs({x[2]:1, x[3]:0, l:1}).tolist(), "at x2=1,x3=0,l=1")
ev = (KL4.subs({x[2]:1, x[3]:0, l:1})*etaL).eigenvals()
print("    eigenvalues of K*eta at that point:", ev)
sig = np.linalg.eigvalsh(np.array(KL4.subs({x[2]:1, x[3]:0, l:1}), dtype=float))
print("    signature of K there (eigs):", np.round(sig,6))
print("ALL PASS" if ok_all else "SOME CHECK FAILED")
sys.exit(0 if ok_all else 1)
