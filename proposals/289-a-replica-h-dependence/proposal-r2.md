# Proposal 289-a-replica-h-dependence, round 2

**Round-2 changes (review-r1, AWRR).** Only these:
- Finding 1 (payload): the corrected snippet of review-r1 is applied verbatim (whitespace-insensitive match,
  exactly once). The sentence in (iv) now attributes the |theta0|/l^2 order to Remark rem:ch3-moyal-check (the
  first correction -(i/24) Theta^3 d^3 f d^3 g to i Theta d f d g, relative order Theta^2 k^2/l^2 = |theta0|/l^2 at
  k^2 ~ 1/|theta0|) instead of to eq:dictionary, which fixes no order. Nothing else in the payload changes
  (asserted by make_payload_r2.py: prefix and suffix byte-identical; CRLF line diff r1 -> r2 = line 48 only).
  Generator REFS: eq:dictionary -> rem:ch3-moyal-check (defined once, ch03 L373). New INS/POST and certificate below.
- Finding 2 (prose only): "H1 is decided for the dressed cut" is replaced by the review's scope: only the
  operator-level entry of h is reduced (h enters the dressed cut's data only through eps dF[(J - M)_s]); the
  data-level effect of (J - M)_s is undecided. The same narrowing is applied to the other proposal-prose
  sentences that read as a data-level decision (Result item 4, the B-gating bullets, the H3 remark, the fork
  table row, open avenue 1).
- Note 3 (FFT box size): acknowledged; the four printed digits are confirmed by the review's independent quadrature.
  No change.

Proposed ordinal 203. Problem A. Frontier edge `A.selection-H1-entropy-level-equivalence` (rank 1 post-288; named
"decisive" by review-288-r2 Open avenue 1).

## Result

First-line claim: **At first order about a Darboux tuple, the commuting dressing removes the selection weight h
from the replica data of the cut at leading order in derivatives. The undressed cut does not get this.**

More precisely, for the Euclidean Gaussian kernel Q_X about X (background gauge term about X, weights w, xi=1),
which depends on X alone:

1. **Reduction (exact covariance).** Any datum F(Q,T) of a kernel and a commuting cut tuple that is invariant under
   joint transport satisfies F(Q_X, J^{Y_h'}) = F(Q_{X_chi}, J^{Y_h}) to first order, with X_chi =
   e^{i eps chi} X e^{-i eps chi}, chi = G_h - G_h' and hat chi = -i u.hat A (u is the vector of the item-198
   paragraph). So the h-dependence of replica data equals the response of a fixed cut's data to a gauge
   transformation of the coordinate matrices. This identifies H1 with the gauge non-invariance of the cut data.
2. **Tuples (exact Weyl-symbol identities, first-order chain).** J^{Y_h} - J^{Y_h'} = eps J_s and
   J'_h - J'_h' = eps (J - M)_s, with s = theta0 d chi divergence-free. Here J_f is the Jordan operator and M_f is
   multiplication. (J - M)_f vanishes for affine f, equals -(1/8) theta theta (dd f) dd exactly for deg f <= 3, and
   in general consists of the even Moyal terms of order >= 2. These identities hold for **any** two first-order
   tuples on the orbit, whatever selects them, and in either signature of w.
3. **Undressed cut.** Up to the Moyal remainder, the h'-cut is the h-cut with regions relabelled by the
   divergence-free displacement 1 + eps s. Under B's area-term hypotheses, and taking that term to depend only on
   the edge, the L_UV^2 term changes at first order. Explicit example (theta0^{01} = theta0^{23} = 1,
   w = h = delta, h' = diag(2,1,1,1), A_alpha = delta_{alpha0} exp(-|x-c|^2/2), c = (0, 1/2, 0, 0)):
   d_1 s^1 = -0.01887 at the origin, so a small slice ball's area changes by eps (8 pi/3) r^2 (0.01887) =
   0.1581 eps r^2. **The undressed cut's replica data depend on h at first order.**
4. **Dressed cut.** F(Q_X, J'_h) - F(Q_X, J'_h') = eps dF[(J - M)_s] + O(eps^2). The displacement cancels. What
   remains carries two more powers of theta0 and two more derivatives of s. At wave numbers up to |theta0|^{-1/2}
   it is suppressed by |theta0|/l^2, which is the relative order of the first correction to the Moyal commutator
   computed in Remark rem:ch3-moyal-check at the same wave numbers. **At first order in eps, h (and any other
   first-order selection on the orbit) enters the dressed cut's replica data only through eps dF[(J - M)_s]; the
   operator-level entry of h is reduced to this Moyal-order term. Whether that term changes the data is
   undecided.**

Not established:
- whether the Moyal-order term (J - M)_s changes the data;
- a kernel whose gauge term is taken about Y_h with weights h;
- the slice, momenta and restricted state on nonconstant backgrounds (F is taken abstractly, with covariance and
  differentiability as inputs);
- Lorentzian data;
- O(eps^2);
- the electric centre or a gauge-invariant subalgebra.

Nothing in Problem A closes.

## Target and status

- **Problem A** (appH `sec:status-A`, L12-20). Status OPEN. Priority CRITICAL PATH for the matrix-derived label.
  Completion PROGRAMME CONDITIONAL. "The general matrix-to-modular map remains unproved."
- **Missing step** (appH L2415-2422, unchanged by this payload): "An error-controlled identification of the
  algebraic inclusion generated by K_0 (or of [X,Phi]) with the modular Hamiltonian H_D of a causal diamond, or
  with U_ent[I(A:B)], that holds for the general (non-quadratic) matrix model before the composite metric is
  defined. ... Assumption ass:dictionary."
- **Chapter 17 criterion** (ch17 L714-716): "Assumption ass:dictionary is derived, or the chains of the other items
  are re-derived without invoking it." ch17 L681-686: A is not placed in the sequence. B or F derivations that
  invoke ass:dictionary are DERIVED only after A is.
- **Original target of this sub-edge:** items 196/198 list "the positive-definite form h and the selection by S_h
  are inputs". Items 198/200/202 each leave open "whether replica traces or entropies of the cut depend on h". The
  edge asks whether h drops out of the data consumed downstream (def:rhoD and ass:EE through the region algebras
  of ch06 sec:ch6-modular).
- **Dependencies.** The current critical-path set at the full-GR / matrix-derived scope is A, B, C, D1, E, F,
  G-derived and N (ch17 L705-735). This was re-derived from ch17 and the ledger labels; no discrepancy was found.
- **Classification of the result:** PROGRAMME-CONDITIONAL sub-lemma. It is exact at the tuple level. At the data
  level it is conditional on the kernel choice and on the abstract covariance and differentiability of F. Its
  nonvanishing example is conditional on B's area-term hypotheses.

### B-gating question (frontier note)

**Does the question need B input?** Mostly not.
- The decisive dressed-cut statement (iv) and the reduction (i) use only:
  - the covariance Q_{UXU*} = Ad_U Q_X Ad_U*, which holds exactly for any kernel built from X;
  - an abstract datum F with joint-transport invariance.
- Neither uses stationarity, ass:EE, proper-time limits or the area formula.
- B's hypotheses (the local expansion, the proper-time limits and the area term of the appH Jordan-cut paragraph
  L3139ff) enter **only** in (iii). There they make the undressed-cut dependence quantitative (the nonvanishing
  example).

The circularity is therefore bounded as follows:
- **review-284-r2 ("H1 is gated on B")** is correct only for the *size* of the undressed-cut dependence. It is not
  correct for the operator-level entry of h into the dressed cut, which (iv) reduces to eps dF[(J - M)_s] without
  B; whether that term changes the data is undecided.
- **review-287-r3 (B avenue 1 is A-gated)** stands: B's avenue needs cut data on nonconstant backgrounds. This
  result feeds it. At first order, the dressed cut's only h-entry is the Moyal-order term eps dF[(J - M)_s], whose
  data-level effect is undecided.

## Source reading

Digest + targeted reads. `python scripts/make_digest.py --check` printed `DIGEST CURRENT`. I did not rely on it for
anchors: PRE was re-hashed directly as 3552ebc1bc3d6b6e88642783537b4ff11c4de7d0 / 1624534.

Read in full:
- appH Problem A ledger label (L12-20);
- appH L2150-2422, which covers:
  - the uniformity paragraph;
  - the Darboux-tuple paragraph (item 196, L2190);
  - the weights paragraph (item 198, L2265);
  - the weights-from-the-action paragraph (item 200, L2302);
  - the Faddeev-Popov paragraph (item 202, L2345);
  - the Missing step (L2415);
- appH Jordan-cut paragraph (L3139-3235);
- appH flux paragraph (L2870-2925, the metric G^{-1} = Theta Theta^T);
- appH L8695-8745 (exit (i), Fock factorisation);
- ch03 ass:dictionary (L334-365);
- ch06 ass:EE (L71-82), sec:ch6-modular with def:rhoD (L122-170) and def:allowed (L330-355);
- ch17 L675-735;
- frontier.yaml edge `A.selection-H1-entropy-level-equivalence` and the post288 bookkeeping;
- open-avenue and no-go sections of reviews 284-r1/r2, 286-r2, 288-r2 and 287-r3.

label_index was run for sec:status-B, rem:ch3-moyal-check and ass:emergent-op (r2; eq:dictionary in r1). Each is
defined once (appH 2425, ch03 373, ch08 288). rem:ch3-moyal-check (ch03 L372-405) was read in full; its use sites
are appH 115, 134, 8153 and ch03 544, 603.

There were no unreadable files. This was not a full scan; the package changes no definition, assumption, scope or
status passage.

## Research and reasoning

**Setup.**
- Weyl calculus of the Darboux tuple x: [x^mu, f]_* = i theta0^{mu alpha} d_alpha f exactly.
- X = x + eps theta0 A.
- Y_h = e^{i eps G_h} x e^{-i eps G_h}, with Delta_K G_h = d(KA). Then hat G_h = -i k.K hat A/(k.Kk), using the
  same Fourier convention as item 198.
- Jordan operator J_f phi = (f*phi + phi*f)/2; multiplication M_f. So J^x = M_x = J_x.

**(i) Reduction.**
- To first order Y_h' = W Y_h W* with W = e^{-i eps chi} and chi = G_h - G_h'. Then hat chi = -i u.hat A with
  u = Kk/(kKk) - K'k/(kK'k), which is the u of item 198.
- The cut transforms as J^{WYW*} = Ad_W J^Y Ad_W*. This is the exact item-196 identity.
- The kernel Q_X is built from X alone: the second variation of the action, the background gauge term about X with
  weights w and xi = 1, and, at finite N, a mass regulator m^2 times the identity. So Q_{UXU*} = Ad_U Q_X Ad_U*
  exactly, by unitary invariance of the trace.
- For F invariant under joint transport, F(Q_X, Ad_W J^{Y_h} Ad_W*) = F(Ad_W* Q_X Ad_W, J^{Y_h}) =
  F(Q_{W*XW}, J^{Y_h}).
- W*XW = e^{i eps chi} X e^{-i eps chi}.
- Finite-N checks (A1-A5) confirm three facts:
  - the joint-transport invariance is exact;
  - transporting the state alone changes the data (teeth);
  - the first-order response is zero for generators that preserve the cut projection or the kernel, is nonzero
    for generic generators, and is additive in the generator.

**(ii) Tuples.**
- Derivation identity: [ad_G, J_f] = J_{[G,f]_*}. By associativity, expanding
  G*(x o f) - (x o f)*G - x o [G,f] gives (1/2)([G,s]*f + f*[G,s]).
- Then Ad_U = 1 + i eps ad_G + O(eps^2) for U = e^{i eps G}.
- Raw tuple: J^{Y_h} = Ad_U J_x Ad_U* = J_x + i eps J_{[G,x]} = J^x + eps J_{theta0 dG}, using
  [G, x^mu]_* = -i (theta0 dG)^mu.
- Dressed tuple:
  - J'_h = sigma_h(J^{Y_h}) = Ad_U M_{sigma_h} Ad_U*, with sigma_h the symbol of U*XU = x + eps theta0 (A - dG_h)
    (as in item 196 (iii)).
  - To first order: M_x + eps M_{theta0(A - dG_h)} + eps J_{theta0 dG_h} = M_{x + eps theta0 A}
    + eps (J - M)_{theta0 dG_h}.
- Differences: raw eps J_s; dressed eps (J - M)_s, with s = theta0 d chi.
- Consistency: J'_h - J^X = eps (M - J)_{theta0 P_K A}. This is the item-198 statement "the multiplication by
  (P_KA) minus its Jordan operator", and B4d checks it.
- (J - M)_f: the odd Moyal terms cancel in the symmetrisation. The n = 2 term is (i/2)^2/2 P^2 = -(1/8) theta theta
  dd f dd. It is exact for deg f <= 3, since the n = 4 term needs four derivatives of f. A degree-4 tooth (B3c)
  shows the n = 4 term appears beyond that degree.
- No step uses w or the selection. The identities hold for any G with square-integrable dG and any signature of w.

**(iii) Undressed cut.**
- M_s = s(J^x) and J^x = J^{Y_h} + O(eps), so J^{Y_h'} = J^{Y_h} - eps J_s =
  (1 - eps s)(J^{Y_h}) - eps (J - M)_s.
- For the function-of-tuple part, 1_R((1 - eps s)(T)) = 1_{(1 - eps s)^{-1}R}(T), and
  (1 - eps s)^{-1}R = (1 + eps s)R + O(eps^2). So the h'-cut is the h-cut relabelled by the image under 1 + eps s.
- The state is h-independent. At first order the shape derivative is evaluated at the constant block, so the
  constant-block area term of the Jordan-cut paragraph applies:
  L_UV^2 term = (1/(48 pi)) Sum_s w_s tr I_s Lambda_s^2 A_G(dD).
- The displaced region lies on a slice tilted by s^t. Taking the area term to depend only on the edge (stated as
  an explicit condition in the payload), the first variation of the edge area is the integral of
  div_{dD}(s_parallel). The normal-to-slice component drops at first order because the slice is flat (totally
  geodesic), so the mean-curvature vector of dD has no time component.
- Small ball: (8 pi/3) r^2 tr_slice(ds) = -(8 pi/3) r^2 d_t s^t, using div s = theta0^{mu alpha} d_mu d_alpha chi
  = 0. Part D checks the (8 pi/3) tr M first-variation formula by quadrature, with a traceless-M tooth.
- Metric of the example: K_w = theta0^T w theta0 = 1, so the per-component Laplacian is the flat one in these
  coordinates. This is consistent with G^{-1} = Theta Theta^T = 1 of appH L2889.
- Example value (Part C, 4D FFT, converged across n = 24/32/40 to 1e-8): d_1 s^1(0) = -0.0188740.
- Teeth:
  - c = 0 gives 0 on the slice by parity in x^1;
  - h' = h gives chi = 0;
  - h' = 3h gives chi = 0 (the item-198 scale invariance);
  - another component and other weights give a nonzero value.

**(iv) Dressed cut.**
- With Q_X fixed, F(Q_X, J'_h) - F(Q_X, J'_h') = eps dF[(J - M)_s] + O(eps^2). This assumes F is differentiable in
  the tuple, which is an input.
- Size: (J - M)_s acting at wave number k carries theta0^2 (dd s) k^2. The displacement term M_s carries s. At
  k^2 ~ 1/|theta0| the ratio is ~ |theta0| |dd s|/|s| ~ |theta0|/l^2. Part E checks the l^{-2} scaling (slope
  -2.0000).
- This is the relative order of the first correction to the Moyal commutator in Remark rem:ch3-moyal-check:
  -(i/24) Theta^3 d^3 f d^3 g against i Theta d f d g, i.e. Theta^2 k^2/l^2 when one factor varies on l and the
  other at wave number k; at k^2 ~ 1/|theta0| this is |theta0|/l^2. The power count uses no dictionary premise
  (eq:dictionary itself fixes no order for its "higher-derivative corrections"). Whether the term changes the
  data is undecided. The dictionary is not derived by this.

**Why this is the right object.**
- Item 198 already showed two things: the dressings agree at leading derivative order, and the algebras differ.
- What was undecided (198/200/202 closers) was the *data*. The new content has three parts:
  - (a) the exact reduction of h-dependence of data to gauge-transport response (i);
  - (b) the h-independence of the state kernel when the gauge term is about X, which makes (ii)'s tuple difference
    the *only* source of h-dependence;
  - (c) the explicit split: undressed gives a relabelling that changes the area term (nonzero, explicit); dressed
    gives a Moyal-order remainder only.
- Part (c) also shows that the choice of labelling decides whether h is visible at leading order.
- Statement (ii) is selection-independent. So it bears on H3 (weight-free selection, bounded in 286/288): **at
  first order, any first-order selection on the orbit enters the dressed cut only through eps dF[(J - M)_s]; whether
  that changes the data is undecided.**

**Hypotheses and relaxations (fork record).** Each hypothesis is listed with its relaxation and what that
relaxation gave.

| Hypothesis | Relaxation | Explored here | Outcome |
|---|---|---|---|
| Kernel with gauge term about X (h-free) | gauge term about Y_h with weights h (item-202 integral) | no | open; adds h-dependence through Q on gauge-variant region fields; item 202 (ii) formal independence applies only to gauge-invariant data |
| Raw labelling of regions by values of Y_h | labelling by values of X (dressing) | yes | operator-level entry of h reduced to eps dF[(J - M)_s] (iv); data-level effect undecided |
| Leading derivative order | Moyal order (J - M)_s | partly (exact operator form, size) | effect on data not decided |
| First order in eps | O(eps^2) | no | open |
| Euclidean | Lorentzian | partly (tuple identities signature-independent) | no first-order selected tuple exists on Lorentzian sections (item 200 (iv)); data not treated |
| Abstract F (covariant, differentiable) | constructed slice/momenta on nonconstant X | no | open (196 lists it as untreated) |
| Gauge-variant region algebra | electric centre / gauge-invariant subalgebra | no | open; if region data were invariant under transport of X at fixed cut, (i) would make h drop out exactly |

**Literature.** None is cited in the payload. The Moyal/Weyl identities are standard and were checked
symbolically. Noncommutative gauge transformations acting at leading order as symplectic (area-preserving)
diffeomorphisms is standard background, used only as motivation and not cited. There are no new bib entries.

## Claim classification

| Claim | Class |
|---|---|
| Q_{UXU*} = Ad_U Q_X Ad_U* for the background-gauge kernel about X | established (exact; finite-N A1) |
| Reduction F(Q_X, J^{Y_h'}) = F(Q_{X_chi}, J^{Y_h}) to first order, hat chi = -i u.hat A | established, given joint-transport invariance of F (input) |
| [ad_G, J_f] = J_{[G,f]_*}; [x, G]_* = i theta0 dG | established (exact; B1, B2) |
| J^{Y_h} = J^x + eps J_{theta0 dG_h}; J'_h = M_{x+eps theta0 A} + eps (J - M)_{theta0 dG_h} (first order) | established (first-order derivation; B4a/c) |
| Raw and dressed differences eps J_s, eps (J - M)_s, for any two tuples on the orbit | established (first order; B4b/c/e) |
| (J - M)_f = 0 (affine); = -(1/8) theta theta dd f dd (deg <= 3) | established (exact; B3) |
| Undressed cut = relabelling by 1 + eps s up to the Moyal remainder | established (first order) |
| L_UV^2 term of the undressed cut changes by eps x coefficient x delta_s A(dD); small-ball value | conditional (B area-term hypotheses; edge-only dependence) |
| Example d_1 s^1(0) = -0.01887 | established numerically (converged FFT) |
| Dressed-cut data: h enters only via eps dF[(J - M)_s] | conditional (kernel choice, differentiability of F are inputs) |
| Suppression factor |theta0|/l^2 at k ~ |theta0|^{-1/2} | established order estimate (not a bound on data) |
| Whether (J - M)_s changes data; Y_h-gauge kernel; Lorentzian; O(eps^2); slice/momenta construction | unresolved |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex` (only).

**Anchor.** Insert immediately before the unique anchor
`\paragraph{Missing step.}\r\nAn error-controlled identification of the algebraic inclusion generated`
(PRE L2415). It directly follows the item-202 closer
"... decide whether replica traces or entropies of the cut depend on \(h\), and close nothing in Problem~A." and
its blank line. No paragraph lies between the Faddeev-Popov paragraph and the anchor (asserted by the generator).
Splice canonically with `replace(anchor, INS + anchor)`.

**Kept:** all existing text. Nothing is replaced. The earlier closers ("do not decide whether replica traces or
entropies of the cut depend on h") stay true for their own paragraphs, and the new paragraph answers them within
its class.

**Refs (verified, each defined once):** `sec:status-B` (appH 2425), `rem:ch3-moyal-check` (ch03 373),
`ass:emergent-op` (ch08 288). No new labels and no citations.

```latex
\paragraph{Dependence of the replica data of the Darboux-tuple cut on the weights (derivation within the class; not closure).}
Keep the notation of the four preceding paragraphs on the Euclidean section, with \(X^\mu=x^\mu+\epsilon\,\theta_0^{\mu\alpha}A_\alpha\) and, to first order in \(\epsilon\), the selected tuples \(Y_h=e^{\mathrm i\epsilon G_h}xe^{-\mathrm i\epsilon G_h}\), where \(\Delta_KG_h=\partial_\alpha(K^{\alpha\beta}A_\beta)\).
For a symbol \(f\) in the Weyl calculus of \(x\) write, in this paragraph, \(\mathcal M_f\) for the multiplication by \(f\), \(\mathcal J_f\phi=\tfrac12(f\star\phi+\phi\star f)\) for its Jordan operator and \((\theta_0\partial f)^\mu=\theta_0^{\mu\alpha}\partial_\alpha f\), so that \(J^x_\mu=\mathcal M_{x^\mu}=\mathcal J_{x^\mu}\).
For the state take the kernel \(Q_X\) of the Gaussian action about \(X\) with the background gauge term about \(X\) with weights \(w\) and \(\xi=1\); it depends on \(X\) alone, and \(Q_{UXU^*}=\mathrm{Ad}_UQ_X\mathrm{Ad}_U^*\) for every unitary \(U\).
Let \(F(Q,T)\) be a datum of a kernel \(Q\) and a commuting tuple \(T\) on the fluctuations, such as a R\'enyi trace or the entropy obtained by Fock factorisation over the range of a joint spectral projection of \(T\), that is unchanged under \((Q,T)\mapsto(\mathrm{Ad}_UQ\,\mathrm{Ad}_U^*,\mathrm{Ad}_UT\,\mathrm{Ad}_U^*)\) and differentiable along the perturbations below.

(i) \emph{Reduction.} Put \(\chi=G_h-G_{h'}\), so that \(\hat\chi=-\mathrm i\,u\cdot\hat A\) with the \(u\) of the paragraph on the dependence of the cut on the weights, and \(s=\theta_0\partial\chi\), which is divergence free since \(\theta_0\) is antisymmetric.
To first order \(Y_{h'}=e^{-\mathrm i\epsilon\chi}Y_he^{\mathrm i\epsilon\chi}\), and therefore
\[
  F\bigl(Q_X,J^{Y_{h'}}\bigr)=F\bigl(Q_{X_\chi},J^{Y_h}\bigr),\qquad
  X_\chi=e^{\mathrm i\epsilon\chi}Xe^{-\mathrm i\epsilon\chi}:
\]
the dependence of the data on \(h\) is their response, at a fixed cut, to a gauge transformation of the coordinate matrices.
This response vanishes when the gauge transformation leaves the cut projection or the kernel invariant, and not in general, since the state about \(X_\chi\) differs from that about \(X\) on a cut that does not move with it.

(ii) \emph{The tuples.} Exactly, \([\mathrm{ad}_G,\mathcal J_f]=\mathcal J_{[G,f]_\star}\), where \(\mathrm{ad}_G\phi=[G,\phi]_\star\), and \([x^\mu,G]_\star=\mathrm i(\theta_0\partial G)^\mu\).
With the commuting dressing \(J'_h\) of the Darboux-tuple paragraph, built from \(Y_h\), this gives, to first order,
\[
  J^{Y_h}=J^x+\epsilon\,\mathcal J_{\theta_0\partial G_h},\qquad
  J'_h=\mathcal M_{x+\epsilon\theta_0A}+\epsilon\,(\mathcal J-\mathcal M)_{\theta_0\partial G_h},
\]
and hence
\[
  J^{Y_h}-J^{Y_{h'}}=\epsilon\,\mathcal J_s,\qquad
  J'_h-J'_{h'}=\epsilon\,(\mathcal J-\mathcal M)_s .
\]
Here \((\mathcal J-\mathcal M)_f\) is the sum of the even terms of order at least two of the Moyal expansion; it vanishes for affine \(f\), and for \(f\) of degree at most \(3\) it is exactly
\[
  (\mathcal J-\mathcal M)_f=-\tfrac18\,\theta_0^{\alpha\beta}\theta_0^{\gamma\delta}\,(\partial_\alpha\partial_\gamma f)\,\partial_\beta\partial_\delta .
\]
These identities hold for any two tuples \(e^{\mathrm i\epsilon G}xe^{-\mathrm i\epsilon G}\) with square-integrable \(\partial G\), whatever selects them, and independently of the signature of \(w\).

(iii) \emph{The cut of \(Y_h\).} Since \(\mathcal M_s=s(J^x)\) is a function of the tuple, to first order
\[
  J^{Y_{h'}}=(1-\epsilon s)(J^{Y_h})-\epsilon\,(\mathcal J-\mathcal M)_s :
\]
up to the Moyal remainder, the cut of \(Y_{h'}\) is that of \(Y_h\) with every region \(R\) replaced by its image under \(1+\epsilon s\), and, the state being fixed, the data of \(R\) for \(h'\) are those of this image for \(h\).
For a region \(D\) of the slice of the paragraph on the Jordan cut in Section~\ref{sec:status-B}, under the hypotheses of its area term, which is proportional to the area of \(\partial D\), and taking that term to depend on the edge \(\partial D\) alone, the term changes at first order by \(\epsilon\) times its coefficient times the first variation of this area along \(s\); the component of \(s\) normal to the flat slice does not enter at this order.
For a ball of small radius \(r\) in the slice, with Euclidean time \(x^t\), this variation is \(\tfrac{8\pi}{3}r^2\) times the trace of the slice block of \(\partial s\), that is \(-\tfrac{8\pi}{3}r^2\,\partial_ts^t\) at leading order in \(r\), since \(\partial_\mu s^\mu=0\).
Take \(\theta_0^{01}=\theta_0^{23}=1\), \(w=h=\delta\), \(h'=\operatorname{diag}(2,1,1,1)\), the slice \(x^1=0\) with time \(x^1\), and \(A_\alpha=\delta_{\alpha0}\,e^{-\lvert x-c\rvert^2/2}\) with \(c=(0,\tfrac12,0,0)\).
Then \(K_w=1\), so the Gaussian operator is the flat Laplacian in these coordinates, and \(\partial_1s^1=-0.01887\) at the origin, so the area term of a small ball about the origin depends on \(h\) at first order; for \(c=0\), \(\partial_1s^1\) vanishes on the slice by parity in \(x^1\).

(iv) \emph{The dressed cut.} For a kernel that depends on \(X\) alone, (ii) gives
\[
  F\bigl(Q_X,J'_h\bigr)-F\bigl(Q_X,J'_{h'}\bigr)=\epsilon\,\mathrm dF\bigl[(\mathcal J-\mathcal M)_s\bigr]+O(\epsilon^2),
\]
with \(\mathrm dF\) the derivative of \(F\) in the tuple.
The displacement of (iii) cancels, and what remains carries two more powers of \(\theta_0\) and two more derivatives of \(s\); for \(s\) varying on a length \(\ell\), at wave numbers up to \(\lvert\theta_0\rvert^{-1/2}\), it is smaller than the displacement by a factor of order \(\lvert\theta_0\rvert/\ell^2\), the relative order of the first correction to the Moyal commutator of Remark~\ref{rem:ch3-moyal-check} at the same wave numbers.
It vanishes when \(s\) is affine.

These are an exact covariance reduction in (i), exact identities on Weyl symbols with a first-order chain in (ii), a first-order relabelling statement with an area variation under the hypotheses of the area term and a numerical value in (iii), and a first-order statement in (iv), with finite-matrix, exact symbolic, Fourier-grid and quadrature computations.
At first order in \(\epsilon\), the weights of the selection, and any other first-order selection of the tuple on the orbit, enter the replica data of the dressed cut only through \((\mathcal J-\mathcal M)_s\), and so not at leading order in derivatives, for a kernel that depends on \(X\) alone; for the cut of \(Y_h\) they enter at that order through a relabelling of regions by the divergence-free displacement \(s\), which changes the area term.
The kernel with the background gauge term about \(X\) and the differentiability of the data are inputs.
They do not decide whether \((\mathcal J-\mathcal M)_s\) changes the data, treat a kernel whose gauge term is taken about \(Y_h\) with weights \(h\), as in the paragraph on the Faddeev--Popov structure, construct the slice, the canonical momenta or the restricted state on nonconstant backgrounds, treat the Lorentzian data, orders beyond the first, the electric centre or a gauge-invariant subalgebra, identify the dressed regions with diamonds without Assumption~\ref{ass:emergent-op}, derive the dictionary assumption, and close nothing in Problem~A.
```

The authoritative bytes are `payload_r2.crlf.tex` (CRLF, sha1 23002ab1..., 7339 B), generated from
`payload_src_r2.tex` (LF, sha1 6dfe444f..., 7283 B), which make_payload_r2.py derives from `payload_src_r1.tex`
(sha1 26a8475f..., 7250 B) by the single review-r1 snippet. The block above is the same text.

**Stale passages elsewhere:** none need changing. ch06 L144-150 ("a first-order construction of a commuting
dressing ... not of the algebra") and appH L8709-8712 remain accurate. The new paragraph does not construct the
algebra. A future ledger line can note that, for the dressed cut at first order, only the operator-level entry of h
is reduced (to eps dF[(J - M)_s]) and that the data-level effect of (J - M)_s is undecided; the review-r1 ledger
wording is the one to use. That is the orchestrator's ledger, not manuscript text.

## Verification scripts

- `verify_289.py` (sha1 ad8efba9...) -> `verify_289.out`: **64 PASS, 0 FAIL**.
  - **Part A, finite N.** Configurations (N, d, w) = (3,2,(1,1)), (3,4,delta) and (4,2,(1,2)). The kernel is the
    background-gauge Hessian about X, extracted exactly as the degree-4 polynomial coefficient, plus an adaptive
    covariant mass m^2 1. The data are entropy and Renyi-2 by Fock factorisation over Jordan-cut subspaces of a
    commuting Y.
    - A1: kernel covariance.
    - A2: cut covariance and joint-transport invariance.
    - A3 (teeth): state-only transport changes the data.
    - A4: generators commuting with Y give 0; generic generators are nonzero (teeth); the response is additive;
      finite cut-commuting transport is exact.
    - A5: a generator commuting with all X_k gives exact invariance, with a tooth showing it moves the cut.
  - **Part B, sympy exact Moyal, 2D and 4D.**
    - B1: [x, G]_* = i theta dG.
    - B2: the derivation identity, with a tooth for mult.
    - B3: (J - M) for affine, deg 2 and deg 3 symbols, with a deg-4 tooth.
    - B4a-e: the first-order chain for dressed and raw tuples, the item-198 consistency check, and cross-formula
      teeth.
  - **Part C, 4D FFT.**
    - C0: K and K'.
    - C1: (P_K' - P_K)A = d chi with hat chi = -i u.hat A.
    - C2: div s = 0.
    - C3: d_1 s^1 is nonzero on the slice.
    - C4: convergence over n = 24/32/40.
    - Teeth: C5 (c = 0), C6 (h' = h), C7 (h' = 3h).
    - C8: another component and other weights.
  - **Part D.** The (8 pi/3) tr M area variation by quadrature (three random M), with a traceless-M tooth.
  - **Part E.** l^{-2} scaling of the dressed remainder.
- `make_payload_r1.py` (sha1 bbe4f56c...) -> `make_payload_r1.out`, `cert-r1.log`: round-1 generator and
  certificate (kept unchanged for audit).
- `make_payload_r2.py` (sha1 7302a2c4...) -> `make_payload_r2.out` (sha1 bae58071...): pins review-r1.md
  (sha1 1e8223ec32394ddbb46cc14ddd49489658c3441b) and payload_src_r1.tex (26a8475f...); checks the OLD/NEW
  snippet texts occur once each in the review (whitespace-normalised); applies the snippet with a
  whitespace-insensitive regex that must match exactly once (positive control: a duplicated occurrence makes it
  fire); asserts prefix/suffix byte identity and that eq:dictionary is gone and rem:ch3-moyal-check occurs once;
  writes payload_src_r2.tex; then runs every r1 guard and control unchanged, with REFS =
  {sec:status-B, rem:ch3-moyal-check, ass:emergent-op}. One mechanical adjustment: the r1 token guard required
  `\Theta` to occur; its only occurrence was in the replaced sentence, so it is now checked as count-equality
  0 == 0 and `\lvert` was added to the presence-required list (16 tokens).
- `cert-r2.log` (sha1 a2b81797...): the out-of-repo compile certificate of the r2 spliced copy.

**Reproduction pack.**
```
python proposals/289-a-replica-h-dependence/verify_289.py
  -> "SUMMARY: 0 failures"; key lines:
     PASS B4b dim=4: J'_h - J'_h' = eps (J - mult)_{theta d chi} + O(eps^2), chi = G_h - G_h'
     PASS B4c dim=4: raw J^{Y_h} - J^{Y_h'} = eps J_{theta d chi} + O(eps^2)
     PASS C4: grid convergence of d_1 s^1 at the origin (n=24,32,40)  24:-0.01887403 32:-0.01887404 40:-0.01887404
     INFO small-ball raw relabelling: dA/(eps r^2) = (8 pi/3)(-d_1 s^1) = 0.158119 at the origin
     PASS E1: ... slope -2.0000
python proposals/289-a-replica-h-dependence/make_payload_r2.py
  review-r1.md sha1 1e8223ec32394ddbb46cc14ddd49489658c3441b  12707 B (pinned)
  snippet applied exactly once (whitespace-insensitive); prefix/suffix byte-identical; delta +33 B
  CTRL-FIRED snippet-once (duplicate occurrence injected); whitespace-variant still matched
  payload_src_r2.tex sha1 6dfe444f5072cefaffb104410e0ba54e3333397e  7283 B
  payload guards: CLEAN ; every CTRL-FIRED (23 kit controls + backslash-survival + label-vocabulary + ref resolution)
  backslash-survival: CLEAN ; token counts src == payload for 16 escape-prone tokens (+ \Theta: 0 == 0)
  ref resolution: CLEAN (sec:status-B, rem:ch3-moyal-check, ass:emergent-op each defined once)
  PRE   sha1 3552ebc1bc3d6b6e88642783537b4ff11c4de7d0  1624534 B
  INS   sha1 23002ab19ddbfabbe2c51a17880b00fdea20b983  7339 B  CRLF=55
  POST  sha1 d3ac8458dd9bfa8831491e608778c5d07e89b030  1631873 B
  anchor PRE line 2415, POST line 2470 ; payload POST lines 2415-2469
  POST slice check: OK; independent replace(anchor, INS+anchor) == POST
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/289-a-replica-h-dependence/appH-microscopic-proofs-spliced-r2.tex
  sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
  undefined citations: 0, undefined references: 0, multiply defined: 0
  Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
  Output written: 659 pages ; git diff --check rc=0 ; control FIRED ; CERT PASS
```
Runtime: verify ~3-4 min, generator <10 s, cert ~3 min.

## Decisions Taken

1. **State kernel: background gauge about X, weights w, xi = 1.**
   - Why: it is h-free, it is exactly covariant, it is the standard background-field Feynman gauge, and at the
     constant block it reduces to the component-wise Laplacians of the Jordan-cut paragraph. With it, the cut is
     the only source of h-dependence, so the result isolates the selection weight.
   - Rejected: the gauge term about Y_h with weights h (item-202 integral). It mixes the selection weight into the
     state on gauge-variant fields; it is recorded as open avenue 2.
2. **Datum F treated abstractly** (joint-transport invariance and differentiability as inputs). Why: the slice,
   momenta and restricted state on nonconstant X are not constructed (item 196 closer). The abstract class covers
   every construction built covariantly from (Q, T), including the constant-block Fock factorisation.
   Constructing them is not attempted here.
3. **Dressed labelling presented as the relevant one.**
   - Why: regions labelled by the values of the coordinate matrices are what ass:emergent-op later identifies with
     diamonds. The undressed labelling by an auxiliary tuple's values is shown to carry h only through a
     relabelling.
   - The payload does not assert that the dressed labelling is the one ass:EE uses; identification with diamonds
     stays under ass:emergent-op.
4. **Nonvanishing example placed under B's area-term hypotheses** rather than attempting a constructive lattice
   entropy on a deformed region. The decision does not depend on it.

5. **(r2) Order attribution in (iv) anchored to rem:ch3-moyal-check** (review-r1 finding 1, snippet verbatim).
   Rejected: keeping eq:dictionary (fixes no order; reads as leaning on the assumption) or adding new text on the
   remark's content (not requested; the remark already displays the Theta^3 term).
6. **(r2) Ledger guidance narrowed** to "operator-level entry of h reduced; data-level effect undecided"
   (review-r1 finding 2), matching the payload closer.

## Milestone assessment

Routine.
- Positive aspect: the result removes the weight input h, and any first-order selection on the orbit, from the
  dressed cut's replica data at leading derivative order and first order in eps.
- Why this is not a MILESTONE trigger:
  - it does not derive a critical-path step;
  - it rests on the kernel choice and the abstract F (inputs);
  - it is first order;
  - the Moyal-order effect is undecided;
  - the region algebra and its identification with diamonds remain unconstructed or assumed.

## Status-label recommendation

None. Problem A stays OPEN, CRITICAL PATH for the matrix-derived label, PROGRAMME CONDITIONAL. The current
critical-path set (ch17) is A, B, C, D1, E, F, G-derived, N; no label is affected.

## Author decision needed

None.

## Remaining open step

To remove h from the A chain beyond this order, and to approach the Missing step. Ranked derivation-first:
1. **Moyal-order data term.**
   - Compute dF[(J - M)_s] for the L_UV^2 term (a local second-order operator perturbation of the cut tuple
     localised at dD).
   - If it is a boundary total derivative or vanishes, h drops out of the dressed cut's first-order data.
   - Positive-aimed.
2. **Kernel with gauge term about Y_h (item-202 setting).**
   - Compute the extra h-dependence through Q on the region fields.
   - Relax via a gauge-invariant region algebra (electric centre): (i) shows that gauge invariance of fixed-cut
     data under transport of X would make h drop out exactly.
   - This links to the frontier edge A.nonconstant-background-joint-J-calculus-centre-gauge-invariance.
3. **Construct the slice, momenta and restricted state of the dressed cut** on X within Hilbert-Schmidt distance of
   a Darboux tuple, at leading derivative order. This replaces abstract F by a constructed datum and feeds B's
   A-gated avenue (review-287-r3) directly.
4. **O(eps^2)**: whether the dressed cut stays selection-independent at second order.
5. **Lorentzian data.** E-gated. There is no first-order selected tuple on the Lorentzian section (item 200 (iv)),
   but (ii) is selection-independent, so a Lorentzian construction would not need one at leading order.

Bottom (same-class negatives, not proposed next): further nonvanishing examples for the undressed cut in other
regions or weights.

## Special instructions for the gatekeeper

- r2: confirm the payload differs from r1 only in the review-r1 snippet (CRLF line 48), that rem:ch3-moyal-check
  resolves once, and the new INS/POST/CERT lines.
- Re-derive [ad_G, J_f] = J_{[G,f]_*} by associativity.
- Re-derive J'_h = Ad_U M_{sigma_h} Ad_U* to first order, and check that the selection-independent part is
  M_{x + eps theta0 A}.
- Check the sign of s and of the relabelling: J^{Y_h'} = (1 - eps s)(J^{Y_h}) gives regions displaced by +eps s.
- Run verify_289.py and spot-check C at an off-default point (change c or h' in `chi_field`).
- Must not be asserted:
  - that replica data of the dressed cut are h-independent beyond leading derivative order;
  - that F is constructed on nonconstant backgrounds;
  - that the dressed labelling is the diamond labelling of ass:EE;
  - that ass:dictionary or any part of the Missing step is derived.
- The area-term statement in (iii) carries two conditions: B's hypotheses and edge-only dependence (the displaced
  region lies on a tilted surface). Both are stated in the payload.
- Number provenance: -0.01887 and 0.1581 come from verify_289.out (C3/C4, INFO). The 8 pi/3 coefficient is
  checked in Part D. No other new numbers appear.
- The word "OPEN" etc. does not appear in the payload (label-vocabulary guard).
