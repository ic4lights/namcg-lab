#!/usr/bin/env python3
"""Item 175: Einstein tensor of ch13 eq:sss, conventions of ch02 eq:christoffel/eq:riemann/eq:einstein-tensor.

Checks the mixed components G^t_t, G^r_r, G^theta_theta, G^phi_phi of
ds^2 = -f dt^2 + dr^2/f + r^2 dOmega^2 from first principles, and compares with
  printed (ch13 L46-51):   G^t_t = G^r_r = -(1-f-rf')/r^2,   G^th_th = -(rf''+2f')/(2r)
  corrected:               G^th_th = +(rf''+2f')/(2r)
Controls: de Sitter (G = -Lambda delta, with ch13 L9 field equation G + Lambda g = 8 pi G T),
Schwarzschild (0), SdS eq:SdS, Reissner-Nordstrom (traceless, G^th_th = -G^t_t), unit 2-sphere
(R = +2, Riemann sign convention), contracted Bianchi identity, and teeth: the printed sign must fail.
Then the ch13 profiles eq:mass-function, eq:f-reg, eq:f-core.
"""
import sympy as sp

t, r, th, ph = sp.symbols('t r theta phi')
L, M, r0, Q, k = sp.symbols('Lambda M r_0 Q k', positive=True)
f = sp.Function('f')(r)
X = [t, r, th, ph]
FAIL = []


def check(name, cond):
    print(('PASS ' if cond else 'FAIL ') + name)
    if not cond:
        FAIL.append(name)


def christoffel(g, X):
    n = len(X)
    gi = sp.simplify(g.inv())
    G = [[[sp.simplify(sum(gi[a, s] * (sp.diff(g[b, s], X[c]) + sp.diff(g[c, s], X[b]) - sp.diff(g[b, c], X[s]))
                           for s in range(n)) / 2) for c in range(n)] for b in range(n)] for a in range(n)]
    return gi, G


def ricci(g, X):
    """R^rho_{sigma mu nu} = d_mu Gam^rho_{nu sigma} - d_nu Gam^rho_{mu sigma} + Gam^rho_{mu lam}Gam^lam_{nu sigma}
    - Gam^rho_{nu lam}Gam^lam_{mu sigma};  R_{mu nu} = R^rho_{mu rho nu}  (ch02 eq:riemann)."""
    n = len(X)
    gi, Gam = christoffel(g, X)

    def Riem(rho, sig, mu, nu):
        e = sp.diff(Gam[rho][nu][sig], X[mu]) - sp.diff(Gam[rho][mu][sig], X[nu])
        e += sum(Gam[rho][mu][l] * Gam[l][nu][sig] - Gam[rho][nu][l] * Gam[l][mu][sig] for l in range(n))
        return e
    Ric = sp.Matrix(n, n, lambda m, v: sp.simplify(sum(Riem(p, m, p, v) for p in range(n))))
    Rs = sp.simplify(sum(gi[a, b] * Ric[a, b] for a in range(n) for b in range(n)))
    return gi, Ric, Rs


def einstein_mixed(g, X):
    gi, Ric, Rs = ricci(g, X)
    Gdn = Ric - g * Rs / 2
    Gmix = sp.simplify(gi * Gdn)          # G^mu_nu = g^{mu a} G_{a nu}
    return Gmix, Rs


# --- convention control: unit 2-sphere has R = +2 under eq:riemann
a, b = sp.symbols('a b')
g2 = sp.diag(1, sp.sin(a) ** 2)
_, _, R2 = ricci(g2, [a, b])
check('unit 2-sphere R = +2 (ch02 eq:riemann sign)', sp.simplify(R2 - 2) == 0)

# --- general static spherical metric eq:sss
g = sp.diag(-f, 1 / f, r ** 2, r ** 2 * sp.sin(th) ** 2)
Gm, Rs = einstein_mixed(g, X)
fp, fpp = sp.diff(f, r), sp.diff(f, r, 2)
Gtt, Grr, Gthth, Gphph = [sp.simplify(Gm[i, i]) for i in range(4)]
print('G^t_t   =', sp.factor(Gtt))
print('G^r_r   =', sp.factor(Grr))
print('G^th_th =', sp.factor(Gthth))
print('G^ph_ph =', sp.factor(Gphph))
print('R       =', sp.factor(Rs))
offdiag = all(sp.simplify(Gm[i, j]) == 0 for i in range(4) for j in range(4) if i != j)
check('G^mu_nu diagonal', offdiag)

printed_tt = -(1 - f - r * fp) / r ** 2
printed_thth = -(r * fpp + 2 * fp) / (2 * r)
corrected_thth = +(r * fpp + 2 * fp) / (2 * r)

check('G^t_t = printed -(1-f-rf\')/r^2', sp.simplify(Gtt - printed_tt) == 0)
check('G^r_r = printed -(1-f-rf\')/r^2', sp.simplify(Grr - printed_tt) == 0)
check('G^th_th = corrected +(rf\'\'+2f\')/(2r)', sp.simplify(Gthth - corrected_thth) == 0)
check('G^ph_ph = G^th_th', sp.simplify(Gphph - Gthth) == 0)
check('TEETH: G^th_th != printed -(rf\'\'+2f\')/(2r) for general f', sp.simplify(Gthth - printed_thth) != 0)
check('trace: R = -G^mu_mu (4D)', sp.simplify(Rs + (Gtt + Grr + Gthth + Gphph)) == 0)

# --- contracted Bianchi identity nabla_mu G^mu_r = 0 for a static diagonal G^mu_nu:
#     d_r G^r_r + (f'/(2f))(G^r_r - G^t_t) + (2/r)(G^r_r - G^th_th) = 0
def bianchi(Gt, Gr, Gth):
    return sp.simplify(sp.diff(Gr, r) + fp / (2 * f) * (Gr - Gt) + 2 / r * (Gr - Gth))

check('Bianchi residual vanishes with corrected G^th_th', bianchi(printed_tt, printed_tt, corrected_thth) == 0)
res_flip = bianchi(printed_tt, printed_tt, printed_thth)
print('Bianchi residual with printed G^th_th =', sp.factor(res_flip))
check('TEETH: Bianchi fails with printed G^th_th', res_flip != 0)


def comps(fx, thth):
    sub = lambda e: sp.simplify(e.subs(f, fx).doit())
    return sub(printed_tt), sub(thth)


# --- positive controls
fdS = 1 - L * r ** 2 / 3
tt, thc = comps(fdS, corrected_thth)
_, thp = comps(fdS, printed_thth)
print('de Sitter: G^t_t =', tt, ' corrected G^th_th =', thc, ' printed G^th_th =', thp)
check('de Sitter: G^t_t = -Lambda', sp.simplify(tt + L) == 0)
check('de Sitter: corrected G^th_th = -Lambda', sp.simplify(thc + L) == 0)
check('TEETH de Sitter: printed G^th_th = +Lambda != -Lambda', sp.simplify(thp - L) == 0)
# direct: de Sitter G^mu_nu from scratch equals -Lambda delta (ch13 L9: G + Lambda g = 0 in vacuum)
GdS, _ = einstein_mixed(g.subs(f, fdS).doit(), X)
check('de Sitter direct: G^mu_nu = -Lambda delta', sp.simplify(GdS + L * sp.eye(4)) == sp.zeros(4))

fS = 1 - 2 * M / r
tt, thc = comps(fS, corrected_thth)
_, thp = comps(fS, printed_thth)
check('Schwarzschild: G^t_t = 0', tt == 0)
check('Schwarzschild: corrected G^th_th = 0', thc == 0)
print('Schwarzschild: printed G^th_th =', thp, '(f\'\'r+2f\' = 0, so Schwarzschild cannot detect the sign)')

fSdS = 1 - 2 * M / r - L * r ** 2 / 3          # eq:SdS
tt, thc = comps(fSdS, corrected_thth)
_, thp = comps(fSdS, printed_thth)
check('SdS eq:SdS: G^t_t = -Lambda', sp.simplify(tt + L) == 0)
check('SdS eq:SdS: corrected G^th_th = -Lambda', sp.simplify(thc + L) == 0)
check('TEETH SdS: printed G^th_th = +Lambda', sp.simplify(thp - L) == 0)

fRN = 1 - 2 * M / r + Q ** 2 / r ** 2
tt, thc = comps(fRN, corrected_thth)
_, thp = comps(fRN, printed_thth)
print('RN: G^t_t =', tt, ' corrected G^th_th =', thc, ' printed =', thp)
check('RN: Maxwell stress traceless -> corrected G^th_th = -G^t_t = Q^2/r^4',
      sp.simplify(thc + tt) == 0 and sp.simplify(thc - Q ** 2 / r ** 4) == 0)
check('TEETH RN: printed G^th_th = G^t_t (trace nonzero)', sp.simplify(thp - tt) == 0)

# --- ch13 profiles
m = sp.Function('m')(r)
fm = 1 - 2 * m / r - L * r ** 2 / 3             # eq:mass-function
tt, thc = comps(fm, corrected_thth)
print('eq:mass-function: G^t_t =', sp.factor(tt), ';  G^th_th =', sp.factor(thc))
check('eq:mass-function: G^t_t = -2m\'/r^2 - Lambda',
      sp.simplify(tt - (-2 * sp.diff(m, r) / r ** 2 - L)) == 0)
check('eq:mass-function: G^th_th = -m\'\'/r - Lambda',
      sp.simplify(thc - (-sp.diff(m, r, 2) / r - L)) == 0)

freg = 1 - 2 * M * r ** 2 / (r ** 3 + r0 ** 3) - L * r ** 2 / 3     # eq:f-reg
tt, thc = comps(freg, corrected_thth)
_, thp = comps(freg, printed_thth)
print('eq:f-reg: G^t_t =', sp.factor(tt))
print('eq:f-reg: corrected G^th_th =', sp.factor(thc))
lim_tt, lim_thc, lim_thp = [sp.limit(e, r, 0) for e in (tt, thc, thp)]
print('eq:f-reg r->0: G^t_t ->', lim_tt, '; corrected G^th_th ->', lim_thc, '; printed G^th_th ->', lim_thp)
check('eq:f-reg centre: G^mu_nu -> -(Lambda + 6M/r0^3) delta (de Sitter core, isotropic)',
      sp.simplify(lim_tt + L + 6 * M / r0 ** 3) == 0 and sp.simplify(lim_thc - lim_tt) == 0)
check('TEETH eq:f-reg centre: printed G^th_th -> +(Lambda + 6M/r0^3) (anisotropic, wrong)',
      sp.simplify(lim_thp - L - 6 * M / r0 ** 3) == 0)
lim_inf = [sp.limit(e, r, sp.oo) for e in (tt, thc)]
check('eq:f-reg r->oo: G^t_t, G^th_th -> -Lambda', all(sp.simplify(e + L) == 0 for e in lim_inf))
check('eq:f-reg: Bianchi with corrected sign', sp.simplify(
    (sp.diff(tt, r) + 2 / r * (tt - thc))) == 0)

fcore = 1 - L * r ** 2 / 3 - 2 * M * r ** 2 / r0 ** 3                # eq:f-core (truncated)
tt, thc = comps(fcore, corrected_thth)
_, thp = comps(fcore, printed_thth)
Leffc = L + 6 * M / r0 ** 3
check('eq:f-core: G^t_t = corrected G^th_th = -(Lambda + 6M/r0^3)',
      sp.simplify(tt + Leffc) == 0 and sp.simplify(thc + Leffc) == 0)
check('TEETH eq:f-core: printed G^th_th = +(Lambda + 6M/r0^3)', sp.simplify(thp - Leffc) == 0)
# Exercise 2 (ch13 L369-371): R at r=0 from eq:f-core, Lambda=0
Rcore = sp.simplify(Rs.subs(f, fcore.subs(L, 0)).doit())
print('Exercise 2: R(eq:f-core, Lambda=0) =', Rcore)
check('Exercise 2: R = 24M/r0^3, finite for r0 != 0', sp.simplify(Rcore - 24 * M / r0 ** 3) == 0)
Rtrace_printed = sp.simplify(-(2 * tt + 2 * thp).subs(L, 0))
print('Exercise 2 via trace of printed eq:G-sss: R =', Rtrace_printed)
check('TEETH Exercise 2: trace of printed eq:G-sss gives R = 0 (wrong)', Rtrace_printed == 0)

print()
print('SUMMARY: %d FAIL' % len(FAIL) if FAIL else 'SUMMARY: ALL PASS')
raise SystemExit(1 if FAIL else 0)
