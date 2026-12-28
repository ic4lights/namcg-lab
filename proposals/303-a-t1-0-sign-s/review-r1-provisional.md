VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: RESEARCHER-DECISION, SME-CONSULT | PROGRESS: first | OPEN: 0/0

## Verdict
The sign result is correct. I re-derived it by hand, checked it with my own finite-matrix test, and re-ran all the numerics, including a small-|Pf| case of my own. The splice and the cert reproduce exactly. Three minor precision fixes to the payload are needed before ACCEPT: one factual factor, one missing background condition, and one wording point about the cited weight rule.

## Source reading
Digest plus targeted reads. A full scan is not required: this is ordinal 216, the next 3(a) scan is due at 217, and the payload changes no definition, assumption, scope or status (see below). `make_digest --check` printed DIGEST CURRENT, which is not evidence of freshness on this tree. I re-hashed appH myself: `e23308cf…/1723546`, which matches PRE. `chapters/` is clean.

Passages read in full:
- ch03 L130–240: `eq:Smatrix`, `def:matrix-coords-ext`, `eq:Smicro` and its sign sentence.
- ch03 L340–365: `ass:dictionary`.
- ch03 L440–540: `rem:ch3-trace-quadratic`, including the boxed S^(2)_YM.
- appH L13–21: Problem A ledger label.
- appH L94–104 and L1325–1340: Weyl data; the S_2/D/background-gauge formula.
- appH L7799–7801: definition (A) and the opposite-sign remark.
- appH L8298–8306: continuation sign rule.
- appH L10213–10216.
- appA L160–164.
- ch17 L716–724.
- Also read: review-302-r2 L136, review-302-r3, proposal-302-r3 L355–375, ledger L9750–9754, and `MILESTONE.md`.

No file was unreadable.

## Claim under review
The claim is that the plain quartic of `eq:Smatrix`, with its printed coefficient −1/(4g²_YM), induces positive-coefficient quadratic actions for Hermitian coordinate fluctuations:
- On any Hermitian background: S_φ = (1/2g²) Σ η_μμ ‖[X^μ,φ]‖²_HS.
- On a constant Θ̄: S_φ = (8π²g²)⁻¹ ∫ρ K ∂f∂f.
- The same sign holds for gauge fluctuations in background Feynman gauge and for a complex transverse pair.
- With the e^{iS} weight of definition (A) and the e^{iS_L} rule of eq:Smicro, the transfer is a negative multiple of the positive-energy form on the cone of K (s = −1).
- The result is even in η.

Original target (ch17 L721–723): "Assumption~\ref{ass:dictionary} is derived, or the chains of the other items are re-derived without invoking it. Renaming the same map does not meet this item."

Problem A (appH L16–17, verbatim): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."

Critical-path set, re-derived from ch17 and the ledger: A, B, C, D1, E, F, G-derived, N. No discrepancy.

## Checks performed

**Re-derived by hand**
- **Factor 2 and sign.** With X^I → φ in one transverse direction, only the (μ,I;ν,I) and (I,μ;I,ν) placements are quadratic. That gives −(1/2g²) η_μν Tr([X^μ,φ][X^ν,φ]). Since [X,φ] = iB with B Hermitian, Tr([X,φ]²) = −‖B‖². This holds only if the other transverse background coordinates vanish (finding m2).
- **Weyl step.** [x^a,f]_⋆ = iΘ^{ab}∂_b f. Then ‖iW(v)‖² = (2π)⁻²ρ∫v², and (1/2g²)(2π)⁻² = 1/(8π²g²). Contracting gives η_μν v^μ v^ν = K^{αβ}∂_αf∂_βf with K = Θ̄ᵀηΘ̄.
- **Gauge sector.**
  - Tr(a[X,[X,a]]) = ‖[X,a]‖², so the first term of D reproduces the scalar form with weight w_k = η_kk.
  - The middle term gives −(1/2g²)‖G‖², which the gauge-fixing term +(1/2g²)‖G‖² of appH L1335 cancels.
  - The ch03 boxed S^(2)_YM = +(1/(4g²(2π)²|Pf|)) ∫𝓕_Θ𝓕_Θ already carries this positive sign. Its K-term gives exactly +(8π²g²)⁻¹ρK∂a∂a, so the payload agrees with merged text.
- **Hamiltonian criterion.**
  - Velocity form: H = σK'⁰⁰ḟ² − σK'^{ij}∂_if∂_jf. The cross term cancels. The Legendre map is bijective for K'⁰⁰ ≠ 0, so the condition is the same in phase space.
  - Interlacing: λ₁ < 0 < λ₂ ≤ μ₂ ≤ μ₃, so every 3×3 principal block has at least two positive eigenvalues. Hence σ = +1 is unbounded in every frame, including K'⁰⁰ = 0.
- **Value of the transfer relative to eq:Smicro.** λ = −1/(8π²g²).
- **Evenness in η.** Correct.
- **L10216 consistency.** (i) "plain and dagger give the two overall signs" agrees. (iii) "free in sign for every class member" concerns matching the g^(0)-cone, which no transfer achieves. The payload's fixed sign for the K-cone escape is an added cost and does not contradict it.

**Is the comparison relative to eq:Smicro meaningful?**
- It is meaningful only as a relative Lorentzian orientation. The Euclidean presentation cannot see it: both e^{±iS_b} continue to the same positive Euclidean model, along conjugate contours.
- Independent corroboration (my own check, own1.py): the printed quartic equals +(1/4g²)Tr F_μνF^μν with F = −i[X,X]. That is the opposite of the dimensional reduction of the positive-energy Lorentzian Yang–Mills action −(1/4g²)Tr F² under e^{iS}.
- Heuristically, the definition-(A) contour rotation of A₀ corresponds, in a commutative reading X⁰ ~ i∂₀, to t = +iτ, while appA uses t = −iτ.
- So s = −1 means that the printed convention (quartic sign plus definition-(A) weight) is the complex-conjugate orientation relative to the appA/eq:Smicro convention. Under the printed conventions this is real, uniform across sectors, and not removable by a signature convention (consistent with m6).

**Citations checked verbatim**
- appH L7800 states the weight e^{iS_b(A)} for "the quartic term … of Equation~\eqref{eq:Smatrix}" and the remark that the opposite sign gives "the complex conjugate". Confirmed.
- appA L162: "adopt S_E=−iS_L under t=−iτ", stated for the vacuum-sign statement. appH L8301–8306 applies this rule to the microscopic kinetic term and "pins the correspondence". The citation is acceptable, but the payload's attribution wording needs adjusting (finding m3).

**Scripts**

| Run | Result |
|---|---|
| verify_303.py (sha1 3dce7843…), default | rc 0, 55 PASS, ALL PASS, G5 −1.000000000000 ×6, H1 (0), s = −1 |
| verify_303.py, pack off-default (seed 9119, N 30, β 1.1/0.8, g 1.7) | identical outcome |
| My variant: all Θ̄ classes ×0.07 (\|Pf\| 8.8e−4 to 2.4e−3), seed 4242, N 28, β 1.4/0.75, g 0.6 | ALL PASS; gauge rel ≤ 7e−15; G5 −1 ×6; truncation tail e^{−βN} ≲ e^{−21} |
| own1.py (independent finite-difference second derivative, 7×7, D = 5) | matches (1/2g²)Σ η‖[X,φ]‖² to rel 1.5e−11; dagger exactly opposite |

- **Teeth are real.** The dagger branch flips sign numerically (G1). The analytic comparator is an independent closed-form Gaussian and rejects a flipped prediction (G2). H2 finds σ = −1 bounded in some frames, so the frame predicate is not vacuous.

**Payload mechanics**
- `payload_kit selftest`: SELFTEST PASS, 23 controls fired.
- `make_payload_r1.py` (sha1 cbdd6989…): all guards CLEAN, all controls FIRED, including escape-survival and no-R1c.
- Independent splice with the full anchor: the anchor occurs exactly once (PRE line 3061, after "…close nothing in Problem~A.\r\n\r\n").

| Item | SHA-1 | Bytes | Notes |
|---|---|---|---|
| INS | 01ff6832f33fcdd901077d4f3cb5ae025f2993b6 | 4374 | 28 CRLF, no bare LF, ASCII, ends CRLF CRLF |
| POST | d895229f95635b0f95bf30824eb99eeb4af5720f | 1727920 | byte-identical to the shipped spliced file |

- The fenced block in the proposal equals INS.
- My cert: rc [0,0,0,0], 0 undefined, 0 multiply defined, Overfull 0, 686 pages, probe 1, diff-check control FIRED, CERT PASS.
- No BibTeX change, so citecheck does not apply.

**R0 scope and emergence**
- The payload contains no G_ρ, no scaffold, no g^(0) := and no R1c wording.
- K is configuration-derived, and η contracts matrix indices only. No fundamental metric is introduced.
- The payload changes no definition, assumption, scope or status.
- Tiering: exact identities, conditional on the printed weight, which is stated explicitly. "Does not fix the weight", "does not derive the dictionary assumption" and "does not close Problem A" are all present.

## Findings
- **m1. Severity: minor. Location: payload L208, "the transferred kinetic form is \(-1\) times the positive-energy form".**
  - Finding: as written this is false. The factor is −(8π²g²_YM)⁻¹.
  - Required action: state the factor (see the corrected snippet).
- **m2. Severity: minor. Location: payload L186 and L192.**
  - Finding: the HS identity with the sum over μ = 0…3, and the K-form, need the other transverse background coordinates to vanish. Otherwise extra terms ‖[X̄^J,φ]‖² appear. "Holds on every Hermitian background" overstates this.
  - Required action: add the background condition and scope the generality claim to the X̄^μ.
- **m3. Severity: minor. Location: payload L205–206 and L208.**
  - Finding (a): the local symbol s (the sign of the Lagrangian, with S_φ having s = +1) clashes with the package's headline "s = −1" (the relative sign), which will appear in the ledger.
  - Finding (b): "the rule S_E = −iS_L … by which the kinetic term … has positive energy" misattributes. The rule fixes the weight e^{iS_L}; positive energy follows from the ch03 sign under that weight.
  - Required action: rename s to σ and reword the attribution (see the snippet).
- **n1. Note, not blocking. Location: proposal §1, "no internal inconsistency follows from that phrase".**
  - Finding: under e^{iS}, the reduction of positive-energy Lorentzian Yang–Mills has the sign opposite to the printed one, while the Euclidean IKKT form matches the printed one. The phrase "IKKT / reduced-Yang–Mills" therefore carries a latent orientation tension that the unstated ch03 weight hides. This is outside the payload. It bears on how A-303-1 is framed (see the SME request).

## Scope of what is established
**Proved: established identities, DERIVED within the class.** The class is: tree level, second order, Hermitian coordinate fluctuations, plain quartic with printed coefficient, constant real non-degenerate central Θ̄ (the HS form holds on any Hermitian X̄^μ with zero transverse background), C = 0, no matter, no fermions. In that class:
- the positive coefficient (8π²g²)⁻¹ of the ρK form;
- the uniform sign across the scalar, gauge (background Feynman gauge) and complex-pair sectors;
- the dagger contraction gives the opposite sign;
- σ = +1 is unbounded below in every frame;
- the result is even in η.

**Conditional.** s = −1 relative to eq:Smicro holds under the pairing of the definition-(A) weight e^{iS_b} with e^{iS_L}. ch03 itself states no weight. The result is a relative-orientation datum that the Euclidean presentation cannot see.

**Consequence.** R1c as forwarded (printed sign and weight) fails at tree level. This is consistent with review-302-r2/r3 m6: the signature convention cannot absorb the sign, because the quartic is even in η. m6 did not consider weight orientation, which is the one remaining degree of freedom. The author's 302 run order ("if s correct, one R1c exploratory package") therefore does not dispatch the R1c package.

**Still open.** Problem A, `ass:dictionary` and its sign clause. Status unchanged: OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change.

**On A-303-1.** This is not an AUTHOR-DECISION item under the 2026-10-14 directive.
- Option (ii) does not violate hermiticity: the integral stays over Hermitian matrices and is the complex conjugate (L7800).
- It is not a renaming of the dictionary map.
- It is a single convention choice for an orientation that ch03 leaves unstated, so adopting it would be a STRUCTURAL fundamentality package, reviewed on the mathematics. It would make the sign clause hold by convention at tree level. It would not derive the sign, and it would require re-reading every definition-(A) result under conjugation.
- The proposal says option (ii) "needs a matrix-internal reason". For the conjugation-symmetric bosonic-plus-Pfaffian sector no such reason can exist, because the two orientations are conjugate. Any orientation datum must come from comparison with an independently oriented sector.

**RESEARCHER-DECISION:** whether to queue that fundamentality scoping (A) or keep R0 with no follow-up (B). Option (A) favours the full-GR route only if the SME confirms the standard-form point in n1.

**Ranked open avenues** (relaxations that could still favour the IR/full-GR derivation):
1. **(H1) Relative weight orientation.** State the eq:Smatrix weight in ch03, aligned with reduced positive-energy Yang–Mills and the Steinacker convention, as a STRUCTURAL convention package. Most promising, but it is a convention and not a derivation.
2. **(H8) The S_matter kinetic term of an independent (Φ) carrier** (A-302-2). The sign is a datum unless a principle fixes it.
3. **(H6) Loop-induced kinetic terms.** Low yield.
4. **Bottom:** (H4) η convention (proved irrelevant); (H5) noncentral or semiclassical leaves (interlacing argument, not established); complex transverse pairs.

## SME consultation request
1. In the Lorentzian IKKT literature (Kim–Nishimura–Tsuchiya 2012; Anagnostopoulos et al.; Steinacker), which sign of −(1/4g²)Tr[A_μ,A_ν][A^μ,A^ν] is paired with e^{iS}? Is the Steinacker opposite sign (recorded at appH L7800) the one that reduces from positive-energy Yang–Mills in (−,+,+,+)?
2. Is it known in the literature that fluctuations of the plain Lorentzian IKKT quartic, with e^{iS} and the KNT sign, have kinetic terms of overall negative energy relative to standard e^{iS} QFT, i.e. that the two conventions differ by time orientation?

These questions affect only the framing of A-303-1, not the payload mathematics.

## Recommended disposition
Revise: apply the three snippets, regenerate the payload, re-pin INS/POST and the token counts (`\bar` rises by 1), and re-run the cert. After that, ACCEPT is expected with no further mathematics.

Integrator instructions (for the revised round): splice INS immediately before the full anchor `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:` in `chapters/appH-microscopic-proofs.tex`, after re-verifying PRE and that the anchor occurs exactly once.

Draft ledger wording: "216 (303 T1(0)): plain eq:Smatrix quartic, printed coefficient, constant Θ̄: S_φ = +(8π²g²)⁻¹∫ρK∂f∂f for transverse, gauge (bg Feynman) and complex-pair fluctuations; under the definition-(A) weight e^{iS} vs e^{iS_L} the transfer is a negative multiple of the K-cone positive-energy form (s = −1); even in η. R1c as forwarded fails at tree level; orientation flip (conjugate integral) is a convention-level STRUCTURAL option, not a derivation. A OPEN, no label change."

## Corrected snippet
No new physics and no extra assumptions; m2 makes explicit a condition that was already implicit.

Replace:
```
with the matrix indices contracted by \(\eta\) as in Equation~\eqref{eq:Smatrix}.
```
with:
```
with the matrix indices contracted by \(\eta\) as in Equation~\eqref{eq:Smatrix}, and with the transverse coordinates of Definition~\ref{def:matrix-coords-ext} vanishing in the background.
```

Replace:
```
since the commutator of two Hermitian operators is anti-Hermitian; this identity holds on every Hermitian background.
```
with:
```
since the commutator of two Hermitian operators is anti-Hermitian; this identity holds for all Hermitian \(\bar X^\mu\), not only for constant \(\bar\Theta\).
```

Replace:
```
In a coordinate frame, the Hamiltonian density of a Lagrangian density \(s\,K'^{ab}\partial_af\,\partial_bf\), with \(K'\) the components of \(K\) in that frame, is bounded below, for \(K'^{00}\neq0\), exactly when \(sK'^{00}>0\) and the spatial block \(sK'^{ij}\) is negative semidefinite.
By Cauchy interlacing that block of \(K'\) has at least two positive eigenvalues, so for the sign of \(S_\varphi\), \(s=+1\), the energy is bounded below in no frame, while for \(s=-1\) it is bounded below in frames adapted to the cone of \(K\).
```
with:
```
In a coordinate frame, the Hamiltonian density of a Lagrangian density \(\sigma\,K'^{ab}\partial_af\,\partial_bf\), with \(\sigma=\pm1\) and \(K'\) the components of \(K\) in that frame, is bounded below, for \(K'^{00}\neq0\), exactly when \(\sigma K'^{00}>0\) and the spatial block \(\sigma K'^{ij}\) is negative semidefinite.
By Cauchy interlacing that block of \(K'\) has at least two positive eigenvalues, so for the sign of \(S_\varphi\), \(\sigma=+1\), the energy is bounded below in no frame, while for \(\sigma=-1\) it is bounded below in frames adapted to the cone of \(K\).
```

Replace:
```
and the rule \(S_E=-\mathrm iS_L\) of Appendix~\ref{app:seeley-dewitt} by which the kinetic term of Equation~\eqref{eq:Smicro} has positive energy, the transferred kinetic form is \(-1\) times the positive-energy form \(-\rho K^{\alpha\beta}\partial_\alpha f\,\partial_\beta f\) built on the cone of \(K\).
```
with:
```
and the weight \(e^{\mathrm iS_L}=e^{-S_E}\) of the rule \(S_E=-\mathrm iS_L\) of Appendix~\ref{app:seeley-dewitt}, under which the kinetic term of Equation~\eqref{eq:Smicro} has positive energy, the transferred kinetic form is \(-(8\pi^2g_{\mathrm{YM}}^2)^{-1}\) times the positive-energy form \(-\rho K^{\alpha\beta}\partial_\alpha f\,\partial_\beta f\) built on the cone of \(K\), a negative multiple.
```

Files:
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\303-a-t1-0-sign-s\proposal-r1.md
- C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk303\own1.py
- C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk303\v_smallpf.py
- C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk303\out_smallpf.txt
