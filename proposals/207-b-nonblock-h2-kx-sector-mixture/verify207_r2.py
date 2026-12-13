"""Item 207 r2 verification (unchanged mathematics of r1; N_tot renamed N_tot per review-r1 M1; m1 line check added) (exact jets over Q(F0,F1,q0,q1,b0,b3,b4,b33,b34,b44)).
Run from anywhere:  python -B proposals/207-b-nonblock-h2-kx-sector-mixture/verify207_r2.py
Every check has an injected control that must FIRE; the run ends with VERIFY207 PASS/FAIL."""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sympy as sp
from jet207 import Rg, K, mul, inv, D, at, path, trunc, x1, x2, x3, x4, t, F0, F1, q0, q1, b0
from geom207 import fields, E_scalar, trBB, Xeta, trEv_direct, schouten, Bup
from ext207 import gamma_trace_table, trbetabeta, ricci_scalar_diag, torsion_invariants

PASS = FAIL = CTL = DEAD = 0
S = lambda v: sp.factor(K.to_sympy(v))
from jet207 import PAR
sF0, sF1, sq0, sq1, sb0 = PAR[0], PAR[1], PAR[2], PAR[3], PAR[4]   # the symbols of the coefficient field


def ok(cond, msg):
    global PASS, FAIL
    PASS += bool(cond); FAIL += (not cond)
    print(('  ok: ' if cond else '  FAIL: ') + msg, flush=True)


def ctl(fires, msg):
    global CTL, DEAD
    CTL += bool(fires); DEAD += (not fires)
    print(('  control FIRED: ' if fires else '  control DEAD: ') + msg, flush=True)


def eq(a, b):
    return sp.simplify(sp.sympify(a) - sp.sympify(b)) == 0


T0 = time.time()
print('V0 jet machinery')
p = Rg(F0) + Rg(F1)*x1**2 + t*Rg(q0)*x3
ok(mul(p, inv(p)) == Rg.one, 'jet inverse: p * inv(p) == 1 exactly')
ctl(mul(p, inv(p + x1*x2)) != Rg.one, 'inverse check bites on a wrong inverse')
T = gamma_trace_table()
gt = all(T[m][n][a][b] == -4*((m == a)*(n == b) - (m == b)*(n == a)) for m in range(4) for n in range(4) for a in range(4) for b in range(4))
ok(gt, 'tr(gamma^{mn} gamma^{ab}) = -4(d^{ma}d^{nb} - d^{mb}d^{na}) (explicit Euclidean gammas)')
ctl(not all(T[m][n][a][b] == 4*((m == a)*(n == b) - (m == b)*(n == a)) for m in range(4) for n in range(4) for a in range(4) for b in range(4)), 'gamma trace check bites on the opposite sign')

print('V1 general jets on the block-diagonal path')
f, bb = path()
Th, G, Gi, rho, sqrtG = fields(f, bb)
area = mul(bb, bb)
dA = S(at(area, 1))
ok(eq(dA, -2*sq0*sb0**2), 'delta a = d/dt sqrt(G_Sigma) = -2 Q(0) b^2')
ok(S(at(rho, 1)) == 0 and S(at(rho - mul(f, bb), 0)) == 0, 'rho_t has no first-order term (exact: rho_t = F b (1 - t^2 Q^2))')
Es = E_scalar(G, Gi, rho, sqrtG)
DEs = S(at(mul(area, Es), 1))
ok(eq(DEs, -4*sF1/sF0**3*dA), 'D[E_s] = -4 F1 F0^-3 delta a  (item-165 scalar value, re-derived)')
ctl(not eq(DEs, -16*sF1/sF0**3*dA), 'scalar coefficient -16 rejected')
BB = trBB(Th, G); Xe = Xeta(Th)
DBB, DX = S(at(mul(area, BB), 1)), S(at(mul(area, Xe), 1))
ok(DBB == 0 and DX == 0, 'D[tr(B_s B^s)] = 0 and D[X] = 0 (X channel first-order silent on Sigma)')
ok(S(at(BB + Xe, 0)) == 0, 'tr(B_s B^s) = -X at t = 0 on Sigma (recorded fibre identity)')
ctl(S(at(BB - Xe, 0)) != 0, 'fibre identity check bites on the sign +X')
Ev, trB = trEv_direct(Th, G, Gi, rho, sqrtG)
ok(all(v == Rg.zero for v in trB), 'tr B^sigma = 0 identically (jet level)')
idv = Ev - Rg(K(4))*Es - BB
ok(S(at(idv, 0)) == 0 and S(at(idv, 1)) == 0, 'tr E_v (direct from E = nabla w + w w) = 4 E_s + tr(B B), orders t^0 and t^1')
ctl(S(at(Ev - Rg(K(4))*Es + BB, 0)) != 0, 'decomposition check bites on 4E_s - tr(BB)')
DEv = S(at(mul(area, Ev), 1))
ok(eq(DEv, -16*sF1/sF0**3*dA), 'D[tr E_v] = -16 F1 F0^-3 delta a (item-165 connection value, re-derived directly)')
ok(eq(DEv, 4*DEs), 'D[tr E_v] = 4 D[E_s]: the -16 vs -4 spread is the fibre trace 4')
ctl(not eq(DEv, DEs), 'fibre-trace check bites (ratio 1 rejected)')
bt = trbetabeta(Th, G, T)
ok(S(at(bt - Rg(K(1)/2)*BB, 0)) == 0 and S(at(bt - Rg(K(1)/2)*BB, 1)) == 0, 'tr(beta_s beta^s) = 1/2 tr(B_s B^s), orders t^0, t^1 (spinor lift)')
ctl(S(at(bt + Rg(K(1)/2)*BB, 0)) != 0, 'spinor-lift check bites on -1/2')
for name, v in (('E_s', DEs), ('tr(BB)', DBB), ('tr E_v', DEv)):
    ok(not sp.sympify(v).has(sq1), 'D[%s] has no Q\'(0) dependence' % name)
print('  time %.1fs' % (time.time() - T0))

print('V2 mixtures and replica weights')
a, c, Ns, nD = sp.symbols('a c N_s n_D', real=True)
Dmix = sp.expand(a*DEv + c*DEs)
ok(eq(Dmix, -4*(4*a + c)*sF1/sF0**3*dA), 'D[a tr E_v + c E_s] = -4(4a + c) F1 F0^-3 delta a')
sol = sp.solve(sp.Eq(Dmix, 0), c)
ok(sol == [-4*a], 'for F1, q0, b0 != 0 the datum cancels iff c = -4a (the pure tr(BB) channel)')
ctl(not eq(Dmix.subs(c, -16*a), 0), 'cancellation check bites on c = -16a')
DEf = 4*DEs + S(at(mul(area, bt), 1))          # tr E_f = 4E_s + tr(beta beta) (tr gamma^{mn} = 0)
kX, Nw = 1 - nD/2, Ns + 2 - 4*nD
Dw = sp.expand(Ns*DEs + 1*DEv - 2*DEs - nD*DEf)   # weights: scalars 1, vector 1, ghosts -2, Dirac -1
ok(eq(Dw, -4*Nw*sF1/sF0**3*dA), 'weighted datum = -4 N_tot F1 F0^-3 delta a, N_tot = N_s + 2 - 4 n_D')
idok = True
for k in (0, 1, 6, 13):                                  # n_D = 0 trace identity at several N_s
    idw_chk = Rg(K(k))*Es + Ev - Rg(K(2))*Es - (Rg(K(k + 2))*Es + BB)
    idok = idok and S(at(idw_chk, 0)) == 0 and S(at(idw_chk, 1)) == 0
ok(idok, 'n_D = 0, N_s in {0,1,6,13}: sum_s w_s tr E_s = N_tot E_s + kappa_X tr(BB), kappa_X = 1 (t^0, t^1)')
ok(not Dw.has(sp.Symbol('kappa_X')) and eq(sp.diff(Dw, nD), 16*sF1/sF0**3*dA), 'the weighted datum depends on n_D only through N_tot (kappa_X drops out)')
ok(eq(Dw.subs({Ns: 6, nD: 2}), 0) and eq(kX.subs(nD, 2), 0) and Nw.subs({Ns: 6, nD: 2}) == 0, '(N_s, n_D) = (6, 2): N_tot = 0 = kappa_X, weighted datum 0')
ok(all(not eq(Dw.subs({Ns: k, nD: 0}), 0) for k in range(0, 40)), 'n_D = 0: weighted datum nonzero for N_s = 0..39 (N_tot >= 2)')
ctl(eq(Dw.subs({Ns: 6, nD: 1}), 0) is False, 'content check bites: (6,1) gives a nonzero datum')
ok(all(Nw.subs({Ns: 4*k - 2, nD: k}) == 0 and eq(Dw.subs({Ns: 4*k - 2, nD: k}), 0) for k in range(1, 9)), 'N_tot = 0 and weighted datum 0 on the whole line N_s + 2 = 4 n_D, e.g. (2,1), (6,2), (10,3) (review m1)')
ok([k for k in range(1, 9) if kX.subs(nD, k) == 0] == [2], 'on that line kappa_X = 0 only at n_D = 2, i.e. (6,2)')
ctl(Nw.subs({Ns: 6, nD: 1}) != 0 and Nw.subs({Ns: 3, nD: 1}) != 0, 'line check bites: (6,1), (3,1) off the line give N_tot != 0')

print('V3 Ricci scalar of G and the Weitzenboeck split')
Ric = ricci_scalar_diag(G, Gi)
DR = S(at(mul(area, Ric), 1))
ok(eq(DR, 8*sb0**2*(sF0*sq1 + 4*sF1*sq0)/sF0**3), 'D[R_G] = 8 b^2 (F0 Q\'(0) + 4 F1 Q(0)) F0^-3')
ok(eq(DR.subs(sq1, 0), -16*sF1/sF0**3*dA) and eq(DEs, DR.subs(sq1, 0)/4), 'Q\'(0) = 0: D[E_s] = (1/4) D[R_G]')
ctl(not eq(DEs, DR/4), 'the equality fails for Q\'(0) != 0 (q1 tooth)')
TT, TTp = torsion_invariants(f, bb, G, Gi)
W = Rg(K(1)/4)*Ric + Rg(K(1)/16)*TT + Rg(K(1)/8)*TTp
ok(S(at(Es - W, 0)) == 0, 'Weitzenboeck identity E_s = R_G/4 + TT/16 + TT\'/8 at t = 0 on Sigma')
res = S(at(mul(area, Es - W), 1))
ok(eq(res, -2*sb0**2*sq1/sF0**2), 'first-order Weitzenboeck residue = -2 b^2 Q\'(0) F0^-2 (vanishes iff Q\'(0) = 0)')
ok(S(at(mul(area, TT), 1)) == 0 and S(at(mul(area, TTp), 1)) == 0 and S(at(TT - Xe, 0)) == 0, 'D[TT] = D[TT\'] = 0, TT = X at t = 0')
ctl(S(at(Es - W + Rg(K(1)/8)*TTp, 0)) != 0, 'Weitzenboeck check bites when the TT\' term is dropped')
h = Rg.one + Rg(K(2))*x1 - Rg(K(3))*x3 + Rg(K(5))*x2*x4 + Rg(K(7))*x1**2 - x4**2
Gc = [[mul(h, h) if i == j else Rg.zero for j in range(4)] for i in range(4)]
Gci = [[inv(Gc[i][i]) if i == j else Rg.zero for j in range(4)] for i in range(4)]
lap = sum((D(D(h, i), i) for i in range(4)), Rg.zero)
Rc = ricci_scalar_diag(Gc, Gci)
ok(S(at(Rc + Rg(K(6))*mul(inv(h), inv(h), inv(h), lap), 0)) == 0, 'Ricci routine: conformally flat R = -6 h^-3 Lap h')
ctl(S(at(Rc - Rg(K(6))*mul(inv(h), inv(h), inv(h), lap), 0)) != 0, 'Ricci validation bites on +6')

print('V4 Poisson members of the path (Schouten bracket, accurate to x-degree 1)')
Sch = schouten(Th)
coef = [K.to_sympy(cf) for comp in Sch.values() for m, cf in comp.items() if sum(m[:4]) <= 1]
ok(all(sp.simplify(v.subs(sq1, 0)) == 0 for v in coef), 'Q\'(0) = 0: Schouten bracket vanishes through x-degree 1 at orders t^0, t^1')
nz = [sp.factor(v) for v in coef if sp.simplify(v) != 0]
ok(len(nz) > 0 and all(v.has(sq1) for v in nz), 'Q\'(0) != 0: nonzero Schouten components, each proportional to Q\'(0): %s' % sorted(set(map(str, nz)))[:3])
ctl(len(nz) > 0, 'Schouten probe alive (non-Poisson direction detected)')

print('V5 teeth outside the class (the silence of the X channel is class-specific)')
r2 = x1**2 + x2**2
for tag, kw in (('non-radial F (F += x1/3)', dict(F=Rg(F0) + Rg(F1)*r2 + Rg(K(1)/3)*x1)),
                ('Q depending on x3 (Q += x3/5)', dict(Q=Rg(q0) + Rg(q1)*r2 + Rg(K(1)/5)*x3))):
    f_, b_ = path(**kw)
    Th_, G_, Gi_, rho_, sG_ = fields(f_, b_)
    a_ = mul(b_, b_)
    dx = S(at(mul(a_, Xeta(Th_)), 1)); dbb = S(at(mul(a_, trBB(Th_, G_)), 1))
    ctl(dx != 0 or dbb != 0, '%s: D[X] = %s, D[tr BB] = %s (nonzero: probe has teeth)' % (tag, str(dx)[:60], str(dbb)[:60]))

print('SUMMARY')
print('  D[E_s]   =', DEs)
print('  D[trE_v] =', DEv, '| D[trBB] =', DBB, '| D[X] =', DX)
print('  D[R_G]   =', DR, '| Weitzenboeck residue =', res)
print('  weighted =', sp.factor(Dw))
print('CONTROLS fired=%d dead=%d' % (CTL, DEAD))
print('VERIFY207 %s (PASS=%d FAIL=%d) time %.1fs' % ('PASS' if FAIL == 0 and DEAD == 0 else 'FAIL', PASS, FAIL, time.time() - T0))
