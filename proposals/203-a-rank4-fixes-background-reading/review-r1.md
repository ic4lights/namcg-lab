VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/1

## Verdict
The central result holds and is not a "closure by reading". Reading (F) is the one the recorded classification uses. The flow element fixes the background exactly. The strict reading (S) contradicts L1359. One sentence of the payload is misleading about the item-202 bracket hypothesis: read together with the payload's own statement about the multiplicity maps, it clashes with L1810-1811. That sentence must be reworded before the payload is integrated.

## Source reading
**Digest + targeted reads. This is not a full scan.**
- `python scripts/make_digest.py --check` printed `DIGEST CURRENT`. The digest shows `dirty-chapters: yes`, which comes from accepted integrations not yet committed, so I read the working-tree files directly.
- PRE pin re-verified: `chapters/appH-microscopic-proofs.tex` sha1 6a4d48aff7348091e7a65ffe78fa9bcea3193837, 1,212,364 B.
- Read in full in appH:
  - L144-168: realization; `U_{alpha,n}` with printed relations at L166; irreducibility at L168.
  - L1108-1128: `h_P = C^{-2}`, `h_P^{it} = (2pi)^{-2it} U_{2t,0}`, `sigma_t(X_0) = X_0 + 2 ell t`.
  - L1340-1379: the quadratic-fluctuations paragraph, including L1354-1359 and L1374.
  - L1669-1699: the cubic-term paragraph.
  - The line-level contexts of L1607, L1630, L1656, L1665, L1667, L1716, L1774 and L1786.
  - Grep of the quartic paragraph L1731-1755.
  - L1795-1827: the tail of the item-202 paragraph and the Missing step.
- Also read: ch03 L139-157 (`eq:Smatrix`); the frontier entry for `A.map.rank4-fixes-background-reading`, extracted by grep only; `proposals/202-a-rank4-symmetry-class-fullness/review-r2.md` L100-112.
- **Protocol 3(a):** not due at ordinal 127.
- **Protocol 3(c):** not triggered. The payload is insert-only, proved byte-exact below. It contains no status or priority tokens, and it changes no `ass:*`, no definition environment, no scope statement and no status passage. It states a reading of L1354 that the existing text already uses (see Check 1). It does not redefine anything.
- No file was unreadable.

## Claim under review
**The claim.** The phrase "preserve the action and fix the background" at appH L1354 means (F): `R_k^l U X_l U^* + c_k = X_k`. Under (F):
- the R = 1 elements are `(1, λU_{α,n}, ℓ(−α,n,0,0))`;
- the flow `(1, h_P^{it}, c_0 = −2ℓt)` fixes the background exactly;
- the stricter reading (S), with c = 0, contradicts L1359;
- for the item-202 open step, "fixes the background" means `T(X) = X`. Under that reading the maps `Y(1⊗V)Y^*` fix the background; what discriminates among them is the cubic term.

**Edge target.** Per the frontier entry `closable_now`: "state and justify what 'fixes the background' must mean for the recorded selecting flow given the recorded X_0 shift, with its src."

**Problem A.** appH L15-20, quoted as the proposal records it: "Status OPEN. Priority CRITICAL PATH for the matrix-derived label. Completion PROGRAMME CONDITIONAL." ch17 L671-676 and L703-706, as cited, list A in the completion criterion (A, B, C, D1, E, F, G-derived, N).

This package sits three hops below the Missing step at appH L1820-1827. It touches no label.

## Checks performed
1. **Which reading L1354-1359 uses, checked sentence by sentence against the manuscript.**
   - L1355-1356 (R is an automorphism up to sign; b = 0; a = ±1 or |a| = 1) holds under both (F) and (S). It does not discriminate between them. The proposal's own Step 2 says "none [of L1355-1357] is valid under (S)", which overstates this; see the minor finding below. The payload does not make that claim.
   - L1357: "the brackets force c_2 = c_3 = 0 ... which constant shifts leave unchanged". This only has content if shifts are allowed. I re-derived it under (F) with R = 1: `UX_2U^* = [UX_0U^*, UX_2U^*]/(iℓ) = [X_0 − c_0, X_2 − c_2]/(iℓ) = X_2`, so c_2 = 0, and likewise c_3 = 0. That is exactly the sentence's argument.
   - L1358: "constant shifts of X_0 and X_1 force this function to be ... |ζ|^{iα} e^{iβφ}". This requires c_0 and c_1 to be non-zero, which is reading (F). Under (S) it would give only α = β = 0.
   - L1359 puts the flow in the class while recording its X_0 shift. That is consistent only under (F).
   - L1665 independently says "The class is defined by transformations that fix the background through compensating shifts".

   The reading is therefore backed by the manuscript's own usage, not imposed by definition.
2. **Signs and the flow.**
   - I wrote an independent sympy check, `scratch/gk203-r1/gk.py`. It gives `U X_0 U^* − X_0 = ℓα` and `U X_1 U^* − X_1 = −ℓn`, using `ζ_2∂_1 − ζ_1∂_2 = −∂_θ`, which I checked in Cartesian form. These agree with the printed inverse relations at L166.
   - For `h_P = r²/(4π²)`, it gives `Ad h_P^{it} X_0 = X_0 + 2ℓt`. So c_0 = −2ℓt fixes X_0, and the X_1, X_2, X_3 components are untouched.
   - The bracket constraint `Σ_m c_kl^m c_m = 0` for `A_{4,12}` solves to {c2: 0, c3: 0}.
   - Composition: `T_2∘T_1 = (U_2U_1, c_1 + c_2)` and `U_{α,n}U_{α',n'} = U_{α+α',n+n'}`. The group law holds.
   - `S_2` covariance follows from `[X_k, UaU^*] = U[U^*X_kU, a]U^* = U[X_k, a]U^*`, with constants dropping out of commutators.
3. **The strict reading (S).**
   - With R = 1 and U unitary, U commutes with every X_k, so U is a constant by irreducibility (L168). An antiunitary U is excluded by L1357; complex conjugation also flips the sign of X_0.
   - For the time index on E_2 or E_3, the identity component has R = Ad(0,1) = 1, so (S) leaves only the identity. The flow fails (S) with residual 2ℓt.
   - When all w_k are equal, `e^{φE_1}` has c = 0. Any extra `U_{α,n}` factor would bring in a non-zero shift. So only the E_1 rotations remain.
   - The contradiction with L1359 holds.
4. **The affinity-lemma implications.**
   - "Every `X + a ↦ X + La` fixes the background" is trivially true. L1374 records that the Y-maps preserve S_2.
   - The cubic paragraph (L1696-1697) records that the defect vanishes for the lifted family and is non-zero for the recorded example.
   - The quartic paragraph records all-orders invariance of the lifted family. It explicitly does not prove that non-lifted members break the quartic term.
   - So "the recorded data that distinguish among them come from the third-order term" is accurate, and is scoped to "recorded". The rigidity paragraphs L1701-1730 analyse that same cubic defect.
   - The problem is with sentence 18; see the major finding.
5. **Reproduction pack, re-run.** All outputs matched the pack.
   - `payload_kit.py selftest`: SELFTEST PASS (23 controls).
   - `test_pins_r1.py`: ALL PINS VERIFIED, with controls firing.
   - `verify203_r1.py`: 19 OK, all 7 teeth FIRED, `FAILURES: 0`, PASS. The output is byte-identical to the stored output apart from wall time.
   - `make203_r1.py`: SELFTEST PASS, `payload guards: CLEAN`, 22 CTRL-FIRED, POST 9b962108…, 1,217,121 B. The rewritten `appH-spliced-r1.tex` matches.
   - `cert203_r1.py`: rc=[0,0,0,0]; 0 undefined or multiply-defined references; Overfull total 0 (above 2pt: 0); 539 pages; closer count 23 in both PDF and source; negative probes 0 with the control firing; scratch removed; CERT203-R1 PASS.
6. **Independent splice check** (`scratch/gk203-r1/sp.py`, `bs.py`).
   - I rebuilt INS as LF→CRLF plus a trailing CRLF: sha1 6d65302b2ca53ee866dbba6b225212d20e14c00c, 4,757 B, 24 CRLF, no bare LF or CR, no non-ASCII bytes, no control characters, no BOM.
   - The two-line anchor occurs exactly once, at PRE L1820; the bare heading occurs 9 times. The anchor is preceded by "…nothing in Problem~A.\r\n\r\n", so there is a blank line on both sides.
   - My own splice reproduces POST 9b962108ac1027ace2d2bc14ba1c155c1658782b, 1,217,121 B, byte-exact with the pack.
   - Backslashes survive: `\alpha` appears 9 times and `\ref{def:rhoD}` once.
   - The `def:rhoD` label exists (ch06 L133).
   - There is no `\cite`, no new label and no bib change. The JOURNAL's superseded draft pins (INS ceadd907…, POST 425d2ca6…) are not used anywhere in the final pack.
7. **Literature:** none cited, so `citecheck.py` was not applicable. There are no unsourced numbers; every number in the payload (2ℓt, (2π)^{−2it}, ℓ(−α,n,0,0)) traces to L166 or L1123-1126.
8. **Process language and closer:** no process language. There is one scoped closer, "and close nothing in Problem~A." Consecutive paragraphs ending with the same closer is this appendix's established convention (22 → 23).

## Findings
1. **Severity: major.**
   - **Location:** payload sentence 18, "…so the bracket condition of the preceding paragraph, read at the background, is then a consequence rather than an additional hypothesis."
   - **Finding:** the claim is literally true, but what it is true of is empty: the image of X is X. The phrase "rather than an additional hypothesis" invites the reading that the item-202 bracket hypothesis is redundant for background-fixing maps. Two sentences later the payload says the Y-maps fix the background. Read together, a reader concludes that the Y-maps satisfy the item-202 bracket condition. But L1810-1811 records "Symmetries outside the bracket-preserving class, including the multiplicity-unitary maps noted above". Item 202's condition is a property of the map on configurations other than X; review-202-r2's avenue 2, "bracket- and action-preserving maps", relies on that.
   - **Reason:** inserting the sentence would create an apparent inconsistency with merged text. It would also downplay the very hypothesis the affinity lemma is meant to use.
   - **Required action:** replace the sentence with the corrected snippet below. It says only what is true: at X the condition is automatic, so it constrains a background-fixing T only through other configurations.
2. **Severity: minor.**
   - **Location:** payload sentence 21, "What excludes those maps from the class is its form".
   - **Finding:** "those maps" refers back to all `Y(1⊗V)Y^*`. But the lifted members are the `U_{α,n}` subgroup (L1636) and lie inside the class. The sentence inherits L1374's loose wording.
   - **Required action:** restrict it to the members outside the class (see the snippet).
3. **Severity: minor, proposal text only, no payload change.**
   - **Location:** proposal Step 2, "none is valid under (S) as written".
   - **Finding:** L1355-1356 also hold under (S). The readings are told apart by L1357-1359, and by L1665's "compensating shifts". The proposal also cites irreducibility at "L164"; it is at L168.
   - **Required action:** correct this in the next round's record. The payload's claim "This is the reading that the classification … uses" stands on L1357-1359.

The anchor, pins, certificate, teeth and scope closer all verified. There are no label issues.

## Scope of what is established
**Established exactly, as an identification of the manuscript's own usage:**
- (F) is the reading that L1357-1359 and L1665 use.
- The R = 1 elements are `(1, λU_{α,n}, ℓ(−α,n,0,0))`, with an additive group law and acting on fluctuations by `a ↦ UaU^*`.
- The flow element `(1, h_P^{it}, −2ℓt e_0)` fixes the background exactly. The X_0 shift recorded at L1126/L1359 belongs to its conjugation part.
- Under (F) the class is the stabilizer of the background among transformations of the recorded form, with c determined by (R, U).

**Bounded negative, exact:**
- **Hypothesis class:** transformations of the recorded affine form with every c_k = 0.
- **Result:** there are no continuous symmetries for the time index on E_2/E_3, and only the E_1 rotations when all w_k are equal. This contradicts L1359, so (S) is not the reading in use.
- **Limit:** it says nothing beyond the affine form.

**Definitional specification:** for the item-202 open step, "fixes the background" means `T(X) = X`. This extends (F) naturally to maps not of the recorded form. It is a hypothesis being fixed, not something derived.

**Still OPEN:**
- the affinity lemma;
- fullness of the symmetry class;
- the treatment of the Y-maps beyond the statement made;
- the selection of `j_P`;
- the interacting action;
- `ass:dictionary`.

Problem A stays OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL. This is a scoped, edge-level DERIVED resolution that closes nothing in A.

**Relaxations and avenues, ranked:**
1. The affinity lemma with the hypothesis now fixed: `T(X) = X`, the full kinetic action preserved, and bracket compatibility on fluctuations. The natural ingredient is invariance of the cubic term (the commutator defect Δ is the bracket-compatibility defect), followed by the item-202 results Der = ad and Aut⁰ inner.
2. The Y-map residual at L1374: does full-action invariance exclude every non-lifted member? The rigidity paragraphs already cover the continuous case.
3. Fullness, which is gated on 1.
4. Gauge-relaxed readings, `T(X) = VXV^*`. These add nothing by the proposal's two-line argument; lowest priority.

## Recommended disposition
Revise. Apply the two-sentence correction below, regenerate the pins and the certificate, and update the cert probe "a consequence rather than an additional hypothes", which will no longer match. No new mathematics is needed. I verified the current pins (payload SRC 0268f02a…, INS 6d65302b…, POST 9b962108…), but they are **not accepted**, because the text will change.

## Corrected snippet
No extra assumptions.

Replace sentence 18 with:
```latex
For a transformation that fixes the background, the image of the background satisfies the \(\mathcal A_{4,12}\) bracket relations because it is the background, so the bracket condition of the preceding paragraph constrains such a transformation only through configurations other than the background.
```
Replace sentence 21 with:
```latex
Those of these maps that lie outside the class are excluded from it by its form, and the recorded data that distinguish among them come from the third-order term of the kinetic action, which the paragraph on that term records as preserved by the lifted family and broken by the recorded non-lifted example.
```

Relevant paths:
- C:/Users/redgi/Projects/namcg-lab@gpu/proposals/203-a-rank4-fixes-background-reading/payload_src_r1.tex
- C:/Users/redgi/Projects/namcg-lab@gpu/proposals/203-a-rank4-fixes-background-reading/proposal-r1.md
- C:/Users/redgi/Projects/namcg-lab@gpu/scratch/gk203-r1/gk.py
- C:/Users/redgi/Projects/namcg-lab@gpu/scratch/gk203-r1/sp.py
