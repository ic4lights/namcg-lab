# check_anchors_356_r1.py -- proposal 356 r1: exact-substring verification of every
# cited src (file, line, verbatim text). Run:
#   python -I proposals/356-problem-a-route-a-dictionary/check_anchors_356_r1.py
# Expected: every line prints OK and the final line prints "ALL ANCHORS OK".
# Exit code 0 iff every anchor is found on the stated line of the stated file.
import io
import sys

APP = 'chapters/appH-microscopic-proofs.tex'
CH17 = 'chapters/ch17-agenda.tex'
CH03 = 'chapters/ch03-matrix-action.tex'
CH04 = 'chapters/ch04-vierbein-emergence.tex'

_cache = {}


def lines(p):
    if p not in _cache:
        # newline='' keeps CRLF intact; split on CRLF so indices are 1-based lines
        _cache[p] = io.open(p, encoding='utf-8', newline='').read().split('\r\n')
    return _cache[p]


def has(p, n, s):
    return s in lines(p)[n - 1]


# (file, line, verbatim substring) -- every citation used in proposal-r1.md
ANCHORS = [
    # --- gating: missing step (i) is gated by Problem A (G section) ---
    (APP, 11128, r'through the infrared dictionary of Assumption~\ref{ass:dictionary}, and deriving the'),
    (APP, 11129, r'identification of a Presentation-A boundary cut with \(\partial M\) that would replace'),
    (APP, 11130, r'this dictionary is missing step~(i), which is gated by Problem~A; the reduction of'),
    (APP, 11131, r'the cut entropy to~\eqref{eq:Sent-exp} is a dictionary identification that is not'),
    (APP, 11138, r'step~(iii) remains the microscopic-dynamics input, gated upstream by missing step~(i),'),
    (APP, 11141, r'Missing step (i) is gated by Problem~A: the dependency structure'),
    (APP, 11142, r'Missing step~(i) is gated by Problem~A; the supplies it requires are not available within the current core.'),
    # --- gating: the same from the Problem A side ---
    (APP, 4725, r'sub-problem is part of the statement of Assumption~\ref{ass:dictionary},'),
    (APP, 4726, r'and the two do not meet the item by themselves; for example, the chain'),
    (APP, 4728, r'uses Assumption~\ref{ass:dictionary} to attribute the heat kernel of'),
    (APP, 4730, r'Problem~G requires an identification of a Presentation-A cut with'),
    (APP, 4735, r'Assumption~\ref{ass:dictionary}; route~(a) would derive that relation,'),
    # --- the five supplies and the further (kinetic-sign) content ---
    (APP, 4739, r'Supply verdicts for route~(a) and a bounded obstruction'),
    (APP, 4740, r'Route~(a) of the missing step above decomposes into five named supplies, plus one further content'),
    (APP, 4740, r'the Hilbert space, the Weyl map, the continuum limit, the error at each order in \(\Theta\), and the Presentation-A carrier'),
    (APP, 4740, r'The first two supplies and the error bound are recorded in two named classes only, the constant-\(\Theta\) Abelian Moyal class and the noncentral rank-\(4\) stationary point'),
    (APP, 4740, r'The continuum limit is supplied only kinematically'),
    (APP, 4740, r'The fifth supply is obstructed on a different basis in each class, and the two records are not one theorem.'),
    (APP, 4740, r'The origin half of the carrier has no candidate specified in the integrated corpus'),
    (APP, 4740, r'the carrier, a dynamical continuum limit and the kinetic-sign datum all remain missing, and Problem~A remains OPEN.'),
    # --- ch17 completion criterion and the A gate ---
    (CH17, 689, r'Problems~A and~E are not placed in this sequence.'),
    (CH17, 692, r'A derivation of B or F'),
    (CH17, 693, r'still invokes Assumption~\ref{ass:dictionary} is DERIVED only after'),
    (CH17, 694, r'Problem~A is.'),
    (CH17, 716, r'DERIVED means no remaining assumed premise in the claimed chain, so'),
    (CH17, 722, r'Problem~A: Assumption~\ref{ass:dictionary} is derived, or'),
    (CH17, 723, r'the chains of the other items are re-derived without'),
    (CH17, 724, r'invoking it. Renaming the same map does not meet this item.'),
    # --- the assumption itself: the two clauses ---
    (CH03, 361, r'\begin{assumption}[Infrared dictionary]'),
    (CH03, 369, r'[\hat X_\mu,\Phi]'),
    (CH03, 371, r'i\Theta_{\mu\nu}D^\nu\Phi'),
    (CH03, 372, r'\qquad\text{plus higher-derivative corrections in \(\Theta\).}'),
    (CH03, 374, r'Under this dictionary the quadratic commutator term'),
    (CH03, 375, r'in~\eqref{eq:Smatrix} is required to generate the kinetic term'),
    (CH03, 376, r'in~\eqref{eq:Smicro}, including its sign in the signature'),
    (CH03, 377, r'\((-,+,+,+)\); this is a matching condition, not an established result.'),
    (CH03, 382, r'Assumption~\ref{ass:dictionary} is the most important unproved bridge'),
    # --- eq:Smicro contracts with the BACKGROUND metric g^(0) ---
    (CH03, 239, r'=\int\mathrm{d}^4x\,\sqrt{-g^{(0)}}'),
    (CH03, 241, r'-\,g^{(0)\mu\nu}(D_\mu\Phi)^\dagger D_\nu\Phi'),
    (CH03, 249, r'In the signature \((-,+,+,+)\) of Chapter~2 the kinetic term is written with'),
    (CH03, 252, r'of Presentation~A reproduces this sign is part of the unproved dictionary'),
    # --- def:matrix-coords-ext: the induced tensor and the operator tensor ---
    (CH03, 192, r'[\hat X^I,\hat X^J]=i\Theta^{IJ}\), \(\Theta^{IJ}=-\Theta^{JI}\).'),
    (CH03, 194, r'\(\eta_{IJ}=\mathrm{diag}(-1,1,\dots,1)\), exactly as \(\eta_{\mu\nu}\)'),
    (CH03, 206, r'tensor \(g_{\alpha\beta}=\eta_{IJ}\partial_\alpha x^I\partial_\beta x^J\)'),
    (CH03, 208, r'\(K^{\mu\nu}=\theta^{\alpha\mu}g_{\alpha\beta}\theta^{\beta\nu}\), which'),
    (CH03, 209, r'is the kinetic tensor of a fluctuation \([\hat X^I,\cdot\,]\) in the'),
    (CH03, 216, r'four-dimensional leaf and a real Lorentzian \(g\), \(K^{-1}\) is'),
    (CH03, 219, r'here to be the emergent metric of Equation~\eqref{eq:g-from-e} or the'),
    # --- the kinetic-sign no-go and its recorded escapes ---
    (APP, 11904, r'Kinetic-sign content of Assumption~\ref{ass:dictionary}: a no-go for quadratic transfers on real data'),
    (APP, 11905, r'(i)~Tensor type: every transfer through the dictionary image \eqref{eq:dictionary} of a quadratic'),
    (APP, 11905, r'whose indices are saturated only by \(g^{(0)}\) and its inverse, dagger or non-dagger and with no inserted background tensors'),
    (APP, 11905, r'\(K^{\mu\nu}=\Theta^{\alpha\mu}g^{(0)}_{\alpha\beta}\Theta^{\beta\nu}\) (plain and dagger contractions give the two overall signs'),
    (APP, 11905, r'(ii)~Non-matching: \(K\) is congruent to \(g^{(0)}_{\mu\nu}\), hence Lorentzian of the same signature'),
    (APP, 11905, r'over the complex numbers the equation for \(g^{(0)}=\eta\) is solved exactly by the (anti-)self-dual class, which contradicts the hermiticity of \(\hat X^\mu\) in Equation~\eqref{eq:NC}.'),
    (APP, 11905, r'(iii)~Sign: the energy of a scalar kinetic term with tensor \(K\) is bounded below exactly for time directions inside the cone of \(K\)'),
    (APP, 11905, r'\((K^{-1})_{00}=|b|^2/\mathrm{pf}(\Theta)^2>0\)'),
    (APP, 11905, r'the kinetic-sign input of the sublemma hypotheses recorded above is not derivable within this transfer class on real data and is a datum, free in sign for every class member'),
    (APP, 11905, r'Escapes outside the class, with costs: complex (anti-)self-dual \(\Theta\) (contradicts Equation~\eqref{eq:NC} and the hermiticity of Definition~\ref{def:matrix-coords-ext})'),
    (APP, 11905, r'transfers with inserted background tensors (outside the quadratic class, none fixed in the book)'),
    # --- the tree-level transfer paragraph the script re-derives ---
    (APP, 3208, r'Overall sign of the tree-level transfer of the quartic term on a constant background (not closure).'),
    (APP, 3216, r'[\bar X^\mu,W(f)]=\mathrm iW(\bar\Theta^{\mu\beta}\partial_\beta f)\) and the trace pairing'),
    (APP, 3218, r'S_\varphi=\frac{1}{8\pi^2g_{\mathrm{YM}}^2}\int\mathrm d^4x\,\rho\,K^{\alpha\beta}\,\partial_\alpha f\,\partial_\beta f,'),
    (APP, 3220, r'K^{\alpha\beta}=\bar\Theta^{\mu\alpha}\eta_{\mu\nu}\bar\Theta^{\nu\beta},'),
    (APP, 3227, r'The tensor \(K\) is congruent to \(\eta\), with one negative and three positive eigenvalues.'),
    (APP, 3228, r"is bounded below, for \(K'^{00}\neq0\), exactly when \(\sigma K'^{00}>0\) and the spatial block \(\sigma K'^{ij}\) is negative semidefinite."),
    (APP, 3229, r"By Cauchy interlacing that block of \(K'\) has at least two positive eigenvalues"),
    (APP, 3234, r'they do not fix the weight of Equation~\eqref{eq:Smatrix}, derive the dictionary assumption or its sign, and this paragraph does not close Problem~A.'),
    # --- the four-coordinate / leaf-dimension statements the no-go depends on ---
    (APP, 10466, r'\(K^{\mu\nu}=\eta_{\alpha\beta}\Theta^{\alpha\mu}\Theta^{\beta\nu}\), \(G=K^{-1}\), \(\rho=1/|\operatorname{Pf}\Theta|\)'),
    (APP, 10472, r'The relation \(K=c\,g^{-1}\), \(c\neq0\), would give \(N^2=-c\) with \(N=\theta g\in\mathfrak{so}(g)\)'),
    (APP, 10479, r'The relation \(G=c\,g\) is excluded for every \(D\ge4\) by the argument of the preceding paragraph'),
    (APP, 10479, r'for a Euclidean induced \(g\) an orthogonal complex structure gives \(G\propto g\), but then \(G\) is Euclidean.'),
    (APP, 10490, r'K^{00}=\langle\sum_{I\ge1}(\Theta^{I0})^2\rangle\ge0'),
    (APP, 10490, r'hence \(c=0\). The case \(K=0\) forces \(\Theta^{I\mu}=0\) for \(\mu\le3\)'),
    (APP, 10490, r'Therefore \(K\ne c\,\eta^{-1}\) for every \(c\ne0\), for every \(D\), every compact fibre and every positive average'),
    (APP, 10490, r'For \(c>0\), \(\det N=c^m>0\), whereas \(\det N=(\operatorname{Pf}\theta)^2\det g_L<0\).'),
    (APP, 10490, r'which forces \(2m\le2\); for \(2m=2\) the relation can hold (\(g_L=\mathrm{diag}(-1,1)\), \(\theta=2\epsilon\) gives \(K=-4g_L^{-1}\))'),
    (APP, 10492, r'The proportionality is not excluded when the base functions are not among the matrix coordinates.'),
    (APP, 10492, r'hence \(K^{\mu\nu}=(M^{45}/R^2)^2\eta^{\mu\nu}\) pointwise'),
    (APP, 10492, r'Here \(\eta^{\mu\nu}\) is the Cartesian form of the functions \(y^\mu\), not the pull-back of the matrix contraction \(\eta_{IJ}\)'),
    (APP, 10517, r'it is a property of the operator \(\Box\), not a consequence of the matrix equations of motion, and it does not show that the physical reduction is the one by \(y^\mu\).'),
    # --- eq:g-from-e: the composite metric comes from a FRAME, not from Theta ---
    (CH04, 161, r'\label{eq:g-from-e}'),
    (CH04, 164, r'\eta_{AB}\,e^A_\mu(x)\,e^B_\nu(x).'),
    (CH04, 172, r'On the region of spacetime under consideration, \(e^A_\mu\) has'),
]


def main():
    bad = []
    for p, n, s in ANCHORS:
        ok = has(p, n, s)
        print('%s %s L%d :: %s' % ('OK  ' if ok else 'MISS', p, n, s[:96]))
        if not ok:
            bad.append((p, n, s))
    print()
    print('anchors checked: %d' % len(ANCHORS))
    if bad:
        print('MISSING ANCHORS: %d' % len(bad))
        for p, n, s in bad:
            print('  %s L%d :: %s' % (p, n, s[:96]))
        sys.exit(1)
    print('ALL ANCHORS OK')
    sys.exit(0)


if __name__ == '__main__':
    main()