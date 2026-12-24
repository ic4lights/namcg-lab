VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: M2 | FLAGS: RESEARCHER-DECISION | PROGRESS: first | OPEN: 0/2

## Verdict
The core holds up. Lemma W, the conformal reduction, the span test and its numerics all check out, and the bounded no-go is real. But the payload's last sentence gives a mechanism that is false on the directions actually tested, and the proposal's ranking of the next avenues rests on that sentence. Both must be fixed before integration.

## Source reading
**Literal full scan at ordinal 182, plus a full read of every file changed since, plus targeted reads.**
- **Digest.** `make_digest.py --check` printed DIGEST CURRENT. The tree is dirty from the accepted, uncommitted items 266-269, which is expected and not itself a scan trigger.
- **Re-hash against `scratch/gk267/manifest-sha1.txt`.**
  - Every `chapters/*.tex` matches the manifest except the three files integrated since: appB `0ad481d1`, ch06 `d56f4bf7` and ch07 `0f94c11d`. These agree with the POSTs recorded for items 267-269 in `reports/ledger.md`.
  - appH is `85ed18dc29cb0a38d499d0f9831d4d2f8344acca` (1,524,996 B), unchanged since the manifest and equal to the PRE pin.
- **Read in full (3(b) delta attestation for M2):** ch06, ch07 and appB.
- **Targeted reads:**
  - appH: the Problem B entry (L2199-2234), the proper-time-limits and closing passage of the locality paragraph (L2860-2910), and the item 265 and 266 paragraphs plus the anchor (L3561-3720).
  - ch17: L19-45 and L120-140.
  - `proposals/266-b-state-term-balance/review-r2.md` (scope and ranked relaxations).
  - The ledger entries for items 265-269.
  - MILESTONE.md.
- **3(c) is not triggered.** The payload is a pure insertion and changes no definition, assumption, scope or status passage.
- No file was unreadable.

## Claim under review
- **Claim.** This is a bounded no-go. Within item 265's class (with its two-jet qualifier) and at order Λ_UV²:
  - no isotropic pointwise area coefficient c(ω), with balls in any metric e^{2ψ(ln ρ)}G, cancels item 266's defect (4π/15)ℓ⁴ c δ𝔖_nn;
  - at order ℓ², the coefficient must be a function of ρ (Lemma R);
  - Lemma W, the weighted-ball expansion and its fixed-volume variation, is a supporting lemma.
- **Original target.** Problem B. Ledger text, verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **ch17 (L121-138).** "CRITICAL PATH; OPEN." Closure requires fixed-volume variations of the tensor (non-conformal) block derived from the microscopic action, a specified map g⁽⁰⁾ ↦ g, and no use of an already-existing metric. This is consistent with the ledger.
- **Critical-path set** (re-derived from ch17 and the ledger): A, B, C, D1, E, F, G-derived and N.
- No label change is proposed.

## Checks performed
**Lemma W, re-derived by hand**
- In Riemann normal coordinates the sphere area element is dA = r²(1 − r²Ric(θ,θ)/6). Using the moment ∫θθ dΩ = (4π/3)δ gives:
  - 4πr²c + r⁴[(1/2)(4π/3)Δc − (1/6)(4π/3)cR];
  - which is 4πr²c + r⁴[(2π/3)Δc − (2π/9)cR]. ✓
- The volume is (4π/3)r³ − (2π/45)Rr⁵. ✓
- At fixed volume, δr = r³δR/90. The R-terms then combine as c r⁴δR(8π/90 − 2π/9) = −(2π/15)c r⁴δR. ✓
- Order r⁵ terms are odd and vanish. The geometry is Riemannian (the Euclidean slice Π), consistent with items 265/266.
- Spot checks:
  - round S³ with constant c gives 4πr² − (4π/3)r⁴/a² ✓;
  - flat space with c = x² gives (4π/3)r⁴ ✓.

**Conformal reduction, re-derived**
- The 3D identities R̃ = e^{−2φ}(R − 4Δφ − 2|dφ|²) and Δ̃w = e^{−2φ}(Δw + ⟨dφ,dw⟩) are correct.
- The result is a = 4Ψ′ + 5W′, with b depending on F′, F″, Ψ′ and Ψ″. Since the span test minimises over all (a, b), no particular (F, ψ) needs to be tracked.
- The proposal's R3 formula for (δΔ̃)w has slips (finding F4). They do not affect the payload.

**Scripts, run by me**
- `ball_lemma.py`:
  - seeds 1 2 7: every residual is 0 and the teeth are nonzero, as in the pack;
  - off-default seeds 11 41: residuals 0, teeth −3791/1260, −2278/525 and 5πr⁴/3.
- `rank_check.py 5 8 21`: output byte-identical to `rank_check_out.txt` once CR is stripped.
- `crho_span.py 21`: output identical to the saved output.
- `crho_span.py`, off-default seeds 3 and 13 (all 16 backgrounds):
  - RES_full is 0.285-0.826;
  - RES_dilaton is at least 0.135;
  - PC is at most 9.3e-16 and TOOTH at least 0.975;
  - the Gauss check is at most 1.0e-15;
  - the constant-block maximum |δR_Π| is at most 6.8e-15.
  - The failure is robust: residuals of about 0.3 against constraint residuals of at most 1e-11.
- The four item-265 jet scripts (`jet2.py`, `onshell2.py`, `variation.py`, `variation2.py`) are byte-identical to the copies in `proposals/265-b-nonconstant-theta/`.

**My own independent check: which jets the three functionals depend on**
- Script: `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk270\jetdep.py`. It uses a randomly rotated nullspace basis.
- It was run at 4 backgrounds, (seed, iso, s) = (5,F,½), (3,T,1), (13,F,1/10) and (21,T,½). On the admissible space:
  - δR_Π lies in the span of the 1-jet of δω at p (residual ≤ 3.5e-14). A random functional gives about 0.9 against that span.
  - δR_Π also lies in the span of the 1-jet at p of the induced-metric change δh_Π. That 1-jet has rank 13. On the 89-dimensional kernel of that 1-jet, max|δR_Π| ≤ 1.6e-10, against ‖δR_Π‖ of about 20-70.
  - L₁ and L₂ also lie in the span of the δh_Π 1-jet (≤ 6e-14).
  - The span residual of δR_Π against {L₁, L₂} is 0.29-0.54.
- This is consistent with the item-265 identity. With 𝔍 = ∂𝔍 = 0 and δ𝔍 = ∂δ𝔍 = 0 at p, δRic(p) = δ[−∇∇ln ρ + 𝔗](p). With δρ vanishing to second order, that term is linear in δω(p) and ∂δω(p) only.

**Mechanics**
- `payload_kit.py selftest`: SELFTEST PASS, 23 controls.
- Generator rerun: rc 0, output identical to `make_payload_r1_out.txt`. The own guards fired, including the HTML-entity guard, the backslash-survival guard and the \rho → CR control.
- Independent POST (my own CRLF conversion and slice):
  - payload `d2a985fbab4a1fc89f3cc3f35402529cf12b3887`, 4,433 B, ASCII, 0 bare CR or LF;
  - POST `8e54463e7ecf2d0028470e71d5d0aee2a44918d1`, 1,529,429 B, equal to `appH-spliced-r1.tex`;
  - the anchor occurs exactly once, at L3715.
- `cert`: rc [0,0,0,0], 0 undefined, 0 multiply defined, 0 bibtex warnings, Overfull total 0 (max 0.000pt), 627 pages, probes 1 and 100, diff-check control FIRED, CERT PASS. The live appH re-hashed to 85ed18dc afterwards.
- The proposal's LaTeX block is byte-equal to `payload_src_r1.tex`. No citation and no new label. `ass:EE` is defined once.

**Not verified.** The SME leads on Iyer–Wald and Frenkel–Hartnoll do not enter the payload.

## Findings
- **F1 (major). Location:** payload, last sentence of the "Order ℓ⁴" block (`payload_src_r1.tex` L44-45): "The two functionals contain the direction and its first derivatives at p only, whereas δR_Π(p) also contains its second derivatives."
  - **Finding.** On the admissible directions, which are the only ones the span test uses, δR_Π(p) is a linear function of the first jet of the direction. It is even a function of the first jet of δh_Π, exactly like L₁ and L₂ (`jetdep.py`; analytically via the Ricci identity of the item-265 paragraph).
  - **Reason.** The sentence is offered as the reason for the obstruction, and on the relevant space it is false. The obstruction is a codimension fact: one linear form among the first-jet forms (rank 13) is not in a particular 2-dimensional subspace. It is not missing second-derivative content.
  - **Required action.** Delete the sentence (corrected snippet below). If r2 wants to state the correct structure, it must be a new verified claim with its own script and quote-check.
- **F2 (major). Location:** proposal record (Result §"What is new", R4 "Mechanism", R5(h1), R5(h4), Remaining open step avenue 1 and "Bottom" item 6).
  - **Finding.** Several recorded statements rest on the refuted mechanism:
    - avenue 1 is ranked first because a quadrupole term "supplies exactly the second-derivative content R4 shows is missing";
    - mixed or non-conformal ball/volume prescriptions are ranked "bottom, same no-go expected" because they add only first-derivative terms.
  - **Reason.** The target functional is itself a first-jet functional on the admissible space. So the rationale for avenue 1 is void, and the "bottom" ranking of h4 is unsupported. Prescriptions that are not ρ-conformal add first-jet functionals of the same type, so they are not excluded by the argument given.
  - **Required action.** In r2, correct the mechanism statements and re-justify or re-rank the avenues (RESEARCHER-DECISION below). The payload's "not covered" list is already neutral and needs no change for this.
- **F3 (minor). Location:** payload L42: "Hence no coefficient that is a function of \(\rho\)".
  - **Finding.** The reduction assumes c = c₀e^{F}, that is, c nowhere zero. A function of ρ that vanishes at ρ(p) is outside the computation.
  - **Required action.** Write "no such coefficient" (snippet below).
- **F4 (minor). Location:** proposal R3, the formula for (δΔ̃)w.
  - **Finding.** The overall factor w and the term W′² are missing. The correct form is e^{−2ψ}w[W′L₁ + (W″ + W′² + Ψ′W′)L₂].
  - **Reason.** This is harmless, because (a, b) are minimised over freely.
  - **Required action.** Correct it in the r2 record. The payload is unaffected.
- **F5 (minor). Location:** `crho_span_out_21.txt` and `crho_span_out_8.txt`.
  - **Finding.** The script's own rank(δω(p)) column reports the sets {5, 6} (seed 21, s = 1) and {4, 5} (seed 8), against the docstring's "must be 5". This is a tolerance artefact: `rank_check.py` with SVD and annihilator angles gives 5. It is not disclosed in the proposal.
  - **Required action.** Disclose it in r2, or tighten the tolerance.
- **F6 (minor, optional). Location:** Lemma R.
  - **Finding.** At any constant block, every constant δω with ∂Pf·δω = 0 is admissible exactly: it is closed, δρ ≡ 0 and δ𝔍 ≡ 0. Every nondegenerate value of ω is a constant block, and the level sets of the (3,3)-signature form Pf are connected. So "only functions of ρ pass" holds exactly; the numerical rank check only confirms it about nonconstant backgrounds.
  - **Note.** This also shows the ℓ² selection largely restates the manuscript's constant-block observation (appH L2884-2892). It is a constraint, not Problem A progress, and the payload correctly says nothing about Problem A.
- **F7 (minor, optional). Location:** payload, "between 0.24 and 0.71".
  - **Finding.** The range is correct for the 18 cases tested. Off-default runs give up to 0.83. "At least 0.24" would be invariant; as written it is acceptable because it is scoped to the two-jets tested.

## Scope of what is established
**Established (exact):**
- Lemma W and its fixed-volume variation.
- The 3D conformal identities.
- The reduction of ℓ⁴ stationarity for c = c₀e^{F(ln ρ)}, with balls in e^{2ψ(ln ρ)}G, to δR_Π ∈ span{L₁, L₂}.
- The ℓ² selection at the constant block (F6).

**Derived within the class (numerical on exact two-jets):**
- δR_Π ∉ span{L₁, L₂} at 18 tested backgrounds, plus 16 more that I ran.
- The dilaton part ∉ span either.

**Bounded no-go (M2).**
- *Hypothesis class:* item 265's H1-H8 with the two-jet qualifier; the local expansion extended to the background; isotropic, pointwise coefficients that depend only on the value of ω; order Λ²; ρ-conformal ball prescriptions; c nowhere zero.
- *Result:* no such coefficient supplies item 266's compensator.
- *Why M2:* it rules out, at the isotropic pointwise level, review-266-r2's relaxation 4 (configuration-dependent proper-time limits), which the manuscript keeps open about nonconstant backgrounds.
- *Priority:* this extends an accepted no-go to a wider class, so under the derivation-first rule it is deprioritised as a dispatch type. It still redirects the compensator search.

**Not a breakthrough.** Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

**Open relaxations, ranked by my judgement after F2:**
1. Orientation-dependent edge densities c(ω, n): a Noether-charge density, or a symplectic-flux Gauss-law count. The rationale must be restated in first-jet terms: they would add first-jet functionals beyond {L₁, L₂}.
2. A first-order covariance change of the state (SME R8). This is the only route with the ζ-weighted modular form of eq:first-law.
3. Ball/volume prescriptions that are not ρ-conformal, built from ω, G and V (h4). This is no longer "bottom". The prescription must stay compatible with ass:EE diamonds built from the emergent metric.
4. H4, the background equation at order Λ² (F-gated).
5. Replica selection at (6,2) (F-coupled).
6. The Lorentzian sign (E-gated).
7. The two-jet extension (it only firms up the obstruction).

**RESEARCHER-DECISION.** Given F2, which avenue comes next: (1), (2) or (3)? I lean to (1) or (3) for the infrared derivation. Both can be computed with the existing `crho_span.py` setup by adding columns, whereas (2) has no literature.

## Recommended disposition
Revise. For r2:
- regenerate the payload with the snippet below and re-run the generator and `cert`;
- correct the proposal record for F2, F4 and F5;
- keep the anchor and PRE pin (85ed18dc…, re-hash first);
- do not integrate r1.

## Corrected snippet
No new physics and no extra assumptions. Replace payload source lines 42-45:
```latex
constant block both functionals vanish together with \(\delta R_\Pi(p)\). Hence no such coefficient,
with balls of any metric \(e^{2\psi(\ln\rho)}G\), supplies the term required by the preceding paragraph.
```
This deletes the sentence "The two functionals contain the direction and its first derivatives at \(p\) only, whereas \(\delta R_\Pi(p)\) also contains its second derivatives." Nothing else in the payload changes. The INS and POST hashes will change; r2 must recompute them and pin them with a new certificate.

**Relevant files**
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\270-b-matrix-subsystem-stationarity\proposal-r1.md`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\270-b-matrix-subsystem-stationarity\payload_src_r1.tex`
- `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk270\jetdep.py`
