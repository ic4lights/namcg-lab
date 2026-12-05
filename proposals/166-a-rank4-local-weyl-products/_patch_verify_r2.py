# _patch_verify_r2.py -- byte-surgery: verify166_products.py -> verify166_products_r2.py
# (1) rename mislabeled Q_* check label -> Q  (review-166 finding 1)
# (2) insert CTRL-E tooth + closed-value chk before the final print
# (3) header/expected-final-line updates. Keeps r1 bytes untouched.
import hashlib
src = open('verify166_products.py', 'rb').read()
assert b'\r\n' in src and src.count(b'\n') == src.count(b'\r\n')

def once(b, old, new):
    assert b.count(old) == 1, 'anchor count != 1: ' + repr(old[:60])
    return b.replace(old, new)

b = src
b = once(b, b'# verify166_products.py  -- item 166 r1:', b'# verify166_products_r2.py  -- item 166 r2:')
b = once(b, b'# Expected final line:  MOY166 PASS=<n> FAIL=0 TEETH_FIRED=4',
            b'# Expected final line:  MOY166 PASS=<n> FAIL=0 TEETH_FIRED=5')
b = once(b, b'chk("||Q(x0)Q(x0) - Q_*(x0 star_* x0)||^2_HS = ell^2 s^2 t^2 / (16 r_*^2)",',
            b'chk("||Q(x0)Q(x0) - Q(x0 star_* x0)||^2_HS = ell^2 s^2 t^2 / (16 r_*^2)  [Q-side chart quantization, r2 rename]",')

BLOCK = '''print("CTRL-E (r2): the Q_*-side defect is a DIFFERENT object from the Q-side defect (renamed check above)")
# At p_*=0, |zeta_*|=r_*/ell, take ell=1, r_*=2, model-window radii s/ell=2, t/r_*=3/2.
# Q-side   defect symbol (renamed check, delta_00): x0(y)^2 + ell^2/2 - (x0 star_Theta* x0) = ell^2/2, const.
# Q_*-side defect symbol: x0(y)^2 + ell^2/2 - (x0 o aff2)^2 = 2*(x0 o aff2)*q0 + q0^2 + ell^2/2 != ell^2/2,
# with (x0 o aff2) = -r_* vp1 and q0 = -(vz . vp).  The tooth fires iff the Q_*-side norm differs from the
# Q-side closed value ell^2 s^2 t^2/(16 r_*^2) = 9/16 at these parameters.
def _diskint(poly_expr, a, bb, rad):
    rr = sp.symbols('_rr', positive=True); aa = sp.symbols('_aa')
    ex = sp.expand(sp.sympify(poly_expr).subs({a: rr*sp.cos(aa), bb: rr*sp.sin(aa)})*rr)
    return sp.integrate(sp.integrate(ex, (aa, 0, 2*sp.pi)), (rr, 0, rad))
vz1e, vz2e, vpe1, vpe2 = sp.symbols('_vz1 _vz2 _vp1 _vp2')
lince = -2*vpe1
q0e2  = -(vz1e*vpe1 + vz2e*vpe2)
Dstare = sp.expand(2*lince*q0e2 + q0e2**2 + sp.Rational(1, 2))
_fz = _diskint(Dstare**2, vz1e, vz2e, 2)
_Ie = _diskint(_fz, vpe1, vpe2, sp.Rational(3, 2))
hse = sp.simplify(_Ie/(2*sp.pi)**2)
print('  info CTRL-E Q_*-side HS value =', hse)
tooth("CTRL-E: Q_*-side norm != Q-side closed value 9/16 (labels must not be interchanged)",
      hse != sp.Rational(9, 16))
chk("CTRL-E agrees with the independent closed form s^2 t^2(6 l^4 r^4+3 l^2 r^2 s^2 t^2+s^2 t^4(4 r^2+s^2))/(96 l^2 r^6) = 657/16",
    hse == sp.Rational(657, 16))

'''
marker = b'print(f"MOY166 PASS={P} FAIL={F} TEETH_FIRED={FIRED}")'
assert b.count(marker) == 1
b = b.replace(marker, BLOCK.replace('\n', '\r\n').encode('ascii') + marker)
assert b.count(b'\n') == b.count(b'\r\n')
open('verify166_products_r2.py', 'wb').write(b)
print('patched', len(b), 'B sha', hashlib.sha1(b).hexdigest()[:10])
