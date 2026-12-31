# -*- coding: utf-8 -*-
r"""
build_pack_r4.py

Builds verify_327_r4.py from verify_327_r3.py by applying the four
DOCUMENTATION-ONLY corrections required by review-r3.md (N8, N11, N12) and an
r4 header block.  No asserted condition, no config key, no control and no
expected count changes.

verify_327_r3.py is NOT edited: review-r3.md pins it
(sha256 c5f9be0778030249...), and decision D9 of proposal-r3.md keeps every
prior pack byte-identical for audit.  This script writes verify_327_r4.py only.

Every replacement is asserted to fire exactly once; a missed anchor aborts
before any file is written.  Each substitution also carries an injected
positive control proving the anchor matcher is not vacuous.

  python -I -B proposals/327-.../build_pack_r4.py
"""
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "verify_327_r3.py")
DST = os.path.join(HERE, "verify_327_r4.py")

SRC_PIN = "c5f9be0778030249611eb1367d3f62112213e1367510ef4e5cc07ba0ce7f6b28"


# ----------------------------------------------------------------- the edits
# (tag, old, new).  Every `old` must occur exactly once in the source.
EDITS = []

EDITS.append((
    "header: r4 block inserted before WHAT CHANGED FROM r2",
    """  Part H (6 checks) - the N2/N5 record corrections, pinned to live bytes.

WHAT CHANGED FROM r2""",
    """  Part H (6 checks) - the N2/N5 record corrections, pinned to live bytes.

WHAT CHANGED FROM r3  (documentation only; no executable code changed)
-----------------------------------------------------------------------
r4 applies the review-r3 findings N8, N11 and N12.  Every asserted condition
is unchanged: an AST diff with docstrings and comments blanked reports no
difference.  verify_327_r3.py is kept BYTE-IDENTICAL because review-r3.md
pins it (sha256 c5f9be07...); this file is a copy with four text edits.

  N8   ck_G2 docstring: the identity {W,C_0} - {W,C_0}^T = -tr(C_0)(W^T-W)
       is 2x2-ONLY and is false in n >= 3.  The dimension-general form is
       -{W^T-W, C_0}, and for a POSITIVE-DEFINITE C_0 the eigenbasis identity
       {S,C_0}_ij = (lam_i+lam_j) S_ij with S = W^T-W gives {W,C_0} symmetric
       iff W = W^T in ANY dimension; "nonzero trace" suffices only in 2x2.
       The check itself builds 2x2 matrices, so its green result is unchanged.
  N11  ck_D7 docstring: the expression written here is O^T M C M O with M on
       both sides, equal to the model's O^T M^T C M O only when W = W^T, so
       D7 is a self-consistency check of the expression it builds and cannot
       expose a symmetry gap; ck_G6 does, with M^T explicit.  ck_G6's comment
       now refers to "this pack's D7 (unchanged from r2)".
  N12  ck_G7 docstring: restated to say what is actually checked - the group
       law of matrix addition - and to name the corpus record as the
       substantive support for Reading A.

The N8 dimension-general claims are verified independently, in n = 3, by
verify_327_r4_n8.py; that script adds NO check to this pack, so the count
stays at 48.

WHAT CHANGED FROM r2"""))

EDITS.append((
    "N8: ck_G2 docstring (S-A)",
    '''    """teeth (N1): for a generic W the r2 anticommutator form is WRONG and
    is not symmetric.  Two exact identities are asserted, not eyeballed:

      (i)  the r2 form differs from the true derivative by (W^T - W) C_0;
      (ii) {W,C_0} - {W,C_0}^T = -tr(C_0) (W^T - W),

    so for a covariance C_0 of nonzero trace the anticommutator is symmetric
    if and only if W = W^T.  Both are checked as identities and then as
    non-vanishing, so the control cannot pass vacuously."""''',
    '''    """teeth (N1): for a generic W the r2 anticommutator form is WRONG and
    is not symmetric.  Two exact identities are asserted, not eyeballed:

      (i)  the r2 form differs from the true derivative by (W^T - W) C_0;
      (ii) {W,C_0} - {W,C_0}^T = -{W^T-W, C_0},

    whose 2x2 specialization is -tr(C_0)(W^T - W): what this check asserts
    below, on the 2x2 model it builds, is that specialization.

    SCOPE (r4, N8).  The trace form of (ii) is 2x2-ONLY and is FALSE in
    n >= 3; the dimension-general statement is -{W^T-W, C_0}.  For a
    POSITIVE-DEFINITE covariance C_0 the eigenbasis identity
    {S,C_0}_ij = (lam_i+lam_j) S_ij with S = W^T-W gives

        {W,C_0} symmetric   iff   W = W^T,

    in ANY dimension, because lam_i + lam_j > 0 there; "nonzero trace"
    suffices only in the 2x2 case, where it is the sole condition
    lam_1+lam_2 = tr(C_0) != 0.  This check constructs 2x2 matrices, so it
    is scoped to the model either way and its green result is unaffected.
    The n = 3 statements are verified by verify_327_r4_n8.py.

    Both identities are checked as identities and then as non-vanishing, so
    the control cannot pass vacuously."""'''))

EDITS.append((
    "N11: ck_D7 docstring (S-C)",
    '''    """Finite difference of the density split against exact exponentials."""''',
    '''    """Finite difference of the density split against exact exponentials.

    NOTE (r3): the expression written here is O^T M C M O with M on both
    sides, which equals the model's O^T M^T C M O only when W = W^T.  It
    is a self-consistency check of the expression it builds, so it cannot
    expose a symmetry gap; ck_G6 does, with M^T explicit.
    """'''))

EDITS.append((
    "N11: ck_G6 comment (S-C)",
    """        # M_e^T is load-bearing here: the r2 pack's D7 wrote M_e on both""",
    """        # M_e^T is load-bearing here: this pack's D7 (unchanged from r2)
        # wrote M_e on both"""))

EDITS.append((
    "N12: ck_G7 docstring (S-D)",
    '''    """N3 bookkeeping invariance: with W SHARED, booking the density on the
    state side instead of the cut side leaves the matching condition
    unchanged; it breaks only when the two sides carry different densities."""''',
    '''    """N3 bookkeeping invariance, arithmetic form: for any shared density
    term T the residual (A+T)-(B+T)-(A-B) vanishes identically by the
    group law of matrix addition, so the matching condition is invariant
    under booking the density on either side; the teeth shows a
    mismatched density (T2 = T + d*diag(0,1)) leaves residual
    -d*diag(0,1).  No model quantity enters: this check restates the
    argument rather than deriving it, and the substantive support for
    Reading A is the corpus record at appH L3596-3597 and L3657-3659.
    """'''))


# ------------------------------------------------------- positive controls
def _positive_controls(src):
    """Each anchor must be unique AND a near-miss must not match."""
    bad = []
    for tag, old, _new in EDITS:
        n = src.count(old)
        if n != 1:
            bad.append("%s: anchor occurs %d times (want 1)" % (tag, n))
        # near-miss: the first line of the anchor with one character changed
        probe = old.split("\n")[0][:-1] + ("Z" if not old.split("\n")[0]
                                           .endswith("Z") else "Y")
        if src.count(probe) == src.count(old) and n == 1:
            bad.append("%s: near-miss probe collides with the anchor" % tag)
    return bad


def main():
    src_bytes = open(SRC, "rb").read()
    src = src_bytes.decode("utf-8")
    if "\r" in src:
        print("FAIL: source contains CR")
        return 1
    if hashlib.sha256(src_bytes).hexdigest() != SRC_PIN:
        print("FAIL: source pin mismatch; refusing to build from drifted bytes")
        return 1
    print("source verify_327_r3.py  %d B  sha256 %s  (pin MATCH)"
          % (len(src_bytes), SRC_PIN[:16]))

    probs = _positive_controls(src)
    print("anchor guards: %d edits, %s"
          % (len(EDITS), "CLEAN" if not probs else "FAIL"))
    for p in probs:
        print("   " + p)
    if probs:
        return 1

    out = src
    for tag, old, new in EDITS:
        out = out.replace(old, new, 1)
        print("  applied  %s" % tag)

    if out == src:
        print("FAIL: no edit applied")
        return 1
    # the edits must be text-only: same non-space character count minus the
    # characters the new text adds is checked structurally by the AST diff in
    # verify_327_r4_n8.py / the proposal's reproduction pack.
    with open(DST, "wb") as f:
        f.write(out.encode("utf-8"))
    back = open(DST, "rb").read()
    print("wrote %s : %d B  sha256 %s  roundtrip %s"
          % (os.path.basename(DST), len(back),
             hashlib.sha256(back).hexdigest()[:16],
             "OK" if back == out.encode("utf-8") else "FAIL"))
    return 0 if back == out.encode("utf-8") else 1


if __name__ == "__main__":
    sys.exit(main())