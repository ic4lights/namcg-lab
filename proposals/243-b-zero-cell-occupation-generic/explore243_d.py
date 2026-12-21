# explore243_d.py -- item 243, avenue D: the n-independent zero-cell threshold
# on the uniform vanishing-jump family tau_j = e^eta, sigma_j = 0.
#
# Derived inputs (verified elsewhere in this package):
#   tr M(0)      = T + T^-1,            T = e^{2 n eta}       (Theorem A, sigma = 0)
#   cos(pi mu_1) = 1/cosh(eta)                                    (Theorem C)
#   zero cell (0, 1/(2n)) occupied  <=>  cosh(eta) cos(pi/(2n)) < 1
# so the threshold eta*(n) solves cosh(eta) cos(pi/(2n)) = 1 and the threshold
# value of the monodromy parameter is T*(n) = exp(2 n eta*(n)).
#
# n = 1 is EXCLUDED: there the cell is (0,1/2) and cos(pi mu_1) = sech(eta) > 0
# for every finite eta, so mu_1 < 1/2 always and no threshold exists (Theorem B).
# The formula arccosh(sec(pi/(2n))) is singular at n = 1; the n = 1 row printed
# by a naive evaluation is a double-precision artifact of sec(pi/2) and is NOT
# a threshold.  This script skips n = 1 and says so.
#
# Claims checked here:
#   D1  eta*(n) = arccosh(sec(pi/(2n))) and 2 n eta*(n) are strictly DECREASING
#       for n >= 2, with limit pi; hence T*(n) decreases strictly to e^pi.
#   D2  consequently, for every n >= 2 and every T >= e^pi the zero cell is
#       EMPTY while tr M(0) = T + 1/T > 2.
#   D3  eta*(n) = pi/(2n) + pi^3/(48 n^3) + O(n^-5), confirmed symbolically by
#       a series expansion (not by fitting the numeric column alone).
#
# Nothing here is a measurement of a functional; it is exact algebra plus a
# monotonicity/limit/series check on an explicit closed form.  The quarantine of
# review-r1-242 (628.8 and 1.25e13 are uniform-grid trapezoid artifacts, not
# measured functional values) is respected.

import sys, io, math
import sympy as sp

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

FAIL = []


def check(name, ok, detail=""):
    print("  %s  %s%s" % ("PASS" if ok else "FAIL", name, ("   " + detail) if detail else ""))
    if not ok:
        FAIL.append(name)


def eta_star(n):
    a = math.pi / (2.0 * n)
    return math.acosh(1.0 / math.cos(a))


def T_star(n):
    return math.exp(2.0 * n * eta_star(n))


def occupied(eta, n):
    """Exact algebraic cell condition, no acos round-trip."""
    return math.cosh(eta) * math.cos(math.pi / (2.0 * n)) < 1.0


print("=" * 78)
print("D0  n = 1 has NO threshold (excluded from D1-D3)")
print("=" * 78)
# cell is (0,1/2); mu_1 < 1/2  <=>  cos(pi mu_1) > 0  <=>  sech(eta) > 0, always.
ok = all(1.0 / math.cosh(e) > 0.0 for e in (0.05, 0.5, 2.0, 20.0))
check("D0: cos(pi mu_1) = sech(eta) > 0 for every finite eta, so mu_1 < 1/2 = 1/(2*1)", ok)
print("  the naive arccosh(sec(pi/2)) is a double-precision artifact:")
print("    1/cos(pi/2) = %.6e  ->  arccosh = %.6f  (NOT a threshold)"
      % (1.0 / math.cos(math.pi / 2.0), math.acosh(1.0 / math.cos(math.pi / 2.0))))

print()
print("=" * 78)
print("D1  the threshold eta*(n), T*(n) = exp(2 n eta*(n)), n >= 2")
print("=" * 78)
print("   n     eta*(n)            2 n eta*(n)       T*(n)             T*-e^pi")
ns = [2, 3, 4, 5, 6, 8, 12, 16, 32, 64, 128, 256, 1024, 4096]
prev = None
mono = True
for n in ns:
    e = eta_star(n)
    s = 2.0 * n * e
    T = T_star(n)
    print("  %5d  %.12f   %.12f   %.12f   %+.6e" % (n, e, s, T, T - math.exp(math.pi)))
    if prev is not None and not (s < prev):
        mono = False
    prev = s

check("D1a: 2 n eta*(n) strictly decreasing for n >= 2", mono)
lim = 2.0 * 262144 * eta_star(262144)
check("D1b: limit of 2 n eta*(n) = pi", abs(lim - math.pi) < 1e-5,
      "gap %+.3e" % (lim - math.pi))
check("D1c: T*(n) decreases strictly to e^pi",
      all(T_star(ns[i]) > T_star(ns[i + 1]) for i in range(len(ns) - 1))
      and abs(T_star(4096) - math.exp(math.pi)) < 1e-3,
      "T*(4096) = %.9f, e^pi = %.9f" % (T_star(4096), math.exp(math.pi)))

print()
print("=" * 78)
print("D2  for every n >= 2 and T >= e^pi the zero cell is EMPTY while tr M(0) > 2")
print("=" * 78)


def tr_M0(eta, n):
    T = math.exp(2.0 * n * eta)
    return T + 1.0 / T


def mu1(eta):
    return math.acos(1.0 / math.cosh(eta)) / math.pi


print("   n    eta      tr M(0)       mu_1        1/(2n)     cell   eta*(n)")
viol = 0
for n in (2, 3, 5, 8, 16):
    for eta in (0.2, 0.5, 1.0, 2.0, 4.0, 8.0):
        cell = occupied(eta, n)
        above = tr_M0(eta, n) > 2.0
        if above and cell and eta > eta_star(n):
            viol += 1
        print("  %3d  %6.3f  %12.6g  %.8f  %.8f   %-5s  %.6f"
              % (n, eta, tr_M0(eta, n), mu1(eta), 1.0 / (2.0 * n),
                 "YES" if cell else "NO", eta_star(n)))
check("D2a: no row with eta > eta*(n) has the cell occupied", viol == 0, "violations %d" % viol)

# the strict boundary: at eta = eta* the inequality is an EQUALITY, and the cell
# is open, so the root is NOT in the cell.
print()
print("  strict boundary at eta*(n) (algebraic condition, no acos round-trip):")
bok = True
for n in (2, 3, 8, 64):
    e = eta_star(n)
    below = math.cosh(e - 1e-9) * math.cos(math.pi / (2.0 * n)) - 1.0
    at = math.cosh(e) * math.cos(math.pi / (2.0 * n)) - 1.0
    above = math.cosh(e + 1e-9) * math.cos(math.pi / (2.0 * n)) - 1.0
    print("    n=%-4d  eta*-1e-9: %+.3e (in cell %s)   eta*: %+.3e (in cell %s)"
          "   eta*+1e-9: %+.3e (in cell %s)"
          % (n, below, below < 0, at, at < 0, above, above < 0))
    bok = bok and (below < 0 and above > 0)
check("D2b: the cell condition is strict and eta*(n) is exactly its boundary", bok)

print()
print("=" * 78)
print("D3  eta*(n) = pi/(2n) + pi^3/(48 n^3) + O(n^-5)  (symbolic series)")
print("=" * 78)
a = sp.Symbol("a", positive=True)
ser = sp.series(sp.acosh(1 / sp.cos(a)), a, 0, 6)
print("  series of arccosh(sec a) at a = 0:")
print("   ", ser)
coef1 = sp.simplify(ser.removeO().coeff(a, 1))
coef3 = sp.simplify(ser.removeO().coeff(a, 3))
print("  coefficient of a   :", coef1)
print("  coefficient of a^3 :", coef3)
check("D3a: leading coefficient is 1 (eta* ~ a = pi/(2n))", sp.simplify(coef1 - 1) == 0)
check("D3b: cubic coefficient is 1/6 (eta* = a + a^3/6 + ...)", sp.simplify(coef3 - sp.Rational(1, 6)) == 0)
# a = pi/(2n)  =>  a^3/6 = pi^3/(48 n^3)
conv = sp.Rational(1, 6) * (sp.pi / 2) ** 3
print("  a^3/6 with a = pi/(2n) gives  pi^3/(48 n^3);  pi^3/48 = %.12f" % float(conv))
print()
# The double-precision difference eta*(n) - pi/(2n) suffers catastrophic
# cancellation for large n (at n = 1024 the difference is ~2e-10 against terms
# of size ~1.5e-3), so the numeric table is printed in double precision for the
# small-n rows only and the convergence test is done in 50-digit arithmetic.
import mpmath as mp
mp.mp.dps = 50


def eta_star_hp(n):
    a = mp.pi / (2 * n)
    return mp.acosh(1 / mp.cos(a))


print("      n     eta*            pi/(2n)          eta*-pi/(2n)     (eta*-pi/2n)/(pi^3/(48 n^3))")
for n in (2, 4, 8, 16, 64, 256):
    aa = math.pi / (2.0 * n)
    e = eta_star(n)
    d = e - aa
    print("   %5d  %.12f  %.12f  %+.6e   %.12f" % (n, e, aa, d, d / (conv / n ** 3)))
print()
print("  50-digit arithmetic (no cancellation):")
ratios = []
for n in (256, 4096, 65536, 1048576):
    aa = mp.pi / (2 * n)
    r = (eta_star_hp(n) - aa) / (conv / n ** 3)
    ratios.append(float(r))
    print("    n = %-8d  ratio = %.20f   (1 - ratio) = %+.3e" % (n, r, 1 - float(r)))
# The residual after the cubic term is O(a^5) = O(n^-5), so the relative
# deviation of the ratio is bounded by C/n^2; the tolerance below is that
# prediction, not a fit.
dev = [abs(r - 1.0) for r in ratios]
nn = (256, 4096, 65536, 1048576)
check("D3c: the ratio (eta*-pi/(2n))/(pi^3/(48 n^3)) -> 1 in 50-digit arithmetic, "
      "with deviation O(n^-2)",
      all(dev[i] < 1e-6 / nn[i] ** 2 * 1e6 for i in range(len(nn))) and dev[-1] < 1e-11,
      "deviations " + ", ".join("%.2e" % d for d in dev))

# higher-order term, same series: a^5/24 with a = pi/(2n) is pi^5/(768 n^5)
resid = []
for n in (4096, 65536):
    aa = mp.pi / (2 * n)
    r5 = (eta_star_hp(n) - aa - conv / n ** 3) / (mp.pi ** 5 / (768 * n ** 5))
    resid.append(float(r5))
    print("    n = %-8d  (eta* - pi/2n - pi^3/(48n^3))/(pi^5/(768 n^5)) = %.12f" % (n, r5))
coef5 = sp.simplify(ser.removeO().coeff(a, 5))
print("  coefficient of a^5 :", coef5, " (a^5/24 with a = pi/(2n) is pi^5/(768 n^5))")
# the residual after the a^5 term is O(a^7), so the deviation is O(n^-2)
check("D3d: the a^5 coefficient is 1/24 (symbolic), so the residual is pi^5/(768 n^5)",
      sp.simplify(coef5 - sp.Rational(1, 24)) == 0 and all(abs(r - 1.0) < 1e-6 for r in resid),
      "ratios " + ", ".join("%.10f" % r for r in resid))

print()
print("=" * 78)
print("SUMMARY: %d FAIL" % len(FAIL))
if FAIL:
    for f in FAIL:
        print("  FAILED:", f)
print("=" * 78)