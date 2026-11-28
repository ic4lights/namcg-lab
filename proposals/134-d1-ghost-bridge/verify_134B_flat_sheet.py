# Item 134, script B: local frame rotations on the flat point, with and without a fibre.
# Vector fields are coefficient lists; [V,W]^i = V(W^i) - W(V^i). Profiles are GENERIC
# functions, so every closed form below is an identity for all profiles.
# (1) Fibre-less configuration on R^4, D_a = k(y)_a^b d_b:
#     rotation by theta(y0,y3) in the 12-plane, boost by chi(y2,y3) in the 01-plane
#     (each depends only on coordinates transverse to its plane, so div D_a = 0 and the
#     Hermiticity term t_a = 1/2 T_ac^c vanishes). With E_b = sum_a eta^{aa}[D_a,[D_a,D_b]]:
#       rotation: E_1 = (box th) D_2 - (dth.dth) D_1,  E_2 = -(box th) D_1 - (dth.dth) D_2,
#                 E_0 = E_3 = 0,  box = eta^{ab} d_a d_b, dth.dth = eta^{ab} d_a th d_b th;
#       boost:    E_0 = (lap chi) D_1 + |grad chi|^2 D_0, E_1 = (lap chi) D_0 + |grad chi|^2 D_1,
#                 E_2 = E_3 = 0, lap and grad over (y2, y3) (Euclidean transverse plane).
#     [D,D] != 0 whenever the profile is non-constant (commutator invariant changes, so the
#     rotated configuration is not unitarily equivalent to d_a).
# (2) Instances: th = y3^2/2 + y3 (E != 0), th = (y0 - y3)^2 null (E = 0, [D,D] != 0),
#     chi = y3^3/3 + y2*y3/2 (E != 0).
# (3) The same frames on the bundle R^4 x SO(2) (resp. SO(1,1)) with fibre coordinate phi,
#     D_a = u(phi)_a^b (e_b + s e_b(profile) d_phi): for exactly one sign s the fields commute
#     and E = 0 (positive control); the other sign must fail (mutation tooth).
# (4) Constant k: [D,D] = 0 and E = 0.
# Usage: python verify_134B_flat_sheet.py
import sympy as sp

y = sp.symbols('y0:4', real=True)
phi = sp.symbols('phi', real=True)
eta = [-1, 1, 1, 1]
TH = sp.Function('th')(y[0], y[3])
CH = sp.Function('ch')(y[2], y[3])


def simp(e):
    return sp.simplify(sp.trigsimp(sp.expand(e)))


def ap(V, f, co):
    return sum(V[i] * sp.diff(f, co[i]) for i in range(len(co)))


def br(V, W, co):
    return [simp(ap(V, W[i], co) - ap(W, V[i], co)) for i in range(len(co))]


def zero(V):
    return all(simp(c) == 0 for c in V)


def E(D, co):
    out = []
    for b in range(4):
        acc = [0] * len(co)
        for a in range(4):
            o = br(D[a], br(D[a], D[b], co), co)
            acc = [acc[i] + eta[a] * o[i] for i in range(len(co))]
        out.append([simp(c) for c in acc])
    return out


def rot(t):
    k = sp.eye(4)
    k[1, 1], k[1, 2], k[2, 1], k[2, 2] = sp.cos(t), sp.sin(t), -sp.sin(t), sp.cos(t)
    return k


def boost(c):
    k = sp.eye(4)
    k[0, 0], k[0, 1], k[1, 0], k[1, 1] = sp.cosh(c), sp.sinh(c), sp.sinh(c), sp.cosh(c)
    return k


def frame(k, n):
    return [[k[a, b] if b < 4 else 0 for b in range(n)] for a in range(4)]


def lin(c1, V1, c2, V2):
    return [c1 * V1[i] + c2 * V2[i] for i in range(len(V1))]


def main():
    ok = True
    co = list(y)
    # rotation, generic theta(y0, y3)
    D = frame(rot(TH), 4)
    Er = E(D, co)
    box = sum(eta[a] * sp.diff(TH, y[a], 2) for a in range(4))
    g2 = sum(eta[a] * sp.diff(TH, y[a]) ** 2 for a in range(4))
    pred = [[0] * 4, lin(box, D[2], -g2, D[1]), lin(-box, D[1], -g2, D[2]), [0] * 4]
    good = all(simp(Er[b][i] - pred[b][i]) == 0 for b in range(4) for i in range(4))
    div0 = all(simp(sum(sp.diff(D[a][i], y[i]) for i in range(4))) == 0 for a in range(4))
    c12 = br(D[0], D[1], co)
    good = good and div0 and not zero(c12)
    ok &= good
    print("rotation th(y0,y3): E_1 = (box th) D_2 - (dth.dth) D_1, E_2 = -(box th) D_1 - (dth.dth) D_2,"
          " E_0 = E_3 = 0; div D = 0; [D_0,D_1] != 0 : %s" % ("PASS" if good else "FAIL"))
    # boost, generic chi(y2, y3)
    D = frame(boost(CH), 4)
    Eb = E(D, co)
    lap = sp.diff(CH, y[2], 2) + sp.diff(CH, y[3], 2)
    gr = sp.diff(CH, y[2]) ** 2 + sp.diff(CH, y[3]) ** 2
    pred = [lin(lap, D[1], gr, D[0]), lin(lap, D[0], gr, D[1]), [0] * 4, [0] * 4]
    good = all(simp(Eb[b][i] - pred[b][i]) == 0 for b in range(4) for i in range(4))
    div0 = all(simp(sum(sp.diff(D[a][i], y[i]) for i in range(4))) == 0 for a in range(4))
    good = good and div0 and not zero(br(D[3], D[0], co))
    ok &= good
    print("boost chi(y2,y3): E_0 = (lap chi) D_1 + |grad chi|^2 D_0, E_1 = (lap chi) D_0 + |grad chi|^2 D_1,"
          " E_2 = E_3 = 0; div D = 0; [D_3,D_0] != 0 : %s" % ("PASS" if good else "FAIL"))
    # instances via the closed forms (exact substitution)
    inst = [("th = y3^2/2 + y3", TH, y[3] ** 2 / 2 + y[3], False),
            ("th = (y0 - y3)^2 (null)", TH, (y[0] - y[3]) ** 2, True)]
    for name, F, val, expect0 in inst:
        b_ = simp(box.subs(F, val).doit())
        g_ = simp(g2.subs(F, val).doit())
        isz = (b_ == 0 and g_ == 0)
        good = (isz == expect0) and simp(sp.diff(val, y[3])) != 0
        ok &= good
        print("instance %-26s: box th = %s, dth.dth = %s -> E = 0 is %s (expected %s) : %s"
              % (name, b_, g_, isz, expect0, "PASS" if good else "FAIL"))
    val = y[3] ** 3 / 3 + y[2] * y[3] / 2
    l_ = simp(lap.subs(CH, val).doit())
    g_ = simp(gr.subs(CH, val).doit())
    good = not (l_ == 0 and g_ == 0)
    ok &= good
    print("instance chi = y3^3/3 + y2*y3/2  : lap = %s, |grad|^2 = %s -> E != 0 : %s"
          % (l_, g_, "PASS" if good else "FAIL"))
    # bundle realisations with generic profiles
    co5 = list(y) + [phi]
    for name, kfun, F in (("rotation", rot, TH), ("boost", boost, CH)):
        k = kfun(F)
        u = kfun(phi)
        res = {}
        for s in (1, -1):
            e = [[k[b, c] for c in range(4)] + [s * ap([k[b, c] for c in range(4)], F, co)] for b in range(4)]
            Dz = [[simp(sum(u[a, b] * e[b][i] for b in range(4))) for i in range(5)] for a in range(4)]
            cz = all(zero(br(Dz[a], Dz[b], co5)) for a in range(4) for b in range(a + 1, 4))
            ez = all(zero(x) for x in E(Dz, co5))
            res[s] = (cz, ez)
        good = sorted(res.values()) == [(False, False), (True, True)]
        ok &= good
        print("bundle %-8s generic profile: sign +1 -> ([D,D]=0, E=0) = %s ; sign -1 -> %s : %s"
              % (name, res[1], res[-1], "PASS" if good else "FAIL"))
    k = rot(sp.Rational(1, 3)) * boost(sp.Rational(1, 2))
    D = frame(k, 4)
    good = all(zero(br(D[a], D[b], co)) for a in range(4) for b in range(4)) and all(zero(x) for x in E(D, co))
    ok &= good
    print("constant k control: [D,D] = 0 and E = 0 : %s" % ("PASS" if good else "FAIL"))
    print("ALL-PASS" if ok else "SOME-FAIL")


if __name__ == '__main__':
    main()
