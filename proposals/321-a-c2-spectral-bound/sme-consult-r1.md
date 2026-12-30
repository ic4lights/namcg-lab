SME: CONSULT COMPLETE | QUESTIONS: 3 | VERIFIED: 7 | UNVERIFIED: 2

# SME consult (mode 2, gatekeeper consultant) - package 321-a-c2-spectral-bound, round 1 - 2026-12-29

Scope: answer the three literature questions of `review-r1.md` ("SME consultation request").
Advisory only: no verdict on the package, no manuscript text, no derivation origination, no
status/priority/completion-label change. The gatekeeper decides; the author decides the merge.

Method: fetched the arXiv:2609.10840 abstract page and the FULL ar5iv body
(ar5iv.labs.arxiv.org/html/2609.10840; 165,489 characters of extracted text - the whole
document, beyond the 0-100,000-character window the review used), plus arXiv API author queries
for Coudreuse / Rademacher / Tse and the abstract page of arXiv:2410.13576. Read from the
fetched body: abstract; Sec. 1 and Sec. 1.1 (intro, main contributions); Sec. 2.1 (Def. 2.1 and eq. (2.1),
Footnote 1, Rem. 2.2(i)-(iii), Rem. 2.3, the N_p / N_Lambda definitions); Sec. 2.2 (Thm. 2.4,
eq. (2.2)); Sec. 2.3 (Thms. 2.5-2.8, condition (Bnu), Cor. 2.9); Sec. 3.1-3.2 (BEC application:
K_a, nu_p^a, Props. 3.1-3.2); Sec. 4 in full (proof of Thm. 2.4: site-wise commuting decomposition,
eq. (4.1), Prop. 4.1 disentanglement, Lemma 4.2 and eq. (4.3), Lemma 4.3, Thm. 2.4 proof);
Sec. 5.3 and Appendix C (CLT by Lindeberg/Lyapunov over the site-wise geometric family); and the
complete reference list. Fetch artifacts (HTML and extracted text) are kept in
`scratch/sme321/` (git-ignored) for audit. WebSearch returned empty in this environment (two
attempts), as in the scout run; all verification is via the fetched pages and the arXiv API.
Quotations below are transliterated to ASCII. NAMCG-side facts are taken from `proposal-r1.md`,
`review-r1.md` and the consult tasking as given; I did not re-run NAMCG numerics (outside this
consult).

Verification key: B = body-level (fetched and read this session); R = record/abstract-level;
as-cited = verified as printed in the fetched reference list of 2609.10840, original not fetched.

## Question 1 - Is the hypothesis-class restriction of arXiv:2609.10840 basis-invariant?

**Answer: No - and the obstruction is deeper than the basis.** "Locally interacting" is a
locality condition tied to the given lattice/site basis, and Theorem 2.4 is a statement about
the SITE-NUMBER OBSERVABLE in that same basis; a canonical transformation that block-diagonalizes
Xi destroys the locality and changes the observable. More decisively, the paper's state class is
squeezed states relative to the bare Fock vacuum, while NAMCG's omega_eps is a Bogoliubov-type
transform whose mean number is computed in the Delta_Pi eigenbasis and whose C_2 carries the
Delta_Pi dressing - a mismatch at the level of the state class that no change of mode basis can
repair. Record A2 ("the geometric-independence machinery does not apply") is therefore NOT too
strong, and the proposed weakening ("does not apply in the given site basis") should NOT be
adopted: it mislocates the obstruction in the basis and invites a future package to try another
basis.

Evidence (all from the fetched body of arXiv:2609.10840):

1. The class and the observable are both defined in the site basis. Def. 2.1, eq. (2.1):
   "Psi_nu := exp(A_nu)Omega, A_nu := sum_{p in Lambda} nu_p [a*_(p,+) a*_(p,-) - a_(p,+) a_(p,-)],
   where Omega denotes the vacuum vector" (nu in ell^2_R(Lambda)). The measured observable is
   defined immediately after Rem. 2.3: "the sum of bosons with positive and negative spin on each
   site p in Lambda is counted by the number operator N_p = a*_(p,+)a_(p,+) + a*_(p,-)a_(p,-).
   The total particle number observable is then given by N_Lambda := sum_{p in Lambda} N_p."
   Thm. 2.4 gives the law of THIS N_Lambda: "P_Psi_nu(N_Lambda in E) = P(2 G_Lambda in E)",
   G_Lambda = sum_p G_p independent, G_p ~ Geo(sech^2(nu_p)).

2. The proof consumes the site-local structure explicitly. Section 4 opens: "The proof of
   Theorem 2.4 is based on the observation that since A_nu is a sum of terms A_{nu_p} =
   nu_p[a*_(p,+)a*_(p,-) - a_(p,+)a_(p,-)], p in Lambda, involving only the creation and
   annihilation operators at the site p in Lambda, for which A_{nu_p} and A_{nu_q} commute when
   p != q, one can express the locally interacting quasi-free vector as
   Psi_nu = prod_p exp(A_{nu_p})Omega = tensor_p exp(nu_p A_loc)Omega_p" - a tensor product over
   sites. Independence (Lemma 4.3) is proved from "the N_p and exp(A_{nu_q}) commute for p != q"
   via a two-site factorization; the single-site law from the su(1,1) disentanglement
   (Prop. 4.1; Lemma 4.2, eq. (4.3): Psi_nu = sech(nu) sum_n tanh^n(nu) |n,n>). Every step
   refers to the site decomposition of the one-particle space ell^2(Lambda x {+,-}).

3. "Locally interacting" is DEFINED as a basis-dependent correlation pattern. Rem. 2.2(ii):
   "As a consequence of the canonical commutation relations (CCR), the only relevant (non-zero)
   two-point correlations for a state rho in our context are given by rho(a*_(p,+)a_(p,+)),
   rho(a_(p,+)a_(p,-)), and rho(a*_(p,+)a*_(p,-)) for p in Lambda, i.e., only the modes (p,+)
   and (p,-) couple. Thus, the state rho is a locally interacting quasi-free state." A non-local
   orthogonal change of mode basis makes the two-point correlations in the new basis non-zero
   across mode pairs; the state is then not "locally interacting" in the paper's sense.

4. The paper itself treats the pairing basis as a choice. In the BEC application (Sec. 3.2): "The
   key observation is that only pairs {p,-p} couple in K_a, which suggests indexing the modes by
   such pairs" (K_a = (1/2) sum_{p != 0} nu_p^a (a*_p a*_{-p} - a_p a_{-p}); Prop. 3.2 identifies
   each momentum pair {p,-p} with the spin space via |pm> <-> pm(2pi/kappa)p). The class is
   entered by CHOOSING a basis (here: momentum pairs) in which the generator becomes
   site-diagonal pair terms. Site-diagonal pairing is a basis property, not an invariant one.

5. The block-diagonalization invoked by the question exists, but its transforming basis is not
   local, and it changes the observable. The premise is correct linear algebra (finite lattice:
   a real antisymmetric matrix is orthogonally similar to a direct sum of 2x2 blocks
   [[0,b],[-b,0]] and zeros - standard real canonical form; for antisymmetric matrices orthogonal
   similarity Q A Q^T and orthogonal congruence Q^T A Q are the same operation up to replacing Q
   by Q^T, since Q^{-1} = Q^T; in the continuum the kernel must be Hilbert-Schmidt/compact,
   matching the paper's mu in ell^2 hypothesis of Footnote 1). But the orthogonal transformation
   realizing it is built from the eigen-/singular vectors of Xi; for a generic banded generator
   (NAMCG's Xi = [T,chi] has support only at offsets pm m, m = max(1, round(bn))) these modes are
   extended - the same plane-wave-like situation as NAMCG's own Delta_Pi eigenbasis, in which the
   consult tasking records O_eps as dense. I did not compute NAMCG's block-diagonalizing basis;
   the point for the consult is that no canonical local choice exists. And in the new basis the
   theorem's conclusion would be about the number observables N'_p = n_{f_p,+} + n_{f_p,-} of the
   new (delocalized) modes - not NAMCG's site numbers, not the Delta_Pi-eigenbasis mean-number
   quantity, not C_2.

6. Decisive point: the state classes differ, and a basis change cannot repair it. The paper's
   states are squeezed vacua relative to the bare Fock vacuum (Def. 2.1, eq. (2.1): Omega is
   "the vacuum vector"; Rem. 2.2(i): "Bogoliubov states or pure Gaussian states"). There is no
   reference-state dressing anywhere in the class. NAMCG's omega_eps, as recorded in the consult
   tasking and the review, is the Bogoliubov-type transform O_eps = exp(eps Xi) whose mean number
   is computed in the Delta_Pi eigenbasis, and its mean-number coefficient
   C_2 = (1/2)[Tr Xi^2 - Tr(Delta_Pi^{1/2} Xi Delta_Pi^{-1/2} Xi)] (item-228 closed form,
   proposal and review) is built from the TWO-operator data (Xi, Delta_Pi). Under any orthogonal
   change of mode basis, Xi -> U Xi U^T and Delta_Pi -> U Delta_Pi U^T simultaneously and the
   trace form is invariant: the dressing is covariant data, not a basis artifact, and it has no
   counterpart in eq. (2.1) or in the paper's E[N_Lambda] = 2 sum_p sinh^2(nu_p) (eq. (2.2)),
   which depends on the pair weights nu alone. No choice of basis reduces NAMCG's
   (Xi, Delta_Pi)-data to the paper's one-parameter-per-pair nu_p.

One honest refinement, in the direction opposite to weakening (and it still does not rescue the
transfer): the total particle number N = dGamma(1) and its law are basis-independent, and for
any state of the form exp(A)Omega with A a Hilbert-Schmidt pairing operator (Footnote 1's
general form, still squeezed relative to the vacuum), running the paper's mechanism in the
block-diagonalizing basis DOES give a basis-invariant statement: the law of N is that of
2 sum_p G_p with independent G_p ~ Geo(sech^2(b_p)), the b_p the block parameters of the pairing
kernel in the paper's generator convention (a [[0,b],[-b,0]] block contributes the squeeze
b(a*_1a*_2 - h.c.)), up to factor conventions. A fragment of the geometric machinery is
basis-invariant. But it applies only to vacuum-squeezed states, and omega_eps is not one
(point 6).

Consequence for A2. A2 can be resubmitted as stated: "the geometric-independence/tail machinery
does not apply" is correct for omega_eps. Do NOT adopt the weakening "does not apply in the
given site basis". If the record is sharpened, the accurate scope is the threefold mismatch:
(i) state class (squeezed vacuum, eq. (2.1), vs the Delta_Pi-dressed Bogoliubov-type transform);
(ii) observable (site number N_Lambda vs the Delta_Pi-eigenbasis mean-number coefficient C_2);
(iii) hypothesis structure (site-diagonal pair weights nu in ell^2 with the site-local
commuting decomposition, vs a band generator Xi = [T,chi] with offsets pm m, dense in the
Delta_Pi eigenbasis). The block-diagonalization of Xi exists algebraically but is delivered by
a dense eigenbasis transformation and changes the observable; it does not create a match.
(I state the scope consequence only; any wording of a record change is the researcher's and
gatekeeper's, not mine.)

## Question 2 - Does the CLT (or any result) cover one-body (non-pairing) Bogoliubov generators?

**Answer: No.** The paper contains no statement - CLT, tail bound, or probabilistic
representation - for one-body (number-preserving) generators, and none for general
(non-site-diagonal) Bogoliubov generators either. Footnote 1's general form is a remark that no
theorem uses. No companion paper by Coudreuse, Rademacher or Tse covers either class. The
scout's R1 route is NOT revived by any published result I could find; it could only be revived
by a NAMCG-internal derivation exhibiting an effective site-paired representation of
omega_eps's mean-number data - a research question, not a literature import.

Evidence:

1. The CLT is stated and proved entirely inside the site-paired class. Thm. 2.8: "Let
   nu: R^d\{0} -> R be a continuous function satisfying condition (Bnu) and consider the sequence
   of scaled centered random variables X_kappa := (G_kappa - mu_kappa)/sigma_kappa. Then ...
   Law(X_kappa) converges weakly to the standard normal distribution N(0,1)" - where
   G_kappa = sum_p G_p^kappa is the sum of the site-wise geometric variables of Thm. 2.4, and
   condition (Bnu) is a pair of bounds on the SITE-WEIGHT FUNCTION: limsup_{|x|->+inf}
   |x|^gamma sinh^2(nu(x)) < +inf for some gamma > d, and limsup_{|x|->0} |x|^beta sinh^2(nu(x))
   < +inf for some beta in (0, d/2). The proof (Sec. 5.3, App. C) is a Lindeberg/Lyapunov CLT for
   triangular arrays of these site-wise geometric variables: "From Theorem 2.4, we know that
   G is a family of independent geometric random variables ... We are left to show the Lyapunov
   condition"; and (Sec. 2.3) "based on a generalization of Lindeberg's Central Limit Theorem". The
   independence the CLT consumes is exactly the site-wise independence of Lemma 4.3 - it fails
   for any generator that is not site-diagonal in the basis defining the number observables.

2. The general Bogoliubov form is recorded but never treated. Footnote 1 (on "Bogoliubov
   transformation" in Rem. 2.2(i)): "We note that general Bogoliubov transformations take the
   form A_mu = sum_{sigma,eta in Lambda x {+,-}} mu_{sigma,eta} (a*_sigma a*_eta - a_sigma a_eta)
   for any intensity function mu in ell^2((Lambda x {+,-})^2)." No theorem in the paper uses
   general mu; a full-text search of the fetched body finds no "one-body", no
   "number-preserving", no general-mu theorem. The only stated generalization is of the lattice
   GEOMETRY, not the generator class: "We expect that such results extend to more general
   families of discrete sets whose rescaled counting measures converge ..." (Sec. 1.1).

3. No companion result exists. arXiv API author queries (this session): "Coudreuse" returns 6
   entries since 2024, only 2609.10840 relevant (the rest are optimal-transport/JKO work);
   "Tse" + (quasi-free OR Bogoliubov) returns exactly 1 entry - 2609.10840 itself; "Rademacher"
   (math-ph/math.PR since 2024-06) returns 30 entries whose quasi-free/Bogoliubov content is the
   BEC/Gross-Pitaevskii line: arXiv:2410.13576 (S. Rademacher, "Generating function for quantum
   depletion of Bose-Einstein condensates"; abstract fetched: GP regime, depletion generating
   function and tail bounds - the predecessor [35] of the paper's Sec. 3 application, same pairing
   class via the operator K_nu, cf. the paper's Footnote 2); arXiv:1903.00365 (Rademacher-
   Schlein, "Central limit theorem for Bose-Einstein condensates" - interacting N-body ground
   states, a different setting); arXiv:2312.01736 (Lemm-Rademacher, OTOCs via Bogoliubov
   theory); arXiv:2511.12748 (Nam-Rademacher-Soffer, Bogoliubov dynamics). None states a
   particle-number limit theorem for one-body or general (non-site-diagonal) Bogoliubov
   generators. (Record-level via the API listings; bodies not fetched.)

4. A structural note on the question's premise (standard fact, offered to fix the hypothesis
   class, not origination): a genuinely one-body, number-preserving Fock generator
   dGamma(theta) = sum theta_ij a*_i a_j satisfies exp(dGamma(theta))Omega = Omega (dGamma
   preserves each particle-number sector and annihilates the vacuum), so the particle number of
   a one-body-transformed Fock vacuum is identically zero - in the paper's own setting a "CLT
   for one-body generators" would be vacuous (N = 0 a.s.). A nontrivial mean number requires a
   pairing (number-non-preserving) component relative to the relevant reference. NAMCG's
   omega_eps has C_2 != 0, so relative to its reference it does carry such a component; but as
   recorded, that component is (i) not site-diagonal (Xi couples y and y pm m, dense in the
   Delta_Pi eigenbasis) and (ii) reference-dressed (the Delta_Pi^{1/2} Xi Delta_Pi^{-1/2} term
   of C_2). Neither sub-case is covered by the paper or by the companion works found.

Consequence for the records. A2 stands unchanged (no published widening of the hypothesis
class). The scout's R1 route is closed as a literature import. It could only be revived by a
NAMCG-internal derivation of an effective paired representation - flagged for the researcher
as a research question, with no source I can point to.

## Question 3 - Is W(r) = (1-sqrt(r))^2/sqrt(r) = 4 sinh^2(t/2) standard, and is the factor 2
in E[N] = 2 sum sinh^2(nu) conventional?

**Answer: The hyperbolic identity is elementary and exact (independently verified); the factor
2 in the paper's mean is conventional and structurally traced to the spin doubling; but W(r) is
NOT a standard mean-number identity in the quasi-free/Bogoliubov literature as far as I could
verify, and the review's parenthetical "per-mode mean-number weight for a two-mode squeeze of
ratio r" is off by factors 4 (per mode) / 2 (per pair). A2' is a functional-form match with
convention residues - a coincidence of conventions unless NAMCG derives the correspondence -
which is exactly how the proposal already classifies it.**

Evidence and verification:

1. The identity (my independent algebraic check; numeric spot-checks at t = 0.3, 0.7, 1.5
   agree to 12 digits): with r = e^{-2t}, sqrt(r) = e^{-t},
   W(r) = (1-sqrt(r))^2/sqrt(r) = e^t - 2 + e^{-t} = 2(cosh t - 1) = 4 sinh^2(t/2)
   = sqrt(r) + 1/sqrt(r) - 2.
   Eigenvalue form (r = lambda_i/lambda_k): cosh t = (lambda_i + lambda_k)/(2 sqrt(lambda_i
   lambda_k)) - the AM/GM ratio of the eigenvalue pair - and W/4 = sinh^2(t/2)
   = (sqrt(lambda_i) - sqrt(lambda_k))^2 / (4 sqrt(lambda_i lambda_k)). This is textbook
   hyperbolic algebra, not a special result of the Bogoliubov literature; its truth is not in
   question. (The proposal's E3 and the review's independent verification already cover the
   lattice/continuum forms; my check confirms the hyperbolic rewriting.)

2. The paper's normalization, verified from the body: eq. (2.2): mu_Lambda = E[G_Lambda] =
   sum_p sinh^2(nu_p), and E[N_Lambda] = 2 mu_Lambda, V[N_Lambda] = 4 sigma_Lambda^2. The
   factor 2 is the per-site spin doubling, not a free convention: Lemma 4.2 (eq. (4.3)) gives
   Psi_nu = sech(nu) sum_n tanh^n(nu) |n,n>, so on the support of the paired state n_+ = n_- = n
   and N_p = n_+ + n_- = 2n; Lemma 4.3: "the local number operators N_p ... share the same
   distribution as the random variable 2G_p", G_p ~ Geo(sech^2(nu_p)). Hence E[N_p] =
   2 E[G_p] = 2 sinh^2(nu_p), and the factor 2 is structural (two modes per site). So yes:
   E[N] = 2 sum sinh^2(nu) is the conventional normalization of this paper, matching the
   two-mode-squeezing literature it confirms (the physics predictions it cites: [11]
   Caves-Schumaker 1985, [17] Gasperini 1990, [36] Tanas-Miranowicz-Gantsog 1996 - as cited in
   the fetched reference list; originals not fetched).

3. W(r) is not a standard mean-number weight; the closest standard structure carries the factors
   explicitly. I found no published source giving W(r) = (1-sqrt(r))^2/sqrt(r) the role of a
   per-mode (or per-pair) mean number. The per-mode mean of a two-mode squeezed state of
   rapidity rho is sinh^2(rho) - so W = 4 sinh^2(t/2) is 4x the per-mode mean, equivalently 2x
   the per-pair mean 2 sinh^2(nu_p), under the identification nu_p <-> t/2. The closest standard
   form: W/4 = sinh^2(r_B) with cosh(2 r_B) = (lambda_i + lambda_k)/(2 sqrt(lambda_i lambda_k)),
   i.e., W/4 has the shape of the Bogoliubov mean number |beta|^2 = sinh^2(r) of a two-mode
   mixing whose frequency ratio is the AM/GM ratio; equivalently, with w = sqrt(lambda),
   W/4 = (w_i - w_k)^2/(4 w_i w_k), the standard mean-number-created shape of a two-mode
   Bogoliubov/quench problem. This last identification is my own algebraic observation (verified
   numerically above); I could NOT verify a published source for it in this environment
   (WebSearch empty; the arXiv API is metadata-only) - marked "not independently verified" as a
   literature claim.

4. The same (1/4)log-ratio shape does occur inside the paper - but derived, not posited. In the
   BEC application (Sec. 3.2) the pair weight is nu_p^a = (1/4) ln(|p|^2/(|p|^2 + 16 pi a)), so the
   per-pair mean 2 sinh^2(nu_p^a) is sinh^2 of (1/4)log of a PHYSICAL ratio (kinetic vs
   kinetic+scattering), from the limiting Bogoliubov state of GP fluctuations (Prop. 3.1, from
   [35]). NAMCG's A2' identification (nu_p <-> t_ik/2 = (1/4) ln(lambda_k/lambda_i)) has the
   same (1/4)log-ratio shape. But in the paper the ratio is a derived physical quantity; in A2'
   the ratio lambda_k/lambda_i is a regulator-eigenvalue ratio and the identification is posited
   by matching functional forms. The parallel is suggestive, not probative.

5. The residues that keep A2' at mechanism level. (i) The factor: W = 2 x (per-pair mean) under
   t/2 <-> nu_p (the review's m8 computation; my check confirms: per-pair mean = 2 sinh^2(nu_p),
   W = 4 sinh^2(t/2)); the paper's factor 2 is spin doubling and has no NAMCG counterpart -
   NAMCG's (1/2) sum_{i<k} comes from symmetrizing the trace form. (ii) The half-rapidity
   identification nu_p <-> t/2 is posited, not derived. (iii) The matrix-element factor |Xi_ik|^2
   multiplying W in C_2 = (1/2) sum_{i<k} W(lambda_i/lambda_k) |Xi_ik|^2 has no counterpart in
   the paper's structure, where each pair carries a single parameter nu_p with no additional
   amplitude. An "effective per-pair squeeze" reading (sinh^2(nu_p^eff) = 2 sinh^2(t_ik/2)
   |Xi_ik|^2) would absorb the mismatch but is a NAMCG-internal construction with no published
   basis.

Consequence for A2'. The record's classification ("conjecture / mechanism-level corroboration
only, not a derivation") is correct and should be kept. The gatekeeper's m8 correction is
supported: any resubmission must state the factor (W = 2x the per-pair mean, equivalently 4x
the per-mode mean, under t/2 <-> nu_p) and the identification explicitly, or soften to "the same
squared-hyperbolic-sine functional form in the log-eigenvalue ratio" - and must NOT present W as
"the per-mode mean-number weight for a two-mode squeeze of ratio r" without the factor-4
residue. On the question this consult was asked to decide - genuine structural correspondence
vs coincidence of conventions - my finding: as it stands, coincidence of conventions (a form
match); it would become a structural correspondence only through a NAMCG-internal derivation,
for which I can point to no published source.

## Verification ledger

Verified this session:
1. arXiv:2609.10840 - F. Coudreuse, S. Rademacher, O. Tse, "Probabilistic representation and
   limit theorems for particle numbers of quasi-free states", math-ph (cross-listed math.PR),
   v1 9 Sep 2026 - B: abstract page + full ar5iv body; every passage quoted above is from it
   (Def. 2.1 and eq. (2.1); Footnote 1; Rem. 2.2(i)-(iii); Rem. 2.3; the N_p/N_Lambda
   definitions; Thm. 2.4 and eq. (2.2); Thm. 2.8 and condition (Bnu); the Sec. 4 proof; the Sec. 5.3 /
   App. C CLT proof; Sec. 3.2 K_a, nu_p^a, Props. 3.1-3.2; the reference list).
2. arXiv:2410.13576 - S. Rademacher, "Generating function for quantum depletion of Bose-Einstein
   condensates" - R: abstract page fetched (GP regime; depletion generating function and tail
   bounds); the paper's ref. [35] gives J. Stat. Phys. 192, 108 (2025).
3. arXiv API author queries (R, record-level): "Coudreuse" since 2024 (6 hits; only 2609.10840
   relevant); "Rademacher" math-ph/math.PR since 2024-06 (30 hits; relevant records 2410.13576,
   1903.00365, 2312.01736, 2511.12748, 2501.15803); "Tse" + (quasi-free OR Bogoliubov)
   (1 hit: 2609.10840).
4. Ref. [17] M. Gasperini (1990), "Bogoliubov transformations and negative binomial
   distributions for particle creation by gravitational fields", Prog. Theor. Phys. 84,
   899-907 - as-cited from the fetched reference list; original not fetched.
5. Ref. [33] A. Perelomov (1986), "Generalized coherent states and their applications",
   Springer - as-cited; original not fetched (the paper's Footnote 3 attributes the su(1,1)
   normal form to [33, Sec. 5] and flags a sign typo in [33, Eq. (5.2.7)]).
6. Ref. [11] C. M. Caves, B. L. Schumaker (1985), "New formalism for two-photon quantum optics.
   I. Quadrature phases and squeezed states", Phys. Rev. A 31, 3068-3092 - as-cited; original
   not fetched.
7. Ref. [36] R. Tanas, A. Miranowicz, T. Gantsog (1996), "Quantum phase properties of nonlinear
   optical phenomena", in Progress in Optics, vol. 35, Elsevier - as-cited; original not fetched.

Not independently verified:
1. The attribution "standard" for the two-mode Bogoliubov mean-number shape |beta|^2 = sinh^2(r),
   cosh(2r) = (omega_1^2 + omega_2^2)/(2 omega_1 omega_2) (equivalently
   (omega_1 - omega_2)^2/(4 omega_1 omega_2)) in the particle-creation literature: no specific
   source fetched this session (WebSearch empty; the algebra itself I verified numerically).
2. The real canonical form of antisymmetric matrices (orthogonal block-diagonalization into
   [[0,b],[-b,0]] blocks): standard linear algebra, stated as such (also the review's premise);
   no source fetched. The infinite-dimensional (Hilbert-Schmidt) caveat is a standard
   observation, not a cited theorem.
Also not fetched: the bodies of the four as-cited originals (items 4-7) and of 1903.00365 /
2312.01736 / 2511.12748 (record-level only, used solely to exclude them as companion results).

## Summary for the gatekeeper

All three answers point the same way: the package's bounded negatives survive consultation, and
no weakening of them is warranted. (1) The hypothesis class of arXiv:2609.10840 is not
basis-invariant: Def. 2.1 ties the state to a site-diagonal pairing relative to the bare Fock
vacuum, Thm. 2.4 and its proof are statements about the site-number observable
N_Lambda = sum_p (n_(p,+) + n_(p,-)) in that same basis, and Rem. 2.2(ii)'s "locally
interacting" is a basis-dependent correlation pattern that a non-local canonical transformation
destroys - the block-diagonalizing transformation of NAMCG's band generator Xi = [T,chi] is a
dense eigenbasis transformation, and the Delta_Pi-dressing of C_2 (Delta_Pi^{1/2} Xi
Delta_Pi^{-1/2}) is covariant data with no counterpart anywhere in the paper's class, so no
change of basis can produce a match. A2's "does not apply" is therefore not too strong, and the
proposed weakening to "does not apply in the given site basis" should not be adopted. (2) The
paper has no CLT or any other result for one-body or general (non-site-diagonal) Bogoliubov
generators - Footnote 1's general form is a remark, Thm. 2.8 is a Lindeberg CLT over site-wise
geometric variables, and no companion paper by Coudreuse, Rademacher or Tse covers either class
- so the scout's R1 route is not revived by any published result. (3) The identity
W(r) = 4 sinh^2(t/2) is elementary and exact, and the paper's factor 2 in
E[N] = 2 sum sinh^2(nu) is the conventional spin-doubling normalization; but W itself is not a
published mean-number weight, the parenthetical "per-mode mean-number weight for a two-mode
squeeze of ratio r" is off by factors 4/2, and the matrix-element factor |Xi_ik|^2 has no
counterpart in the paper's one-parameter-per-pair structure - so A2' is a form match (a
coincidence of conventions) unless derived, and should keep its "mechanism-level corroboration
only" classification with the m8 factor/identification stated explicitly. I give no verdict on
the package; that is the gatekeeper's alone, and the merge decision is the author's.
