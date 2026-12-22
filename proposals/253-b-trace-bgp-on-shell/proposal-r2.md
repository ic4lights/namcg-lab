# Proposal 253-b-trace-bgp-on-shell, round 2

## r1 -> r2 diff summary

Payload (one insertion, same anchor, PRE unchanged): INS 4,230 B / 58 CRLF -> 5,307 B / 70 CRLF; POST
9bf2fa44... / 1,414,420 B -> **314995f2b53bc1e14aeeba43e18fe0a885b23a5f / 1,415,497 B**.

| Finding | Change | Where |
|---|---|---|
| F1 (major) | gatekeeper snippet (c) verbatim: sign restricted to Euclidean section, positive definite A(X), one sector or positive weights; "no null direction"; "the sign fails for an indefinite A(X)"; the undefined "shell of Gamma_1 in xi" removed | payload para 2 |
| F2 (major) | gatekeeper snippet (a) verbatim: Yang--Mills and cubic terms only; connection, ghost and commutator-coupled scalar operators; matter term of eq:Smatrix "not specified and is not covered". Two consistency edits (not in the snippet): "Write S for the bosonic action" -> "Write S for the sum of these terms"; scope paragraph "Gaussian order of the bosonic action" -> "of the Yang--Mills and cubic terms" | payload para 1, para 3 |
| F3 (major) | ghost-weight sentence of snippet (b) verbatim; heading keeps "one-loop shell" only together with it | payload para 1 |
| F4 (minor) | symmetry-zero-mode clause of snippet (b) verbatim; optional tree-mass note taken ("with a tree mass term added for the instance with delta J=0"); ADDED one sentence (not in the snippet): at commuting configurations the traceless common-diagonal deformations are non-symmetry tree zero modes with S_D != 0 in general (verified, see R2) | payload para 1, para 2 |
| F5 (minor) | "For \(\delta J=0\)" (snippet (b) verbatim) | payload para 1 |
| F6 (minor) | frontier mapping corrected here: the package relaxes review-252-r3 relaxation 2 (drop H2) jointly with relaxation 1 (H4) | this file, Target and status; ledger note |
| teeth | new `verify253_r2.py` (no `ensure_pd` in the F1 teeth): exact quadratic-form test shows the Fisher sign fails for indefinite Euclidean connection and Lorentzian scalar operators while E3 still holds; PD control holds; symmetry zero modes give S_D = 0; non-symmetry commuting zero modes give S_D != 0 | new script |
| scope sentence | "do not identify \(u\)" -> "do not identify \(u\) for that cover" (to keep it distinct from the commuting-mode example) | payload para 3 |

r1 files are untouched (`gen_payload_253.py` a4a5e2c2..., `payload_r1_crlf.tex` 91c0f269..., `verify253.py`
d383f438...). All r2 artifacts use new filenames.

## Result

Unchanged in substance from r1, narrowed as required by review-r1. In the normalised Gaussian conical-contact class
at finite N, about a configuration of the Yang--Mills and cubic terms of eq:Smatrix with background gauge fixing,
and for a tip carried by a fixed background displacement u, P = DA(X)[u]:

- (E2) S_D = -2 DGamma1(X)[u];
- (E3) d_eps S_D = Tr(G1 B G1 P) - Tr(G1 D2A[dX,u]) = -2 D2Gamma1(X)[dX,u], exactly, for any invertible A
  (positive definite or not, Euclidean or Lorentzian contraction);
- (E4) on the linearised one-loop shell, d_eps S_D = 2 D2S[dX,u] - 2<dJ,u>; for dJ = 0 it vanishes whenever u is a
  tree-Hessian zero mode. Symmetry zero modes (translations; gauge modes at tree solutions) give S_D = 0 identically,
  so the statement carries entropy only for non-symmetry zero modes; at commuting configurations (tree solutions of
  the Yang--Mills + cubic action) the traceless common-diagonal deformations are such modes and give S_D != 0. The
  one-loop equation of the gauge-fixed action carries the ghost sector at weight -2, so on the physical one-loop shell
  E4 holds for a ghost-weighted S_D, which is not treated as an entropy (the weighting tension, now stated in the
  payload).
- (E5, bounded companion, P fixed) the Fisher sign -1/2 Tr(G1BG1B) < 0 holds on the Euclidean section for positive
  definite A(X) with one sector or positive weights, and fails for indefinite A(X).

Classification (as review-r1): conditional reformulation / correctly scoped sub-lemma; not derivation-grade input
for the B missing step; closes nothing.

## Target and status

- **Problem B** (appH `sec:status-B`, L2199-2205, byte-intact; re-checked in the r2 generator): "Status: OPEN.
  Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the
  stationarity condition for the tensor block is not derived."
- **Original target** (appH Missing step L2225-2234; ch17 sequence item 5, completion item 2): derive dS_D = 0 from
  the microscopic dynamics for the allowed fixed-volume variations, with the area term, without presupposing the
  emergent metric and without ass:dictionary.
- **Dependencies:** as r1 (B-with-dictionary DERIVED only after A, ch17 L671-676; area half gated on F). This
  package uses neither.
- **Frontier mapping (F6 correction).** r1 said the package attempts review-252-r3 ranked relaxation 1. Correct
  statement: the package relaxes **relaxation 2 (drop H2, fixed P) jointly with relaxation 1 (H4, all-B -> on-shell
  class)**: the transported tip P = DA(X)[u] drops H2, and E4 restricts to the linearised one-loop shell. Neither
  relaxation alone gives the result: with H2 kept the shell form is the Fisher form (E5, no null direction for
  PD A), and with H4 kept (all B) the transported response is -2 D2Gamma1[dX,u], which vanishes for all dX only for
  u in ker Hess Gamma1. The integrator's ledger entry should use this wording.
- **Classification:** PROGRAMME-CONDITIONAL.
- **Discrepancies:** none between ch17 and appH on B's label.

## Source reading

Digest + targeted reads. Live appH sha1 re-verified 0dc6d437120c7cfbb92c6105a7d52646d00b4443 / 1,410,190 B (= PRE
pin; the generator pins both). Round-2 reads: review-r1.md (all findings, snippets, scope, ranked relaxations),
proposal-r1.md, JOURNAL.md, payload_src_r1.tex, gen_payload_253.py, verify253.py; appH L2436-2450 (anchor region,
item-252 scope paragraph) re-read. The r1 targeted reads (appH L2196-2450, L2832-2960, L3154-3330; ch03 L120-175;
ch17 L650-710; ledger ## 246/247/251/252; review-252-r3; frontier; scout 20261221-1544) are relied on unchanged; no
definition, assumption, scope or status passage is changed, so no full scan is required. No unreadable files.

## Research and reasoning

r1 sections 1-6 (E1-E5 derivations) stand; review-r1 re-derived E2-E5 by hand and independently. Round-2 additions:

### F1. Where the Fisher sign needs positive definiteness

For B = DA[w], Tr(G B G B) = sum_{ij} |B_ij|^2 / (lambda_i lambda_j) in the eigenbasis of A. If A > 0 every term is
>= 0 and the sum vanishes only for B = 0. If A has eigenvalues of both signs, mixed-sign pairs (i,j) contribute
negatively and the form can be negative on Ran DA. With weights, sum_s w_s Tr(G_s B_s G_s B_s) is positive for
w_s > 0 and PD A_s; for a negative weight (ghost -2) no sign follows. E3/E4 do not use positivity (they are
derivative identities for any invertible A). The Lorentzian contraction of def:matrix-coords-ext makes the scalar
operator sum_mu eta_mumu ad(X^mu)^2 indefinite for generic backgrounds, hence the Euclidean-section restriction.

`verify253_r2.py` R1 tests the sign **exactly** rather than by sampling: the form is the quadratic form w.M.w with
M_ij = Tr(G E_i G E_j), E_i = DA[e_i], and its sign on (ker DA)^perp is decided by the eigenvalues of M there.
(A first version sampled 20 random w and missed the negative directions at N = 3; recorded in JOURNAL.md. This is
itself a teeth lesson: random sampling under-detects the failure.) Results (seed 2532):
- Euclidean connection operator, m2 = 0.3 (no ensure_pd): spectrum [-15.50, 69.21] (N=2), [-13.65, 60.71] (N=3);
  E3 holds to 1e-5 relative; form minimum eigenvalue -2.49 (6/12 negative, N=2), -175.8 (13/32, N=3). CONTROL FIRED.
- Same backgrounds with ensure_pd (m2 = 16.80, 14.95): minimum eigenvalue +5.6e-2, +1.06e-1 (connection);
  +2.6e-3, +3.1e-3 (scalar). PASS. Positive-weight sum (1, 1/2): positive. PASS.
- Lorentzian scalar operator (eta = diag(-1,1,1,1), X^0 scaled by 2.5, m2 = 0.5): spectrum [-12.85, 6.92] (N=2),
  [-17.57, 33.03] (N=3); still quadratic in X (third difference 0); E3 holds; form minimum -1.15 (2/6), -4.87
  (11/26). CONTROL FIRED.

### F2. Degree <= 2 is a statement about the Yang--Mills + cubic terms

As review-r1: S_matter is an unspecified placeholder (appH L4809), so no degree statement is made for it. E1 is
asserted for the connection operator (with background gauge fixing), the ghost operator, and the operator
sum_mu[X^mu,[X^mu,.]] of a commutator-coupled scalar. R1 additionally confirms the Lorentzian scalar operator is
quadratic in X (the eta contraction does not change the degree).

### F3. Ghost weighting

The gauge-fixed one-loop effective action is Gamma_1 = 1/2 ln det A_conn - ln det A_ghost (+ scalars), i.e. ghost
weight -2 in units of 1/2 ln det. E4 is linear in sector weights: it holds for S_D summed with the same weights.
With physical weights, S_D contains -2 x (ghost term), which the manuscript does not treat as an entropy (appH
L2442-2446 already says "do not treat ghost-weighted sums as entropies"). With positive weights only, the shell is
that of a truncated functional. The payload now states this (snippet (b)); it is recorded as open relaxation 2 below.

### F4. Symmetry zero modes, and non-symmetry zero modes that carry entropy

- Translations X^mu -> X^mu + c^mu 1: every operator depends on X only through ad(X^mu) (the cubic term through
  [X,X] and ad(X)), so DA[c 1] = 0 and S_D = 0. They are tree zero modes everywhere.
- Gauge directions u = [Lambda, X]: A(U X U^dag) = Ad_U A(X) Ad_U^dag (background-covariant gauge fixing), so
  DA[[Lambda,X]] = [ad Lambda, A] and Tr(G [ad Lambda, A]) = 0 at **every** X (T6 of r1). They are tree zero modes
  only at tree solutions: differentiating DS(X)[[Lambda,X]] = 0 gives D2S[dX,[Lambda,X]] = -DS[[Lambda,dX]], which
  vanishes for all dX iff DS = 0. Hence the snippet's "at tree-level solutions" qualifier is exactly right.
- **Non-symmetry zero modes with S_D != 0 exist.** A configuration of commuting Hermitian matrices solves the tree
  equation of the Yang--Mills + cubic action (all commutators in DS vanish). The Hessian at such X annihilates
  every deformation that stays diagonal in the common eigenbasis (the quadratic Yang--Mills form is a sum of
  |[X^a,dX^b]-[X^b,dX^a]|^2 and the cubic Hessian a sum of traces of commutators, all zero for commuting
  matrices). The traceless such deformations are orthogonal to translations (trace part) and to gauge directions
  (off-diagonal), so they are not generated by the symmetries. For the scalar operator,
  S_D = -sum_{i != j} 2 sum_a (x_i^a - x_j^a)(u_i^a - u_j^a) / (sum_b (x_i^b - x_j^b)^2 + m^2),
  which is nonzero for generic eigenvalues and generic u. Hence "in general".
- `verify253_r2.py` R2 (N = 2, 3): DS = 0 exactly at commuting X; gauge and translation modes are tree zero modes
  there; S_D = 0 for translations (P = 0 exactly) and gauge modes in scalar, connection and ghost sectors; teeth:
  generic u gives S_D != 0 (|S_D| 0.22-34.5), and at a non-solution the gauge mode is not a tree zero mode
  (|HS u|/|u| = 7.85, 15.2); the traceless diagonal mode is a tree zero mode, lies outside the span of translations
  and gauge directions (relative residual 1.000), and gives S_D = -0.896, -3.71 (N=2 scalar, conn), -8.18, -34.5
  (N=3).

This answers one of review-r1's open items ("whether a non-symmetry tree zero mode with S_D != 0 exists for
eq:Smatrix"): yes for the Yang--Mills + cubic terms, at commuting configurations. It does **not** say that the
replica tip is carried by such a mode; the commuting backgrounds are the degenerate (rank-0 bivector) sector, and no
emergent-geometry reading is claimed.

### F5. delta J = 0 vs J = 0

Only dJ = 0 is used; the later "sourceless solution" (tree-carried cover) means J = 0. Payload now says "For
\(\delta J=0\)".

### Hypotheses and avenues (unchanged from r1 except as marked)

| Hypothesis | Relaxation | Explored? | Outcome |
|---|---|---|---|
| H2 fixed P (with H4) | transported tip, jointly with on-shell class | yes | E3, E4 (F6 wording) |
| PD / Euclidean / positive weights (E5 only) | indefinite A, Lorentzian, ghost weights | yes (r2) | sign fails for indefinite A (exact); E3/E4 unaffected |
| u a symmetry zero mode | non-symmetry zero modes | yes (r2) | commuting moduli: S_D != 0, vanishing response for dJ = 0 |
| positive weights on the shell | physical ghost weight -2 | partly (r2, stated) | E4 holds for ghost-weighted S_D; entropy assignment open |
| tip form unproven; u unidentified; regular u; fixed-volume class | as r1 | no | open (ranked below) |

## Claim classification

- E1 (degree <= 2 for connection with background gauge fixing, ghost, commutator-coupled scalar of the Yang--Mills +
  cubic terms; either eta): **established**. Matter term: **not covered**.
- E2, E3 (any invertible A): **established** within the normalised class.
- E4 (shell formula; vanishing for dJ = 0 and tree-zero-mode u; tree-carried S_D = -2<J,u>): **established**.
- Symmetry zero modes give S_D = 0: **established** (covariance argument + R2/T6).
- Commuting-configuration non-symmetry zero modes with S_D != 0 in general: **established** (explicit formula for the
  scalar sector; numerics for scalar and connection at N = 2, 3).
- E5 sign: **established** for Euclidean, PD A, one sector or positive weights; **false** for indefinite A
  (exact counterexamples); ghost-weighted sign: **unresolved** (no claim).
- Physical one-loop shell carries ghost-weighted S_D: **established**; its entropy reading: **unresolved**.
- Tip of the Tr rho_D^n cover is DA(X)[u]; which u: **unresolved / hypothesis**.

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`. Pure insertion, no existing text replaced. Anchor (unique, PRE
L2448, count 1, preceded by a CRLF blank line):
`\paragraph{The interface-deformed cone operator (model classification; not closure).}`.
Inserted immediately before it, i.e. after the item-252 paragraph closing "...Problem~B remains open and PROGRAMME
CONDITIONAL." (L2446). New text POST L2448-2517. Labels: `eq:Smatrix` (ch03), `ass:EE` (ch06:71), both verified to
exist once (review-r1 also verified). No new \label, \cite or bib change.

Deviations from the gatekeeper snippets (each explained): (i) "Write \(S\) for the bosonic action" -> "for the sum
of these terms" and "the Gaussian order of the bosonic action" -> "of the Yang--Mills and cubic terms": accuracy,
since F2 removes "bosonic action" as the defined object; (ii) one added sentence on commuting configurations
(F4 non-vacuity, verified in R2); (iii) the numerical sentence lists the r2 checks; (iv) "do not identify \(u\)
for that cover". Snippets (a), (b), (c) are otherwise verbatim (line breaks reflowed only).

```latex
\paragraph{The response with the tip carried by a displacement of the background, and its vanishing on the one-loop shell (derivation within the class; not closure).}
Keep the normalised class of the preceding paragraph at finite \(N\), with the Gaussian order taken
about a configuration \(X=(\hat X^\mu)\) of the Yang--Mills and cubic terms of
Equation~\eqref{eq:Smatrix}, background gauge fixing, and a constant regulator where one is needed
for each fluctuation operator \(A(X)\) to be invertible. These terms are polynomials of degree four
and three in the matrices, so the connection operator, the ghost operator and the operator
\(\sum_\mu[\hat X^\mu,[\hat X^\mu,\cdot\,]]\) of a scalar that enters only through commutators are
polynomials of degree at most two in \(X\), the cubic term contributing a part linear in \(X\); the
matter term of Equation~\eqref{eq:Smatrix} is not specified and is not covered. Write \(S\) for the
sum of these terms, \(\Gamma_1(X)=\tfrac12\ln\det A(X)\) for one sector and \(D\) for the derivative
along a displacement of \(X\), and let the tip operator be carried by a fixed displacement \(u\) of
the background,
\[
  P(X)=DA(X)[u] ,
\]
so that \(P\) changes with the background. This relaxes the hypothesis of the preceding paragraph that
\(P\) is independent of \(\varepsilon\). Then \(S_D=-\operatorname{Tr}(G_1P)=-2\,D\Gamma_1(X)[u]\), and for
\(X\mapsto X+\varepsilon\,\delta X\), with \(B=DA(X)[\delta X]\),
\[
  \partial_\varepsilon S_D
  =\operatorname{Tr}(G_1BG_1P)-\operatorname{Tr}\bigl(G_1\,D^2A[\delta X,u]\bigr)
  =-2\,D^2\Gamma_1(X)[\delta X,u]
\]
exactly, where \(D^2A\) does not depend on \(X\). The response is therefore minus twice the
linearisation at \(\delta X\) of the one-loop term \(D\Gamma_1\) of the field equation, paired with
the displacement that carries the tip.
It vanishes for every such \(u\) if and only if \(\delta X\) lies in the kernel of the Hessian of
\(\Gamma_1\). Every \(X\) solves the one-loop equation \(D(S+\Gamma_1)(X)=J\) for one source \(J\);
if \(\delta X\) solves the linearised equation with source \(\delta J\), then
\[
  \partial_\varepsilon S_D=2\,D^2S(X)[\delta X,u]-2\langle\delta J,u\rangle .
\]
For \(\delta J=0\) the response is \(2\langle\delta X,D^2S(X)\,u\rangle\), which vanishes for
every such \(\delta X\) whenever \(u\) is a zero mode of the tree-level Hessian; zero modes generated
by translations, and at tree-level solutions by gauge transformations, give
\(\operatorname{Tr}(G_1P)=0\) and hence \(S_D=0\). At a configuration of commuting matrices, which
solves the tree-level equation, the traceless deformations diagonal in a common eigenbasis are zero
modes of the tree-level Hessian that are not generated by these symmetries, and they give
\(S_D\neq0\) in general. For the one-loop equation of the gauge-fixed action \(\Gamma_1\) contains
the ghost sector with weight \(-2\), and these statements then hold for \(S_D\) weighted alike,
which is not treated here as an entropy. The term in \(D^2S\) is absent for a cover whose action
also carries \(u\) at order \(\tfrac1n-n\), that is \(nS(X)+(\tfrac1n-n)\,DS(X)[u]\). There
\(\partial_\varepsilon S_D=-2\langle\delta J,u\rangle\), but also \(S_D=-2\langle J,u\rangle\), which
vanishes at every sourceless solution, so at finite \(N\) that cover carries no entropy there.

With \(P\) held fixed at its value at \(\varepsilon=0\), the response is
\[
  \operatorname{Tr}(G_1BG_1P)=-2\,D^2\Gamma_1(X)[\delta X,u]+\operatorname{Tr}\bigl(G_1\,D^2A[\delta X,u]\bigr).
\]
In the variables \(\xi=(X,X\otimes X)\), in which \(A\) is affine, it is \(-2\) times the mixed Hessian
of \(\Gamma_1\) in \(\xi\), and, on the Euclidean section \(\eta=\delta\) with \(A(X)\) positive
definite and for one sector or positive weights, that Hessian takes the value
\(-\tfrac12\operatorname{Tr}(G_1BG_1B)<0\) on the direction of every deformation with \(B\neq0\), so
that it has no null direction with \(B\neq0\); the sign fails for an indefinite \(A(X)\). With \(P\)
fixed, on the shell in \(X\) the response is the expression above for \(\partial_\varepsilon S_D\) plus
the term \(\operatorname{Tr}(G_1\,D^2A[\delta X,u])\), which the tip that moves with the background
removes. The identities were checked numerically at \(N=2,3,4\) for the scalar and connection
sectors with the cubic term, on the one-loop shell at \(N=2,3\), with a tree mass term added for
the instance with \(\delta J=0\), and the sign and zero-mode statements at \(N=2,3\).

These statements are for finite \(N\), the Gaussian order of the Yang--Mills and cubic terms with
background gauge fixing, first order in \(\varepsilon\), one sector or a sum of sectors with
\(\Gamma_1\) and \(S_D\) weighted alike, a tip of the stated form and the continuation in \(n\) of the
paragraph on the replica insertion identity. They do not show that the cover of
\(\operatorname{Tr}\rho_D^n\) has a tip of this form, do not identify \(u\) for that cover or show
that it is a zero mode of the tree-level Hessian, and do not use or identify the fixed-volume class. They do not treat
ghost-weighted sums as entropies or the Poisson limit, and they do not derive
Assumption~\ref{ass:EE}. Problem~B remains open and PROGRAMME
CONDITIONAL.

```

**Stale passages elsewhere:** none (as r1; the item-252 text is explicitly for epsilon-independent P).

## Verification scripts

Folder `proposals/253-b-trace-bgp-on-shell/` (r1 files retained unchanged).

| File | sha1 | Size | Checks |
|---|---|---|---|
| `verify253.py` (r1, unchanged) | d383f438a84a05a7dd8c4b2e09f1cc18d35e3921 | 22,796 B | T1-T6, 97 checks, 27 controls |
| `verify253_r2.py` (new; imports the Model of verify253) | 30e9ecf79761c34fa7088c8123bb8e23a41d1d8a | 11,427 B | R1 (F1 teeth, exact form), R2 (F4) |
| `verify253_r2_output.txt` | dbc2bec25dd2b668dc757d289ad5e5e2b9f520f6 | | its output |
| `gen_payload_253_r2.py` | 44076956ba591fe71feafdc37f68e3ff1b937e85 | 7,156 B | kit generator r2 |
| `gen_output_r2.txt` | 82504fd8a856b77211887e78969d215ff97524f1 | | generator output |
| `payload_src_r2.tex` | a6fe8d5cb5841669755b0515231420c8209ed6e8 | 5,237 B | LF source |
| `payload_r2_crlf.tex` | 4466852a337a906fe07e33557690aadeccd2eb5a | 5,307 B, 70 CRLF | CRLF payload |
| `appH-spliced-r2.tex` | 314995f2b53bc1e14aeeba43e18fe0a885b23a5f | 1,415,497 B | spliced file |
| `cert_253_r2_output.txt` | | | compile certificate |

Generator guards: kit `check_payload` (22 kit controls FIRED) + r1 extra guards (backslash survival with \rho -> CR
and \langle -> TAB controls; label words; single PROGRAMME; no label/cite; 4/4 displays; source line length) + new
r2 guard **review-wording**: 12 required phrases (F1-F5) present and 5 superseded phrases ("bosonic action",
"bosonic part", "sourceless shell", "shell of \(\Gamma_1\) in", "contains no deformation") absent, whitespace-
normalised; controls: removing "positive weights" fires, injecting "the bosonic action" fires, and the r1 payload
fails it (12 missing + 5 forbidden). NEED list extended by `\sum_\mu`, `\eta=\delta`, `\cdot`.

Reproduction pack (repo root):

```
python proposals/253-b-trace-bgp-on-shell/verify253_r2.py
  -> ALL R2 CHECKS PASSED (42 checks, 12 controls fired)     [rc 0, < 1 min]
     R1 indefinite Euclidean conn (m2=0.3): form min eig -2.490e+00 (N=2), -1.758e+02 (N=3)  CTRL-FIRED
     R1 indefinite Lorentzian scalar:       form min eig -1.146e+00 (N=2), -4.868e+00 (N=3)  CTRL-FIRED
     R1 E3 holds for indefinite A (4 cases); PD conn/scalar form min eig > 0; positive-weight sum > 0
     R2 S_D = 0 for translations and gauge zero modes at commuting solutions (scalar, conn, ghost)
     R2 commuting traceless diagonal zero mode: S_D = -0.8957, -3.7118 (N=2), -8.1828, -34.473 (N=3)
python proposals/253-b-trace-bgp-on-shell/verify253.py      (r1, unchanged)
  -> ALL CHECKS PASSED (97 checks, 27 controls fired)
python proposals/253-b-trace-bgp-on-shell/gen_payload_253_r2.py
  -> payload guards: CLEAN; 22 kit CTRL-FIRED; 7 extra CTRL FIRED (incl. review-wording)
     PRE   sha1 0dc6d437120c7cfbb92c6105a7d52646d00b4443  1410190 B
     INS   sha1 4466852a337a906fe07e33557690aadeccd2eb5a  5307 B  CRLF=70
     POST  sha1 314995f2b53bc1e14aeeba43e18fe0a885b23a5f  1415497 B
     anchor PRE line 2448, POST line 2518; payload POST lines 2448-2517
     POST independently recomputed by slicing: MATCH
python scripts/payload_kit.py cert <scratch-outside-repo> \
   chapters/appH-microscopic-proofs.tex=proposals/253-b-trace-bgp-on-shell/appH-spliced-r2.tex \
   --probe "tip carried by a displacement" --probe "no null direction" --probe "commuting matrices"
  -> rc=[0, 0, 0, 0]; undefined citations 0, undefined references 0, multiply defined 0
     Overfull hbox: total 0, > 2.0pt 0, max 0.000pt; 593 pages; probes 1, 1, 10
     git diff --check rc=0; trailing-space control FIRED; CERT PASS
```

Independent POST (outside the generator): `pre[:i] + payload + pre[i:]` with i = index of the anchor gives sha1
314995f2... / 1,415,497 B, byte-equal to `appH-spliced-r2.tex`; payload CR 70 / LF 70 / CRLF 70, no BOM.

Parameter coverage / off-default: R1 uses m2 = 0.3 (indefinite), ensure_pd values 16.80/14.95, Lorentzian m2 = 0.5
with X^0 scaled 2.5; R2 uses random commuting backgrounds at N = 2, 3. Any seed should keep R1 teeth firing as
long as A is indefinite on the chosen background (the generator of the failure is a mixed-sign eigenpair with
nonzero DA coupling); the gatekeeper's independent run (m2 = 0.3, Lorentzian scalar) found the same failure.

## Decisions Taken

1. **Snippets used verbatim** except the four accuracy/consistency deviations listed in Proposed changes; each keeps
   the review's intent and removes a now-undefined object or an ambiguity.
2. **Added the commuting-configuration sentence.** Reason: F4 shows the vanishing statement is vacuous for symmetry
   modes; exhibiting non-symmetry zero modes with S_D != 0 for the Yang--Mills + cubic terms shows it is not vacuous
   for the action itself, which favours the derivation route (the transported-tip class has entropy-carrying
   on-shell content). Rejected: leaving non-vacuity open (it is a one-line exact fact with a closed formula).
   The sentence makes no claim that the replica tip is such a mode.
3. **Exact form test instead of sampling** for the F1 teeth, after sampling missed the N = 3 failure.
4. **F6** is corrected in the proposal text and handed to the ledger entry; no payload change.

## Milestone assessment

Routine. Correctly scoped conditional sub-lemma; no critical-path step derived. Not a breakthrough.

## Status-label recommendation

Critical-path set from ch17 L650-710 and the ledger: A, B, C, D1, E, F, G-derived, N. Affected: Problem B, unchanged
(OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL). No label change proposed.

## Author decision needed

None.

## Remaining open step

Ranked derivation-first (review-r1 ranking adopted, updated with r2):

1. **Derive the tip form P = DA(X)[u] for an actual Tr rho_D^n cover** with n-copy-class normalisation; candidate:
   the algebra replica (cover background X_n). Matrix-side, ungated; makes E3/E4 apply to the entropy itself. r2
   transfers: if the derived u is a non-symmetry tree zero mode (as the commuting moduli are), E4 gives dS_D = 0 on
   the dJ = 0 shell with S_D != 0.
2. **Ghost/entropy weighting** (F3): a gauge-invariant entropy assignment for the ghost sector (edge/contact
   treatment) so that the physical one-loop shell and S_D carry the same weights.
3. **Singular (continuum) u** lifting the finite-N degeneracy S_D = -2<J,u> of the tree-carried cover; gated on F
   for the emergent-metric reading.
4. **Residual 2<dX, D2S u>** for the first-order Poisson-structure cone u on the fixed-volume TT class.
5. **Fixed-volume class in fluctuation space.**
6. Record only: second order in eps; H1 relaxations; ghost-weighted Fisher sign.

## Special instructions for the gatekeeper

- Do not assert that dS_D = 0 is derived for the Tr rho_D^n cover, that the replica u is a commuting modulus, or
  that the commuting backgrounds carry geometry.
- Re-check the added commuting-configuration sentence: DS = 0 at commuting X for Yang--Mills + cubic; the Hessian
  kernel contains the traceless common-diagonal deformations; they are orthogonal to translations and gauge
  directions; S_D != 0 from the closed scalar formula above.
- Re-run `verify253_r2.py`; check that the R1 teeth use no `ensure_pd` before the CONTROL lines and that the form is
  tested by exact eigenvalues on (ker DA)^perp.
- Confirm the four snippet deviations are accuracy-preserving.
- Right margin: cert 0 Overfull; longest body source line <= 120 B (guard), kit long-inline guard clean.
