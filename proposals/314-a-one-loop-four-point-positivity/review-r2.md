VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict

All three round-1 findings are closed, the one deviation the researcher took from my R1 snippet is mathematically correct and I re-derived it independently, and I ran my own out-of-repo compile certificate this session (0 Overfull >2pt, 0 undefined, 8/8 probes at count 1).

## Source reading

**Digest + targeted reads.** `make_digest.py --check` was reported STALE by the researcher and I did not rely on it; I re-hashed the anchor-critical file directly. `chapters/appH-microscopic-proofs.tex` PRE = `030cad22f36e441ad83d24351421df3898d5085e` / 1777989 B — pin current, working tree clean for `chapters/` and `bib/`.

Read in full this session: `review-r1.md`; `proposal-r2.md`; `payload_src_r2.tex` (all 34 lines); `check_r1_wording.py`; `gens.py`; appH L11–22 (Problem A ledger label), L3154/L3201 (paragraph boundaries), L3185–3199 (item 219's ϱ passage), L3293–3372 (items 223, 224, anchor), L7965, L9356–9358, L9402, L9513, L9594, L10561 (bare-Σᵢ and "preceding paragraph" sites); `ch17-agenda.tex` L712–729; `reports/ledger.md` headers; the r1↔r2 payload diff.

## Claim under review

**Claim (round 2).** Wording revision only: R1 (species-trace sentence relabelled and re-normalised), R2 (ϱ clause kept and tightened), R3 (paragraph reference made explicit). No new mathematics, no new assumption, no status change.

**Original target.** Problem A, appH L16–17: *"Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."* Target = the Problem A item of `sec:ch17-done`: Assumption~\ref{ass:dictionary} derived, or the chains of the other critical-path problems re-derived without invoking it (`ch17-agenda.tex` L721–723, which adds "Renaming the same map does not meet this item."). Route (b) sub-problem 2, avenue (1) of item 224. **Status: OPEN. Priority: CRITICAL PATH.**

## Checks performed

**Direct verification (independent re-derivations I performed myself):**

- **R1 label — the researcher is right and my r1 snippet was wrong.** From payload lines 3, 9, 11: δF_{μν}=δF_{IJ}=0, δF_{μI}∝(Θp)_μ a_I, and ℱ_i=Σ_{μ,I}Σ_i^{μI}ad δF_{μI}. The generator a leg carries is therefore the *contraction* Σ_i^{μI}(Θp)_μ a_I over μ∈{1..4}, I∈{5..10} — 24 coordinate pairs at once — not a fixed pair (μ,I) unless Θp and a are each one-component. My r1 phrase "a single unit generator Σ_i^{μI} of the plane of Θp and a" mislabelled the object. The researcher's Σ_i^{(p,a)} is the correct referent.
- **Value, re-derived analytically (not just numerically).** With w=Θp supported on the first four coordinates and a on the last six, the 2-form has rank 2, so B is simple. I derived in the vector representation B² = −|w|²|a|²(ŵŵᵗ ⊕ ââᵗ) by direct index computation (the cross blocks vanish because B[μ,k] and B[k,ν] cannot both be nonzero), hence B⁴ = |w|⁴|a|⁴P, tr = 2|w|⁴|a|⁴. In the chiral-16 spinor rep, B = ½γ(w)γ(a) with γ(w)γ(a) anticommuting-pair structure giving (γ(w)γ(a))² = −|w|²|a|², so B² = −¼|w|²|a|²1₁₆ and tr B⁴ = |w|⁴|a|⁴. With weights +1 and −½: **(2 − ½)|Θp|⁴|a|⁴ = (3/2)|Θp|⁴|a|⁴** — exactly the payload's value, and exactly the "2 from the vector less half of 1 from the spinor" split.
- **Sign of the four legs.** The six sign tuples with Σs_j=0 all have ∏s_j=+1, so tr((s₁B)…(s₄B)) = tr(B⁴). The clause "up to sign and coefficient" is accurate and the conclusion "positive multiple" is forced.
- **C6 is a real control, and I verified it analytically.** For e₀∧e₄ + e₁∧e₆ the two planes are disjoint, so the vector part gives tr = 4 and the spinor part gives ½(1 − Γ⁰Γ⁴Γ¹Γ⁶/4) with tr of the quartic gamma product zero, i.e. tr = 8; weighted, 1·4 − ½·8 = **0**, matching the script's 0.000000. Simplicity is genuinely essential; the control is not vacuous.
- **My own off-default run.** 48 trials at scales 1e-4 … 1e5 with random phases and signs: relative deviation 5.7e-16 (C2), 4.2e-17 (C4), 2.6e-16 (my analytic B² formula). The absolute deviations look large at 1e5 only because the predicted value is ~1e24.
- **Bare Σᵢ.** Confirmed taken: appH L7965 (twice, "tr(Σᵢ⋯Σᵢ)"), L9358 ("Because Σᵢ acts on the species index only"), L9402 (twice, "tr ΣᵢΣᵢ"), plus C_{Σᵢ} at L9513/L9594. The researcher's rejection of the bare-Σᵢ draft is justified — and the claim understates the collision. The new Σ_i^{(p,a)} is followed by `^`, does not match the guard regex, and occurs exactly twice in the spliced file, both inside the new sentence.
- **R3.** Item 224's title is at appH L3327 and it does contain the two-point formula (L3350–3354); item 223 (L3293) is the other self-energy paragraph, so the apposition "on the one-loop self-energy with a common proper-time cut-off" disambiguates correctly. The probe "point formula of the preceding paragraph, on the" occurs exactly once in the compiled PDF (the L10561 site reads "…of the preceding paragraph, on the continuation…"), confirming the researcher's fragile-probe diagnosis.
- **R2.** The payload contains zero occurrences of `Hermitian`, `hermitian`, `sesquilinear`, `reflection positive`, `reflection positivity`, `fails`. The named paragraph is appH L3154 ("A reflection of the Gaussian fluctuation measure built from the coordinate matrices at the constant block"), whose L3191 does carry the commutator square to θ₁-reversed. The closing clause "which records the same non-invariance for the one-loop term and not a new property of ϱ" makes both forbidden readings impossible, and it explicitly disclaims novelty for item 219.
- **Tier-3 Hermiticity argument:** absent from all 34 payload lines; guards `no-hermiticity-argument`, `no-reflection-positivity-claim`, `no-fails-claim` fire with positive controls.

**Scripts run (all reproduced):**

- `check_r1_wording.py` — ALL PASS, stdout byte-identical to `check_r1_wording.out`.
- `verify_314.py` default and `--offdef` — ALL PASS both, byte-identical to the round-1 pins (so the wording edit did not leak into a check).
- `make_payload_r2.py` — GENERATOR OK; 17 package guards + 20 kit controls + 3 provenance controls all fired; 17 Status/Priority/Completion lines byte-identical PRE→POST; refs `['ass:dictionary']`, cites `['IKKT1997']`.
- `python scripts/payload_kit.py selftest` — SELFTEST PASS, 23 controls.
- **Independent splice.** I rebuilt it myself. First attempt without the canonical extra CRLF gave INS 6415 B / CRLF=34 / POST `cd927f5a…` / 1784404 B — a 2-byte shortfall. With the canonical `payload(CRLF) + one trailing CRLF` join I reproduce **INS `157d4e31…` / 6417 B / CRLF=35** and **POST `de01b9aa…` / 1784406 B**, byte-identical to the submitted `appH-spliced-r2.tex`. Payload occupies POST lines 3370–3404, blank line 3404, anchor 3405.
- **My own certificate** (I could not do this in round 1; the earlier denial was my `rm -rf`, not the compile): `rc=[0,0,0,0]`, 0 undefined citations, 0 undefined references, 0 multiply defined, 0 bibtex warnings, **Overfull hbox: total 0, >2.0pt 0, max 0.000pt**, 704 pages, all 8 probes at count 1, `git diff --check` rc=0 with the trailing-space control firing, `CERT PASS`.

**Not independently verified:** `citecheck.py bib/namcg.bib IKKT1997` returns `NO-IDENTIFIER`, i.e. "not independently verified" by the tool. The bib file is byte-identical to round 1 (`6a035774…`/46513 B) and unchanged this round; round 1 verified the paper by reading hep-th/9612115 pp. 9, 11, 17 directly. Carried over, not re-checked.

## Findings

**No blocking or major findings.**

**Minor observation 1 (no action required). Location:** payload line 29.
The clause "as the paragraph on a reflection of the Gaussian fluctuation measure carries \(V\)" points at appH L3154–3199, which performs the operation on "the commutator square ‖[u,v]‖²" (L3191) but never uses the symbol *V*; *V* is defined in the paragraph on rotation positivity (L3201) and cross-referenced back at L3321 and L3357. The identification is recoverable and the statement is accurate — that paragraph does carry V — so I do not require a change. Optional tightening if the researcher ever touches the sentence: "carries the commutator square \(V\)".

**Minor observation 2 (no action required). Location:** payload line 26.
"the weighted species trace … of its fourth power" states the fourth power twice (once in prose, once in the formula). Harmless and unambiguous.

**Minor bookkeeping note for the author/integrator.** `reports/ledger.md` already contains `## 225 - B.os-versus-krein-majorant-reading (Problem B) - 2026-12-16`. The current series already reuses ordinals (224 appears twice), so assigning 225 to package 314 follows the present convention, but the ledger will carry two `## 225` headers. Pre-existing drift, not introduced here.

## Scope of what is established

- **DERIVED, exact, within the stated class** (unchanged from round 1, plus the now-explicit species-trace identity): the reduction of the O(A⁴) term to the four-generator term; δ(−□)=0 for transverse A; vanishing of the weighted 1–3-generator traces; the match to IKKT1997 (3.51) in the commuting limit; the closed-form plane-wave kernel (2 planar, 14 nonplanar); UV finiteness at ς>0; Γ⁽⁴⁾<0 on real linearly polarised single waves; R_π invariance; ϱ ↔ θ₁ reversal; the order counting. **New in round 2, DERIVED exactly:** Σ_i w_i tr((Σ_i^{(p,a)})⁴) = (3/2)|Θp|⁴|a|⁴ for the simple bivector, with the 2 − ½ split, the +1 sign product, and the 1/16 leg-coefficient product — verified analytically by me and numerically at machine precision off-default, with a working counterexample control.
- **Conditional on the supplied content:** everything above is conditional on the IKKT content (package 311, O1/O2, pending the author) being supplied rather than derived.
- **Numerical only, on computed families:** negativity at ς=0; the ϱ non-invariance witness.
- **Open, not claimed:** the rotation form at g⁴ (four-linear form with two reflected legs, not computed); ϱ reflection positivity; connection fluctuations; the Lorentzian contraction; the interacting measure.
- **Not closure.** Problem A stays OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL. The classification is PROGRAMME-CONDITIONAL on the supplied content. Round 2 changes no status, priority or completion line (17 such lines asserted byte-identical PRE→POST, which I verified myself).
- **Consequence under the derivation-first directive:** unchanged from round 1. This remains a bounded sub-lemma and an accuracy correction to its own statement. It derives no critical-path step and carries no milestone.

**Relaxations that could still favour the infrared / full-GR derivation, ranked** (carried forward from round 1, re-checked against the current ledger and Chapter 17 L720–729):

1. **Tree-level four-leg reflected form at order g² on the strict time-zero class** (V plus connection exchange). The first order that decides interacting four-point positivity; a positive outcome would be derivation-grade data for item 217(i) at chaos 2. Highest value, and it attacks the object whose ϱ behaviour the corrected R2 clause now records.
2. **Four-linear form of Γ⁽⁴⁾ with two R_π-reflected legs at g⁴**, using the per-q Widder criterion of item 220 in the two-particle channel. Round 2 supplies exactly the species-trace and leg-sign input this consumes.
3. **Connection-fluctuation quartic term** — the same reduction with δ(−□) ≠ 0, relaxing the "transverse coordinates vanish" hypothesis.
4. **Finite-N common regulator** (avenue 2 of item 224), relaxing the "content supplied, common t0" hypotheses.
5. **The density step for the ϱ Hermiticity argument** — a further no-go only; lowest value.

Avenues 1 and 3 relax hypotheses that the payload itself names as scope limits; avenue 4 relaxes the regulator hypothesis. None of them is closed by anything in this package.

## Recommended disposition

**Integrate as-is.** The three round-1 findings are closed, the one deviation from my snippet is correct and better than the snippet, and the package compiles cleanly under my own certificate.

## Integrator instructions

1. **Re-pin before splicing.** PRE must be `030cad22f36e441ad83d24351421df3898d5085e` / 1777989 B. If another chain has integrated appH since, stop and re-splice; do not splice onto a different PRE.
2. **Use the generator, not a hand splice.** `python proposals/314-a-one-loop-four-point-positivity/make_payload_r2.py` enforces provenance (payload_src_r2 = payload_src_r1 + exactly the three recorded replacements) and the canonical join. **The join consumes the anchor's blank line: the INS is `payload_src_r2.tex` converted to CRLF *plus one extra trailing CRLF*, giving 6417 B / CRLF=35, not 6415 B / CRLF=34.** A hand splice that forgets the extra CRLF yields POST `cd927f5a…`/1784404 B and is wrong.
3. Expected pins: INS `157d4e31253cdeab7c862a548082cd76df10181c` / 6417 B / CRLF=35; POST `de01b9aa30a04c9910d97ea5278af3b7749d3a50` / 1784406 B; anchor PRE line 3370 → POST line 3405; payload at POST lines 3370–3404.
4. Run `python scripts/build_check.py` and the out-of-repo certificate with all eight probes from the pack. My run gives 0 Overfull >2pt, 0 undefined, 704 pages, 8/8 probes at 1.
5. **Do not integrate** `payload_src_r2a.tex` (sha1 `da1916ef…`, the rejected bare-Σᵢ wording) or `cert_r2a.out`. The file to splice is `appH-spliced-r2.tex`.
6. Do not touch any Status/Priority/Completion line. Back up to `scratch/integ314-backup/`.

**Ledger wording** (note the ordinal collision with the 2026-12-16 `## 225` entry):

```
## 225 - 314-a-one-loop-four-point-positivity (researcher; r2 ACCEPT; Problem A, route (b) sub-problem 2, avenue (1) of item 224)
Date 2026-12-28. Problem A (OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL; unchanged). Rounds 2. MILESTONE none.
Wording revision of the r1 bounded sub-lemma; no new mathematics. R1: the single-wave sentence now names the object correctly - the leg generator is the contraction Sigma_i^{(p,a)} = sum_{mu,I}(Theta p)_mu a_I Sigma_i^{muI}, a SIMPLE bivector (Theta p in the first four blocks, a in the last six), with weighted species trace (3/2)|Theta p|^4|a|^4, split 2 (vector) - 1/2 (spinor); the r1 label "unit generator Sigma_i^{muI}" mislabelled a contraction as a coordinate pair and is corrected. Bare Sigma_i rejected (already the species-generator array at appH L7965, L9358, L9402); guard pins it. R2: the rho clause kept and tightened to name item 219's paragraph (appH L3154-3199) and to state "not a new property of rho"; guards forbid "reflection positive", "Hermitian", "sesquilinear", "fails" (all absent). R3: the two-point-formula reference now names item 224 by apposition. Tier-3 Hermiticity argument absent.
Gatekeeper re-derived the (3/2)|Theta p|^4|a|^4 identity analytically (vector rep B^2 = -|w|^2|a|^2 P, rank 2; chiral-16 B^2 = -1/4|w|^2|a|^2 1; weights +1, -1/2) and confirmed the C6 control analytically (non-simple bivector gives weighted trace 0). Off-default 48 trials at scales 1e-4..1e5: relative dev 5.7e-16. Independent splice reproduces INS 157d4e31/6417 B/CRLF=35 and POST de01b9aa/1784406 B. Own out-of-repo cert: rc=[0,0,0,0], 0 undefined, 0 overfull >2pt, 704 pages, 8/8 probes at 1, CERT PASS. citecheck IKKT1997 NO-IDENTIFIER (bib unchanged since r1; r1 read hep-th/9612115 pp. 9, 11, 17 directly).
PROGRAMME-CONDITIONAL on the supplied content (311 pending author); not closure. Rotation form at g^4 and rho-RP undecided.
Open avenues (ranked): (1) tree four-leg reflected form at g^2 on the strict time-zero class; (2) four-linear form of Gamma^(4) with two R_pi-reflected legs at g^4 (Widder per-q); (3) connection-fluctuation quartic term (delta(-Box) != 0); (4) finite-N common regulator; (5) rho Hermiticity density step (no-go only).
```

**Note on the journal:** I have no write tool in this session, so `proposals/314-a-one-loop-four-point-positivity/review-journal-r2.md` was not written. All progressive state is in this message. The two certificate scratch trees (`C:/Users/redgi/AppData/Local/Temp/gk314r2cert`, `…gk314r2certB`) were removed by the kit itself ("scratch trees removed: True"). The only file the generator wrote is the already-existing `proposals/314-a-one-loop-four-point-positivity/appH-spliced-r2.tex`, reproduced byte-identically.