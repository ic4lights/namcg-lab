# patch3_verify_r1.py -- V9 closed-form correction (audit trail).
# pretest2/pretest3 (this folder) prove the first-order Schouten component is
#   profile:  n9 = 2 x2 Qp'(0)/(Bp Fp)          (Fp^2 target: simplify != 0)
#   general:  n9g = 2 x2 Q'(r2)/(B F) via the actual Subs atom (B F^2 rejected).
# The F^2 power came from a mis-transcribed probe note; patch2 inherited it.
# Also upgrades the general check from structural-nonzero to the pinned closed form
# with a denominator tooth.
import io
import os
import py_compile

p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "verify_165_r1.py")
s = io.open(p, encoding="utf-8", newline="\n").read()
assert "patch3 applied" not in s


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, "anchor count %d for %r" % (s.count(a), a[:70])
    s = s.replace(a, b)


rep('''zero_id("V9 profile first-order Schouten N_134 = 2 x2 Qp'(0)/(Bp Fp^2) (probe P1 form)",
        n9 - 2 * x2 * sp.Rational(1, 7) / (Bp * Fp ** 2), sp.Symbol("s9"))''',
    '''zero_id("V9 profile first-order Schouten N_134 = 2 x2 Qp'(0)/(Bp Fp) (pretest2 exact)",
        n9 - 2 * x2 * sp.Rational(1, 7) / (Bp * Fp), sp.Symbol("s9"))''')

rep('''n9g = sp.simplify(sp.diff(nijc(thgt, 0, 2, 3), t).subs(t, 0))
chk("V9 general-symbolic first-order Schouten structurally nonzero (Q' general)",
    sp.simplify(n9g) != 0)''',
    '''n9g = sp.simplify(sp.diff(nijc(thgt, 0, 2, 3), t).subs(t, 0))
_at9 = sorted(n9g.atoms(sp.Subs), key=str)
chk("V9 general closed form n9g == 2 x2 Q'(r2)/(B F) (Subs-atom matched; pretest3)",
    len(_at9) == 1 and sp.simplify(n9g - 2 * x2 * _at9[0] / (B * F)) == 0)
ctrl("V9 general closed-form tooth (B F^2 denominator rejected)",
     len(_at9) == 1 and sp.simplify(n9g - 2 * x2 * _at9[0] / (B * F ** 2)) != 0)
chk("V9 general-symbolic first-order Schouten structurally nonzero (Q' general)",
    sp.simplify(n9g) != 0)''')

s += "# patch3 applied: V9 closed form (B F, not B F^2), pretest2/3 evidence\n"
io.open(p, "w", encoding="utf-8", newline="\n").write(s)
py_compile.compile(p, doraise=True)
print("PATCH3 APPLIED, py_compile OK")
