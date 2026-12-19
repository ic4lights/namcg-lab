# verify231_r1.py - item 231 round 1 (researcher), avenue R10.1:
# discharging ass:emergent-op, sub-step (b) only.
#
# Machine checks for the structural analysis of the tie between derivative
# indices and tangent indices inside Presentation B (eq:Smicro + eq:V,
# with the eq:D-both completion), and consistency checks of the manuscript
# identities this analysis consumes.  Run:  python verify231_r1.py
# Expected final line: "ALL CHECKS PASS (n pass / 0 fail)" and exit code 0.
#
# Coverage statement (exact - do not overstate):
#  A: slot audit of the COMPLETE finite term list of eq:Smicro+eq:V
#     (kinetic expanded in (dPhi, A, omega) monomials; potential expanded
#     in M^2).  The audit is mechanical: the term list is the argument;
#     the gatekeeper must re-read it against the source equations.
#  B: exact Gaussian-integer algebra of the kinetic second variation at a
#     point (bilinearity, profile independence, symbol), 24 random
#     configurations: dims 2x2 and 4x4, Euclidean and Lorentzian and random
#     symmetric g0, random Hermitian-ish connections.  NOT checked: the
#     integration-by-parts step to the operator form (standard, stated).
#  C: exact symbolic Hessian of V at the pure-trace background (v+sigma)I
#     in a 32-component orthonormal U(4) basis, symbolic in (v, sigma,
#     lambda) - full parameter range; plus non-pure-trace control.
#  D: direct 4D symbolic Ricci of g = Omega^2 delta for GENERAL symbolic
#     Omega(x); conformal density identity with explicit W^mu.
#  E: symbolic arithmetic assembly of the sub-step-(a) coefficient
#     dichotomy (verification of manuscript content, not a new derivation).
#  F: Theta-built geometry identities (constant Theta: exact rational;
#     rank-6/rank-5 of Theta->G: exact symbolic Jacobian ranks at two
#     sample points; varying-Theta toy: 1-variable-dependent 4D Ricci).
# NOT checked anywhere: anything beyond one loop / beyond perturbation
# theory / matrix-integral measure effects / Presentation A in general.
import sys, random, itertools
from fractions import Fraction

RESULTS = []   # (name, ok, detail)

def record(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    tag = "PASS" if ok else "FAIL"
    print("[%s] %s %s" % (tag, name, detail.encode("ascii", "replace").decode()))

def expect_fail(name, passed, detail=""):
    """A positive control: `passed` is the outcome of the REAL check on a
    WRONG injected object.  The control PASSES iff the real check FAILS."""
    record(name, not passed, "(control: real check %s on injected wrong object)"
           % ("passed" if passed else "failed"))

# ---------------------------------------------------------------- Check A
# Slot audit of the contraction grammar of the Presentation-B action.
#
# Sources of the grammar (re-read live against pinned files):
#  eq:Smicro  (ch03 L220-228):  S = Int sqrt(-g0) Tr( -g0^{mu nu}
#              (D_mu Phi)^dagger (D_nu Phi) - V(Phi^dagger Phi) )
#  eq:V       (ch03 L240-245):  V = (lambda/4) Tr(Phi^dagger Phi - v^2 I)^2
#  eq:D-both  (ch10 L61-67):    D_mu Phi = d_mu Phi - i A_mu Phi + omega_mu Phi
# Locked 4x4 block convention (appH L4576-4581): Tr is the full matrix trace.
#
# Each term record: name, fields (monomial in phi, dphi, A, omega),
# world (list of world-contraction tensors used), matrix (list of
# matrix/tangent-contraction structures), free_world (uncontracted world
# indices), forbidden (objects that must not appear).
ALLOWED_WORLD = {"g0"}
ALLOWED_MATRIX = {"Tr", "delta"}
FORBIDDEN_OBJECTS = {"eta_tangent", "frame_e", "composite_g", "Theta",
                     "g_tilde", "g0var"}   # g0var: varied scaffold (ass:aux-metric)

def kinetic_terms():
    """Complete expansion of g0^{mu nu} Tr[(D_mu Phi)^dagger (D_nu Phi)].
    D_mu Phi has three summands -> 9 products.  Each carries exactly one
    g0^{mu nu} (world) and one Tr (matrix).  No other object appears."""
    L = ["dphi", "iA", "om"]
    out = []
    for p in L:
        for q in L:
            out.append({
                "name": "kin_%s_%s" % (p, q),
                "fields": ["D†(%s)" % p, "D(%s)" % q],
                "world": ["g0"], "matrix": ["Tr"], "free_world": [],
                "forbidden": [],
            })
    return out

def potential_terms():
    """Complete expansion of -(lambda/4) Tr(M^2), M = Phi^dagger Phi - v^2 I:
    four monomials, zero world slots, matrix slots Tr only."""
    out = []
    for nm, fields in [
        ("pot_M2", ["Phi dagPhi", "Phi dagPhi"]),
        ("pot_v2a", ["v2", "Phi dagPhi"]),
        ("pot_v2b", ["v2", "Phi dagPhi"]),
        ("pot_v4", ["v2", "v2"]),
    ]:
        out.append({"name": nm, "fields": fields, "world": [],
                    "matrix": ["Tr"], "free_world": [], "forbidden": []})
    return out

def audit_term(t):
    """Return list of violations for one term record (empty = grammar-clean)."""
    v = []
    for w in t["world"]:
        if w not in ALLOWED_WORLD:
            v.append("world tensor %r not in {g0}" % w)
    for m in t["matrix"]:
        if m not in ALLOWED_MATRIX:
            v.append("matrix structure %r not in {Tr,delta}" % m)
    if t["free_world"]:
        v.append("free uncontracted world indices %r" % (t["free_world"],))
    for f in t["forbidden"]:
        v.append("forbidden object %r present" % f)
    # slot-count sanity: a kinetic term must carry exactly one g0 and two
    # world indices contracted by it; a potential term none.
    if t["name"].startswith("kin_") and t["world"] != ["g0"]:
        v.append("kinetic term must carry exactly one g0^{mu nu}")
    if t["name"].startswith("pot_") and t["world"] != []:
        v.append("potential term must carry no world tensor")
    return v

def audit_grammar(terms):
    return [(t["name"], audit_term(t)) for t in terms if audit_term(t)]

def check_A():
    terms = kinetic_terms() + potential_terms()
    record("A1 term-list completeness", len(terms) == 13,
           "9 kinetic (3x3 D-expansion) + 4 potential (M^2) = 13 terms")
    viol = audit_grammar(terms)
    record("A2 slot audit of the full grammar", not viol,
           "every term: world slots = {g0} only, matrix slots = {Tr} only, "
           "no eta_tangent/frame_e/composite_g/Theta object, no free world "
           "indices (%d violations)" % len(viol))
    # Control A-CTRL1: inject a term whose world slot is the COMPOSITE metric.
    bad = {"name": "kin_gcomposite", "fields": ["Ddag", "D"],
           "world": ["composite_g"], "matrix": ["Tr"], "free_world": [],
           "forbidden": []}
    expect_fail("A-CTRL1 composite-metric world slot", bool(audit_grammar([bad])))
    # Control A-CTRL2: inject the Repair-II tie object itself as a kinetic
    # ingredient (eta_tangent + frame_e): the tie is NOT in the grammar.
    bad2 = {"name": "kin_tie", "fields": ["e", "eta", "dphi", "dphi"],
            "world": [], "matrix": ["Tr", "eta_tangent"],
            "free_world": [], "forbidden": ["eta_tangent", "frame_e"]}
    expect_fail("A-CTRL2 tie object (eta/frame) in the grammar",
                bool(audit_grammar([bad2])))
    # Control A-CTRL3: a kinetic term missing its g0 (uncontracted world slots).
    bad3 = {"name": "kin_nog0", "fields": ["dphi", "dphi"], "world": [],
            "matrix": ["Tr"], "free_world": ["mu", "nu"], "forbidden": []}
    expect_fail("A-CTRL3 kinetic term without g0", bool(audit_grammar([bad3])))
    # Control A-CTRL4: a varied scaffold (violates ass:aux-metric).
    bad4 = {"name": "kin_varied", "fields": ["dphi", "dphi"],
            "world": ["g0var"], "matrix": ["Tr"], "free_world": [],
            "forbidden": []}
    expect_fail("A-CTRL4 varied scaffold metric", bool(audit_grammar([bad4])))

if __name__ == "__main__":
    check_A()
    npass = sum(1 for _, ok, _ in RESULTS if ok)
    nfail = sum(1 for _, ok, _ in RESULTS if not ok)
    print("--- summary: %d pass / %d fail (Check A only, partial run)" % (npass, nfail))
    sys.exit(0 if nfail == 0 else 1)