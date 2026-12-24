VERDICT: ACCEPT | MILESTONE: M3 | FLAGS: PRIOR-CLAIM-ERROR | PROGRESS: first | OPEN: 0/0

## Verdict
I accept all four edits. Each replaces a merged sentence that is false as written (Friedrichs selection claimed for the Dirac sectors; "commutator of first-order operators is not first-order"; "zeroth-order slot") with a statement I re-derived and checked against the merged Dirac chain and the class definitions. The edits change no label, equation or status, and the payload reproduces and compiles cleanly. O1 is real: it is a pre-existing error in merged text, and I flag it as PRIOR-CLAIM-ERROR. Edit D is correct without O1 and stays correct after O1 is fixed, so routing O1 to its own package is acceptable.

## Source reading
Digest + targeted reads. This is not a full scan: none is owed at ordinal 193 (the next 3(a) scan is due at 197). 3(c) is not triggered, because no definition, assumption, scope statement or status passage changes; the scope sentences touched are paragraph-local "These statements are for..." lines. On this resumed session everything below was re-verified, not recalled.
- Digest: `scratch/digest.md` head e0843d8, `dirty-chapters: yes`. The dirt comes from accepted integrations, as expected. `make_digest.py --check` printed DIGEST CURRENT, which is vacuous on a dirty tree, so I hashed the files directly.
- Live `chapters/appH-microscopic-proofs.tex` = dc4dce85d140b6cbee2a3178dbc3cf8fd592332a / 1,576,724 B (= PRE).
- `bib/namcg.bib` = 2773ecfe179dcf7de3884ed17a9f6cba53962bec.
- Passages read in full: appH L3855-3865, L3918-3934, L4040-4052, L4255-4268, L4276-4400 (interface-deformed cone, transmission data, the "forced" paragraph, the connection sector), L4778-4783 (fermion replica gluing), L6530-6545 (the first-order equivariant class, the class relations, the coordinate form of the D_a, local rotations), L6618-6622 (the toy).
- Ledger labels: `sec:status-B` and `sec:status-D`. MILESTONE.md triggers. Tail of `reports/ledger.md`.
- Greps: "Friedrichs" in all chapters; "paragraph on the Friedrichs" for downstream uses; "zeroth-order"/"torsion-free"; references to the toy.
- No unreadable files.

## Claim under review
The package corrects four merged sentences in appH:
- **(A-C)** The items 236/237 paragraphs assert the Friedrichs extension of the doubled-coefficient form, and the representation-theorem selection, for "the scalar and Dirac sectors". The merged Dirac chain uses the less singular extension at the apex, which is not the componentwise-regular (Friedrichs) domain. The edits restrict the Friedrichs statements to the scalar sector and record the Dirac apex extension.
- **(D)** The toy sentence "commutator of two first-order operators is not itself first-order ... zeroth-order slot ½R S" is replaced by the correct reason: the vertical remainder −ξ lies outside the A-span of the horizontal D_a.
- **O1** is reported but not edited.

Targets, quoted verbatim from the ledger:
- Problem B: `Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.`
- Problem D: `Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. Reduced-scope result: D2, imposed local ...` (D1, the matrix-derived target, is open).

This is a correction package and derives nothing toward either target.

## Checks performed
**Reproduction pack:**
- `verify_279.py`: 44 PASS, ALL CHECKS PASS (re-run). Off-default teeth also fire: P3.T2 (ω=0 puts the commutator in the span), P3.T3, P2.T1 and O1.T.
- `make_payload_r1.py`: 89 CTRL-FIRED, 0 CTRL-DEAD, ALL GENERATOR CHECKS PASS. The OLD/NEW sha1 values match the pack for all four edits. PRE = dc4dce85… / 1,576,724; POST = a4900ec71f1a20d9a126c807bb86fe6356aa33e9 / 1,577,525 (+801 B, +7 lines).
- `payload_kit.py selftest`: SELFTEST PASS (23 controls).

**Independent POST.** I wrote my own splice: the `editX_old/new` fragments, LF to CRLF, applied in sequence, each OLD occurring exactly once. Result a4900ec71f1a20d9a126c807bb86fe6356aa33e9 / 1,577,525, byte-identical to `appH-spliced-r1.tex`.

**Certificate.** Re-run out of repo, in the scratchpad: rc=[0,0,0,0]; 0 undefined citations, 0 undefined references, 0 multiply defined; Overfull hbox 0 in total, 0 above 2pt; both probes = 1; the diff-check control FIRED; CERT PASS.

**Re-derivation, P3-1 (by hand):**
- In coordinates (θ, φ, ψ) with ξ = ∂_ψ: D_1 = ∂_θ (since ω_1 = 0) and D_2 = cscθ ∂_φ + cotθ ∂_ψ (since ω_2 = −cotθ).
- [D_1, D_2] = −cscθ cotθ ∂_φ − csc²θ ∂_ψ = −cotθ D_2 + (cot²θ − csc²θ) ξ = −cotθ D_2 − ξ.
- The commutator of two vector fields is a vector field, so the old sentence "not itself first-order" is false.
- The old "vertical part ... −csc²θ ξ" was also wrong. With the connection splitting, the vertical part is −ξ; −csc²θ is only the coordinate ξ-component. Edit D's wording ("in the coordinates the ξ-component") corrects this.
- L6536 defines 𝒮_cd as derivations of 𝒜, so ½R S = R_12^12 𝒮_12 = −ξ is first order, and the only order-zero slot is F_ab. "Zeroth-order slot" was therefore false.
- D_1, D_2, ξ are pointwise independent, so −ξ is not in the 𝒜-span of the D_a.
- The D_a are horizontal for the Abelian connection form dψ + ω^{12}: (dψ + ω)(D_a) = −ω_a + ω_a = 0.

Edit D is correct.

**Re-derivation, P2-1:**
- L4778 fixes, for the Dirac blocks, "the less singular self-adjoint extension of the first-order operator", with constant a² + 1/6 against the componentwise-regular B_2(|a|). The difference is |a|, which vanishes only at a = 0.
- L3925 says the less singular domain is unlike the Friedrichs domain. L4048 gives a² against a² − |a|.
- Hence "the one-loop operator is the Friedrichs extension" read for the Dirac sector at the apex contradicts merged text. It would shift the Dirac trace by Σ|a_k| (n/4 or (n²−1)/(4n)); I spot-checked n = 2, 3 against the script.
- The representation-theorem argument (L4355-4357) needs a closed semi-bounded form, and the first-order Dirac operator has none. So the researcher's scalar restriction is mathematically more accurate than my earlier suggestion "at the rays", and I accept the deviation.
- "For nonzero twist" is correctly qualified: for odd n the k = 0 block has a = 0, where the two domains coincide.
- Downstream, only L4374/L4389 cite the "forced" paragraph, and they apply it per eigencomponent of a bosonic field. Nothing loses support.

**Re-derivation, O1 (by hand):**
- The D_a have ψ-independent coefficients, so [ξ, D_a] = 0.
- The first class relation (L6535) with c=1, d=2, a=1 and Euclidean η requires [𝒮_12, D_1] = η_12 D_1 − η_11 D_2 = −D_2 ≠ 0. The toy fields therefore violate the class relation the paragraph claims to illustrate. They are the lifts of a fixed frame and lack the fibre factor u_a^b of the coordinate form at L6536.
- Take B_1 = cosψ D_1 − sinψ D_2 and B_2 = sinψ D_1 + cosψ D_2. Then [ξ, B_1] = −B_2 and [ξ, B_2] = B_1.
- For [B_1, B_2]: the coefficient-derivative terms sum to 0·D_1 + cotθ D_2, and (c² + s²)[D_1, D_2] = −cotθ D_2 − ξ, so [B_1, B_2] = −ξ. Hence T = 0 and R_12^12 = −1.
- The stated "T_12^2 = cotθ" is therefore the anholonomy of the frame and contradicts "torsion-free" later in the same paragraph.
- A third symptom the proposal mentions only in the follow-up: the toy's [λξ, D_a] = −(D_a λ)ξ lacks the λ^c_a D_c term of the merged general formula at L6538. For λ^{12} = λ that term is −λ B_2 for a = 1.
- O1 is confirmed.

**Other checks:**
- Edit D survives O1: B_1, B_2, ξ is also a pointwise frame, so −ξ is outside the span of the B_a.
- LaTeX: no new labels, references or citations. "The paragraph on fermion replica gluing" is an existing prose-reference style (L3861) and resolves uniquely to L4778. No process language. Each "Problem~B remains open" closer appears once per paragraph and is unchanged.
- Literature: none needed or cited. The bib is unchanged.

## Findings
- **None blocking or major in the package.**
- **Minor (no action required).** Location: Edit C, "which is not the Friedrichs extension".
  - Finding: for a first-order operator, "Friedrichs extension" means the componentwise-regular domain of the square O_f, and at a = 0 the two coincide.
  - Reason: the wording matches the established usage at L3925, and Edit A already carries the "nonzero twist" qualifier.
  - Action: none.
- **Major, pre-existing merged text, outside this package (PRIOR-CLAIM-ERROR, routed). Location: appH L6622 (POST ≈ L6629).**
  - The toy's D_a = e_a − ω_a ξ violate [𝒮_12, D_1] = −D_2.
  - "T_12^2 = cotθ" is frame anholonomy, which contradicts "torsion-free".
  - [λξ, D_a] = −(D_a λ)ξ lacks the rotation term of the general formula at L6538.
  - Required action: a follow-up package (CORR.279-O1) that replaces the D_a by the equivariant B_a, states T = 0, [B_1, B_2] = −ξ and [𝒮_12, B_a] per the first relation, and corrects [λξ, B_a] = λ[ξ, B_a] − (B_a λ)ξ.
  - Why it is not required here: integrating Edit D without it does not make the paragraph newly misleading. Edit D adds no claim that depends on the D_a satisfying the first relation, and it removes two false statements. O1 is a pre-existing defect that Edit D neither introduces nor worsens. The fix replaces a merged equation, so it belongs in its own reviewed package. It should be dispatched next on this paragraph, before any other work touches it.

## Scope of what is established
- **Established (exact):**
  - [D_1, D_2] = −cotθ D_2 − ξ, a first-order derivation.
  - The slot ½R S is a first-order vertical derivation and is not optional when the curvature is nonzero.
  - The merged Dirac chain uses the less singular, non-Friedrichs extension at the apex.
  - The representation-theorem selection holds for the scalar sector, and per eigencomponent for the connection sector.
  - O1, as stated above.
- **Nothing is DERIVED** toward B or D1. Both stay OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change.
- **Milestone: M3.** Merged claims are wrong (a false scope/implication in a Problem-B discharge paragraph; false statements in the Problem-D toy; and, via O1, toy fields that violate the class relation they illustrate). The impact on derivations is nil: no coefficient, result or status depended on the false readings.
- **Avenues** (for a correction there is no no-go to relax):
  1. The O1 follow-up (highest priority; same paragraph).
  2. A Dirac analogue of the "forced" paragraph: deriving the less singular extension at the apex from the matrix/one-loop structure, rather than choosing it (L4778 records it as a choice). This would remove a conditional input from the Dirac half of the Problem B chain.

## Recommended disposition
Integrate as-is.

**Integrator instructions** (run alone; single file):
1. Pre-check that live `chapters/appH-microscopic-proofs.tex` has sha1 dc4dce85d140b6cbee2a3178dbc3cf8fd592332a and is 1,576,724 B. Abort on mismatch.
2. Method: byte copy `proposals/279-corr-P2-1-P3-1/appH-spliced-r1.tex` over it. The equivalent alternative is four sequential `replace_once` edits A-D from the `editX_old/new` fragments (LF→CRLF, each OLD exactly once).
3. Post-check: sha1 a4900ec71f1a20d9a126c807bb86fe6356aa33e9, 1,577,525 B, CRLF only, label count unchanged.
4. `bib/namcg.bib` must remain 2773ecfe179dcf7de3884ed17a9f6cba53962bec.
5. Run `python scripts/build_check.py` (0 Overfull hbox above 2pt), then refresh the digest.

**Ledger wording:**
"## 279 - CORR.P2-1+P3-1 (Problems B, D; correction) - MILESTONE M3. Four in-line replacements in appH:
- (A-C) the Friedrichs extension of the doubled-coefficient form and its representation-theorem selection are restricted to the scalar sector; the Dirac sectors take at the apex the less singular extension of the fermion-replica paragraph, which differs from the componentwise-regular domain for nonzero twist and is not selected by that argument.
- (D) in the finite-N toy, [D_1,D_2] is a first-order derivation and ½R S a first-order vertical derivation; the slot is not optional because the remainder −ξ is outside the A-span of the horizontal D_a.

No equation, label, citation or status changed; B and D remain OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. PRIOR-CLAIM-ERROR routed: O1. The toy's D_a violate [S_12,D_1]=−D_2; T_12^2=cotθ is frame anholonomy (not torsion, contra 'torsion-free'); [λξ,D_a] lacks the rotation term. The fix is the equivariant B_a with T=0 and [B_1,B_2]=−ξ (follow-up CORR.279-O1, next on this paragraph). appH PRE dc4dce85… → POST a4900ec7… / 1,577,525 B; bib unchanged."

## Corrected snippet
None required. The proposal's edits A-D are approved verbatim as in `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\279-corr-P2-1-P3-1\editA_new.tex` through `editD_new.tex` (spliced file `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\279-corr-P2-1-P3-1\appH-spliced-r1.tex`).
