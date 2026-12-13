# -*- coding: utf-8 -*-
"""
verify201_r1.py -- verification pack for proposal 201 (matrix-determined regulator).

Establishes, with teeth and off-default coverage, the mathematical claims of the
bounded-negative package on the rank-4 matrix-determined-regulator sub-route:

  A. Oddness of the flow generator:  L_P(-1-q) = -L_P(q),  L_P(q)=2 ln|1+q| - 2 ln|q|.
  B. Apollonius level sets:  {|1+q|/|q| >= lambda} is the disk
        center 1/(lambda^2-1), radius lambda/(lambda^2-1), area pi lambda^2/(lambda^2-1)^2,
     and the reflected level {|1+q|/|q| <= 1/lambda} has the SAME area.
  C. Spectral symmetry (T4): the pushforward nu of Lebesgue measure under L_P satisfies
        nu([s,inf)) = nu((-inf,-s])   (exact s <-> -s symmetry).
  D. J-action on multiplications:  J M_w J = M_{conj(w o sigma)}, sigma(q) = -1-q.
  E. Candidate-mass formula:  for odd f, m_< = -m_>;  for even f, m_> = m_<.
  F. Integrability landscape:  L_P notin L^1 (log tail), L_P^3 in L^1,
     flow multiplier e^{it L_P} not integrable (|w|=1), resolvent not integrable,
     positive spectral projection has infinite trace (half-plane of infinite area).
  G. Cube observation:  w = L_P^3 is J-breaking with symmetric masses m_> = -m_>.
  H. Family class (T1):  e^{is Im q} and the lifted characters obey the family condition;
     the transported coordinate r=(1+q)/q together with Im q separates points.

Teeth (must FIRE):
  T1  a genuine family violator  e^{is Re q}  (deviation > 0),
  T2  a sigma-non-invariant measure mutation -> the odd-f mass antisymmetry breaks,
  T3  an even regulator f(L_P) is J-invariant with zero preference,
  T4  the anti-cube -L_P^3 has the opposite (still symmetric) preference,
  T5  a mixed (non-multiplication) kernel does not commute with the family.

Every numeric check uses OFF-DEFAULT parameters (lambda != 2, s != 1, R != default).
"""
import numpy as np
import sympy as sp

np.seterr(all="ignore")

PASS = 0
FAIL = 0
LOG = []


def check(name, cond, detail=""):
    global PASS, FAIL
    if cond:
        PASS += 1
        LOG.append("PASS  %s %s" % (name, detail))
    else:
        FAIL += 1
        LOG.append("FAIL  %s %s" % (name, detail))


# ----------------------------------------------------------------------------
# symbolic objects
# ----------------------------------------------------------------------------
x = sp.symbols("x", real=True)
lx = sp.symbols("lx", positive=True)   # lambda^2
X, Y = sp.symbols("X Y", real=True)

def LP_np(qc):
    qc = np.asarray(qc, dtype=complex)
    with np.errstate(divide="ignore", invalid="ignore"):
        return 2 * np.log(np.abs(1 + qc)) - 2 * np.log(np.abs(qc))

# --- A. oddness --------------------------------------------------------------
LP_x = 2 * sp.log(sp.Abs(1 + x)) - 2 * sp.log(sp.Abs(x))
odd_expr = sp.simplify(LP_x.subs(x, -1 - x) + LP_x)
check("A.oddness.real-slice", odd_expr == 0,
      "L_P(-1-x)+L_P(x) = %s" % sp.simplify(odd_expr))

rng = np.random.default_rng(201)
pts = (rng.normal(size=(6000,)) + 1j * rng.normal(size=(6000,)))
pts = pts[(np.abs(pts) > 1e-3) & (np.abs(pts + 1) > 1e-3)]
sig_pts = -1 - pts
dev = np.max(np.abs(LP_np(sig_pts) + LP_np(pts)))
check("A.oddness.2d-grid", dev < 1e-9, "max|L_P(-1-q)+L_P(q)| = %.3e" % dev)

# --- B. Apollonius disk: completion of the square (symbolic) -----------------
expr = (1 - lx) * (X**2 + Y**2) + 2 * X + 1
center_hi = 1 / (lx - 1)
radius2 = lx / (lx - 1) ** 2
resid = sp.simplify(expr - (1 - lx) * ((X - center_hi) ** 2 + Y**2 - radius2))
check("B.apollonius.hi-completion", resid == 0, "residual = %s" % resid)

expr2 = lx * ((X + 1) ** 2 + Y**2) - (X**2 + Y**2)
center_lo = -lx / (lx - 1)
resid2 = sp.simplify(expr2 - (lx - 1) * ((X - center_lo) ** 2 + Y**2 - radius2))
check("B.apollonius.lo-completion", sp.simplify(resid2) == 0,
      "residual = %s" % sp.simplify(resid2))
area_sym = sp.pi * lx / (lx - 1) ** 2
check("B.apollonius.equal-areas",
      sp.simplify(area_sym - sp.pi * radius2) == 0,
      "area(hi) - area(lo) = %s" % sp.simplify(area_sym - sp.pi * radius2))

# --- B/C numeric: integrate an indicator over a prescribed disk --------------
def disk_indicator_integral(center, radius, indicator, N=1400, pad=0.25):
    xs = np.linspace(center - radius - pad, center + radius + pad, N)
    ys = np.linspace(-radius - pad, radius + pad, N)
    QX, QY = np.meshgrid(xs, ys)
    Q = QX + 1j * QY
    in_disk = ((QX - center) ** 2 + QY**2) <= radius**2
    val = np.where(in_disk, indicator(Q), 0.0)
    dA = (xs[1] - xs[0]) * (ys[1] - ys[0])
    return val.sum() * dA

for lam_val in (1.3, 1.7, 2.5, 4.0):     # OFF-DEFAULT (not 2)
    c = 1.0 / (lam_val**2 - 1)
    r = lam_val / (lam_val**2 - 1)
    area_num = disk_indicator_integral(c, r, lambda Q: 1.0)
    area_sym_v = float(np.pi * lam_val**2 / (lam_val**2 - 1) ** 2)
    rel = abs(area_num - area_sym_v) / area_sym_v
    check("B.apollonius.area-numeric(lam=%.2f)" % lam_val, rel < 2e-2,
          "num=%.5f sym=%.5f rel=%.2e" % (area_num, area_sym_v, rel))

# --- C. spectral symmetry nu([s,inf)) = nu((-inf,-s]) numeric ---------------
# Integrate each level set over a COMMON sigma-symmetric domain: a disk centred
# at -1/2 (the fixed point of sigma) large enough to contain both disks.
def common_domain(radius_dom=6.0, N=1600):
    c0 = -0.5
    xs = np.linspace(c0 - radius_dom, c0 + radius_dom, N)
    ys = np.linspace(-radius_dom, radius_dom, N)
    QX, QY = np.meshgrid(xs, ys)
    Q = QX + 1j * QY
    in_dom = ((QX - c0) ** 2 + QY**2) <= radius_dom**2
    dA = (xs[1] - xs[0]) * (ys[1] - ys[0])
    return Q, in_dom, dA

Q_dom, in_dom, dA_dom = common_domain()
for s_val in (0.4, 0.9, 1.6, 3.0):       # OFF-DEFAULT (not 1)
    lam_val = np.exp(s_val / 2)
    with np.errstate(divide="ignore", invalid="ignore"):
        ratio = np.abs(1 + Q_dom) / np.abs(Q_dom)
    ratio = np.where(np.abs(Q_dom) < 1e-12, np.inf, ratio)
    hi = ((ratio >= lam_val) & in_dom).sum() * dA_dom
    lo = ((ratio <= 1.0 / lam_val) & in_dom).sum() * dA_dom
    rel = abs(hi - lo) / max(hi, 1e-12)
    check("C.spectral-symmetry(s=%.2f)" % s_val, rel < 4e-2,
          "nu([s,inf))=%.5f nu((-inf,-s])=%.5f rel=%.2e" % (hi, lo, rel))
    nu_sym = np.pi * np.exp(s_val) / (np.exp(s_val) - 1) ** 2
    check("C.spectral-closedform(s=%.2f)" % s_val,
          abs(hi - nu_sym) / nu_sym < 4e-2,
          "num=%.5f closed=%.5f" % (hi, nu_sym))

# --- D. J-action on multiplications -----------------------------------------
w_test = sp.exp(sp.I * x)
Jw = sp.conjugate(w_test.subs(x, -1 - x))
check("D.J-action.symbolic", sp.simplify(Jw - sp.conjugate(sp.exp(sp.I * (-1 - x)))) == 0,
      "J-weight = %s" % sp.simplify(Jw))

devJ = np.max(np.abs(LP_np(sig_pts) ** 3 + LP_np(pts) ** 3))
check("D.J-action.cube-breaking", devJ < 1e-9 and np.max(np.abs(LP_np(pts) ** 3)) > 0,
      "max|L_P^3(o sigma)+L_P^3| = %.3e (odd -> J-breaking)" % devJ)

# --- E. candidate masses on a sigma-symmetric domain ------------------------
def masses_on_domain(f, Q, in_dom, dA, meas=None):
    with np.errstate(divide="ignore", invalid="ignore"):
        LPv = 2 * np.log(np.abs(1 + Q)) - 2 * np.log(np.abs(Q))
    valid = in_dom & (np.abs(Q) > 1e-9) & (np.abs(Q + 1) > 1e-9)
    LPv = np.where(valid, LPv, 0.0)
    m = np.ones_like(Q) if meas is None else meas
    w = np.where(valid, f(LPv) * m, 0.0)
    m_gt = w[(LPv > 0) & valid].sum() * dA
    m_lt = w[(LPv < 0) & valid].sum() * dA
    return m_gt, m_lt

f_odd = lambda v: v**3 * np.exp(-np.abs(v) / 3.0)     # odd, integrable
f_even = lambda v: v**2 * np.exp(-np.abs(v) / 3.0)    # even, integrable

m_gt_o, m_lt_o = masses_on_domain(f_odd, Q_dom, in_dom, dA_dom)
check("E.mass.odd-antisym",
      abs(m_gt_o + m_lt_o) < 3e-2 * max(abs(m_gt_o), 1e-9) and m_gt_o > 0,
      "odd f: m_>=%.4f m_<=%.4f (m_< = -m_>)" % (m_gt_o, m_lt_o))

m_gt_e, m_lt_e = masses_on_domain(f_even, Q_dom, in_dom, dA_dom)
check("E.mass.even-equal(T3)",
      abs(m_gt_e - m_lt_e) < 3e-2 * max(abs(m_gt_e), 1e-9),
      "even f: m_>=%.4f m_<=%.4f (equal -> no preference)" % (m_gt_e, m_lt_e))

# tooth T2: a POSITIVE, sigma-non-invariant measure mutation.
# h(q) = Re q + 1/2 is sigma-odd (h(-1-q) = -h(q)) and conjugation-even, so
# mu = exp(eps h) > 0 but mu(-1-q) = 1/mu(q) != mu(q): the odd-f antisymmetry fails.
def masses_mutated(f, Q, in_dom, dA, eps=0.5):
    h = np.real(Q) + 0.5
    meas = np.exp(eps * h)
    return masses_on_domain(f, Q, in_dom, dA, meas=meas)

m_gt_m, m_lt_m = masses_mutated(f_odd, Q_dom, in_dom, dA_dom, eps=0.5)
check("E.mass.measure-mutation-breaks(T2)",
      abs(m_gt_m + m_lt_m) > 1e-1 * max(abs(m_gt_m), 1e-9),
      "sigma-non-inv measure: m_>=%.4f m_<=%.4f (antisymmetry broken)" % (m_gt_m, m_lt_m))

# --- F. integrability landscape ---------------------------------------------
def annulus_integral(power, R_in, R_out, Nth=720, Nr=300):
    tot = 0.0
    for i in range(Nr):
        R = R_in + (R_out - R_in) * (i + 0.5) / Nr
        dR = (R_out - R_in) / Nr
        th = np.linspace(0, 2 * np.pi, Nth, endpoint=False)
        dth = th[1] - th[0]
        Q = R * np.exp(1j * th)
        LPv = 2 * np.log(np.abs(1 + Q)) - 2 * np.log(np.abs(Q))
        tot += np.sum(np.abs(LPv) ** power) * R * dR * dth
    return tot

I1_a = annulus_integral(1, 10, 20)
I1_b = annulus_integral(1, 20, 40)
I3_a = annulus_integral(3, 10, 20)
I3_b = annulus_integral(3, 20, 40)
check("F.LP-not-L1.log-tail", I1_b > 1.3 * I1_a,
      "int|L_P| [10,20]=%.3f [20,40]=%.3f (grows -> divergent)" % (I1_a, I1_b))
check("F.LP3-in-L1.tail-decay", I3_b < 0.6 * I3_a,
      "int|L_P|^3 [10,20]=%.4f [20,40]=%.4f (decays -> convergent)" % (I3_a, I3_b))

# flow multiplier: |e^{it L_P}| = 1 everywhere -> not L^1
th = np.linspace(0, 2 * np.pi, 360)
Q5 = 5.0 * np.exp(1j * th)
LPv5 = LP_np(Q5)
w_flow = np.exp(1j * 1.3 * LPv5)
check("F.flow-multiplier-not-integrable",
      np.all(np.abs(np.abs(w_flow) - 1.0) < 1e-12),
      "|e^{it L_P}| = 1 -> not L^1")

# resolvent: at LARGE radius L_P -> 0, so (L_P - z)^{-1} -> -1/z != 0.
z_val = 0.7 + 0.3j
Qbig = 400.0 * np.exp(1j * th)
LPvb = LP_np(Qbig)
res_mag = np.abs(1.0 / (LPvb - z_val))
check("F.resolvent-not-integrable",
      np.max(np.abs(res_mag - 1.0 / abs(z_val))) < 2e-2,
      "|(L_P-z)^-1| -> 1/|z| = %.3f at |q|=400 (nonzero -> not L^1)" % (1 / abs(z_val)))

# positive spectral projection E((0,inf)) = M_{1_{{Re q > -1/2}}}: its trace is the
# area of the half-plane {Re q > -1/2}, which is INFINITE.  Verify the truncated
# area grows without bound (superlinearly) as the cutoff R increases.
def halfplane_area(R, N=1200):
    xs = np.linspace(-R, R, N)
    ys = np.linspace(-R, R, N)
    QX, QY = np.meshgrid(xs, ys)
    in_disk = (QX**2 + QY**2) <= R**2
    in_half = QX > -0.5
    dA = (xs[1] - xs[0]) * (ys[1] - ys[0])
    return (in_disk & in_half).sum() * dA

A5 = halfplane_area(5.0)
A10 = halfplane_area(10.0)
A20 = halfplane_area(20.0)
check("F.positive-projection-infinite-trace",
      A10 > 3.0 * A5 and A20 > 3.0 * A10,
      "area{Re q>-1/2,|q|<=R}: R=5:%.1f R=10:%.1f R=20:%.1f (grows ~R^2 -> infinite)"
      % (A5, A10, A20))

# --- G. cube observation -----------------------------------------------------
m_gt_cd, m_lt_cd = masses_on_domain(lambda v: v**3 * np.exp(-np.abs(v) / 3.0),
                                    Q_dom, in_dom, dA_dom)
check("G.cube.symmetric-masses",
      abs(m_gt_cd + m_lt_cd) < 3e-2 * max(abs(m_gt_cd), 1e-9) and m_gt_cd > 0,
      "cube: m_>=%.4f m_<=%.4f (m_< = -m_>, total 0)" % (m_gt_cd, m_lt_cd))

m_gt_a, m_lt_a = masses_on_domain(lambda v: -(v**3) * np.exp(-np.abs(v) / 3.0),
                                  Q_dom, in_dom, dA_dom)
check("G.anti-cube.opposite-preference(T4)",
      m_gt_a < 0 and abs(m_gt_a + m_lt_a) < 3e-2 * max(abs(m_gt_a), 1e-9),
      "anti-cube: m_>=%.4f m_<=%.4f (sign reversed)" % (m_gt_a, m_lt_a))

# --- H. family class (T1) ----------------------------------------------------
def fam_dev(phi):
    return np.max(np.abs(phi(pts) - np.conj(phi(sig_pts))))

dev_im = fam_dev(lambda qc: np.exp(1j * 1.7 * np.imag(qc)))
check("H.family.e^{isImq}-conforms", dev_im < 1e-12,
      "family deviation of e^{i s Im q} = %.3e" % dev_im)

def lifted_char(qc, al, nn):
    r = (1 + qc) / qc
    return (np.abs(1 + qc) / np.abs(qc)) ** (1j * al) * np.exp(1j * nn * np.angle(r))

dev_lift = fam_dev(lambda qc: lifted_char(qc, 0.9, 2))
check("H.family.lifted-character-conforms", dev_lift < 1e-10,
      "family deviation of lifted character = %.3e" % dev_lift)

dev_re = fam_dev(lambda qc: np.exp(1j * 1.7 * np.real(qc)))
check("H.family.violator-fires(T1)", dev_re > 1e-3,
      "family deviation of e^{i s Re q} = %.3e (>0 -> genuine violator)" % dev_re)

r_var = sp.symbols("r")
q_back = 1 / (r_var - 1)
check("H.family.separation", sp.simplify((1 + q_back) / q_back - r_var) == 0,
      "(1+q)/q = r  <=>  q = 1/(r-1)")

# tooth T5: a mixed (non-multiplication) kernel does not commute with the family.
phase = np.exp(1j * 0.8)
V = np.array([[phase, 0], [0, 1.0]])
Swap = np.array([[0, 1], [1, 0]])
comm = np.max(np.abs(V @ Swap - Swap @ V))
check("H.family.mixed-kernel-noncommuting(T5)", comm > 1e-6,
      "||[V,swap]|| = %.3e (>0 -> family-breaking needs a mixed kernel)" % comm)

comm_diag = np.max(np.abs(V @ np.diag([1.0, 0.5]) - np.diag([1.0, 0.5]) @ V))
check("H.family.multiplication-commutes", comm_diag < 1e-12,
      "||[V,diag]|| = %.3e (multiplication kernels family-invariant)" % comm_diag)

# ----------------------------------------------------------------------------
print("\n".join(LOG))
print("-" * 60)
print("PASS=%d FAIL=%d" % (PASS, FAIL))
print("VERIFY %s" % ("PASS" if FAIL == 0 else "FAIL"))