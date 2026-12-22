"""Item 257: exact identities used by the P_A locality lemma.

C1  rho-weighted operator D = -rho^{-1} d_mu(rho G^{mu nu} d_nu) equals
    -(nabla+omega)^2 + E on the metric G with omega = (1/2) d sigma,
    E = (1/2) Lap_G sigma + (1/4)|d sigma|_G^2, sigma = ln(rho/sqrt G);
    and e^{sigma/2} D e^{-sigma/2} = -Lap_G + E (drift removed by a
    multiplication).  Checked for a general (non-diagonal) 2D metric and
    general rho, and for a diagonal 4D metric with general functions.
C2  For G^{-1} = Theta^T Theta (Euclidean, Theta antisymmetric invertible
    4x4): sqrt(det G) = rho^2 with rho = 1/|Pf Theta|, hence sigma = -ln rho
    and the G-volume per matrix state (trace density rho/(2 pi)^2) is
    (2 pi)^2 rho: a function of rho alone.
C3  First-order change of the eta- and G-contracted magnitudes
    (1/2) Theta_{mu nu} Theta^{mu nu} about the constant block on
    delta rho = 0: equal to 2 theta1 F12 (theta1^2 - theta2^2)
    (eta) - nonzero off the isotropic locus; and along the constant relative
    rescaling theta1(1+e), theta2(1-e): 2e(theta1^2-theta2^2) (eta),
    -2e(theta1^-2 - theta2^-2) (G).  Control: Pf (i.e. rho) is stationary.
"""
import sympy as sp

ok = True
def check(name, expr):
    global ok
    e = sp.simplify(expr)
    good = (e == 0)
    ok &= good
    print(f"{name}: {'PASS' if good else 'FAIL'}  residual={e}")

# ---------- C1 in 2D, general symmetric metric ----------
x, y = sp.symbols('x y', real=True)
X = [x, y]
a = sp.Function('a')(x, y); b = sp.Function('b')(x, y); c = sp.Function('c')(x, y)
rho = sp.exp(sp.Function('l')(x, y))           # rho > 0
phi = sp.Function('phi')(x, y)
Ginv = sp.Matrix([[a, b], [b, c]])              # G^{mu nu}
detGinv = Ginv.det()
sqrtG = 1/sp.sqrt(detGinv)                      # sqrt(det G_{mu nu})

def D_op(f):
    return -sum(sp.diff(rho*sum(Ginv[m, n]*sp.diff(f, X[n]) for n in range(2)), X[m]) for m in range(2))/rho

def lapG(f):
    return sum(sp.diff(sqrtG*sum(Ginv[m, n]*sp.diff(f, X[n]) for n in range(2)), X[m]) for m in range(2))/sqrtG

sigma = sp.log(rho) - sp.log(sqrtG)
dsig = [sp.diff(sigma, v) for v in X]
grad2 = sum(Ginv[m, n]*dsig[m]*dsig[n] for m in range(2) for n in range(2))
E = sp.Rational(1, 2)*lapG(sigma) + sp.Rational(1, 4)*grad2
omega = [sp.Rational(1, 2)*d for d in dsig]
# -(nabla+omega)^2 f = -Lap f - 2 omega.grad f - (div omega) f - |omega|^2 f
def covlap(f):
    om_grad = sum(Ginv[m, n]*omega[m]*sp.diff(f, X[n]) for m in range(2) for n in range(2))
    div_om = sum(sp.diff(sqrtG*sum(Ginv[m, n]*omega[n] for n in range(2)), X[m]) for m in range(2))/sqrtG
    om2 = sum(Ginv[m, n]*omega[m]*omega[n] for m in range(2) for n in range(2))
    return lapG(f) + 2*om_grad + div_om*f + om2*f
check("C1a 2D  D = -(nabla+omega)^2 + E, omega=dsigma/2", D_op(phi) - (-covlap(phi) + E*phi))
conj = sp.exp(sigma/2)*D_op(sp.exp(-sigma/2)*phi)
check("C1b 2D  e^{s/2} D e^{-s/2} = -Lap_G + E", conj - (-lapG(phi) + E*phi))
# curvature of omega: d omega = 0
check("C1c 2D  d omega = 0", sp.diff(omega[1], x) - sp.diff(omega[0], y))

# ---------- C1 in 4D, diagonal metric, general functions ----------
xs = sp.symbols('x1:5', real=True)
gfun = [sp.exp(sp.Function(f'g{i}')(*xs)) for i in range(4)]   # G^{ii} > 0
rho4 = sp.exp(sp.Function('L')(*xs))
psi = sp.Function('psi')(*xs)
sqrtG4 = 1/sp.sqrt(gfun[0]*gfun[1]*gfun[2]*gfun[3])
def D4(f):
    return -sum(sp.diff(rho4*gfun[m]*sp.diff(f, xs[m]), xs[m]) for m in range(4))/rho4
def lap4(f):
    return sum(sp.diff(sqrtG4*gfun[m]*sp.diff(f, xs[m]), xs[m]) for m in range(4))/sqrtG4
sig4 = sp.log(rho4) - sp.log(sqrtG4)
E4 = sp.Rational(1, 2)*lap4(sig4) + sp.Rational(1, 4)*sum(gfun[m]*sp.diff(sig4, xs[m])**2 for m in range(4))
conj4 = sp.exp(sig4/2)*D4(sp.exp(-sig4/2)*psi)
check("C1d 4D  e^{s/2} D e^{-s/2} = -Lap_G + E", sp.expand(sp.simplify(conj4 - (-lap4(psi) + E4*psi))))

# ---------- C2: sqrt det G = rho^2 for G^{-1} = Theta^T Theta ----------
t = sp.symbols('t1:7', real=True)
Th = sp.Matrix([[0, t[0], t[1], t[2]], [-t[0], 0, t[3], t[4]], [-t[1], -t[3], 0, t[5]], [-t[2], -t[4], -t[5], 0]])
Pf = t[0]*t[5] - t[1]*t[4] + t[2]*t[3]
check("C2a det(Theta) = Pf^2", Th.det() - Pf**2)
Ginv4 = Th.T*Th
check("C2b det(G^{-1}) = Pf^4  (so sqrt det G = rho^2)", Ginv4.det() - Pf**4)
print("C2c G-volume per matrix state = sqrt(G) * (2 pi)^2 / rho = (2 pi)^2 rho  [rho = 1/|Pf|]")

# ---------- C3: cutoff magnitudes on delta rho = 0 ----------
th1, th2, e = sp.symbols('theta1 theta2 epsilon', positive=True)
F = sp.Matrix(4, 4, lambda i, j: 0)
Fs = {}
for i in range(4):
    for j in range(i+1, 4):
        Fs[(i, j)] = sp.Symbol(f'F{i+1}{j+1}')
        F[i, j] = Fs[(i, j)]; F[j, i] = -Fs[(i, j)]
Thb = sp.Matrix([[0, th1, 0, 0], [-th1, 0, 0, 0], [0, 0, 0, th2], [0, 0, -th2, 0]])
dTh = -Thb*F*Thb                                   # delta Theta = -Theta F Theta
eta_mag = lambda T: sp.Rational(1, 2)*sum(T[i, j]**2 for i in range(4) for j in range(4))
d_eta = sp.expand(sp.diff(eta_mag(Thb + e*dTh), e).subs(e, 0))
Pf_of = lambda T: T[0, 1]*T[2, 3] - T[0, 2]*T[1, 3] + T[0, 3]*T[1, 2]
d_Pf = sp.expand(sp.diff(Pf_of(Thb + e*dTh), e).subs(e, 0))
print("C3a delta Pf =", sp.factor(d_Pf), "   delta(eta-magnitude) =", sp.factor(d_eta))
sol = sp.solve(d_Pf, Fs[(2, 3)])[0]                # impose delta rho = 0 (delta Pf = 0)
res = sp.factor(d_eta.subs(Fs[(2, 3)], sol))
print("C3b on delta rho = 0: delta(eta-magnitude) =", res)
check("C3b' equals 2*theta1*F12*(theta1^2-theta2^2)", res - 2*th1*Fs[(0, 1)]*(th1**2 - th2**2))
# rescaling path
Th_e = sp.Matrix([[0, th1*(1+e), 0, 0], [-th1*(1+e), 0, 0, 0], [0, 0, 0, th2*(1-e)], [0, 0, -th2*(1-e), 0]])
check("C3c rescaling: delta Pf = 0 at first order", sp.diff(Pf_of(Th_e), e).subs(e, 0))
check("C3d rescaling: delta(eta-mag) = 2(theta1^2-theta2^2)", sp.diff(eta_mag(Th_e), e).subs(e, 0) - 2*(th1**2 - th2**2))
Ge = (Th_e.T*Th_e).inv()
Glow = lambda T: Ge*T*Ge                          # Theta_{mu nu} = G T G (G symmetric)
Gmag = sp.Rational(1, 2)*sum((Glow(Th_e))[i, j]*Th_e[i, j] for i in range(4) for j in range(4))
check("C3e rescaling: delta(G-mag) = -2(theta1^-2-theta2^-2)", sp.simplify(sp.diff(Gmag, e).subs(e, 0) + 2*(th1**-2 - th2**-2)))
# teeth: on the isotropic locus both vanish
check("C3f tooth: isotropic locus theta1=theta2 -> eta-variation 0", res.subs(th2, th1))
nz = res.subs({th1: 2, th2: 1, Fs[(0, 1)]: 1})
print("C3g tooth: off isotropic (theta1=2,theta2=1,F12=1) eta-variation =", nz, "(nonzero expected)")
ok &= (nz != 0)
print("ALL", "PASS" if ok else "FAIL")
