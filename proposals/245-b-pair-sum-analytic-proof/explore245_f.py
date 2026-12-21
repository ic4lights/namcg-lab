# explore245_f.py -- item 245 ROUND 2 verification pack.  No new physics, no new claim.
# Closes review-r1 findings:
#   F1(a) a reflection check that actually exists (round 1 shipped NO reflection check);
#   F1(b) the folding identity is recorded as DERIVED ALGEBRAICALLY.  explore245_a.py's
#         "T+corr-S" column runs T at J=400 unconditionally while Ksum breaks on its own
#         criterion, so it prints cancellation noise and confirms nothing.  This script
#         separates (i) the term-wise reflection at the reflected orders, (ii) the
#         MATCHED-truncation aggregate closure, and (iii) the divergence of the two-sided
#         sum as J -> infinity, which are three different statements.
#   F3    the a=1 multiplicity: each odd order appears TWICE at a=1.
#   F6    the corrected Poisson-type representation (the t-integral, NOT K_nu); the same
#         correction is applied in place in explore245_d.py.
#   F7    the factor-2 column header and the reconciliation with the item-244 r1 ratios.
# Run:  python -I -X utf8 explore245_f.py        (dps=60, a few seconds)
# Symbolic/numerical output is a CHECK, not a proof.
import mpmath as mp
import sys

mp.mp.dps = 60


def p(*a):
    print(*a)
    sys.stdout.flush()


def E(x):
    return mp.e ** x


def ex(x):
    return mp.e ** (-x)


def pair_sum(a, x, J):
    """One-sided pair sum over j=0..J in BOTH progressions: the NAMCG S(a,x) truncation."""
    tot = mp.mpf(0)
    for j in range(J + 1):
        tot += ex(x) * mp.besseli(a + 2 * j, x)
        tot += ex(x) * mp.besseli((2 - a) + 2 * j, x)
    return tot


def P(a, x, J):
    """sum_{j=0}^{J} e^{-x} I_{a+2j}(x)."""
    return sum((ex(x) * mp.besseli(a + 2 * j, x) for j in range(J + 1)), mp.mpf(0))


def Q(a, x, J):
    """sum_{m=1}^{J} e^{-x} I_{2m-a}(x)."""
    return sum((ex(x) * mp.besseli((2 * m) - a, x) for m in range(1, J + 1)), mp.mpf(0))


def T_bilat(a, x, J):
    """T(J) = sum_{j=-J}^{J} e^{-x} I_{a+2j}(x): the SIGNED TWO-SIDED order lattice."""
    return sum((ex(x) * mp.besseli(a + 2 * j, x) for j in range(-J, J + 1)), mp.mpf(0))


def Ksum(a, x, J):
    """K(J) = sum_{m=1}^{J} e^{-x} K_{2m-a}(x), truncated at the SAME J as T(J)."""
    return sum((ex(x) * mp.besselk((2 * m) - a, x) for m in range(1, J + 1)), mp.mpf(0))


def C(a, x, J=600):
    return (pair_sum(a, x, J) - mp.mpf('0.5')) * E(2 * x)


# ---------------------------------------------------------------- S1  (F1a)
p("=== S1  reflection formula  I_{-nu}(x) = I_nu(x) + (2/pi) sin(nu pi) K_nu(x) ===")
p("     (DLMF 10.27.2, in section 10.27 'Connection Formulas'; checked against")
p("      dlmf.nist.gov/10.27 on 2026-12-21.  review-r1 cited 10.27.5, which is the")
p("      integer-order K_n limit: a numbering slip only, the formula is unaffected.)")
p("     INVARIANT: RELATIVE residual <= 1e-60 at dps=60 at every (nu,x) below.")
p("     (The ABSOLUTE residual scales with the term magnitude, e.g. 5e-37 at x=60.)")
for nu, x in [(mp.mpf('0.37'), mp.mpf('3.3')), (mp.mpf('1.9'), mp.mpf('21.7')),
              (mp.mpf('0.05'), mp.mpf('0.4')), (mp.mpf('2.71'), mp.mpf(60)),
              (mp.mpf('0.25'), mp.mpf(8)), (mp.mpf('0.5'), mp.mpf(3))]:
    Im = mp.besseli(-nu, x)
    Ip = mp.besseli(nu, x)
    corr = (2 / mp.pi) * mp.sin(nu * mp.pi) * mp.besselk(nu, x)
    r = Im - Ip - corr
    scale = max(mp.fabs(Im), mp.fabs(Ip), mp.fabs(corr))
    p(f"nu={mp.nstr(nu,5)} x={mp.nstr(x,5)}: |I_-nu|={mp.nstr(mp.fabs(Im),6)} |I_nu|={mp.nstr(mp.fabs(Ip),6)} "
      f"|corr|={mp.nstr(mp.fabs(corr),6)}  resid={mp.nstr(r,4)}  REL resid={mp.nstr(r/scale,4)}")

# ---------------------------------------------------------------- S2  (F1b)
p()
p("=== S2  folding identity  S = T_a + (2/pi) sin(a pi) Ksum ===")

p("     S2a: term-wise reflection at the reflected orders a-2m = -(2m-a), nu := 2m-a.")
p("          INVARIANT-1: I_{-nu} - I_nu - (2/pi) sin(nu pi) K_nu = 0   (plain reflection).")
p("          INVARIANT-2: I_{a-2m} - I_{2m-a} + (2/pi) sin(a pi) K_{2m-a} = 0")
p("                       (the folded form, using sin(nu pi) = -sin(a pi)); both at the dps floor.")
a0, x0 = mp.mpf('0.25'), mp.mpf(8)
sa = mp.sin(a0 * mp.pi)
for m in range(1, 9):
    nu = (2 * m) - a0
    Ineg = ex(x0) * mp.besseli(a0 - 2 * m, x0)
    Ipos = ex(x0) * mp.besseli(nu, x0)
    Kk = ex(x0) * mp.besselk(nu, x0)
    c1 = (2 / mp.pi) * mp.sin(nu * mp.pi) * Kk
    r1 = Ineg - Ipos - c1
    r2 = Ineg - Ipos + (2 / mp.pi) * sa * Kk
    sc = max(mp.fabs(Ineg), mp.fabs(Ipos), mp.fabs(c1))
    p(f"  m={m} nu={mp.nstr(nu,6)}: e^-x|I_-nu|={mp.nstr(mp.fabs(Ineg),8)}  "
      f"resid1={mp.nstr(r1,4)}  resid2={mp.nstr(r2,4)}  REL1={mp.nstr(r1/max(sc,mp.mpf('1e-300')),4)}")

p("     S2b: sign constancy  sin((2m-a) pi) + sin(a pi) = 0  (the algebraic step of the folding).")
p("          INVARIANT: at the dps floor (<= 1e-58 absolute at dps=60).")
for a in [mp.mpf('0.25'), mp.mpf('0.5'), mp.mpf('0.9')]:
    row = [mp.nstr(mp.sin(((2 * m) - a) * mp.pi) + mp.sin(a * mp.pi), 3) for m in [1, 2, 3, 7, 50]]
    p(f"  a={mp.nstr(a,4)}: m=1,2,3,7,50 -> {row}")

p("     S2c: MATCHED truncation (both sides cut at the SAME J; here J <= x/2 so no term is large).")
p("          INVARIANT: T(J) + (2/pi) sin(a pi) K(J) - [P(J)+Q(J)] = 0, and")
p("                     T(J) + (2/pi) sin(a pi) K(J) - S_J + e^{-x} I_{2(J+1)-a}(x) = 0.")
for J in [2, 4]:
    tJ = T_bilat(a0, x0, J)
    cJ = (2 / mp.pi) * sa * Ksum(a0, x0, J)
    sJ = pair_sum(a0, x0, J)
    tail = ex(x0) * mp.besseli((2 * (J + 1)) - a0, x0)
    p(f"  a={mp.nstr(a0,4)} x={x0} J={J}: T={mp.nstr(tJ,12)} corr={mp.nstr(cJ,12)} S_J={mp.nstr(sJ,12)}")
    p(f"      resid1 = T+corr-(P+Q)               = {mp.nstr(tJ + cJ - (P(a0,x0,J)+Q(a0,x0,J)),4)}")
    p(f"      resid2 = T+corr-S_J+e^-x I_(2J+2-a) = {mp.nstr(tJ + cJ - sJ + tail,4)}   (tail = {mp.nstr(tail,4)})")

p("     S2d: LARGE matched J (J=400, as in explore245_a.py).  Both sides are ~1e1487, so the")
p("          ABSOLUTE residual is rounding at the MAGNITUDE of the terms, not a failure.")
p("          INVARIANT: |T+corr-S_J| / (|T|+|corr|) <= 1e-55 at dps=60.")
aL, xL, JL = mp.mpf('0.1'), mp.mpf(8), 400
tJ = T_bilat(aL, xL, JL)
cJ = (2 / mp.pi) * mp.sin(aL * mp.pi) * Ksum(aL, xL, JL)
sJ = pair_sum(aL, xL, JL)
res = tJ + cJ - sJ
p(f"  a={mp.nstr(aL,4)} x={xL} J={JL}: T={mp.nstr(tJ,10)} corr={mp.nstr(cJ,10)} S_J={mp.nstr(sJ,10)}")
p(f"      |T+corr-S_J| = {mp.nstr(mp.fabs(res),5)}   RELATIVE residual = {mp.nstr(mp.fabs(res)/(mp.fabs(tJ)+mp.fabs(cJ)),5)}")
p("      explore245_a.py prints only the ABSOLUTE value 6.36e+1429 in its 'T+corr-S' column;")
p("      that column is cancellation noise and must not be read as a check (review-r1 F1b).")

p("     S2e: DIVERGENCE of the signed two-sided sum (the obstruction).  Each T(J) is computed")
p("          FRESH, not accumulated: accumulating from j=-256 loses the growth signal once the")
p("          running sum exceeds the working precision relative to the later terms.")
p("          INVARIANT: |T(J)| grows with J, and e^-x|I_{a-2m}| grows for 2m >> x.")
for J in [2, 4, 8, 16, 32, 64, 128, 256]:
    p(f"  x={xL} a={mp.nstr(aL,4)}: |T(J={J})| = {mp.nstr(mp.fabs(T_bilat(aL, xL, J)),6)}")
for m in [8, 32, 64, 128, 200, 256]:
    p(f"  term e^-x |I_(a-2m)| at m={m}: {mp.nstr(mp.fabs(ex(xL) * mp.besseli(aL - 2 * m, xL)),6)}")
p("  => the reflected orders do NOT tend to zero: K_nu(x) ~ (1/2)Gamma(nu)(x/2)^{-nu} GROWS")
p("     with order at fixed x.  The signed two-sided Bessel sum diverges.  Hypothesis class:")
p("     two-sided order lattice with non-integer shift; it does NOT obstruct the one-sided sum")
p("     or integer shifts.")

# ---------------------------------------------------------------- S3  (F3)
p()
p("=== S3  the a=1 multiplicity: at a=1 the two progressions {1+2j} and {(2-1)+2j} COINCIDE, ===")
p("    so each odd order appears TWICE.  INVARIANT: the pair sum equals e^{-x} sinh x =")
p("    1/2 - e^{-2x}/2, while the multiplicity-ONE reading equals HALF of that, 1/4 - e^{-2x}/4.")
for x in [mp.mpf(3), mp.mpf(6), mp.mpf(10)]:
    s = pair_sum(mp.mpf(1), x, 200)
    odd = sum((ex(x) * mp.besseli(2 * m + 1, x) for m in range(0, 60)), mp.mpf(0))
    p(f"  x={x}: S(1,x)={mp.nstr(s,16)}  e^-x sinh x={mp.nstr(ex(x)*mp.sinh(x),16)}  "
      f"1/2-e^-2x/2={mp.nstr(mp.mpf('0.5')-E(-2*x)/2,16)}")
    p(f"      S-(1/2-e^-2x/2)={mp.nstr(s-(mp.mpf('0.5')-E(-2*x)/2),4)}   "
      f"multiplicity-one e^-x sum I_(2m+1)={mp.nstr(odd,16)}  (=1/4-e^-2x/4={mp.nstr(mp.mpf('0.25')-E(-2*x)/4,16)},"
      f" differs from S(1,x) by {mp.nstr(odd-s,4)})")

# ---------------------------------------------------------------- S4  (F7)
p()
p("=== S4  factor-2 column (F7).  explore245_b.py's LAST column is C(a)/((1/2)cos(pi a)),")
p("    i.e. TWICE C(a)/cos(pi a); the round-1 header mislabelled it.  INVARIANT: the two")
p("    conventions differ by exactly the factor 2 at every a.")
mp.mp.dps = 70
xs4 = mp.mpf(16)
p(f"  reference x = {xs4}")
p("  a       C(a)           cos(pi a)        C/cos(pi a)     C/((1/2)cos(pi a))  [b.py column]")
for a in [mp.mpf('0.1'), mp.mpf('0.2'), mp.mpf('0.25'), mp.mpf('0.3'), mp.mpf('0.4'),
          mp.mpf('0.5'), mp.mpf('0.6'), mp.mpf('0.61'), mp.mpf('0.7'), mp.mpf('0.8'), mp.mpf('0.9')]:
    c = C(a, xs4)
    co = mp.cos(a * mp.pi)
    p(f"  {mp.nstr(a,4)}  {mp.nstr(c,10)}  {mp.nstr(co,10)}  {mp.nstr(c/co,6)}  {mp.nstr(c/(co/2),6)}")
p("  At a=1/2 the divisor cos(pi a) vanishes (4e-72 at dps=70) while C(1/2,16) = -0.049 != 0, so")
p("  C is NOT proportional to cos(pi a): this is the numerical content of the manuscript claim")
p("  that the measured coefficient is not (1/2)cos(pi a), which vanishes at a=1/2.")

p()
p("  Cross-check of the factor-2 identification against review-r1 itself: the review halved the")
p("  b.py column at x=16 and quoted 0.471 / 0.426 / 0.318 / 0.621 / 0.503 at a=0.1/0.25/0.4/0.6/0.9.")
p("  The C/cos(pi a) column above gives 0.471110 / 0.426087 / 0.318381 / 0.620839 (a=0.6) /")
p("  0.503185: an exact match to the review's three digits, pinning the convention independently.")

p()
p("  Reconciliation with the item-244 r1 record (that review's L35 lists ratios 0.465, 0.371,")
p("  0.184, 0.676, 0.505 at a=0.07, 0.25, 0.4, 0.61, 0.9; it states neither convention nor x).")
p("  INVARIANT: under C/cos(pi a) at x=5 the recorded 0.371 and 0.184 are reproduced exactly;")
p("  the halved convention C/((1/2)cos) is ruled out at every x by a factor 2.")
r1 = [(mp.mpf('0.07'), '0.465'), (mp.mpf('0.25'), '0.371'), (mp.mpf('0.4'), '0.184'),
      (mp.mpf('0.61'), '0.676'), (mp.mpf('0.9'), '0.505')]
p("  a        C/cos(pi a): x=3       x=5        x=16        r1 record")
for a, ref in r1:
    p(f"  {mp.nstr(a,4)}   {mp.nstr(C(a,mp.mpf(3))/mp.cos(a*mp.pi),6)}   "
      f"{mp.nstr(C(a,mp.mpf(5))/mp.cos(a*mp.pi),6)}   {mp.nstr(C(a,mp.mpf(16))/mp.cos(a*mp.pi),6)}   {ref}")
p("  => 0.371 and 0.184 match x=5 exactly; 0.465 and 0.505 match to <=0.3%; 0.676 is 1.2% from")
p("     the x=5 value 0.684.  The record does not state its x or its rounding, so the residual")
p("     offset at a=0.61 is NOT explained here and is not load-bearing: the conclusion -- C is")
p("     not proportional to cos(pi a), and the two packages measured at different x -- holds")
p("     either way.")