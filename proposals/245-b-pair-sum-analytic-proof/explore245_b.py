# explore245_b.py  -- item 245 round 1, part b
# High-precision extraction of the leading correction coefficient C(a) and the decay rate.
# Questions:
#   (Q1) Is S(a,x)-1/2 ~ C(a) e^{-2x} with C(a) x-independent in the limit, or is there a
#        subleading (algebraic or e^{-4x}) term shifting the apparent C(a)?
#   (Q2) What is the true a-dependence of C(a)?  Test hypotheses: (1/2)cos(pi a), linear, etc.
#   (Q3) Resolve the rate at large x where e^{-2x} is still above the mpmath floor.
import mpmath as mp
mp.mp.dps = 70

def _e(x):
    return mp.e ** x

def S(a, x, J=600):
    ex = _e(-x)
    tot = mp.mpf(0)
    j = 0
    while j <= J:
        v1 = ex * mp.besseli(a + 2 * j, x)
        v2 = ex * mp.besseli((2 - a) + 2 * j, x)
        tot += v1 + v2
        if mp.fabs(v1) + mp.fabs(v2) < mp.mpf('1e-68') and j > mp.ceil(x):
            break
        j += 1
    return tot

print("=== Q1/Q3: correction magnitude, local rate, apparent C(a) at large x ===")
a_probes = [mp.mpf('0.25'), mp.mpf('0.5'), mp.mpf('0.75')]
xs = [mp.mpf(k) for k in range(8, 25, 2)]
for a in a_probes:
    print(f"--- a = {a} ---")
    prev = None
    for x in xs:
        d = S(a, x) - mp.mpf('0.5')
        C = d * _e(2 * x)
        line = f"x={x}: S-1/2={mp.nstr(d,6)}  C(a)=(S-1/2)e^2x={mp.nstr(C,8)}"
        if prev is not None and prev != 0:
            # local rate from consecutive x (spacing 2): r = log(prev/cur)/2
            r = mp.log(prev / d) / 2
            line += f"  local-rate={mp.nstr(r,6)}"
        print(line)
        prev = d

print()
print("=== Q2: C(a) vs hypotheses at the largest resolved x ===")
# Use x=16,18 where correction ~e^{-32},e^{-36} still resolvable at dps=70
def Cfit(a, x):
    return (S(a, x) - mp.mpf('0.5')) * _e(2 * x)

xref = mp.mpf('16')
print(f"reference x = {xref}")
# ROUND-2 CORRECTION (review-r1 F7): the round-1 header had SIX names for the FIVE values
# printed below, including a spurious "(1/2)(1-2a)cos?" column that is never computed, and it
# labelled the last column "C(a)/cos(pi a)".  The code prints C/hcos with hcos = cos(pi a)/2,
# i.e. the last column is C(a)/((1/2)cos(pi a)) = 2*C(a)/cos(pi a).  Corrected below; see
# explore245_f.py S4 for the factor-2 reconciliation with the item-244 r1 ratios.
print("a      C(a)        (1/2)cos(pi a)   1/2 - a      C(a)/((1/2)cos(pi a))")
for a in [mp.mpf('0.1'), mp.mpf('0.2'), mp.mpf('0.25'), mp.mpf('0.3'), mp.mpf('0.4'),
          mp.mpf('0.5'), mp.mpf('0.6'), mp.mpf('0.7'), mp.mpf('0.8'), mp.mpf('0.9')]:
    C = Cfit(a, xref)
    hcos = mp.cos(a * mp.pi) / 2
    hlin = mp.mpf('0.5') - a
    print(f"{mp.nstr(a,4)}  {mp.nstr(C,8)}  {mp.nstr(hcos,8)}  {mp.nstr(hlin,8)}  {mp.nstr(C/hcos,6)}")

print()
print("=== exact endpoint coefficients at x=16 ===")
for a, lab in [(mp.mpf(0), "a=0"), (mp.mpf(1), "a=1")]:
    C = Cfit(a, xref)
    print(f"{lab}: C(a)={mp.nstr(C,10)}   cos(pi a)/2={mp.nstr(mp.cos(a*mp.pi)/2,10)}")