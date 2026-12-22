VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/1

## Verdict
The proposal's central identities and the small-ball geometry are correct; I re-derived them by a different route at parameters other than the proposal's defaults. The package is honestly scoped as a sub-lemma that rests on the stated premise P_A. One payload sentence makes a false universal claim (F1, major), and four minor fixes are needed. F3 is now resolved concretely after the SME answer. Milestone M1 is not warranted, because the area contribution that the missing step asks for is exactly the assumed premise.

## Source reading
**Mode: digest + targeted reads.** This was not a full scan.

- **Digest.** `make_digest --check` printed DIGEST CURRENT, which proves nothing on this dirty tree. I hashed the live appH directly: sha1 `880697581c5247a78c67c0dae838c3fc061cb2df`, 1,432,597 B, which equals the proposal's PRE.
- **3(d), applied as the 2026-10-15 directive asks.** I read in full every hunk of `git diff -U0 -- chapters bib`, which covers items 252–255: appH L2255–2257 and L2372–2704. None contradicts the payload.
- **Read in full:**
  - appH L2196–2370: the B ledger entry, the missing step, the counted family and the fixed-volume correction.
  - appH L3089–3110, including the Problem-F dependence sentence at L3100–3103.
  - appH L3153–3188, L3213, L3226, L3354–3377 and L3487–3576.
  - ch06 `ass:EE`; ch08 `ass:emergent-op`; ch03 `eq:Smatrix` and `ass:dictionary`; ch04 `ass:lorentzian`; ch17 L650–712.
  - Ledger `## 255`, review-255-r2, MILESTONE.md, the proposal, its JOURNAL, and `sme-consult-r1.md` (read in full).
- **3(c) is not triggered, as the proposal says.** The payload is one conditional paragraph and changes no definition, assumption, scope statement or status passage. It identifies the balls with the diamonds of `ass:EE` through `ass:dictionary` and `ass:emergent-op`. That is the same convention the manuscript already uses for the wedge (L3541, L3576).
- **3(b) and 3(a) do not apply.** No milestone code is assigned, and ordinal 171 is not a fifth item.
- No unreadable files.

## Claim under review
**Claim.** All statements hold in the Poisson limit, at first order about the constant block, with `G^{-1} = Theta Theta^T`, on the Euclidean section.
- (i) The linearised Ricci tensor of G is `R1 = 1/2 dd tau - sym(wbar grad J)`, with `R1 = Box_Gbar tau` and `J_nu = wbar_{a nu} frakJ1^a`. Here `frakJ1`, the linearised tree-level equation, is identically the linearised Yang–Mills equation.
- (ii) For small balls, `dA|_V = -(2pi/15) l^4 R_Pi - (pi/105) l^6 Lap R_Pi + O(l^8)`, the same for chart balls and geodesic balls.
  - On `delta rho = 0` this becomes `(4pi/15) l^4 d1 frakJ1^1 + O(l^6)`.
  - It vanishes over all hyperplanes and points if and only if `frakJ1 = 0`, given decay.
- (iii) Under P_A, the fixed-volume stationarity of the `LUV^2` term on small balls is equivalent to the linearised tree-level equation.

**Original target.** Problem B. The ledger label (appH L2203–2205) reads verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **Missing step (L2225–2234):** derive `delta S_D = 0` for the allowed fixed-volume variations from the microscopic dynamics, and establish the area contribution and its relation to the emergent metric.
- **Chapter 17:** item 5 and the done-criterion (L707–710) agree with the ledger.
- **Critical-path set:** A, B, C, D1, E, F, G-derived, N, unchanged. No discrepancy between ch17 and the ledger.

## Checks performed
**Independent re-derivation.** My scratch scripts use the Christoffel route rather than the researcher's V_b decomposition. They build `G = omega^T omega` with `omega = wbar + eps d varpi`, using a random degree-3 `varpi`. I ran them at `(theta1, theta2) = (-3/7, 5/3)` with seed 7 and at `(9/2, -2/5)` with seed 123. All of the following hold exactly:
- `delta G = -(F wbar + wbar F)`.
- `tau = -2 drho/rhobar`, with `rho = Pf(omega)`.
- The linearisation of the Moser `frakJ` equals `Thetabar^{mu a} d_a dTheta^{mu nu}`. This is in fact exact beyond linear order, because `d_mu(rho Theta^{mu nu}) = 0`.
- The Ricci identity holds, and the flipped-sign tooth fails as it should.
- `R1 = Box_Gbar tau`, which agrees with L3213.
- The direct 3D curvature of the induced metric on the slice `x2 = 0` gives `R_Pi = Box tau - th1^2 d2^2 tau - 2 d1 frakJ1^1`.

**Gauss equation, by hand.** With `n = theta1 d2`, `Ric1_22 = 1/2 d2^2 tau + th1^{-2} d1 frakJ^1`. This gives the coefficient `4pi/15`.

**Ball coefficients.** The slice is three-dimensional, so the 3D expansion applies.
- **Chart balls.** An exact integral for a generic symmetric degree-4 `h`, centred off the origin, matches the display, with no `l^2` term.
- **Gauge tooth.** For pure gauge, `dA|_V = 0` while `dA` alone is nonzero.
- **Conformal check by hand.** With `phi = c r^2` and `phi = c r^4` this fixes `Lap = +nabla^2`.
- **Geodesic balls.** The Gray expansions give `-(2pi/9) + 4pi/45 = -2pi/15` and `-(pi/75) + 2pi/525 = -pi/105`. Chart and geodesic balls agree because the round sphere is critical for area at fixed volume.

**Converse (Fourier).** For `k ≠ 0`, `u = wbar k ≠ 0`, so `u J + J u = 0` forces `J(k) = 0`. A `J` that vanishes at infinity is tempered, so `J` is a polynomial and hence zero. Polarisation over all hyperplanes is valid.

**Stokes, surface element and cubic term.**
- Stokes on closed `dD`: verified.
- The `(d1, d3)` surface element changes by the relative amount `theta1 theta2 delta rho`: verified.
- In the cubic term only the totally antisymmetric part of C enters, and `det = 16 th1^2 th2^2`: verified.

**Signature.** Everything is on the Euclidean section, as stated. The Lorentzian reading goes through `ass:lorentzian`, as stated.

**Reproduction pack, re-run.** All outputs are identical to the recorded ones.
- `verify256.py`: A 29, B 14, C 6, D 6, E 43 PASS.
- `check_frakJ`, `check_C3`: PASS. `check_quoted_256`: 23 quotes, 4 controls, PASS.
- Kit selftest: PASS.
- The generator reproduces INS `bf5278ba…` (8,508 B, 94 CRLF) and POST `811d4b36…` (1,441,105 B).
- My own splice: the anchor is unique; the result has sha1 `811d4b362543cdf039229012b8f3eb7f7af63ba7` and is byte-equal to `appH-spliced-r1.tex`. CRLF is clean, with no non-ASCII or control bytes.
- `cert`: CERT PASS. 601 pages, 0 undefined references, 0 Overfull boxes; the diff-check control fired.

**Payload hygiene.**
- Labels resolve. There is no `\label`, no `\cite`, no label change and no process language.
- There is a single scoped status sentence.
- Neither of the two unverified literature mentions is in the payload.

**Literature.**
- Rivelles, hep-th/0212262: I read the body. Eqs. (19)–(20) give a trace-bearing linearised Ricci tensor that vanishes on the Maxwell shell while the Riemann tensor does not.
- I weighed the SME answer; its findings were checked against the PDF bodies.
  - Steinacker 0708.2426, eqs. (69)–(73): the full G keeps the `1/2 dd h` term, and Ricci-flatness is shown only for the unimodular metric. Steinacker attributes it to Rivelles.
  - Steinacker2010, eq. (133): `R = 0` for a traceless `h` on an isotropic (anti-)self-dual background, with no `delta rho` term.
  - No source states the anisotropic, off-shell `J` form. The SME reports this as "not found", not as proof that it is unpublished.

## Findings
**F1 (major).** Location: the "Balls" paragraph, the sentence "…and is not zero for directions with \(\delta\rho=0\) that violate the linearised equation."
- Finding: as a universal statement this is false. The `l^4` term is `(4pi/15) l^4 d1 frakJ1^1(p)`. It vanishes at p for directions with `d1 frakJ1^1(p) = 0`, and for directions that violate the equation only away from p. The equivalence holds only over all planes and points, as the payload's later paragraph correctly says.
- Required action: use the F1 snippet below. Item 2 of the proposal's Result ("nonzero off it") has the same overstatement. Read it as "nonzero at the sampled off-shell directions".

**F2 (minor).** Location: the "Entropy" paragraph, "This is the extension to bounded regions of the area formula of the paragraph on the Dirichlet-to-Neumann data".
- Finding: the DtN formula is stated for the wedge and for rotation-invariant `varpi` only. P_A also extends it to arbitrary `varpi`.
- Required action: use the F2 snippet below.

**F3 (minor, resolved concretely).** Attribution.
- Finding: the flat-background, first-order form of the identity is published. Rivelles (2003), eqs. (19)–(20), gives Ricci as the θ-contraction of the derivative of the Maxwell equation plus a trace term, vanishing on shell with nonzero Riemann. Steinacker attributes the matrix-model version to Rivelles. What is not found in the literature is the payload's generalisation: an anisotropic constant block at finite `Thetabar`, keeping the `tau` term and the off-shell `J` term.
- Required action:
  - Add a new BibTeX entry `Rivelles2003`:
    - V. O. Rivelles, "Noncommutative Field Theories and Gravity", Phys. Lett. B 558 (2003) 191–196.
    - `doi = {10.1016/S0370-2693(03)00271-5}`, `eprint = {hep-th/0212262}`.
    - `python scripts/citecheck.py <bib> Rivelles2003` must return VERIFIED. MISMATCH or NOT-FOUND blocks.
  - Insert the F3 clause below.
  - `Steinacker2010`, eq. (133), may be added as an optional second key. It is already in the bib but carries no identifier and is not yet cited anywhere. If you use it, add `eprint = {1003.4134}` and `doi = {10.1088/0264-9381/27/13/133001}` and run citecheck on it. Rivelles alone is sufficient.
  - Do not use the H. S. Yang paper; its body has not been read.
  - Re-run the guards and the cert (adding a `\cite` changes the guard expectations) and recompute POST, which will change because the bib changes.

**F4 (minor).** Location: the first ball display.
- Finding: `\Delta` is undefined, and the sign of the `l^6` term depends on it. I verified the sign as `+nabla^2`.
- Required action: use the F4 snippet below.

**F5 (minor).** Location: the "Entropy" paragraph, the one-loop sentence.
- Finding: the cited one-loop paragraph (L2448–2517) is at finite N and states that it does not treat the Poisson limit (L2515). The derivative-of-source form also holds only on `delta rho = 0`.
- Required action: make the sentence conditional, using the F5 snippet below.

**F6 (record, no action).**
- The proposal-only material is correctly kept out of the payload: C3, the all-order `kappa_k` argument, the spectral-projector reading, and the abstract-level mentions.
- No merged claim is wrong. The merged L2691–2692 statement about a patch `D ⊂ Sigma` remains true.

**Milestone, re-confirmed after the SME answer.**
- **M1 is not warranted.** The missing step has two parts: (a) `delta S_D = 0` from the dynamics, and (b) the area contribution and its relation to the emergent metric.
  - Part (b) is assumed for bounded regions as P_A.
  - Only the `LUV^2` part of (a) is obtained, and only under that premise. The state term, the log and finite terms, and the one-loop balance stay open.
  - What is derived unconditionally is a generalisation of a published linearised identity (Rivelles; Steinacker) plus the standard small-ball expansion.
- The SME's Q3 notes that the Solodukhin locality result covers `D = -(nabla^2 + X)` but not the first-order `rho`-weight term. That supports treating P_A as a genuine open input.
- No M2–M5 trigger. No BREAKTHROUGH. No label change is implied or applied.

## Scope of what is established
**Established identities** (Poisson limit, first order, constant block, `G^{-1} = Theta Theta^T`, Euclidean section):
- `frakJ1` equals the linearised Yang–Mills equation.
- `Ric1 = 1/2 dd tau - sym(wbar grad J)` and `R1 = Box_Gbar tau`.
- The `R_Pi` formula.
- The 3D small-ball `dA|_V` through `l^6`, the same for chart and geodesic balls.
- On `delta rho = 0`, `(4pi/15) l^4 d1 frakJ1^1`, with the all-plane equivalence given decay.
- The constant block solves the tree-level equation only if `C_antisym = 0`.

**Conditional (PROGRAMME-CONDITIONAL):** the entropy reading, which depends on P_A, `ass:dictionary`, `ass:emergent-op` and `ass:lorentzian`.

**Still open:**
- P_A and its coefficient (gated on Problem F).
- The rest of `delta S_D`: the state term and the log and finite terms.
- The one-loop balance.
- The `tau` sector: on the tree-level shell `Ric1 = 1/2 dd tau ≠ 0` for the full G, so G is Ricci-flat only on `delta rho = 0`.
- Nonconstant backgrounds, second order and Moyal corrections.
- `ass:EE` itself.

Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

**Open relaxations, ranked by how promising they are:**
1. **Relax H7: derive P_A's locality.** Show that the `LUV^2` term for a smooth closed surface is a fixed coefficient times `A_G(dD)` for the `rho`-weighted operators, including the cut or edge sector of the matrix algebra. The SME notes this is not covered by `-(nabla^2 + X)`. Locality is ungated; the value is gated on F.
2. **Relax H3: nonconstant backgrounds.** Find a covariant version of (I2) about tree-level solutions. This is ungated and is the direct route to full GR.
3. **Relax H6: the state term and one-loop balance** against `(4pi/15) l^4 d1(source)`.
4. **Relax H8: the `tau` sector (C3).** This needs P_A off `delta rho = 0` and the K6 convention, and it touches Problem C.
5. **Second order, and the Lorentzian reading without `ass:lorentzian`** (gated on E).

## Recommended disposition
Revise, then integrate. Apply F1 (major) and F2–F5. For F3, add `Rivelles2003` with a VERIFIED citecheck result. Then regenerate the payload, the guards (with a `\cite` now expected), the quote-check and the cert, and recompute POST, including the bib change.

## Corrected snippet
None of these needs new physics or assumptions.

F1:
```latex
which vanishes through order \(\ell^6\) wherever \(\mathfrak J_{(1)}=0\) near \(p\), and need not vanish for
directions with \(\delta\rho=0\) that violate the linearised equation near \(p\).
```
F2:
```latex
This extends the area formula of the paragraph on the Dirichlet-to-Neumann data, stated there for the wedge and
rotation-invariant \(\varpi\), to bounded regions and arbitrary \(\varpi\), and it is not derived here.
```
F3: insert immediately after "…forces \(\mathfrak J_{(1)}=0\) whenever \(\mathfrak J_{(1)}\) vanishes at infinity."
```latex
To first order about flat space the corresponding statement, a linearised Ricci tensor that vanishes on the
Maxwell shell while the Riemann tensor does not, is in~\cite{Rivelles2003}; the identity above holds about an
anisotropic constant block and keeps the term in \(\tau\) and the term in \(J\) off the shell.
```
F4:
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

**Files:**
- Proposal: `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\256-b-bounded-region-wedge\proposal-r1.md`
- SME answer: `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\256-b-bounded-region-wedge\sme-consult-r1.md`
- Spliced candidate: `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\256-b-bounded-region-wedge\appH-spliced-r1.tex`
- My checks: `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk256\ric.py`, `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk256\ball.py`, `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk256\post.py`
