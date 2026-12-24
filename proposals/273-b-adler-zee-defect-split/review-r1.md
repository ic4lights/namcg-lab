PROVISIONAL VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/3

## Verdict
Both identities (I1) and (I2) are proved, and I confirmed them with a separate method of my own. The density, c_T, Δ and gap algebra is correct and agrees with the manuscript. Three statements in the payload need fixing before acceptance:
- one sentence is false as it would naturally be read;
- one identification is presentation-dependent but stated without that qualifier;
- one scope condition for n_D > 0 is missing, and the (6,2) pointer depends on it.

This verdict is provisional. It becomes final only after the separate full-scan passes attest.

## Source reading
- **Coverage:** digest + targeted reads; literal full scan pending in separate passes. Those passes are to attest in `scratch/gk273/scan-attestation-*-of-*.md` against `scratch/gk273/manifest-sha1.txt` (31 entries).
- **Pins:** I re-hashed the live tree. appH is `79a3a97e6f377cb7890072627b5efd96d2cb9369` and bib is `f41cd0c0461d0c7574b3d0dd38da216a6cd87629`; both match the manifest. I did not rely on the digest; I navigated by grep on the live working tree.
- **Read in full:**
  - appH L2195–2240: Problem B ledger label and Missing step.
  - appH L3561–3767: items 265, 266, 270.
  - appH L2806–2812: setting of the item-257 locality paragraph.
  - appH L4216–4294: replica cone, normalisation including the item-272 E3 sentence, gauge parameter, fermionic content, Dirac gluing, spin term, replica prescriptions.
  - appH L4380–4473: order Λ², local frame rotations, Moser variables, covariant variables, matrix gauge realisation.
  - appH L4698–4733: locality / Gauss-law edge, edge integral.
  - The anchor paragraph L3768–3819.
  - ch17 L19–45 and L115–140.
  - Ledger `## 265`, `## 266`, `## 270`, `## 271`, `## 272`.
  - Scout `reports/sme-scout-20261222-1830.md`: §0, R1 and §4.
- **Unreadable files:** none.

## Claim under review
- **Problem B.** Verbatim from appH L2203–2205: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **ch17 L122–123:** "*CRITICAL PATH; OPEN.* The fixed-algebra first-law identity is established, but not the required stationarity." The two sources agree.
- **Critical-path set** (re-derived): A, B, C, D1, E, F, G-derived, N. H, I and J are optional.
- **Original target.** Derive δS_D = 0 for the fixed-volume variations of the non-conformal tensor block from the microscopic action. This must use a specified map g^(0) → g, no pre-existing metric, and no import of Jacobson's hypothesis.
- **Claims:**
  - (I1) and (I2) hold exactly, off shell, for every closed ω.
  - The order-Λ² density equals √G(c_T R_G + b|V|²) + 4κ_X ρ² V·J up to a divergence.
  - c_T = c_A + Δ with Δ = n_D − 4, independent of α on the stated families.
  - The J-type terms drop at first order on the item-265 class.
  - The item-266 defect splits as c_A δA = c_T δA + (c_A − c_T) δA.
  - An entropy term of coefficient Δ cancels the defect iff c_T = 0, i.e. N_s = 22 − 8n_D, which includes (6,2).
  - The compensator is identified as (a) an entropy term of coefficient Δ plus (b) a ξ-term with stress c_T.

## Checks performed
**Reproduction pack (default parameters)** — every output matches the pack:
- `prove_scalar_identities.py L`: 80 directions, 0/0 nonzero.
- Q chunks: 225, 217, 188 and 190 directions (820 in total), all 0/0.
- Teeth: all True.
- `az_algebra.py`: ALL ASSERTIONS PASSED.
- `onshell_controls.py`: 4 ONSHELL and 2 OFFSHELL lines, as expected.

**Off-default runs:**
- `onshell2.onshell` with s2 = 1/3 and s3 = 2/5, seeds 41 and 57 on shell and 63 and 88 off shell: I1 = I2 = 0 exactly. The W2 relations fail off shell, which is consistent with them being on-shell records only.
- Teeth with RNG seed 29: all fire.

**Independent re-derivation (different method)** — `scratch/gk273/gk_indep2.py`:
- Explicit closed ω = ω̄ + dA with A a random rational polynomial of degree 2, 3 or 4, and ω̄ generic (not block form).
- Evaluated exactly at random rational points p ≠ 0.
- Derivatives of G⁻¹ from matrix identities. T is built directly from the coframe, with closedness checked rather than assumed. None of the proposal's jet library is used.
- Results at seeds 5, 101 and 202 (degree 3), 303 (degree 4) and 5 (degree 2): I1 = I2 = 0 exactly, and the Weitzenböck relation R = −(X/4 + Y/2 − |V|²) − 2 Box holds exactly. Changing 4R → 3R, halving the Y weight, or dropping the J term each gives a nonzero residual.

**Is the proof logically a proof?** Yes.
- Every term is an O(4)-joint scalar of derivative weight −2, so ω(p) can be put in block form and scaled to θ₂ = 1.
- The residual has two-derivative structure L(j2) + Q(j1), with no constant, j1-linear or mixed terms.
- The 40 quadratic-ϖ and 80 cubic-ϖ directions span the closed first and second jets (Poincaré lemma).
- Q vanishing on a spanning set and on all pair sums gives B(v_i, v_j) = 0, hence Q ≡ 0. This is valid polarisation, not sampling. The arithmetic is exact in Q(θ₁).

**Algebra re-derived by hand:**
- 4d conformal rule: ρR[g_ρ] = √G(R + 3 Box − (3/2)|V|²), with g_ρ = G/ρ.
- Coefficients after substituting (I2): R gives c_T = N_tot/6 − 4κ_X = N_s/6 + 4n_D/3 − 11/3, which equals the recorded value at L4263 (α = 1). |V|² gives b. Box ln ρ gives N_s/2 + 3n_D − 9. ∂J gives n_D − 2.
- ρ² ∂J = ∂(ρ²J) − 2ρ² V·J.
- c_A = (N_s + 2)/6 + n_D/3, as at L4263. Δ = n_D − 4 = −(c_A − c_T) as at L4381.
- Per-sector Δ: 0, 0, −4 and +1, where the Dirac +1 = +2 (from ρ²X) − 1 (gluing).
- c_T(α) = (N_s + α − 23)/6, which equals the recorded (N_s + α − 1)/6 − 11/3. Δ(α) = −4.
- Table rows: (22,0), (14,1), (6,2), (6,0) and (0,0) all check.
- Units: 1/G = cΛ²/2π, so the gap is (4 − n_D)Λ²/2π, which is 2Λ²/π at n_D = 0 (L4251). The stress c/2π equals c_TΛ²/16π².
- On the δρ = 0 modes, |V|² is O(ε⁴) and V·J is O(ε³), so √G R_G inherits the eigenvalue −1/4. This gives ρ²X → 1, as at L4438.
- Uniqueness within {R_G, |V|², divergences, V·J} follows because that eigenvalue is nonzero. It does not conflict with L4400/L4404 (r undetermined once S², q² or W2 are kept).

**Consistency with item 272 (E3):** −Δ is stated as the magnitude gap 1/G_A − 1/G_T of the normalisation paragraph, and the sign of the (b) term is left as "of the form", as item 266 leaves it. Consistent.

**Moser paragraph:** "(numerical, not proved)" at L4436 attaches to the ϑ-relation. The X-relation there is derived from that relation together with a numerical a₁ identity. (I2) proves the X-relation directly. The ϑ-relation is still numerical: given (I2), it is equivalent to the numerical a₁ identity. So L4436, L4404 and L4472 all remain true, nothing becomes stale, and no edit is required. A forward pointer is optional.

**Gauss-law −1:** imported, not derived. L4711 sets it "in the normalisation in which it equals the Kabat-type contact … here the electric centre and the normalisation are inputs", via Donnelly–Wall. The payload states the inputs honestly.

**Contact term cited as an entropy:** no. The payload names Δ as curvature-coupling plus contact terms and says an entropy term of that coefficient is needed and not derived.

**Literature:**
- `citecheck`: Solodukhin2015contact VERIFIED (doi ok; arxiv ok).
- I read the arXiv v4 text myself:
  - §3.4: c^(1) = 1, Kabat.
  - §6 item 7: gauge-independent for s = 1; possibly gauge-dependent for s = 2.
  - §7.1: the "entanglement entropy" is defined by a prescription that ignores the conical delta of the curvature coupling.
  - §8: contact terms "do not appear at all in the entanglement entropy"; the conical entropy is "not determined by a well-defined density matrix".
- CMT 1412.6522: I read the intro, eqs. (3)–(5), and the conclusion. The RS area formula equals the ⟨ΘΘ⟩ term of AZ. The second term, ⟨δΘ/δR⟩, and the contact terms enter (4G)⁻¹ but not the area term. The attribution is supported.

**Payload mechanics:**
- `payload_kit.py selftest`: PASS (23 controls).
- Re-running the generator regenerates byte-identical outputs. It reports 34 CTRL-FIRED and 6 BCTRL-FIRED, including html-entity, backslash-survival and \rho → CR. Payload guards and bib guards are CLEAN, and the quote check finds 10/10.
- The anchor occurs exactly once (PRE L3768), preceded by a CRLF blank line.
- I recomputed the POSTs independently:
  - appH: INS `466c5a0aab53dafcd95f9ecd99dfb1834c5c2850` / 7,559 B / 85 CRLF → POST `869364dc63ad3c3c179b732a433ab1508bb6cc6d` / 1,537,500 B.
  - bib: INS `1719093c21aab81f96f7f5134b1c267a08cb94ed` / 327 B → POST `2773ecfe179dcf7de3884ed17a9f6cba53962bec` / 45,195 B.
- No lone LF, non-ASCII byte, tab or trailing space. No duplicate bib key.
- My own compile certificate (out of repo): CERT PASS. 629 pages, rc = [0, 0, 0, 0], 0 undefined, 0 multiply defined, 0 bibtex warnings, Overfull 0 (max 0.000pt). Probes 'Adler' = 3 and 'induced Newton' = 1. The diff-check control fired.
- The anchor paragraph (L3768–3819) contains no "preceding" reference, so the insertion does not re-target any adjacency reference.

## Findings
**F1 — major.** Location: payload "The defect", source lines 65–67, "…leaves \(c_T\,\delta A_G(\partial D)|_V\), which no term of this kind cancels."
- **Finding.** Read after "Every area term with a constant coefficient contributes a multiple of the same change", the phrase "of this kind" means a constant-coefficient area term. Under that reading the sentence is false: a term of coefficient −c_T cancels the remainder. The same false claim appears in proposal §5 ("No constant-coefficient area term … cancels that remainder").
- **Required.** Replace with the snippet below, and correct the §5 record.

**F2 — major.** Location: "The first term is the fixed-volume first variation of the Wald functional \((c_T\LUV^2/8\pi)A_G\) of the induced density".
- **Finding.** The Wald/Noether coefficient of this density depends on the presentation: L4400 and L4404 say "the density fixes no value of r", and c_W(r) varies with r. It equals c_T only in the presentation of (I2). The payload's own Adler–Zee sub-block says so, but this sentence states it unqualified.
- **Required.** Add "in the presentation above" (snippet below).

**F3 — major (missing scope condition).** Location: "The defect" sub-block, and the (6,2) clause.
- **Finding.** The entropy reading of items 265 and 266 uses the item-257 local expansion for bounded regions, which is stated for "the bosonic sectors with \(n_D=0\)" (L2809). The ledger `## 266` records "c_A = 2 at (6,2), pending Dirac extension of item 257", and the proposal itself lists this as needed. The payload extends c = c_AΛ²/8π, and hence the defect split and the (6,2) statement, to n_D > 0 without saying so.
- **Required.** Insert the qualifier sentence below.

**F4 — minor.** Location: "for gauge fields the published contact term is absent from the entanglement entropy~\cite{Solodukhin2015contact}".
- **Finding.** Solodukhin's "entanglement entropy" is defined by his §7.1 prescription, which drops the delta. Stated without that qualifier, the sentence sits badly with the next statement that the Gauss-law edge entropy supplies −1, which Donnelly–Wall identify with the same Kabat term (L4713). It also departs from the manuscript's own wording at L4285, "bulk-mode entanglement entropy".
- **Required.** Snippet below.

**F5 — minor.** Location: "\emph{Identification.} … term therefore splits into".
- **Finding.** −c_A δA = Δ δA − c_T δA is one of a one-parameter family of rewritings. Δ is singled out only by taking the stress to be that of the induced action, with coefficient c_T.
- **Required.** Snippet below.

**F6 — minor.** Location: "together with the Dirac gluing term".
- **Finding.** In Δ = −4κ_X − n_D the gluing enters with a minus sign: it raises c_A by n_D (L4270, L4274).
- **Required.** Snippet below.

**F7 — minor.** Location: "(80 second-jet directions, 820 first-jet directions and pair sums)".
- **Finding.** The count is 40 directions plus 780 pair sums. Item 265's own wording is "40 directions … and on the 780 sums".
- **Required.** Snippet below.

**F8 — minor.** Location: the α sentence, "with the connection density … the coefficient of \(R_G\) is the value \(c_T(\alpha)\)".
- **Finding.** The R_G coefficient of the connection density alone is (α − 21)/6. c_T(α) is the coefficient of the whole density with scalars and ghosts. Also, the recorded c_T(α) comes from off-shell mode fits (L4260); the payload states an equality, not a derivation, which is correct. The proposal's C6 wording "now a derivation" overstates this.
- **Required.** Snippet below, and soften C6 in the record.

**O1 — optional.** Source line 64 is much longer than the surrounding wrap. This is cosmetic only; the certificate passes.

No PRIOR-CLAIM-ERROR. **Optional route:** L4400's sentence that the r = −4 torsion remainder "vanishes on every such mode and not on pairs of modes with different wave vectors". With (I1) and (I2), that remainder equals 6|V|² − 2 Box ln ρ − 2∂J. Its plane-wave averages therefore vanish for every superposition of δρ = 0 modes, so the sentence can only be true in a pointwise reading. This is a tier/wording audit, not a finding against this payload.

## Scope of what is established
- **DERIVED (exact; every closed nondegenerate ω; Euclidean η = δ; four matrix coordinates; Poisson limit):** (I1) and (I2). These turn the X-relation recorded on J = ∂J = 0 jets into a consequence of a proved off-shell identity. The ϑ-relation stays numerical.
- **PROGRAMME-CONDITIONAL**, on the recorded one-loop Λ² density, one proper-time limit, the fixed-state replica, α = 1 outside the stated family, the item-265/266 class (H1–H8 with the two-jet qualifier), the local expansion, and, for n_D > 0, its Dirac extension (F3):
  - the c_T R_G + b|V|² + 4κ_X ρ² V·J form;
  - c_T as the unique R_G coefficient in that presentation class;
  - Δ = n_D − 4;
  - the defect split;
  - "cancels iff c_T = 0";
  - the (a) + (b) rewriting of the compensator.
- **Nothing supplied:** neither the entropy term (a) nor the ξ-term (b).
- **Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.** No label change.
- **Milestone: none.**
  - M1 does not fire: the identities do not derive stationarity or ass:EE.
  - M2 does not fire: once F1 is fixed, the only negative content is inside the classes of items 266 and 270.
  - M3 does not fire: no merged claim is wrong.
  - The "(6,2) → one edge-type entropy unit" statement is a conditional sharpening that depends on F3's Dirac extension and on the Gauss-edge normalisation input. It is not a redirect that rules a route in or out.

**Open avenues, ranked:**
1. **Dirac extension of the item-257 bounded-region local expansion with antiperiodic gluing.** This is within the core and derivation-grade, and it gates every n_D > 0 statement here, including (6,2).
2. **At (6,2), an entropy term of coefficient −1 after the Gauss edge**, from a second or non-singlet U(N) edge sector (R6). Fliss–Frenkel is not independently verified.
3. **H4: the Iyer–Wald identity of the (I2) form √G(c_T R + b|V|²) + 4κ_X ρ² V·J** on an order-Λ² background. This is F-gated, and V·J enters at first order there.
4. **Replica selection.** c_A^sm = 0 = c_T at (6,2), but this is an equality of vanishing coefficients.
5. **Orientation-dependent or non-pointwise area densities** (relaxation 3 of item 270).
6. **Lorentzian sign** (E-gated). It does not affect the split.

## Recommended disposition
Revise in round 2 with F1–F8 applied verbatim, and correct the record (proposal §5 sentence, C6 wording, a C10/C11 note on the Dirac extension). Regenerate the payload, POSTs and certificate. No author decision and no SME consultation are needed.

## Corrected snippet
No new physics. The only assumption added is F3's, and it is stated explicitly in the text.

F7 — replace
`(80 second-jet directions, 820 first-jet directions and pair\nsums)`
with
```latex
(80 second-jet directions, 40 first-jet directions and their 780
pair sums)
```

F8 — replace `\(\mathfrak J=0\), the coefficient of \(R_G\) is the value \(c_T(\alpha)\) recorded there,` with
```latex
\(\mathfrak J=0\), the coefficient of \(R_G\) in the whole density is the value \(c_T(\alpha)\) recorded there,
```

F4 — replace `for gauge fields the published contact term is absent from the\nentanglement entropy~\cite{Solodukhin2015contact}.` with
```latex
for gauge fields the contact term of~\cite{Solodukhin2015contact} is absent from the entanglement entropy as
defined there.
```

F6 — replace `\(-4\kappa_X\) of \(\rho^2X\) to \(R_G\) together with the Dirac gluing term,` with
```latex
\(-4\kappa_X\) of \(\rho^2X\) to \(R_G\) together with \(-n_D\), the excess of the antiperiodic Dirac gluing in \(c_A\),
```

F3 — after `backgrounds of this class as well, so the defect is the shared term alone.` insert
```latex
For \(n_D>0\) this also takes the local expansion for bounded regions of the slice, recorded for the bosonic
sectors, to hold for the Dirac sectors with the antiperiodic gluing, which is not derived here.
```

F2 — replace `of the Wald functional \((c_T\LUV^2/8\pi)A_G\) of the induced\ndensity,` with
```latex
of the Wald functional \((c_T\LUV^2/8\pi)A_G\) of the induced
density in the presentation above,
```

F1 — replace `\(c_T\,\delta A_G(\partial D)|_V\), which no term\nof this kind cancels.` with
```latex
\(c_T\,\delta A_G(\partial D)|_V\); a further area
term cancels this remainder only by making the total area coefficient zero.
```

F5 — replace `term therefore splits into an entropy term` with
```latex
term can therefore be written as the sum of an entropy term
```
and replace `and, for \(c_T\neq0\), a term of the form` with
```latex
and, for \(c_T\neq0\), with the stress taken from the induced action, a term of the form
```

No integrator instructions are given, because the verdict is not ACCEPT. Files relevant to this pass:
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\273-b-adler-zee-defect-split\proposal-r1.md`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\273-b-adler-zee-defect-split\payload_src_r1.tex`
- `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk273\gk_indep2.py`
- `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk273\cert_gk.txt`
- `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk273\math-journal.md`
