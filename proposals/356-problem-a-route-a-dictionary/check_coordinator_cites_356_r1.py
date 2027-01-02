# check_coordinator_cites_356_r1.py -- proposal 356 r1. Independent verification of
# the four citations in the coordinator's 2027-01-02 course correction, plus the two
# scope disclaimers the coordinator flagged as a caution against over-reading.
#
# The coordinator's reading is treated as a LEAD, not a finding: every quoted string
# is tested as an exact substring of the stated line of the stated file.
#
# Run: python -I proposals/356-problem-a-route-a-dictionary/check_coordinator_cites_356_r1.py
# Expected: every line OK, final line "ALL COORDINATOR CITATIONS VERIFIED".
import io
import sys

APP = 'chapters/appH-microscopic-proofs.tex'
CH03 = 'chapters/ch03-matrix-action.tex'
_c = {}


def lines(p):
    if p not in _c:
        _c[p] = io.open(p, encoding='utf-8', newline='').read().split('\r\n')
    return _c[p]


CLAIMS = [
    # (id, file, line, verbatim substring, what it establishes)
    ("C1 continuum-limit disclaimer", APP, 4740,
     r"so that verdict is an absence over the integrated corpus and not a proof that no dynamical continuum limit exists.",
     "the continuum-limit verdict is EXPLICITLY disclaimed as a no-go: an absence over the corpus, not a proof of impossibility"),
    ("C2a Hilbert/Weyl as realizations", APP, 4740,
     r"the Hilbert-space and Weyl-map data are recorded as realizations on \(L^2(\mathbb R^2)\) rather than as constructions from the matrix integral itself",
     "supplies 1-2 are CONSTRUCTION/realization gaps, not impossibility theorems"),
    ("C2b Weyl ordering not selected", APP, 4740,
     r"the Weyl ordering being recorded as a two-parameter family of equivalences that closedness with respect to the matrix trace does not select",
     "the Weyl ordering is a SELECTION gap, not an obstruction"),
    ("C3a origin half has no candidate", APP, 4740,
     r"The origin half of the carrier has no candidate specified in the integrated corpus",
     "the origin half of the fifth supply is recorded as absent, not obstructed"),
    ("C3b S_matter cross-reference", APP, 4740,
     r"records the matter term \(S_{\mathrm{matter}}\) of Equation~\eqref{eq:Smatrix} as a symbolic placeholder that has never been specified",
     "L4740 itself cites the selection paragraph for the origin half: the corpus makes the link"),
    ("C3c matter sector not excluded", APP, 4740,
     r"so a specified matter sector is not excluded and Assumption~\ref{ass:frame-lock}, under which the Goldstone modes associated with the broken generators are available to be eaten by a connection, remains an unexcluded mechanism.",
     "SOURCE-NAMED UNEXCLUDED ENTRY POINT for the origin half"),
    ("C4a S_matter placeholder verbatim", APP, 9352,
     r"the matter term \(S_{\mathrm{matter}}\) of Equation~\eqref{eq:Smatrix} is a symbolic placeholder that has never been specified",
     "confirmed verbatim at the paragraph L4740 cross-references"),
    ("C4b what closing would require", APP, 9359,
     r"closing the selection would require an explicit \(S_{\mathrm{matter}}\) or lift, or a specified group, fermion content and ultraviolet boundary condition on \((c_3,c_2,c_1)\) at the cutoff \(\LUV\) of Equation~\eqref{eq:LUV-def}, or a non-renormalizable double-trace completion, none of which Equation~\eqref{eq:Smatrix} supplies",
     "the three named ways to close the SELECTION"),
    ("C4c not excluded from realizing the slice", APP, 9359,
     r"none of the listed data, if specified, is excluded from realizing the slice.",
     "specifying the data is not excluded -- but the object is the SLICE, not the carrier"),
    # --- the coordinator's caution against over-reading ---
    ("K1 L9349 closes nothing", APP, 9349,
     r"nothing in this paragraph closes Problem~D, Problem~D1, or Problem~A.",
     "the selection paragraph disclaims closing A"),
    ("K2 L9360 closes nothing", APP, 9360,
     r"it is constrained but underdetermined as datum, and nothing in this paragraph closes Problem~D, Problem~D1, or Problem~A.",
     "repeated at the end of the one-loop paragraph"),
    ("K3 L9349 subject is the slice", APP, 9349,
     r"Constraint results on the Presentation-A selection of Equation~\eqref{eq:V}.",
     "the paragraph's stated subject is the selection of eq:V"),
    ("K4 L9351 subject is the selection datum", APP, 9351,
     r"One-loop and scheme-level constraints on the selection datum.",
     "the S_matter remark sits in a paragraph about the SELECTION DATUM"),
    ("K5 L9359 subject is the slice of eq:V", APP, 9359,
     r"these computations constrain but do not select the slice of Equation~\eqref{eq:V}",
     "the recorded object of the matter computations is the slice"),
    # --- the shift-covariance fact that bears on the transfer ---
    ("T1 commutator lifts are shift-invariant", APP, 9352,
     r"lifts of Equation~\eqref{eq:Smatrix} to the bifundamental of Equation~\eqref{eq:Smicro} in which \(\Phi\) enters only through commutators are invariant under \(\Phi\mapsto\Phi+\kappa\,\mathbb I\), a symmetry that forbids any potential",
     "a commutator-only lift cannot carry a potential"),
    ("T2 the dictionary bridge is not shift-covariant", APP, 9352,
     r"whereas the lift of Equation~\eqref{eq:Smicro} with \(D_\mu\Phi=\partial_\mu\Phi-iA_\mu\Phi\) acting on the \(I\) index, and the bridge of Assumption~\ref{ass:dictionary}, are not shift-covariant",
     "the left action of eq:Dmu-Phi and the dictionary bridge are NOT shift-covariant"),
    ("T3 every local W(X) is an added datum", APP, 9352,
     r"every local \(W(X)\) assigned in Presentation~B is therefore an added datum rather than an output of Equation~\eqref{eq:Smatrix}.",
     "the potential is an added datum, not an output"),
    # --- the left-action half, for the target decision ---
    ("L1 fifth supply obstructed on a different basis", APP, 4740,
     r"The fifth supply is obstructed on a different basis in each class, and the two records are not one theorem.",
     "only the FIFTH supply is recorded as obstructed"),
    ("L2 H3 third case unspecified not excluded", APP, 4740,
     r"a remainder that could carry a multiplication part lies outside the first two cases of (H3) and is unspecified rather than excluded.",
     "SOURCE-NAMED UNEXPLORED escape on the left-action half"),
    ("L3 H3 third case is a corpus absence not a theorem", APP, 4740,
     r"Under the third case of (H3) the same half is not supplied by anything in the integrated corpus; that is a corpus-absence claim and not a theorem, and the two conclusion types are not interchangeable.",
     "explicitly NOT a theorem: the escape is open"),
    ("L4 constant-Theta left action incompatible", APP, 4740,
     r"records the printed left action as exactly incompatible with that class, the mismatch being a right-action product no commutator produces.",
     "the same right-action/no-commutator mismatch as T2"),
    ("L5 the three items still missing", APP, 4740,
     r"the carrier, a dynamical continuum limit and the kinetic-sign datum all remain missing, and Problem~A remains OPEN.",
     "the corpus's own summary of what is missing"),
]


def main():
    bad = []
    for cid, p, n, s, why in CLAIMS:
        ok = s in lines(p)[n - 1]
        print('%s %-46s %s L%-6d %s' % ('OK  ' if ok else 'MISS', cid,
                                         p.split('/')[-1], n, why[:70]))
        if not ok:
            bad.append(cid)
    print()
    print('claims checked: %d' % len(CLAIMS))
    if bad:
        print('NOT VERIFIED: %s' % bad)
        sys.exit(1)
    print('ALL COORDINATOR CITATIONS VERIFIED')


if __name__ == '__main__':
    main()