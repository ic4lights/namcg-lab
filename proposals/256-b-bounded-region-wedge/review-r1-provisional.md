VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: SME-CONSULT | PROGRESS: first | OPEN: 0/1

## Verdict
The central identities and the small-ball geometry are correct, and I re-derived them by a different route at off-default parameters. The package is honestly scoped as a sub-lemma that depends on the premise P_A. One payload sentence states a false universal claim (major, F1) and four minor wording fixes are needed. Milestone M1 is not warranted, because the step that would close B's missing step is exactly the premise that is assumed.

## Source reading
**Mode: digest + targeted reads.** This is not a full scan.

- **Digest.** `DIGEST CURRENT`, which is vacuous on this dirty tree. I hashed the live appH directly: `880697581c5247a78c67c0dae838c3fc061cb2df`, 1,432,597 B, equal to PRE.
- **3(d), applied as the 2026-10-15 directive requires.** I read in full every hunk of `git diff -U0 -- chapters bib` (items 252-255):
  - appH L2255-2257;
  - appH L2372-2704, the whole 252-255 block.
  - No contradiction with the payload.
- **Read in full:**
  - appH L2196-2370 (B ledger entry, missing step, counted family, fixed-volume correction);
  - L3089-3110 (the "which first law" paragraph, including the Problem-F dependence sentence at L3100-3103);
  - L3153-3188 (replica cone coefficient, normalisation, the `eq:deltaA-G`/Jacobson use);
  - L3213 and L3226 (`R_G^(1) = -2 Box_Gbar delta ln rho`, consistent with `R1 = Box tau`);
  - L3354-3377 (Moser variables, `frakJ`);
  - L3487-3576 (Rényi trace, nonconstant-Theta modular flow, rotation-covariant directions, the DtN area formula);
  - ch06 `ass:EE` (L60-100); ch08 `ass:emergent-op` (L280-300); ch03 `eq:Smatrix` and `ass:dictionary`; ch04 `ass:lorentzian`;
  - ch17 L650-712; ledger `## 255`; review-255-r2 (scope and relaxations); MILESTONE.md; the proposal and its JOURNAL.
- **3(c) claim verified.** The payload inserts one conditional paragraph. It changes no definition, assumption, scope statement or status passage. It identifies the balls with the diamonds of `ass:EE` through `ass:emergent-op` and `ass:dictionary`, which is the convention the manuscript already uses for the wedge (L3541, L3576). The full scan of 3(c) is not triggered.
- **3(b) and 3(a).** 3(b) does not apply because no M-code is assigned. Ordinal 171 is not a 5th item, so 3(a) does not apply either.
- No unreadable files.

## Claim under review
**Claim.** All statements hold in the Poisson limit, at first order about the constant block, with `G^{-1} = Theta Theta^T`, on the Euclidean section.
- (i) The linearised Ricci identity holds: `R1_{mu nu} = 1/2 d d tau - sym(wbar grad J)` and `R1 = Box_Gbar tau`, where `J_nu = wbar_{a nu} frakJ1^a`. Here `frakJ1` is the linearised tree-level equation, which is identically the linearised Yang-Mills equation.
- (ii) Small-ball geometry: `dA|_V = -(2pi/15) l^4 R_Pi - (pi/105) l^6 Lap R_Pi + O(l^8)`, the same for chart balls and geodesic balls. On `delta rho = 0` this equals `(4pi/15) l^4 d1 frakJ1^1 + O(l^6)`. Over all hyperplanes and all points it vanishes if and only if `frakJ1 = 0`, given decay.
- (iii) Under premise P_A, the fixed-volume stationarity of the `LUV^2` term on small balls is equivalent to the linearised tree-level equation.

**Original target.** Problem B. Ledger (appH L2203-2205), verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived." The missing step (L2225-2234) is to derive `delta S_D = 0` for the allowed fixed-volume variations from the microscopic dynamics, and to establish the area contribution and its relation to the emergent metric. ch17 item 5 and the done-criterion (L707-710) match. The critical-path set is A, B, C, D1, E, F, G-derived, N, unchanged; no discrepancy between ch17 and the ledger.

## Checks performed
**Independent re-derivation (my scratch scripts, outside the repo, Christoffel route rather than the researcher's `V_b` route):**
- I built `G = omega^T omega` with `omega = wbar + eps F`, `F = d varpi` and random degree-3 integer `varpi`. I ran it at `(theta1, theta2) = (-3/7, 5/3)` with seed 7, and at `(9/2, -2/5)` with seed 123. In exact arithmetic:
  - `delta G = -(F wbar + wbar F)`;
  - `tau = -2 drho/rhobar`, using `rho = Pf(omega)`;
  - the linearisation of the Moser `frakJ = rho^{-1} d_mu(rho G^{mu nu})` equals `Thetabar^{mu a} d_a dTheta^{mu nu}`. It is in fact exact nonlinearly: `d_mu(rho Theta^{mu nu}) = 0` gives `frakJ^nu = Theta^{a mu} d_mu Theta^{a nu}`, the Poisson limit of `[X,[X,X]]`;
  - the Ricci identity holds, and the flipped sign fails (tooth);
  - `R1 = Box_Gbar tau`, with `Box_Gbar` the positive Laplace-Beltrami operator, consistent with appH L3213;
  - a direct 3D curvature of the induced metric on `x2 = 0` gives `R_Pi = Box tau - th1^2 d2^2 tau - 2 d1 frakJ1^1`, for all x.
- By hand: Gauss at first order (the `K^2` terms are second order), with `n = theta1 d2`, gives `Ric1_22 = 1/2 d2^2 tau + th1^{-2} d1 frakJ^1`. This reproduces the slice formula and the coefficient `(4pi/15)`.
- **Ball coefficients.**
  - Chart balls: an exact sympy integral with a generic symmetric degree-4 `h` on flat R^3, at an off-origin centre with random seed, reproduces the display exactly, with no `l^2` term.
  - Gauge `h = L_xi delta`: `dA|_V = 0`, while `dA` alone is nonzero.
  - By hand with conformal `h = 2 phi delta`: `phi = c r^2` gives `16 pi c/5 = -(2pi/15)(-24c)`, and `phi = c r^4` gives `32 pi c/7 = -(pi/105)(-480c)`. This fixes the sign: `Lap` is `+nabla^2`.
  - Geodesic balls: the 3D Gray expansions give `4pi l^2 (1 - R l^2/18 - l^4 Lap R/(4·175)...)` and `V = (4pi/3) l^3 (1 - R l^2/30 - l^4 Lap R/700)`. Then `-(2pi/9) + (4pi/45) = -(2pi/15)` and `-(pi/75) + (2pi/525) = -(pi/105)`.
  - The slice is three-dimensional, so the 3D coefficients are the right ones. The chart/geodesic equality follows from the criticality of the round sphere, since the term `-(2/l) dV` cancels the boundary displacement.
- **Converse.** `Ric1(k) ∝ u J + J u` with `u = wbar k ≠ 0` for `k ≠ 0` forces `J(k) = 0`. A `J` that vanishes at infinity is bounded, hence tempered, so it is a polynomial and therefore zero. Polarisation of `Ric1(n,n)` over all `n` on `tau = 0` is correct.
- **Stokes.** `∫_{dD} iota* d varpi = 0` on a closed `dD`. I checked by hand that the `(d1, d3)` surface element has relative area change `-(theta1 F12 + theta2 F34) = theta1 theta2 delta rho`, independent of `F13`.
- **Cubic term.** `Tr(C[X,X]X)` is totally antisymmetric by cyclicity. The equation of motion at a central `[X,X] = i Thetabar` is `∝ eps_{mn l s} Thetabar^{mn} v^s`, whose matrix has Pfaffian `4 th1 th2`, so `det = 16 th1^2 th2^2`. This is consistent with appH L4178 (the "C = 0 central constant-Theta branch").
- **Signature.** The work is on the Euclidean section, `eta = delta`, which the payload states. `R_Pi = -2 Einstein_E(n,n)` continues to `2 G_00` only via `ass:lorentzian`, which the payload also states.

**Reproduction pack, re-run (all outputs identical to the recorded files after CR normalisation):**
- `verify256.py` A 29, B 14, C 6, D 6, E 43 PASS;
- `check_frakJ` 4 PASS;
- `check_C3` ALL PASS;
- `check_quoted_256` `QUOTE-CHECK PASS (23 quotes, 4 controls)`;
- `payload_kit selftest` PASS (23 controls);
- the generator reproduces INS `bf5278ba…` (8,508 B, CRLF = 94) and POST `811d4b36…` (1,441,105 B).

**My independent splice.** The anchor occurs exactly once and is preceded by a blank line. `pre[:i] + payload + pre[i:]` gives sha1 `811d4b362543cdf039229012b8f3eb7f7af63ba7`, 1,441,105 B, byte-equal to `appH-spliced-r1.tex`. The payload equals the CRLF form of the LF source, with 0 bare LF, 0 non-ASCII and 0 control bytes.

**Certificate.** `payload_kit cert` gives CERT PASS: 601 pages, 0 undefined, 0 multiply defined, 0 Overfull hbox (max 0.000pt), probe hit, and the diff-check control FIRED.

**Payload hygiene:**
- labels used: `ass:EE`, `ass:dictionary`, `ass:emergent-op`, `ass:lorentzian`, `eq:Smatrix` (all resolve);
- no `\label` and no `\cite`;
- one "PROGRAMME" and one scoped status sentence;
- none of Jacobson, Rivelles, Steinacker, Frenkel, Hartnoll, Mazenc or Hampapura appears, so the unverified literature mentions are not in the payload;
- no process language and no label change.

**Literature.**
- Rivelles, arXiv:hep-th/0212262: I fetched and read the body. Eqs. (19)-(20) give the linearised Ricci tensor of the first-order-in-θ metric about flat space, `R_{mu nu} = 1/4(theta_mu^a d_a d^b F_{b nu} + (mu<->nu) + 1/2 eta theta^{ab} Box F_{ab})`. The paper states that Ricci and the scalar curvature vanish on the Maxwell shell while Riemann does not.
- Steinacker, arXiv:0708.2426: abstract only. The body is not independently verified.

## Findings
**F1 (major). Payload, paragraph "Balls", sentence "…and is not zero for directions with \(\delta\rho=0\) that violate the linearised equation."**
- Finding: the sentence is false as a universal statement. The `l^4` term is `(4pi/15) l^4 d1 frakJ1^1(p)`. A direction that violates the equation only away from p, or that has `d1 frakJ1^1(p) = 0`, gives zero at that p and that plane. The iff holds only over all planes and points, as the later paragraph correctly says.
- Required action: replace it with "and need not vanish for directions with \(\delta\rho=0\) that violate the linearised equation near \(p\)" (snippet below). Result item 2 of the proposal ("nonzero off it") carries the same overstatement; read it as "nonzero for the sampled off-shell directions".

**F2 (minor). Payload, "Entropy": "This is the extension to bounded regions of the area formula of the paragraph on the Dirichlet-to-Neumann data".**
- Finding: the DtN formula (L3570-3572) is stated for the wedge and for rotation-invariant `varpi` only. P_A extends it to bounded regions and to arbitrary `varpi`. As written, the sentence understates what the premise assumes.
- Required action: use the snippet below. The required phrase "it is not derived here" is kept.

**F3 (minor). Attribution of (I2).**
- Finding: the same structure, Ricci equal to the symmetrised θ-contraction of the derivative of the Maxwell equation plus a trace term, vanishing on shell with nonzero Riemann, is published in Rivelles 2003, eqs. (19)-(20). That result is in the flat, first-order-in-θ expansion. The payload's version (finite constant `Thetabar`, `G = (Theta Theta^T)^{-1}`, anisotropic `Gbar`) is a generalisation, not new in kind. The payload claims no novelty, but a reader would infer it.
- Required action: add one attributive clause, for example "(the analogous statement to first order in \(\Theta\) about flat space is in~\cite{…})". It needs a new BibTeX entry checked with `citecheck.py`, or `Steinacker2010` (already in the bib) if the SME confirms it states the constant-background version.

**F4 (minor). Notation.**
- Finding: `\Delta` in the ball display is undefined, and the `l^6` coefficient depends on its sign (`+nabla^2`, as I verified). The "All reflection planes" sentence uses `\Box` for the matrix-model operator of the Rényi paragraph, which equals `-\Box_{\bar G}`, in the same paragraph as `\Box_{\bar G}`.
- Required action: define `\Delta` (snippet below). The `\Box` reference is acceptable because it cites the Rényi paragraph.

**F5 (minor). Payload, "Entropy": the one-loop sentence.**
- Finding: the cited paragraph (L2448-2517) is at finite N and records that it does not treat the Poisson limit (L2515). Reading its source as a source of `frakJ_(1)` takes a Poisson limit that is not derived, and the `d1(source)` form holds only on `delta rho = 0`.
- Required action: make it conditional (snippet below).

**F6 (record, no action).**
- The proposal-only material (C3, the all-order `kappa_k` argument, the spectral-projector reading, the Rivelles and Steinacker abstracts) is correctly kept out of the payload.
- Review-255's lead (1) said the bounded-region boundary term is "generically nonzero". That referred to a 2D patch of Σ, which is not an entangling surface. The merged L2691-2692 statement stays true as a statement about the area of a patch, so there is no PRIOR-CLAIM-ERROR.

**Milestone and flags.**
- **M1 is not warranted.** Trigger 1 requires deriving an important remaining step. The B missing step has two parts:
  - (a) derive `delta S_D = 0` from the dynamics;
  - (b) establish the area contribution and its relation to the emergent metric.

  The package assumes (b) for bounded regions; that assumption is P_A. It obtains only the `LUV^2` part of (a), conditionally, and leaves the modular and state term (`delta<H>`), the log and finite terms, and the one-loop balance open. What it derives unconditionally is:
  - a linearised geometric identity of known type (Rivelles);
  - the standard small-ball expansion (Gray; Jacobson 2016).

  The result is a valuable sub-lemma that links fixed-volume area stationarity to the matrix equation of motion on `delta rho = 0`. It is not a derived critical-path step.
- **No other trigger.** There is no new no-go (M2), no merged error (M3), no label change (M4) and no structural change (M5).
- **No BREAKTHROUGH.**
- **No label change** is implied or applied.

## Scope of what is established
**Established identities** (Poisson limit, first order, constant block, `G^{-1} = Theta Theta^T`, Euclidean section):
- the linearised `frakJ` equals the linearised Yang-Mills equation;
- `Ric1 = 1/2 dd tau - sym(wbar grad J)` and `R1 = Box_Gbar tau`;
- the `R_Pi` formula;
- the 3D small-ball `dA|_V` through `l^6`, the same for chart and geodesic balls;
- on `delta rho = 0`: `dA|_V = (4pi/15) l^4 d1 frakJ1^1 + O(l^6)`;
- the all-plane iff, given decay;
- the constant block is a tree solution only if `C_antisym = 0`.

**Conditional (PROGRAMME-CONDITIONAL):** the entropy reading, on P_A, `ass:dictionary`, `ass:emergent-op` and `ass:lorentzian`.

**Still open:**
- P_A and its coefficient (F-gated);
- the full `delta S_D` of a ball (state term, log and finite terms);
- the one-loop balance;
- the `delta rho != 0` sector. On the tree-level shell `Ric1 = 1/2 dd tau ≠ 0`, so G is not Ricci-flat there.
- nonconstant backgrounds, second order, Moyal corrections;
- `ass:EE`.

Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

**Open relaxations, ranked by how promising they look for the infrared / full-GR derivation:**
1. **Relax H7, derive P_A's locality.** Show in the Poisson-limit Gaussian theory that the `LUV^2` term for a smooth closed entangling surface is a fixed coefficient times `A_G(dD)`, independent of the region, including the cut or edge sector of the matrix algebra. This is ungated for locality and F-gated for the value. It is the one input that would turn this sub-lemma into a derivation of the area part of B.
2. **Relax H3, nonconstant backgrounds.** Find the covariant analogue of (I2) about tree-level solutions with `dTheta ≠ 0`. This is ungated and is the direct full-GR lever. It merges with `B.stationarity-nonconstant-theta-ww-dagger-phi-j`.
3. **Relax H6, the state term.** Compute the first-order modular expectation for a ball and test the balance against `(4pi/15) l^4 d1(source)`. The structure is ungated; the comparison of `G_A` with `G_T` is F-gated.
4. **Relax H8, the `tau` sector.** On shell `Ric1 = 1/2 dd tau`. Ask whether all-plane stationarity forces `tau = 0` (C3). This needs P_A off `delta rho = 0` and the K6 convention, and it touches the scalar mode (Problem C).
5. Second order; the Lorentzian reading without `ass:lorentzian` (E-gated).

## SME consultation request
1. Does Steinacker, JHEP 0712:049 (arXiv:0708.2426), or Steinacker, CQG 27 (2010) 133001 (bib key `Steinacker2010`), state that the effective metric `G` of a Poisson or matrix background is Ricci-flat at linear order for on-shell U(1)/Poisson fluctuations about a constant-θ background? If so, give the exact equation and whether it includes the `delta rho` (conformal / `tau`) term, `Ric1 = 1/2 dd tau`.
2. Is the general identity `Ric1[G] = 1/2 dd tau - sym(wbar d J)`, for `G = (Theta Theta^T)^{-1}` about a constant, anisotropic, invertible `Thetabar` at finite θ, published anywhere (Steinacker, H.S. Yang, Rivelles follow-ups)? Which reference is the most appropriate single attribution for F3?
3. Is the leading `LUV^2` coefficient of heat-kernel-regulated entanglement entropy for a smooth closed entangling surface of a Laplace-type operator on a smooth background the flat-cone value times the area, with no shape dependence at that order (as context for P_A; not for citation in this payload)?

## Recommended disposition
Revise, then integrate: apply F1 (required), and F2, F4 and F5 (minor, required). Resolve F3 after the SME answer by adding one citecheck-verified attribution clause. Regenerate the payload, guards, cert and POST, and re-run `check_quoted_256` with any changed quotes.

## Corrected snippet
No new physics or assumptions are needed.

F1, replacing "and is not zero for directions with \(\delta\rho=0\) that violate the linearised equation.":
```latex
which vanishes through order \(\ell^6\) wherever \(\mathfrak J_{(1)}=0\) near \(p\), and need not vanish for
directions with \(\delta\rho=0\) that violate the linearised equation near \(p\).
```
F2:
```latex
This extends the area formula of the paragraph on the Dirichlet-to-Neumann data, stated there for the wedge and
rotation-invariant \(\varpi\), to bounded regions and arbitrary \(\varpi\), and it is not derived here.
```
F4, after the first ball display:
```latex
with \(R_\Pi\) the scalar curvature of the induced metric and \(\Delta\) the Laplace--Beltrami operator of the flat
metric that \(\bar G\) induces on \(\Pi\), for both definitions.
```
F5:
```latex
If the linearised equation carries a source, \(\mathfrak J_{(1)}=s\), as the one-loop equation of the paragraph on
the response with the tip carried by a displacement of the background would in a Poisson limit not taken here, then
on \(\delta\rho=0\) the area term at fixed volume is \(\tfrac{4\pi}{15}\ell^4\partial_1s^1(p)+O(\ell^6)\).
```
F3: one attributive parenthesis with a citecheck-verified key, chosen after the SME answer.

**Files:**
- Proposal: `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\256-b-bounded-region-wedge\proposal-r1.md`
- Spliced candidate: `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\256-b-bounded-region-wedge\appH-spliced-r1.tex`
- My checks: `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk256\ric.py`, `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk256\ball.py`, `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk256\post.py`
