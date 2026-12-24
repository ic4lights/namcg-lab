"""Item 269 r2 add-on: the explicit F2 witness eps_12 = eps_21 = 1 with k in the (t,z)-plane.

Usage (repo root): python proposals/269-thm-mT-on-shell/onshell_check_r2.py [seed]
Signature (-,+,+,+); E[T] is ch07 eq:einstein-op. k^mu = (w,0,0,q) (index up), m_T^2 = -k.k = w^2 - q^2.
Checks, for timelike (m^2>0), spacelike (m^2<0) and null (m^2=0) k, in the rest/standard frame and at
random rational (w,q):
  traceless, symmetric, transverse k^mu eps_{mu nu} = 0; div T0 = 0; E[T0] = m^2 T0 (so T0 solves eq:FP-eom
  and its traceless projection); T0(0) = eps != 0 and eps is not a multiple of eta; the contraction
  E(0)_{mu nu} u^mu u^nu = m^2 eps_uu is axis-dependent exactly when m^2 != 0 (u_a=(1,0,0,0), u_b=(3,2,2,0)).
Positive controls must FIRE.
"""
import sys, random
import sympy as sp

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 20261222
random.seed(seed)
print('seed', seed)
eta = sp.diag(-1, 1, 1, 1)
X = sp.symbols('x0:4', real=True)
FAIL = []
npass = nctrl = 0


def ok(name, cond):
    global npass
    print(('PASS ' if cond else 'FAIL ') + name)
    if cond:
        npass += 1
    else:
        FAIL.append(name)


def ctrl(name, fired):
    global nctrl
    print(('CTRL-FIRED ' if fired else 'CTRL-DEAD ') + name)
    if fired:
        nctrl += 1
    else:
        FAIL.append('dead control ' + name)


def d(f, mu):
    return sp.diff(f, X[mu])


def box(f):
    return sum(eta[a, a] * d(d(f, a), a) for a in range(4))


def div(T):
    return [sum(eta[r, r] * d(T[r, n], r) for r in range(4)) for n in range(4)]


def E_op(T):
    dv = div(T)
    s = sum(eta[n, n] * d(dv[n], n) for n in range(4))
    return sp.Matrix(4, 4, lambda m, n: sp.simplify(box(T[m, n]) - d(dv[n], m) - d(dv[m], n) + eta[m, n] * s))


def trace(M):
    return sp.simplify(sum(eta[a, a] * M[a, a] for a in range(4)))


def transverse(k, eps):  # k index up, eps indices down
    return all(sp.simplify(sum(k[m] * eps[m, n] for m in range(4))) == 0 for n in range(4))


def uu(M, u):
    return sp.simplify(sum(M[a, b] * u[a] * u[b] for a in range(4) for b in range(4)))


EPS = sp.zeros(4, 4); EPS[1, 2] = EPS[2, 1] = 1
u_a = [1, 0, 0, 0]
u_b = [3, 2, 2, 0]
assert -u_b[0] ** 2 + u_b[1] ** 2 + u_b[2] ** 2 + u_b[3] ** 2 == -1  # unit timelike


def witness(tag, w, q, eps=EPS, report=True):
    k = [w, 0, 0, q]
    m2 = sp.nsimplify(w ** 2 - q ** 2)
    kdn = [eta[a, a] * k[a] for a in range(4)]
    kx = sum(kdn[a] * X[a] for a in range(4))
    T0 = eps * sp.cos(kx)
    E = E_op(T0)
    res = dict(sym=eps == eps.T, traceless=trace(eps) == 0, transverse=transverse(k, eps),
               div=all(sp.simplify(v) == 0 for v in div(T0)),
               onshell=sp.simplify(E - m2 * T0) == sp.zeros(4, 4),
               tproj=sp.simplify((E - m2 * T0) - trace(E - m2 * T0) / 4 * eta) == sp.zeros(4, 4),
               nonzero=T0.subs({x: 0 for x in X}) == eps and eps != sp.zeros(4, 4),
               not_eta=sp.Matrix(eps).rank() > 0 and sp.simplify(eps - (trace(eps) / 4) * eta) != sp.zeros(4, 4))
    E0 = E.subs({x: 0 for x in X})
    diffc = sp.simplify(uu(E0, u_b) - uu(E0, u_a))
    res['axis'] = (diffc != 0) == (m2 != 0)
    if report:
        kind = 'timelike' if m2 > 0 else ('spacelike' if m2 < 0 else 'null')
        for key, v in res.items():
            ok('%s [%s, k=(%s,0,0,%s), m^2=%s] %s' % (tag, kind, w, q, m2, key), v)
        print('INFO %s m^2=%s  E(0)_uu(u_b)-E(0)_uu(u_a) = %s (= 8 m^2)' % (tag, m2, diffc))
        ok('%s contraction difference equals 8 m^2' % tag, sp.simplify(diffc - 8 * m2) == 0)
    return res


# standard frames
witness('rest timelike', sp.Integer(2), sp.Integer(0))
witness('standard spacelike', sp.Integer(0), sp.Integer(3))
witness('standard null', sp.Integer(1), sp.Integer(1))
# random rational momenta of each type
def rq():
    return sp.Rational(random.randint(1, 9), random.randint(1, 5))
for i in range(2):
    q = rq(); w = q + rq()
    witness('random timelike %d' % i, w, q)
    w = rq(); q = w + rq()
    witness('random spacelike %d' % i, w, q)
    w = rq()
    witness('random null %d' % i, w, w if i == 0 else -w)

# positive controls
bad_tr = sp.zeros(4, 4); bad_tr[1, 1] = 1
ctrl('traceless detector (eps_11 = 1)', not witness('c', sp.Integer(2), sp.Integer(0), bad_tr, False)['traceless'])
bad_tv = sp.zeros(4, 4); bad_tv[0, 3] = bad_tv[3, 0] = 1
ctrl('transverse detector (eps_03 = eps_30 = 1, k=(2,0,0,1))',
     not witness('c', sp.Integer(2), sp.Integer(1), bad_tv, False)['transverse'])
# rotation step needed: same eps_12 with k having an x-component is not transverse
kx_ = [2, 1, 0, 0]
ctrl('rotation-needed (eps_12 with k=(2,1,0,0) not transverse)', not transverse(kx_, EPS))
# wrong-sign mass: claim E = m^2 T with m^2 = +k.k fails for timelike k
w, q = sp.Integer(3), sp.Integer(1)
k = [w, 0, 0, q]; kx = -w * X[0] + q * X[3]
T0 = EPS * sp.cos(kx); E = E_op(T0)
ctrl('wrong-sign mass detector', sp.simplify(E - (q ** 2 - w ** 2) * T0) != sp.zeros(4, 4))
ctrl('nonzero detector (eps=0)', not witness('c', sp.Integer(2), sp.Integer(0), sp.zeros(4, 4), False)['nonzero'])
# axis detector fires on axis-dependent tensor, and a pure eta term is axis-independent
ctrl('axis detector (eps_uu differs)', uu(EPS, u_b) - uu(EPS, u_a) != 0)
ok('eta term axis-independent (eta_uu = -1 for both axes)', uu(eta, u_a) == uu(eta, u_b) == -1)
ctrl('not-eta detector (eps = eta rejected)', sp.simplify(eta - (trace(eta) / 4) * eta) == sp.zeros(4, 4))

print('SUMMARY: %d PASS, %d CTRL-FIRED, %d FAIL' % (npass, nctrl, len(FAIL)))
print('ALL PASS' if not FAIL else 'FAILURES: %s' % FAIL)
sys.exit(1 if FAIL else 0)
