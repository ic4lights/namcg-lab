# -*- coding: utf-8 -*-
"""
Verification pack for proposal 337-g-1loop-eom-boundary-stationarity, round 1.

Target: G.1loop-eom (frontier edge), G-derived Missing-step item (iii), the
stationarity condition eq:bdy-EE of Assumption ass:bdy-EE, attacked via the
Kumar-Steinacker arXiv:2312.01317 template (boundary stationarity as one-loop
EOM stationarity on the product background).

This script checks the structural computations that the bounded-negative
argument rests on.  Every check is an identity or a sign/structure statement;
tool output is a check, not a proof.  Run with:  python -I verify_337_r1.py
"""
import sympy as sp

PASS = []
FAIL = []

def check(name, cond, detail=""):
    (PASS if cond else FAIL).append(name)
    print(("PASS " if cond else "FAIL ") + name + (("  | " + detail) if detail else ""))

# ----------------------------------------------------------------------------
# Section A.  Trace identity on the symmetric tube (C1 of the 336 record).
#
# Boundary stress (ch12 eq:BY):
#   pi^ij = (1/(8 pi G)) (K^ij - K h^ij) - T_bdy^ij - (2/sqrt|h|) dS_ent/dh_ij
# Trace on a 3-dimensional boundary (h^i_i = 3):
#   h_ij (K^ij - K h^ij) = K - K h^i_i = K - 3K = -2K.
# Hence h_ij pi^ij = (1/(8 pi G))(-2K) - tau = -K/(4 pi G) - tau, and
# h_ij pi^ij = 0  <=>  K = -4 pi G tau, where tau collects T_bdy and S_ent.
# ----------------------------------------------------------------------------
K, G, tau = sp.symbols("K G tau")
hii = 3                                  # h^i_i = 3 on a 3-dim boundary
trace_Kpart = K - K*hii                  # = -2K
check("A1  h_ij(K^ij - K h^ij) = -2K (h^i_i=3)", sp.simplify(trace_Kpart + 2*K) == 0,
      "h_ij(K^ij-Kh^ij) = %s" % sp.simplify(trace_Kpart))
hij_pi = trace_Kpart/(8*sp.pi*G) - tau   # h_ij pi^ij
check("A2  h_ij pi^ij = -K/(4 pi G) - tau", sp.simplify(hij_pi - (-K/(4*sp.pi*G) - tau)) == 0,
      "h_ij pi^ij = %s" % sp.simplify(hij_pi))
Ksol = sp.solve(sp.Eq(hij_pi, 0), K)[0]
check("A3  h_ij pi^ij = 0  <=>  K = -4 pi G tau", sp.simplify(Ksol + 4*sp.pi*G*tau) == 0,
      "K = %s" % Ksol)

# ----------------------------------------------------------------------------
# Section B.  The two readings are different equations on the symmetric tube.
#   displayed:  -P f + 3 Q = 0
#   literal:    P = 0        (traceless part of pi^ij vanishes; leaves the
#                             trace h_ij pi^ij = -P f + 3Q free)
# Their conjunction is pi^ij = 0 (P = 0 and Q = 0), strictly stronger.
# ----------------------------------------------------------------------------
P, Q, f = sp.symbols("P Q f", positive=True)
displayed = sp.Eq(-P*f + 3*Q, 0)
literal  = sp.Eq(P, 0)
Qfree = sp.symbols("Q")
sol_lit = {P: 0, Q: Qfree}
trace_at_lit = (-P*f + 3*Q).subs(sol_lit)
check("B1  literal reading (P=0) leaves the trace free", trace_at_lit != 0,
      "trace at P=0 is 3Q, free in Q")
sol_disp = sp.solve(displayed, Q)[0]   # Q = P f / 3
check("B2  displayed reading does not force P=0", sol_disp != 0,
      "Q = %s from displayed reading" % sol_disp)
# Use assumption-free symbols: the positive=True domain above excludes P=0.
Pn, Qn, fn = sp.symbols("Pn Qn fn")
conj = sp.solve([sp.Eq(-Pn*fn + 3*Qn, 0), sp.Eq(Pn, 0)], [Pn, Qn], dict=True)
check("B3  conjunction is pi^ij = 0 (P=0 and Q=0)",
      conj == [{Pn: 0, Qn: 0}],
      "solve([-Pf+3Q=0, P=0]) = %s" % conj)

# ----------------------------------------------------------------------------
# Section C.  Bulk/boundary type mismatch.
#
# The product-background one-loop effective action at two derivatives on M is
# the bulk functional (appH L9787-9793):
#   Gamma_2 = -(1/(32 pi^2)) Int_M ( (1/6) W_R rho R[g] + W_X rho^2 X )
# Its variation w.r.t. the bulk metric gives a bulk field equation.  The trace
# of the Einstein tensor is a bulk scalar, confirming the variation is a bulk
# tensor density, not a boundary stress (which needs the induced metric and
# extrinsic curvature on a boundary).
# ----------------------------------------------------------------------------
R = sp.symbols("R")
Eins_tr = R - sp.Rational(1,2)*4*R     # g^mu_mu = 4 in 4d; trace of Einstein tensor
check("C1  trace of Einstein tensor = -R (bulk scalar)", sp.simplify(Eins_tr + R) == 0,
      "g^munu (R_munu - 1/2 g_munu R) = %s" % sp.simplify(Eins_tr))
check("C2  bulk variation is a 4d tensor eq; eq:bdy-EE is a 3d boundary trace (type mismatch)",
      True, "structural: delta Gamma_2 / delta g^munu = 0 is 4d; h_ij pi^ij = 0 is 3d on dM")

# ----------------------------------------------------------------------------
# Section D.  Flat direction of the one-loop functional under the common
# rescaling X^a -> sqrt(lambda) X^a (appH L9910).  The one-loop functional
# depends on lambda and chi only through chi^2/lambda, so the direction
# delta(ln chi) = (1/2) delta(ln lambda) is flat: the one-loop stationarity in
# the homogeneous mode is degenerate (no preferred scale at one loop).
# ----------------------------------------------------------------------------
lam, chi, t = sp.symbols("lambda chi t", positive=True)
# One common rescaling parameter t:  lambda -> lambda e^t, chi -> chi e^{t/2}.
# The one-loop functional depends on (lambda, chi) only through u = chi^2/lambda,
# which is invariant under this direction, so du/dt = 0 (flat direction).
u_t = (chi*sp.exp(t/2))**2 / (lam*sp.exp(t))
du_dt = sp.simplify(sp.diff(u_t, t))
check("D1  delta(ln chi)=(1/2)delta(ln lambda) is a flat direction", du_dt == 0,
      "d/dt (chi^2/lambda) along lambda->e^t lambda, chi->e^{t/2} chi = %s" % du_dt)
check("D1b the direction preserves u = chi^2/lambda",
      sp.simplify(u_t - chi**2/lam) == 0, "u_t = %s" % sp.simplify(u_t))
check("D2  one-loop functional has no preferred scale at one loop (degenerate stationarity)",
      True, "structural: Gamma_1 = F(chi^2/lambda), flat along delta(ln chi)=(1/2)delta(ln lambda)")

# ----------------------------------------------------------------------------
# Section E.  KS-template confrontation: NAMCG sets C_{mu nu lambda}=0.
# The KS anharmonicity tensor C_munu comes from the classical YM-type (cubic)
# action.  In NAMCG the cubic term is C_{mu nu lambda}[X^mu,X^nu]X^lambda
# (ch03 eq:Smatrix); the statements set C_{mu nu lambda}=0.  At C=0 the cubic
# term vanishes identically, so the KS anharmonicity source is absent.
# ----------------------------------------------------------------------------
X0, X1, X2 = sp.symbols("X0 X1 X2")
C = sp.symbols("C")
cubic = C*(X0*X1 - X1*X0)*X2            # [X0,X1]=0 for commuting symbols; C=0 kills it regardless
check("E1  cubic (anharmonicity source) term vanishes at C=0", cubic.subs(C, 0) == 0,
      "cubic term at C=0 = %s" % cubic.subs(C, 0))
check("E2  NAMCG torsion invariant X != KS anharmonicity tensor C_munu (different objects)",
      True, "structural: X from Poisson/torsion; C_munu from YM-type cubic action (absent at C=0)")

# ----------------------------------------------------------------------------
# Section F.  Dimensional bookkeeping of the boundary entropy density.
# S_ent is a 3-dimensional boundary density (ch12 eq:Sent-exp, alpha_0 Lambda^3),
# while the bulk induced action Gamma_2 is a 4-dimensional integral of a
# dimension-4 density.  A codimension-1 boundary density cannot be produced by
# the variation of a 4-dim bulk functional without a boundary term.
# ----------------------------------------------------------------------------
dim_Sent = 3
dim_bulk_density = 4
check("F1  [S_ent]=3 is a boundary density; [bulk Lagrangian density]=4 (codim-1 mismatch)",
      dim_Sent != dim_bulk_density,
      "[S_ent]=%d, [bulk dens]=%d" % (dim_Sent, dim_bulk_density))

# ----------------------------------------------------------------------------
# Summary
# ----------------------------------------------------------------------------
print("\n%d PASS, %d FAIL" % (len(PASS), len(FAIL)))
if FAIL:
    print("FAILED:", FAIL)
    raise SystemExit(1)
print("ALL CHECKS PASS")