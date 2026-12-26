VERDICT: ACCEPT | MILESTONE: M5, M3 | FLAGS: PRIOR-CLAIM-ERROR | PROGRESS: improving | OPEN: 0/0

## Verdict
Package 281 r4 is accepted. It applies the one required correction (P2-F1, new edit E18) verbatim, and it applies every recommended item. The new mathematics re-derives correctly: the squeezing example, the fixed-covariance witness and the G_T = G_A ⟺ eq:Top-norm identity. Every new sentence passes the rule-3 test. All four POSTs and the certificate reproduce byte-exactly.

## Source reading
**Literal full scan of the manifest at ordinal 195 (5 passes, attestations `scratch/gk281/scan-attestation-{1..5}-of-5.md`), plus targeted reads of the r4 delta.**

- **Manifest re-hash.** All 31 entries of `scratch/gk281/manifest-sha1.txt` match the live tree by sha1 and byte count, re-hashed by me just now. `git status --short chapters/ bib/` is empty.
- **Attestation hashes.** All five match the pins: 7451959a…, 869993d8…, 2c2cee5a…, 95264145…, 24ff1a68…. I read all five in full.
- **Coverage is complete:**
  - appH L1-2320, L2290-4640, L4610-6960 and L6930-9277. appH has 9277 lines, and the ranges overlap.
  - The 29 non-appH `.tex` files, each read in full.
  - bib checked by hash.
  - The manifest's 30 `.tex` files are the entire `chapters/*.tex` set.
- **Caveat on pass 3.** Some of its chunks were read before a session pause. I accept them because the sha1 was confirmed identical at three points.
- **The scans were made against r3 text.** I re-read the r4 delta in its spliced r4 context:
  - appH L3663-3762 (E18, the three candidates, the configuration-dependent paragraph including its L3752 "Stationarity therefore requires", and L3759);
  - appH L3836-3842 (L3839, inheritance);
  - appH L4764-4772 (E15/E16), L7769 (E19), L8308-8356 (E20, E17, E17b, E21);
  - every ass:EE use in L3600-3870;
  - ch06 L60-170, L280-380, L490-551;
  - ch07 L180-262, L266-316, L340-440, L490-520, L628-645;
  - appH L2225-2262 (to judge the deferral).
- **Digest.** `make_digest --check` is not relied on, because the tree is permanently dirty; the hashes above are the evidence.

## Claim under review
24 replacements in ch06, ch07, ch17 and appH:
- author decisions D1-D3 (281-note);
- R4-D1, the local-vacuum-character family clause in E03 and in the E07 witness (281-note-2), which the author approved subject to ACCEPT of exactly this text;
- the scan corrections E18-E22.

No status, priority or completion label changes. Verbatim statuses, re-confirmed by the attestations and unchanged:
- **B** (appH L2203-2205): "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived." ch17 L123: "CRITICAL PATH; OPEN."
- **A** (appH L15-20): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL. …"
- **D** (L5693-5696), **F** (L6994-6997), **G** (L8292-8295 / L8303-8307: "mechanism CLOSED CONDITIONALLY … derivation … OPEN") and **N** (L8938-8939): as quoted in passes 3-4, no drift.

The ch17 criterion still lists A, B, C, D1, E, F, G-derived and N, with H, I and J optional.

## Checks performed

**Reproduction (all re-run by me):**

| Check | Result |
|---|---|
| `verify_281.py` (078c6e70…, plus r2_ext b4835221… and r4_ext e378de79…) at off-default seed 4242 | 41/41 PASS |
| `make_payload_r4.py` (cb7d82ef…) | MAKE PAYLOAD R4 PASS. All guards clean; 19 kit controls, HTML-entity and backslash-survival controls fired; POSTs equal the pins. Spliced copies byte-identical before and after the re-run |
| `post_check_r4.py` (2acfb261…) | POST CHECK R4 PASS |
| `payload_kit.py selftest` | SELFTEST PASS (23 controls) |
| My own POST (`C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk281r4\indep_post_r4.py`): live PRE, LF→CRLF, count==1 asserted per edit | ch06 57ec7520…/25292; ch07 2cb27856…/31241; ch17 3773d61a…/40396; appH 0466aa29…/1579262. All equal the pins and the spliced copies; 0 bare LF; no BOM |
| Proposal fenced blocks vs `payload_src_r4/*` | 24 edits, 48 blocks, 0 mismatches. The accepted text is exactly the payload bytes |
| Certificate, re-run out of repo | rc [0,0,0,0]; 0 undefined, 0 multiply defined; Overfull total 0 (max 0.000pt); 645 pages; my 6 probes each found once; diff-check control FIRED; CERT PASS. Working tree unchanged |

**Independent re-derivations:**

1. **Squeezing example.**
   - For ρ = |0⟩⟨0| Gaussian and even, the state |0⟩ + s v with v even (the two-particle part of x²|0⟩) has ⟨x⟩ = ⟨p⟩ = 0 for all s, by parity.
   - δρ = s(|v⟩⟨0| + |0⟩⟨v|) gives δS_D = Tr(δρ_D H_D) = 2s Re⟨0|H_D⊗1|v⟩.
   - My own numerics (`…\scratchpad\gk281r4\sq.py`; parameters not those of the researcher: ω = 1.3, g = 0.3, truncation 24 and 30; ω = 0.8, g = −0.25):
     - dS/ds = 0.019428 and 0.12792. Finite difference and first-law value agree to 1e-10. d⟨x₁⟩/ds ≈ 1e-17.
     - The one-particle superposition gives dS = 0 with d⟨x⟩ ≠ 0.
     - The coherent shift gives ΔS ≈ 1e-16.
   - Verified: δS_D is not a function of δ⟨Φ⟩.
2. **Fixed-covariance Weyl shift.**
   - W*ΦW = Φ + sT is a c-number shift, so connected correlators are invariant. A Gaussian state's region entropy depends only on the covariance, so it is invariant for every region, exactly.
   - It injects no entropy. Under the ch06 L326-329 gloss ("do not inject an arbitrary excited-state entropy into D"), it is therefore a vacuum-character-preserving Condition-4 family.
   - E07 restricts this to Gaussian ρ, which is a sufficient and correct condition.
3. **G_T = G_A ⟺ eq:Top-norm.**
   - S_EH^(2) = −(1/32πG)∫h·G^(1)[h], and G^(1) = −½E on traceless h. With h = cT this is (c²/64πG)∫T E[T]. Equating to ½∫T E[T] gives G_T = c²/(32π), matching the thm:mT remark.
   - eq:Top-norm reads λ = −c/(16πG_eff). With λ = −2/c it gives G_eff = c²/32π = G_T, so with G_eff = G_A it is G_T = G_A. With λ = +2/c it gives G_A = −G_T, matching the existing appH sentence.
   - More generally, in the appH paragraph's own normalisation λ = −c/(16πG_T), so the identity holds without fixing the action normalisation.
   - "Has the form of" is the right wording: G_A is the first-law area coefficient and G_T the quadratic-action Einstein coefficient. These are the shapes of E13's two coefficients, not shown to be the same objects.
4. **E22 wording.**
   - Under Condition 4 the intended answer is a mixture or number-state family: δ⟨Φ⟩ = 0, δS_D ≠ 0, not vacuum-character preserving, so ass:EE is silent.
   - The first-order superposition |0⟩ + s|1⟩ is the coherent family (verified numerically above). The wording "a family of states … (a one-particle excitation)" is coherent.
5. **E01 "do not all commute".** [J_μ, J_ν] = ¼ ad_{[X^μ,X^ν]}. On a nonconstant background some C^{μν} is not central, so that pair of J's fails to commute, even though some pairs may commute (rank-4: [X₂, X₃] = 0). The wording is correct.

**Protocol 5, findings re-verified:**

- **P2-F1 (MAJOR): closed.**
  - E18 NEW at appH L3680 is the pass-2 text verbatim (asserted by make_payload_r4 and checked by me).
  - Inheritance holds. L3759 ("the term required by the preceding paragraph") sits in the \paragraph that follows the defect \paragraph (L3663). L3839 refers to "the paragraph on the defect". Both describe the term, which is now required only conditionally; their bounded no-go statements stay true as statements about that term.
  - L3752 "Stationarity therefore requires …" is a computation inside the inherited setting, not a fresh use of ass:EE.
  - The other ass:EE hits in L3600-3870 (L3655, 3661, 3712, 3765, 3854) are identification or denial closers.
  - The sweep-row #065 withdrawal is correct.
- **review-r2 M1 (E17b) and m1 (E11b)**: remain closed in r4.
- **P5-F1**: applied (ch06 L361-363, "its restriction to the allowed variations").
- **P3-F1 / P4-F4**: applied as the E16 clause, re-derived above. P3-F2 wording applied.
- **P4-F1** (E20), **P4-F3** (E19), **P4-F2 / P5-F7** (E17 and E21 "single Jordan operator", E01 "do not all commute", E04 comma) and **P5-F4** (E12 "Which conditions … fail"): all applied and correct.
- **P5-F3 not applied: the reason is correct.** prop:mT-onshell assumes eq:deltaA-G (ch07 L422-424), which is half of Hypothesis 6, so "Hypothesis 6 is not needed" would be false. The remark stays true for thm:mT as stated, and prop:mT-onshell follows it immediately.
- **P5-F8 not applied: the reason is correct.** ch07 L385-387 concerns discarding boundary terms when integrating the action by parts.
- **Deferral of F2 / P2-F2 / P3-F3 / P2-F4 / P3-F4: acceptable.**
  - At each site the passages quantify over deformations they never call allowed, and close with denials.
  - The appH L2236-2250 "exact criterion" is itself phrased along paths of states (Σ(ε) for ρ_ε), consistent with E03.
  - E18 and E16 remove the only consuming use and the only motivation gap.
  - Nothing becomes false or newly misleading at integration.

**Rule-3 test of every new r4 sentence:**
- **E18, E19, E20, E21**: they add premises or rename referents, so they only weaken claims.
- **E16 clause**: an identity plus a stated resemblance. No closure, and it does not imply that Hypothesis 6 is derived.
- **E03 family sentence**: it uses ass:EE's own wording, and "every such family" strengthens the test rather than narrowing B's target. ass:EE's statement and the ch17 B item (L707-710) are unchanged.
- **E07 vacuum-character clause**: grounded in Gaussian ρ and the ch06 L326-329 gloss, with no new definition.
- **E22, E12, E01**: questions or precision only.
- **Process language**: none.
- **Emergence**: preserved. No metric enters any new text.

Literature: none new; no citation changes. bib is unchanged at 2773ecfe179dcf7de3884ed17a9f6cba53962bec.

## Findings
No blocking or major findings remain. Two new non-blocking items are routed, not required for this package:

**G1. Severity: minor (route to the batched correction package or the author).** Location: E03 family sentence, read with appH L2236-2245 and L3691-3696.
- Finding: under E03, δS_D = 0 holds identically at Gaussian order along fixed-covariance families. If a later argument claimed that only such families preserve the local vacuum character, ass:EE would become vacuous at Gaussian order.
- The manuscript already records the needed facts: the first law carries no stationarity information (L2240-2242), and "a balancing contribution requires a change of the covariance" (L3696). E03 does not exclude covariance-changing families, and the ch17 B item governs closure. Nothing is false now.
- Required action: none in 281. A later B-ledger sentence could state explicitly that stationarity along fixed-covariance families is automatic at Gaussian order and that E03 does not exclude covariance-changing vacuum-character-preserving families (such as the vacua of neighbouring backgrounds, L3685-3689).

**G2. Severity: informational.** Location: E22.
- The intended answer needs a mixture or number-state family. A first-order superposition |0⟩ + s|1⟩ is coherent, and ass:EE is not silent about it. The exercise is coherent as worded. A hint could be added later.

## Scope of what is established
- **Established:**
  - T1-T11;
  - that δS_D is not a function of δ⟨Φ⟩ alone;
  - the G_T = G_A ⟺ eq:Top-norm identity (λ = −2/c, G_eff = G_A);
  - the off-shell ⟺ on-shell ∧ eq:Top-norm equivalence;
  - the spatial-TT decoupling and the witness;
  - the commutation of the J_μ at constant Θ;
  - the ill-posedness of the old def:rhoD clause (M3).
- **Conditional:**
  - lem:arbitrary, given eq:FP;
  - the vacuum-character reading of the witness, given Gaussian ρ and the ch06 gloss;
  - E18's consequence, given an unshown allowedness premise.
- **Interpretive specification:** R4-D1 (E03), which the author approved.
- **Scope statement:** E13 (D3).
- **Unresolved:**
  - c_ent = c_T;
  - the O(ℓ⁶) first law for the non-conformal tensor block;
  - the algebra on nonconstant backgrounds, its centre and gauge invariance;
  - whether the H4 directions are allowed;
  - which covariance-changing families preserve the local vacuum character.
- **Problem status:** A, B, D1, F and G are all PROGRAMME-CONDITIONAL and OPEN. This is not M1 and not a BREAKTHROUGH.
- **Open avenues, ranked:**
  1. A derivation of δS_D along covariance-changing vacuum-character-preserving families. This is B's operative step (L3685-3696).
  2. c_ent = c_T on the def:rhoD algebra, including edge and centre terms. The current gap is 4 − n_D; the n_D part also needs the fermionic Jordan cut (P2-F5).
  3. Realising the H4 two-jets as decaying Lorentzian on-shell state families (finite propagation, constraint structure). Not established.
  4. (A-i): the joint J-calculus on nonconstant backgrounds.

**Routed list (not edited in 281):**
- **Deferred drift (R4-D2):**
  - F2: L2236-2237 and L2259-2297;
  - P2-F2: L2362-2363, L2397-2416, L2442-2444, L2474;
  - P3-F3: L4992-5016 and the L5095 head;
  - P2-F4 / P3-F4: L4427-4430 and L4724-4732 (replica source on the preparing half).
- **m4** (author): the electric centre and the modular identification are not named as Problem-A sub-problems (extended by pass-1 F4).
- **m5**: appH L2249-2250 should read "lies in".
- **P3-F5**: repeated closers at appH L5164-5250, L8103-8169, L8207-8284, L8427-8493.
- **P5-F9**: appG L6 and L46-48 should read δS_D = 0.
- **P5-F10**, hard-coded numbers: ch16 L215, L276; appE L227, L292; appH L8297 "Chapter~12", L8616 "Chapter~17".
- **P5-F11**, typography: ch05 L173-181; ch01 L339-340; ch09 L397-398.
- **R7 qualifiers** (author only): H (appH L8503 vs ch17 L521) and G placement (L8292-8295 vs L8303-8307 / ch17 L475).
- **Informational:** P2-F5, P4-F5, P5-F5, P5-F6; the stale ordinal back-references at appH L8439-8493; G1 and G2 above.

## Recommended disposition
Integrate as-is, as integration ordinal 195.

**Integrator instructions:**

1. **Pre-checks.** Confirm the live PREs, then confirm bib is unchanged at 2773ecfe179dcf7de3884ed17a9f6cba53962bec (45195 B):

| File | PRE sha1 | PRE bytes |
|---|---|---|
| `chapters/ch06-entanglement-equilibrium.tex` | d56f4bf75de4cf42c4ac94b77ee205cf2f5f679d | 23022 |
| `chapters/ch07-massless-tensor.tex` | df37ddd3e8ac00ebef812486a60dbd63407bda7b | 28725 |
| `chapters/ch17-agenda.tex` | 76e2d8bfbb938631eae3295fa3caef30097e6e34 | 39763 |
| `chapters/appH-microscopic-proofs.tex` | b498394c6f3d68a5495500220b8ecb01421519dd | 1578367 |

   Abort on any mismatch; another integration has moved the text.

2. **Method.** For each file, read the PRE bytes. For each edit in the order below, take `proposals/281-fund-gating-assumptions/payload_src_r4/<E>.old.tex` and `.new.tex`, convert LF→CRLF, assert the OLD occurs exactly once, and `replace(old, new, 1)`. Write the result UTF-8 without BOM.
   - ch06: E01, E02, E03, E04, E22.
   - ch07: E05, E06, E07, E08, E09, E10, E11, E11b, E12.
   - ch17: E13.
   - appH: E14, E18, E15, E16, E19, E20, E17, E17b, E21. E15 and E16 are disjoint substrings of L4767.

   Equivalently, after the PRE check, copy `*-spliced-r4.tex` from the proposal folder; those are byte-identical to the computed POST.

3. **Expected POSTs:**

| File | POST sha1 | POST bytes |
|---|---|---|
| ch06 | 57ec752020f5bde1850c6d49cc81eeec11dd7458 | 25292 |
| ch07 | 2cb278563390ee1b80d4188b259c6f7db731bd8c | 31241 |
| ch17 | 3773d61aa0e509f03af413799ed68bb1f9f2ba26 | 40396 |
| appH | 0466aa29afde5b2609222458723229d7d1b9bd2a | 1579262 |

   Each POST has 0 bare LF and no BOM.

4. **Build.** Run `python scripts/build_check.py`. Expect 0 undefined, 0 multiply defined, no Overfull \hbox above 2pt, and 645 pages. Then refresh the digest.

**Ledger wording (append; ASCII only, CR-free):**
```
## 195 - 281-fund-gating-assumptions (STRUCTURAL; fundamentality; r4 ACCEPT)
Integrated proposals/281-fund-gating-assumptions/proposal-r4.md: 24 replacements in ch06 (E01-E04, E22), ch07 (E05-E12, E11b), ch17 (E13), appH (E14-E21, E17b). The author approved D1, D2 and D3 (## 281-note) and R4-D1 (## 281-note-2), each conditional on gatekeeper ACCEPT of exactly this text; gatekeeper ACCEPT r4 given, after a literal full scan of the manifest at ordinal 195 (5 passes, scratch/gk281/scan-attestation-{1..5}-of-5.md; 31/31 entries re-hashed OK). D4/D5 carry no text.
Content: def:rhoD Presentation-A clause replaced by the chart-free Jordan-cut algebra at Gaussian order about the constant block (PRIOR-CLAIM-ERROR, M3: old clause ill-posed, appH ~L2927-2928); def:allowed Condition 4 (first-order changes of the state); delta S_D in ass:EE taken along every Condition-4 family preserving the local vacuum character of rho (R4-D1); lem:arbitrary restricted to spatial TT solutions with a fixed-covariance Weyl witness; ch17 B scope sentence for the induced-action reading (D3); appH L3680 consequence made conditional on the H4 directions being allowed (P2-F1); G_T = G_A identified with eq:Top-norm at lambda = -2/c, G_eff = G_A (E16).
POST: ch06 57ec752020f5bde1850c6d49cc81eeec11dd7458/25292; ch07 2cb278563390ee1b80d4188b259c6f7db731bd8c/31241; ch17 3773d61aa0e509f03af413799ed68bb1f9f2ba26/40396; appH 0466aa29afde5b2609222458723229d7d1b9bd2a/1579262; bib unchanged 2773ecfe179dcf7de3884ed17a9f6cba53962bec.
No status, priority or completion label changed; A, B, C, D1, E, F, G-derived and N remain OPEN and PROGRAMME CONDITIONAL. Milestones M5 and M3. Spacetime and metric remain emergent.
Recorded consequence: along the witness family delta S_D = 0 at Gaussian order; B's entropy content must come from covariance-changing vacuum-character-preserving families (appH ~L3685-3696).
Routed to the batched correction package: F2, P2-F2, P3-F3, P2-F4/P3-F4 (R4-D2); m5; P3-F5; P5-F9; P5-F10; P5-F11; G1 (guard sentence on fixed-covariance families); G2. Routed to the author: m4/pass-1 F4; the R7 H and G qualifiers.
```

## Corrected snippet
None required.
