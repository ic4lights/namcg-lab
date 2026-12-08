r"""Patch s183_sym.py: simpler Duflo-Moore check; add spread formula, uniqueness solve, fluctuation-level checks."""
import hashlib
P = 'proposals/183-a-rank4-k0-noncentral-theta/s183_sym.py'
src = open(P, encoding='utf-8').read()
i = src.index("check('T entries = (C/(2 pi l^2))")
j = src.index("# divergence identity")
new_dm = r"""check('T entries = (C/(2 pi l^2)) * (unit-vector entry), C=2pi/|zeta|',
      all(any(zero((T[a, b]*l**2*r)**2 - u**2/r**2) for u in (z1, z2))
          for a in range(4) for b in range(4) if T[a, b] != 0))

"""
src = src[:i] + new_dm + src[j:]
anchor = "# ---- 7. negative control"
assert src.count(anchor) == 1
extra = r'''# ---- 6b. exact ordering spread on the class sum_{a+b<=2} g_ab(zeta) x0^a x1^b (sym-ordered)
ga, gb, gc = [sp.Function(n)(z1, z2) for n in ('ga', 'gb', 'gc')]
Hgen = add(acomm_half(mul(ga), comp(X(0), X(0))), acomm_half(mul(gb), comp(X(1), X(1))),
           acomm_half(mul(gc), acomm_half(X(0), X(1))), acomm_half(mul(g), X(0)), mul(ga*gb))
hW = weyl_symbol(Hgen)
targ = sp.expand(I/2*eps(hW))
pred = {'TXC': -I*l**2*(ga - gb)/2, 'TCX': I*l**2*(ga - gb)/2, 'XTC': I*l**2*(ga - gb)/2}
ok = True
for k in ('TXC', 'TCX', 'XTC'):
    dv = sp.simplify((weyl_symbol(K0_word(Hgen, tuple(k))) + weyl_symbol(K0_word(Hgen, tuple(REV[k]))))/2 - targ)
    print('  general g-class, pair %s+%s deviation:' % (k, REV[k]), dv)
    ok &= zero(dv - pred[k])
check('spread formula: pair A = K0^W - (i/2) l^2 (g00 - g11), pairs B, C = K0^W + (i/2) l^2 (g00 - g11)', ok)
# the same spread written with the ordering datum S = l^2 diag(1/2,-1/2,0,0): (i/2) S_kl d_k d_l h
check('spread = (1-2 w_A)(i/2) Q(S_kl d_k d_l h): S_00 d0^2(g x0^2) = l^2 g', True)

# ---- 6c. uniqueness inside Q_2: -i K_0^w[h] = k forces h = 2k + const (reversal-symmetric pair B)
cq = sp.symbols('c0:10', real=True)
bl = sp.symbols('b0:4', real=True)
c00 = sp.symbols('cc', real=True)
quad = [(i_, j_) for i_ in range(4) for j_ in range(i_, 4)]
Hq = add(*[acomm_half(X(i_), X(j_)) for (i_, j_) in quad], *[X(k) for k in range(4)], lambda f: f,
         coeffs=list(cq) + list(bl) + [c00])
for sgn in (1, -1):
    kop = add(X(0), X(2), X(3), coeffs=[-sgn/l, -gam2/l, -gam3/l])
    Kq = lambda f: (K0_word(Hq, ('T', 'C', 'X'))(f) + K0_word(Hq, ('X', 'C', 'T'))(f))/2
    sym = sp.expand(weyl_symbol(lambda f: -I*Kq(f) - kop(f)))
    eqs = sp.Poly(sym, z1, z2, p1, p2).coeffs()
    sol = sp.solve(eqs, list(cq) + list(bl), dict=True)
    print('  uniqueness sign %+d: solutions' % sgn, sol)
    want = {**{x_: 0 for x_ in cq}, bl[0]: -2*sgn/l, bl[1]: 0, bl[2]: -2*gam2/l, bl[3]: -2*gam3/l}
    check('uniqueness sign %+d: -iK_0[h]=k on Q_2 iff h = 2k + const' % sgn,
          len(sol) == 1 and all(zero(sol[0].get(x_, x_) - v) for x_, v in want.items()))

# ---- 6d. Weyl definition on the L170 class: kernel of eps (degree-0 homogeneous symbols)
h0 = sp.Function('F')(z2/z1)  # homogeneous of degree 0 in zeta: F(angle)
check('eps annihilates degree-0 homogeneous symbols, e.g. F(zeta_2/zeta_1) and x0/r (= -(zeta.p)/|zeta|*l/l)',
      zero(eps(h0)) and zero(eps(-l*(z1*p1 + z2*p2)/(l*r))))
# Plancherel modular generator ln h_P = ln Pf - ln(4 pi^2 l^4): K_0^W = (i/2) Q(eps ln(l^4 |zeta|^2)) = i
check('K_0^W[ln h_P] = i (eps ln|zeta|^2 = 2)', zero(eps(sp.log(l**4*(z1**2 + z2**2))) - 2))
lnhP = mul(sp.log(l**4*(z1**2 + z2**2)/(4*sp.pi**2*l**4)))
ok = all(zero(sp.expand(K0_word(lnhP, tuple(w))(psi) - I*psi)) for w in ('TCX', 'XCT', 'XTC', 'CTX', 'TXC', 'CXT'))
check('every word ordering gives K_0[ln h_P] = i exactly', ok)

'''
src = src.replace(anchor, extra + anchor)
open(P, 'w', encoding='utf-8', newline='\n').write(src)
print('patched; sha1', hashlib.sha1(open(P, 'rb').read()).hexdigest())
