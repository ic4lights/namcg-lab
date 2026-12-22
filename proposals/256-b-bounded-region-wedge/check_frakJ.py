"""Item 256: the linearised tree-level equation of the Moser paragraph, frakJ^nu = rho^{-1} d_mu(rho G^{mu nu}),
equals the linearised Yang-Mills equation E^nu = Theta^{mu c} d_c Theta^{mu nu} (eta = delta), about the constant block.
Run: python check_frakJ.py"""
import sympy as sp, sys
sys.path.insert(0, '.')
import verify256 as v
X = v.X; th1, th2 = v.th1, v.th2
eps = sp.Symbol('eps')
vp = [sp.Function('w%d' % (a+1))(*X) for a in range(4)]
d = v.fields_from_varpi(vp, th1, th2)
Tb, F, J = d['Tb'], d['F'], d['J']
Th = Tb - eps*Tb*F*Tb
def pf(M): return M[0, 1]*M[2, 3] - M[0, 2]*M[1, 3] + M[0, 3]*M[1, 2]
rho = 1/pf(Th)
Ginv = Th*Th.T
frakJ = [sp.diff((sum(sp.diff(rho*Ginv[m, n], X[m]) for m in range(4))/rho), eps).subs(eps, 0) for n in range(4)]
E = [sum(Tb[nu, c]*sp.diff((-Tb*F*Tb)[nu, mu], X[c]) for nu in range(4) for c in range(4)) for mu in range(4)]
for s in (1, -1):
    if all(sp.expand(frakJ[n] - s*E[n]) == 0 for n in range(4)):
        print('PASS linearised frakJ^nu = %+d * E^nu identically (generic varpi, symbolic theta)' % s); break
else:
    diff = [sp.simplify(frakJ[n] - E[n]) for n in range(4)]
    print('NOT EQUAL; residual', diff[0]); sys.exit(1)
# index form used in the payload: J_nu = wbar_{alpha nu} frakJ^alpha ; Ric = 1/2 dd tau - 1/2 (wbar_{mu a} d_a J_nu + wbar_{nu a} d_a J_mu)
wb, Gi, tau = d['wb'], d['Gi'], d['tau']
Jp = [sum(wb[a, n]*frakJ[a] for a in range(4)) for n in range(4)]
ok1 = all(sp.expand(Jp[n] - J[n]) == 0 for n in range(4))
print(('PASS' if ok1 else 'FAIL') + ' J_nu = wbar_{alpha nu} frakJ^alpha_(1)'); 
if not ok1: sys.exit(1)
Ric = v.ricci_lin(d['h'], Gi)
ok2 = all(sp.expand(Ric[m, n] - (sp.Rational(1, 2)*sp.diff(tau, X[m], X[n]) - sp.Rational(1, 2)*sum(wb[m, a]*sp.diff(Jp[n], X[a]) + wb[n, a]*sp.diff(Jp[m], X[a]) for a in range(4)))) == 0 for m in range(4) for n in range(4))
print(('PASS' if ok2 else 'FAIL') + ' R1_{mu nu} = 1/2 d_mu d_nu tau - 1/2 (wbar_{mu a} d_a J_nu + wbar_{nu a} d_a J_mu) (generic varpi)')
if not ok2: sys.exit(1)
# tooth: the opposite relative sign fails
ok3 = any(sp.expand(Ric[m, n] - (sp.Rational(1, 2)*sp.diff(tau, X[m], X[n]) + sp.Rational(1, 2)*sum(wb[m, a]*sp.diff(Jp[n], X[a]) + wb[n, a]*sp.diff(Jp[m], X[a]) for a in range(4)))) != 0 for m in range(4) for n in range(4))
print(('PASS' if ok3 else 'FAIL') + ' tooth: the opposite sign of the J term is rejected')
