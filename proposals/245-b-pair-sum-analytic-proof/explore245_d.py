# explore245_d.py  -- item 245 round 1, part d (fast, unbuffered, finite limits)
# Key question: is the leading 1/2 the CONTINUUM density G(x)=Int_0^inf e^{-x} I_nu(x) dnu ?
# If G(x)=1/2+O(exp small) with NO algebraic part, then the lattice sum S(a,x) differs from
# 1/2 only by a discreteness/boundary correction, and the O(e^{-2x}) target is the lattice effect.
#
# ROUND-3 CORRECTION (review-r2 finding M5, recommended): the round-1/round-2 printout labelled
# G as Int_0^inf while mp.quad was in fact run over the FINITE split [0, 0.5, x, 2x+12].  The
# truncation is a posteriori negligible, but nothing in the output said so.  The header now names
# the actual window, and a window-refinement audit (the same style as the B(2T)-B(T) audit printed
# for the representation below) measures the discarded tail directly.  No claim in the proposal or
# in the manuscript payload depends on this block beyond the numerical tier C7, and the audit
# quantifies the truncation instead of merely asserting it.
import mpmath as mp
mp.mp.dps = 40
def E(x): return mp.e ** x
def p(*a):
    print(*a); import sys; sys.stdout.flush()

# ---- continuum integral G(x) = Int_0^N e^{-x} I_nu(x) dnu,  N = 2x+12 (FINITE window) ----
def G(x, extra=0):
    ntop = 2*x + 12 + extra
    f = lambda nu: E(-x) * mp.besseli(nu, x)
    return mp.quad(f, [0, mp.mpf('0.5'), x, ntop])

p("=== G(x)=Int_0^N e^{-x} I_nu(x) dnu  vs 1/2,  N=2x+12 (FINITE window; tail audited below) ===")
for x in [mp.mpf(3), mp.mpf(5), mp.mpf(8), mp.mpf(12), mp.mpf(16), mp.mpf(20)]:
    g = G(x)
    d = g - mp.mpf('0.5')
    p(f"x={x}: G={mp.nstr(g,14)}  G-1/2={mp.nstr(d,5)}  sqrt(x)*(G-1/2)={mp.nstr(mp.sqrt(x)*d,5)}  (G-1/2)e^2x={mp.nstr(d*E(2*x),4)}")

# ---- ROUND-3 (M5): window-refinement audit.  Extend the upper limit and measure what was cut. ----
p()
p("=== truncation audit (M5): G over [0, N], [0, N+24], [0, N+48],  N = 2x+12 ===")
p("    INVARIANT: the discarded tail is orders of magnitude below the measured |G-1/2|, and")
p("    far below any algebraic tail (2 pi x)^(-1/2), so the finite window does not create the")
p("    'no algebraic tail' reading.  dps=40, so a delta at the 1e-40 floor means the window is")
p("    already converged to working precision at that x.")
for x in [mp.mpf(3), mp.mpf(5), mp.mpf(8), mp.mpf(12), mp.mpf(16), mp.mpf(20)]:
    N = 2*x + 12
    g0, g1, g2 = G(x), G(x, 24), G(x, 48)
    d1, d2 = g1 - g0, g2 - g1
    alg = 1/mp.sqrt(2*mp.pi*x)
    p(f"x={x}: N={N}  G(N)={mp.nstr(g0,14)}  dG[24]={mp.nstr(d1,4)}  dG[48]={mp.nstr(d2,4)}"
      f"  |G-1/2|={mp.nstr(abs(g0-mp.mpf('0.5')),4)}  (2 pi x)^-1/2={mp.nstr(alg,4)}"
      f"  tail/|G-1/2|={mp.nstr(d1/abs(g0-mp.mpf('0.5')),3)}")

# ---- sanity: one-sided INTEGER lattice sum = (1+e^{-x}I_0(x))/2, has algebraic part ----
p()
p("=== one-sided integer sum (1+e^{-x}I_0)/2 : algebraic correction present ===")
for x in [mp.mpf(5), mp.mpf(12), mp.mpf(20)]:
    s = (1 + E(-x)*mp.besseli(0, x))/2
    p(f"x={x}: S_int={mp.nstr(s,14)}  S_int-1/2={mp.nstr(s-mp.mpf('0.5'),5)}  sqrt(x)*(S_int-1/2)={mp.nstr(mp.sqrt(x)*(s-mp.mpf('0.5')),5)}")
p("=> integer lattice has ~1/(2 sqrt(2 pi x)) algebraic tail; NAMCG lattice (a>0, no nu=0) does not.")

# ---- integral representation check (ROUND-2 CORRECTION, review-r1 finding F6) ----
# The round-1 version of this block printed "A - I_nu - (sin(nu pi)/pi) K_nu" and reported the
# residuals -9.86e-5 / -7.41e-6 / -0.103 as though they were quadrature error.  They are not:
# that expression is NOT an identity.  The correct Poisson-type (Neumann) representation is
#     I_nu(x) = A(nu,x) - (sin(nu pi)/pi) * B(nu,x),
#     A(nu,x) = (1/pi) Int_0^pi e^{x cos th} cos(nu th) dth,
#     B(nu,x) = Int_0^inf e^{-x cosh t - nu t} dt,
# and B is NOT K_nu(x): K_nu(x) = Int_0^inf e^{-x cosh t} cosh(nu t) dt has cosh(nu t), not
# e^{-nu t}.  With B the residual is at the dps=40 floor (0.0 in all three cases below).
# The t-integral is cut at T and the analytic tail bound
#     Int_T^inf e^{-x cosh t - nu t} dt <= e^{-x cosh T - nu T} / nu    (nu>0, cosh t >= cosh T)
# is printed so the truncation is auditable.  NOTE: mp.quad with an INFINITE endpoint hangs at
# high dps in this environment (two round-2 prototype runs had to be killed); every integral
# here uses finite limits plus the bound above.
p()
p("=== representation check (CORRECTED, F6): I_nu = A - (sin(nu pi)/pi) B,  B = Int_0^inf e^{-x cosh t - nu t} dt ===")
for nu, x, T in [(mp.mpf('0.3'), mp.mpf(5), 6), (mp.mpf('0.7'), mp.mpf(8), 5), (mp.mpf('0.25'), mp.mpf('0.25'), 9)]:
    Iv = mp.besseli(nu, x)
    A = mp.quad(lambda th: mp.exp(x*mp.cos(th))*mp.cos(nu*th)/mp.pi, [0, mp.pi])
    B = mp.quad(lambda t: mp.exp(-x*mp.cosh(t)-nu*t), [0, mp.mpf(T)/2, T])
    B2 = mp.quad(lambda t: mp.exp(-x*mp.cosh(t)-nu*t), [0, mp.mpf(T)/2, T, 2*T])
    tail = E(-x*mp.cosh(T)-nu*T)/nu
    Kw = mp.besselk(nu, x)
    p(f"nu={nu} x={x} T={T}: I_nu={mp.nstr(Iv,10)}  A={mp.nstr(A,10)}  B={mp.nstr(B,8)}  tail bound<={mp.nstr(tail,3)}")
    p(f"    A-I_nu={mp.nstr(A-Iv,5)}")
    p(f"    A-(sin(pi nu)/pi)B-I_nu={mp.nstr(A-(mp.sin(nu*mp.pi)/mp.pi)*B-Iv,5)}   [CORRECT form: dps floor]")
    p(f"    A-I_nu-(sin(pi nu)/pi)K_nu={mp.nstr(A-Iv-(mp.sin(nu*mp.pi)/mp.pi)*Kw,5)}   [round-1 form: NOT an identity]")
    p(f"    truncation audit: B(T)={mp.nstr(B,8)}  B(2T)={mp.nstr(B2,8)}  dB={mp.nstr(B2-B,5)}")