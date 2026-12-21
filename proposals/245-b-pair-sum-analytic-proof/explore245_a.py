# explore245_a.py  -- item 245 round 1 exploration
# Numerically probe the pair-sum  S(a,x) = sum_{j>=0} e^{-x} I_{a+2j}(x) + sum_{j>=0} e^{-x} I_{(2-a)+2j}(x)
# for a in (0,1), x -> infinity.  Goals:
#   (1) confirm S(a,x) -> 1/2 and resolve the leading correction coefficient C(a);
#   (2) folding identity  S = T_a + (2/pi) sin(a pi) Ksum, where T_a = sum_{j in Z} e^{-x} I_{a+2j}(x)
#       (bilateral) and Ksum = sum_{m>=1} e^{-x} K_{2m-a}(x).
#       ROUND-2 NOTE (review-r1 finding F1b), read this before using the column below:
#       the identity is DERIVED ALGEBRAICALLY, not verified by this script -- apply the reflection
#       formula I_{-nu} = I_nu + (2/pi) sin(nu pi) K_nu (DLMF 10.27.2) term by term at the reflected
#       orders a-2m = -(2m-a), then use sin((2m-a) pi) = -sin(a pi).  Both T_a and Ksum DIVERGE for
#       non-integer a (K_nu(x) ~ (1/2)Gamma(nu)(x/2)^{-nu} grows with order), so the printed
#       "T+corr-S" column compares two divergent series truncated at DIFFERENT J (T_bilateral runs
#       to J=400 unconditionally, Ksum breaks on its own |v|<1e-55 criterion) and prints pure
#       cancellation noise: at dps=60 the two sides are ~1e1487, so the absolute residual ~1e1429 is
#       rounding at the magnitude of the terms.  It is not a check.  The real numerical checks are
#       the term-wise reflection and the MATCHED-truncation closure in explore245_f.py S2a-S2d.
#   (3) probe whether the bilateral sum T_a itself equals 1/2 (the density statement);
#   (4) check the exact endpoints S(0,x), S(1,x).
# High precision via mpmath.  Symbolic/numerical output is a CHECK, not a proof.
import mpmath as mp
mp.mp.dps = 60

def _e(x):
    return mp.e ** x

def bessel_sum_terms(a, x, J):
    # returns list of e^{-x} I_{a+2j}(x) for j=0..J and e^{-x} I_{(2-a)+2j}(x)
    ex = _e(-x)
    t1 = [ex * mp.besseli(a + 2 * j, x) for j in range(J + 1)]
    t2 = [ex * mp.besseli((2 - a) + 2 * j, x) for j in range(J + 1)]
    return t1, t2

def S(a, x, J=400):
    ex = _e(-x)
    tot = mp.mpf(0)
    # sum until term magnitude negligible; also cap at J
    j = 0
    while j <= J:
        nu1 = a + 2 * j
        nu2 = (2 - a) + 2 * j
        v1 = ex * mp.besseli(nu1, x)
        v2 = ex * mp.besseli(nu2, x)
        tot += v1 + v2
        if mp.fabs(v1) + mp.fabs(v2) < mp.mpf('1e-55') and j > mp.ceil(x):
            break
        j += 1
    return tot

def T_bilateral(a, x, J=400):
    ex = _e(-x)
    tot = mp.mpf(0)
    for j in range(-J, J + 1):
        tot += ex * mp.besseli(a + 2 * j, x)
    return tot

def Ksum(a, x, J=400):
    ex = _e(-x)
    tot = mp.mpf(0)
    for m in range(1, J + 1):
        v = ex * mp.besselk((2 * m) - a, x)
        tot += v
        if mp.fabs(v) < mp.mpf('1e-55') and m > mp.ceil(x):
            break
    return tot

def C_of_a(a, x):
    return (S(a, x) - mp.mpf('0.5')) * _e(2 * x)

print("=== (4) exact endpoints ===")
for a, label in [(mp.mpf(0), "a=0"), (mp.mpf(1), "a=1")]:
    for x in [mp.mpf(6), mp.mpf(10), mp.mpf(14)]:
        s = S(a, x)
        print(f"{label} x={x}: S={mp.nstr(s,20)}  S-1/2={mp.nstr(s-mp.mpf('0.5'),6)}  "
              f"(S-1/2)e^2x={mp.nstr((s-mp.mpf('0.5'))*_e(2*x),8)}")
# closed forms
for x in [mp.mpf(6), mp.mpf(10), mp.mpf(14)]:
    print(f"  check a=0: e^-x cosh x - 1/2 = {mp.nstr(_e(-x)*mp.cosh(x)-mp.mpf('0.5'),8)} ; e^-2x/2={mp.nstr(_e(-2*x)/2,8)}")
    print(f"  check a=1: e^-x sinh x - 1/2 = {mp.nstr(_e(-x)*mp.sinh(x)-mp.mpf('0.5'),8)} ; -e^-2x/2={mp.nstr(-_e(-2*x)/2,8)}")

print()
print("=== (1)(2)(3) interior a: folding identity and coefficient ===")
xs = [mp.mpf(8), mp.mpf(10), mp.mpf(12), mp.mpf(14)]
a_list = [mp.mpf('0.1'), mp.mpf('0.2'), mp.mpf('0.25'), mp.mpf('0.3'), mp.mpf('0.4'), mp.mpf('0.5'), mp.mpf('0.6'), mp.mpf('0.7'), mp.mpf('0.8'), mp.mpf('0.9')]
for x in xs:
    print(f"--- x = {x} ---")
    for a in a_list:
        s = S(a, x)
        tA = T_bilateral(a, x)
        ks = Ksum(a, x)
        corr = (2 / mp.pi) * mp.sin(a * mp.pi) * ks
        rhs = tA + corr
        C = (s - mp.mpf('0.5')) * _e(2 * x)
        # ROUND-2 (F1b): the last column is cancellation noise, NOT a check -- see the header note.
        # Its RELATIVE value |T+corr-S|/(|T|+|corr|) is ~1e-58 at dps=60 (explore245_f.py S2d).
        print(f"a={mp.nstr(a,4)}: S={mp.nstr(s,16)}  C(a)=(S-1/2)e^2x={mp.nstr(C,10)}  "
              f"T_a={mp.nstr(tA,16)}  (2/pi)sin(a pi)Ksum={mp.nstr(corr,6)}  T+corr-S={mp.nstr(rhs-s,3)}")