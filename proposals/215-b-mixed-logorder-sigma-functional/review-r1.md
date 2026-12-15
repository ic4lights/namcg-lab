VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/2

## Verdict
The central identities are correct: I re-derived them by hand, checked them independently, and the full pack reproduces with matching pins. Two payload statements go beyond what is established and must be fixed before integration:
- **The τ_Ω relation.** The completed and fixed-state functionals, and the (6,2) value −4Y, rest on D[τ_Ω] = −D[R_ijij]. That relation is only sampled, but those results are written as holding on all radial backgrounds.
- **The independence sentence.** It is false for constant b. Its construction also leaves the compact-support class in which the integrated identities hold.

## Source reading
- Method: digest plus targeted reads. `make_digest.py --check` printed DIGEST CURRENT. On this dirty tree that is not evidence of freshness, so I re-hashed the live appH: 36c529d76d2961804a2dba2e95457b0da177fa66, 1,299,457 B. It matches the pinned PRE. The tree is dirty only from accepted items 211–214.
- **appH, read in full:**
  - Problem B ledger label and Missing step (L2199–2236).
  - Cone log coefficient at (6,2), contact terms, content dependence (σ_per, σ_cmp, σ_fs, ā_1, ā_1^bos, N_tot, κ_X) and bundle-curvature entropy (L2396–2438).
  - Rotation-covariant directions and the P caveat, DtN, Gauss-law edge and edge integral (L2690–2759).
  - The item-165, item-207 and item-211 paragraphs, and the anchor (L2761–2858).
- **ch17, read in full:** the Problem B passage (L118–138) and L640–735.
- **Review 211-r2:** Verdict, Scope and avenues.
- **Not read in full:** reviews 165-r2 and 207-r2, and ledger ## 165 / ## 207 / ## 211. I relied on them only through the integrated text above, and every claim I needed was checked against that text.
- **Full scan:** not performed and not required. The payload is insert-only and changes no definition, assumption, scope or status passage, so 3(c) does not apply. Ordinal 139 is not a 3(a) item, and dirty-chapters comes only from accepted, build-verified items.

## Claim under review
- **Claim:** the complete first-order log-order Σ-functional along closed, fixed-volume (δρ = 0), mixed-component directions about radial block backgrounds, for the periodic, completed and fixed-state replicas. It is stated in the data A, Y, Z, and the claim includes:
  - the κ_X datum Z cancels at N_s = 6;
  - edge, weighted-edge, extrinsic and Kabat terms carry no Y;
  - at (6,2): σ_per = σ_cmp = 0, and σ_fs = −4Y/24π with the stated pointwise density;
  - the two completion contacts split as +16A + 2Y and −16A + 2Y.
- **Original target (Missing step):** derive δS_D = 0 for fixed-volume variations, including the tensor block, from the microscopic dynamics, together with the area term and its relation to the emergent metric.
- **Ledger, quoted verbatim:** "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **ch17:** "CRITICAL PATH; OPEN." The completion list is A, B, C, D1, E, F, G-derived, N, as in the dispatch, so there is no discrepancy.

## Checks performed
**Re-derived by hand:**
- **D[R_G].** δR = −R̄^{mn}h_mn + ∇∇h with tr h = 0, and R̄^{mn}h_mn = 2φ(R_⊥ − R_∥).
  - The diagonal part contributes 2(□_⊥ − □_∥)φ.
  - Closedness gives ∂_i h_{i3} = −b d_4 − F∂_3δω_12 and ∂_i h_{i4} = b d_3 − F∂_4δω_12.
  - The Δ_⊥ terms cancel (±2b lpw/F²). The Δ_∥ terms give −2Δ_∥(δω_34/b + δω_12/F) = 0 by δρ = 0.
  - The non-derivative terms collapse to 2δa R_⊥, with R_⊥ = −8F′/F³.
  - Result: D[R_G] = −16F′F⁻³δa − 2Jt/F², which agrees with the recorded item-207 value on the constant-Q path.
- **D[R_ijij].** The conformal rescaling of the normal block gives −2φR_⊥ − 2F⁻²Δ_⊥φ. The mixed-type Γ̄ vanish on the product, and so does the ⊥-type Γ̄ at r = 0, so there are no other contributions. Result: −16F′F⁻³δa − 2b lpw/F².
- **D[R_Σ] and D[R_ii].** D[R_Σ] = 2Δ_∥φ = −Δ_∥(δa/b²), a total derivative. D[R_ii] then follows from Gauss.
- **W.** W = R_ijij − R_ii + R/3, so R_Σ − 3W = R_ii − 2R_ijij for totally geodesic Σ, as the proposal uses.
- **Integrated data, all reproduced:** ∫tang = Z/2; ∫D[R_G] = −16A + 2Y; ∫D[R_ii] = −16A; ∫D[R_ijij] = −16A − 2Y; ∫D[W] = −16A/3 − 4Y/3; ∫D[E_s] = −4A + Y/2 + Z/8.
- **Replica functionals, all reproduced:** every A, Y and Z coefficient in all three replicas. The Z coefficients are (6 − N_s)/8, −(6 − N_s)/16 and (6 − N_s)/8, for every n_D.
- **(6,2) and the contacts, all reproduced:**
  - fs = −4Y;
  - τ gives 16A + 2Y, and −(3/2)ā_1^bos gives −16A + 2Y;
  - the Kabat contact gives −16A;
  - the Y-zero loci are as stated, and the fs locus (3N_s + 6 + 8n_D)/10 > 0.
- **Recorded (6,2) density, worked pointwise:** the δa, L and tang terms cancel, leaving 2(Jt − b lpw)/F², which integrates to −4Y.
- **Smaller identities:** the Liouville identity (√G_Σ X = 2|∂ln b|² = ½|∂ln√G_Σ|²) holds, A = −⅛∫R_ijij δa holds, and Y is half of ∫(R_ijij δa − √G_Σ δR_ijij).
- **Edge densities:** both have zero first-order datum. The Δ ln w term is a total derivative, the |∇ ln w|² term is 2D conformally invariant, and δρ = 0.

**Reproduction pack:**
- `payload_kit selftest`: PASS, 23 controls.
- `coeff215.py`: COEFF215 PASS, all invariants as stated.
- `verify215.py`: default PASS 27/0 with 17 controls fired and 0 dead; off-default VERIFY_SEED=4471 also PASS 27/0.
- `verify215_span.py`, off-default SEED=777, BGSET=alt, BGIDX=2: dim V = 56, rank 56, PASS 617/0 in 142 s.
- **My own τ check** (`C:\Users\redgi\AppData\Local\Temp\claude\s\770595257545\scratchpad\gk215_tau.py`):
  - two new backgrounds, outside the pack's 8, with F″ ≠ 0 (the pack has F″ = 0 throughout) and cubic b, 3 random directions each;
  - (T), (R) and (Rn) hold exactly, and δρ = 0 holds.
  - This is further sampling. It is not a proof.
- `make215_r1.py`: SRC, INS and POST pins as dispatched, all CTRL-FIRED, anchor at PRE L2856.
- `test_pins_r1.py`: ALL PINS VERIFIED.
- `cert215_r1.py`: CERT PASS.
  - rc=[0,0,0,0]; 0 undefined, 0 multiply defined; Overfull total 0 (max 0.000pt); 563 pages; diff --check clean, and its control fires.
- **Independent splice** (`C:\Users\redgi\AppData\Local\Temp\claude\s\770595257545\scratchpad\gk215_post.py`, backslash built with bytes([92])):
  - INS 8e513623…, 9,155 B, 46 CRLF;
  - two-line anchor occurs exactly once, preceded by a blank CRLF line;
  - POST 7052f87fc71fa36fcb250e0363b0c4847fd87729, 1,308,612 B, byte-identical to `appH-spliced-r1.tex`;
  - 0 control bytes, 0 non-ASCII;
  - no Status:, CRITICAL PATH, DERIVED, \label, \cite or IKKT tokens; PROGRAMME appears once, in the closer;
  - the three refs are each defined once (ch03, ch06, ch08);
  - "Problem~B remains open and PROGRAMME CONDITIONAL." goes from 12 to 13. A raw count of "Problem~B remains" gives 13 → 14, because of the bare L2256 "remains open."
- **Item (6):** "IKKT" appears only in the proposal prose, not in the payload, so nothing unsourced enters the manuscript.
- **Literature:** no new citations. Solodukhin2011 enters only through recorded densities. I did not re-verify it here.

## Findings
1. **Severity: major. Location:** payload, metric/holonomy and replica parts, and the final scope sentence.
   - **Finding:** D[τ_Ω] = −D[R_ijij] is introduced correctly as "exact arithmetic at the backgrounds stated below". But ∫D[τ_Ω] = 16A + 2Y is then displayed beside the derived integrals with no qualifier. The σ_cmp and σ_fs functionals, the (6,2) value −4Y, and the contact split all depend on it. The closing sentence lists "radial block backgrounds" as the class, and its "pointwise formulas were checked …" groups derived and sampled formulas together.
   - **Reason:** the relation is verified only at sampled background jets: the pack's 8 plus my 2. Sampling rational points of an 8+-parameter rational function is not a proof.
   - **Required action:** state that the completed and fixed-state functionals, and the (6,2) statements, rest on the sampled τ relation off the sampled backgrounds. Alternatively, supply a symbolic general-jet verification of (T) at a point, as item 211 did for E_s and X, and say so. The periodic functional does not depend on τ and needs no qualifier.
2. **Severity: major. Location:** the payload sentence "The three are independent: …".
   - **Finding, part (i):** the construction ϖ_4 = ∫s dx³ gives d_4 = 2∫^{x³}χ dx³′ on Σ. This is not compactly supported unless ∫χ dx³ = 0 on every line. So the direction leaves the class "δa and d_γ with compact support" for which ∫Jt = −∫b lpw, and hence the Y-form of every functional, holds.
   - **Finding, part (ii):** closedness gives Δ_⊥δω_34 = ∂_3d_4 − ∂_4d_3. So for constant b and compact d_γ, Y = bF⁻²∫curl d = 0, and Z = 0 as well. "Y is independent of the other two" is therefore false at constant b.
   - **Required action:** add the line-integral condition on χ, so that d_γ has compact support. Restrict the independence claim to nonconstant b, swapping x³ and x⁴ if ∂_3b ≡ 0, and record that Y = Z = 0 for constant b. The researcher must check the construction under the added condition, so that Y = −2F⁻²∫∂_3b·v ≠ 0 for suitable compact v.
3. **Severity: minor. Location:** "The datum Y is therefore carried only by R_G, by R_ijij through W, and by τ_Ω."
   - **Finding:** e = E_s carries Y/2 in ∫D[E_s]. It does so through its R_G/4 part, since D[E_s] − ¼D[R_G] = tang/4.
   - **Required action:** say "by R_G (also through e, whose datum is ¼D[R_G] plus a tangential term), by R_ijij and by τ_Ω".
4. **Severity: minor. Location:** the sentence "directions whose jets span the space of closed first-order directions … (of dimension 56)".
   - **Finding:** the direction space is infinite-dimensional. The 56 is the dimension of the space of their second-order jets at the point.
   - **Required action:** reword accordingly.

## Scope of what is established
- **Proved, conditional on the class:**
  - The class: Poisson limit, Gaussian order, one loop, α = 1, radial block backgrounds, first order in t, H1 and H2, the recorded replica densities with the formal Dirac weights for n_D > 0, Assumption dictionary and Assumption emergent-op.
  - Within it:
    - the pointwise D[R_G], D[R_ijij], D[R_Σ] (a total derivative, so the Euler term has no datum) and D[R_ii];
    - the integrated data apart from τ;
    - the periodic functional;
    - the (6 − N_s) proportionality of the Z channel in the periodic replica.
- **Sampled only:**
  - D[τ_Ω] = −D[R_ijij], and with it the completed and fixed-state coefficients and the (6 − N_s) factor in those replicas;
  - the (6,2) fs value −4Y and the contact split. The pointwise fs density formula is derived given τ.
- **Not established:** stationarity of S_D; replica selection; the induced-action (Wald-type) side; H1 (connection-sector reduced density matrix along P-breaking directions); the emergent metric.
- **Classification:** PROGRAMME-CONDITIONAL. Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change.
- **Value:** a useful, exact sharpening. It turns the (6,2) replica ambiguity on tensor directions into one metric datum, Y, which is nonzero only for nonconstant b. It is not a breakthrough.

**Open avenues, ranked:**
1. A general-jet (symbolic) proof of D[τ_Ω] = −D[R_ijij] on radial backgrounds. It is cheap and would make Finding 1 moot.
2. Matrix-side replica selection at (6,2): Dirac gluing and contact content. This decides between 0 and −4Y on these tensor directions. It is gated on fermion replica gluing and on A.
3. Removing H1: the connection-sector reduced density matrix along P-breaking directions on nonconstant b (211-r2 avenue 2). Alternatively, a P-preserving direction with D[X] ≠ 0.
4. The induced-action side of A, Y and Z at log order. Dong's term is O(k²), so at first order this is a Wald-term comparison.
5. Non-radial F (the (12) channel), and second order in t (squashed-cone k² terms).

## Recommended disposition
Revise: apply Findings 1–4, then regenerate SRC, INS and POST and re-certify. Current pins, valid only for r1:
- PRE: 36c529d76d2961804a2dba2e95457b0da177fa66, 1,299,457 B.
- SRC: ea7143e4580a4de4dee923b2afa56d6b568dddb3, 9,108 B.
- INS: 8e5136231d431292514893deaabf88977cfee889, 9,155 B, 46 CRLF.
- POST: 7052f87fc71fa36fcb250e0363b0c4847fd87729, 1,308,612 B.
- Anchor: PRE L2856, POST L2902. Closer count 12 → 13.

## Corrected snippet
These need no new physics or assumptions. For Finding 2 the researcher must verify the construction.
- **After the τ sentence,** add: "(at the sampled backgrounds; not proved at others)".
- **At the end of "The three replicas",** add: "The periodic functional does not involve \(\tau_\Omega\); the completed and fixed-state functionals and the statements on \((N_s,n_D)=(6,2)\) below use \(\int\mathsf D[\tau_\Omega]\), and away from the sampled backgrounds they rest on the relation \(\mathsf D[\tau_\Omega]=-\mathsf D[R_{ijij}]\)."
- **Independence sentence:** "… with \(\psi\), \(\chi\) of compact support on \(\Sigma\) and \(\int\chi\,\mathrm dx^3=0\) for every \(x^4\), so that \(d_\gamma\) has compact support, … ; so for nonconstant \(b\) the datum \(\mathsf Y\) is independent of the other two … . For constant \(b\), \(\mathsf Y=\mathsf Z=0\), since \(\Delta_\perp\delta\omega_{34}=\partial_3d_4-\partial_4d_3\)."
- **Findings 3 and 4:** use the wording given in the Required actions above.

END OF REVIEW 215-r1
