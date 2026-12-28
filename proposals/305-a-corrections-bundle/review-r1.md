VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/1

## Verdict
Five of the six edits are correct and match their authorisations: A1, A2a, A2b, A3 and C1. One edit needs a revision. A4 (Part 1) adds "its transformation law, Equation~\eqref{eq:Phi-transform}" to route (a). That law includes the local-Lorentz factor Λ, which is D1 content. It is not in the text of `ass:dictionary` and not in the accepted 302 definition of (Φ). So A4 makes route (a) of Problem A stricter, while it claims to add "no new requirement".

## Source reading
**Full scan under rule 3(c), done by carry-forward under the established protocol.**
- I hashed all 30 `chapters/**/*.tex` files into `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk305-manifest.txt` (format `sha1 path bytes`).
- I compared them with `scratch/gk304/manifest-sha1.txt`, which comes from the 304 review's full scan (ledger: "3(a) full scan at r1"):
  - 29 files have the same SHA-1 and are carried forward unchanged;
  - only `appH-microscopic-proofs.tex` differs: 498748e8…/1728213 → 8cab784b…/1735660.
- The pre-217 backup `scratch/integ304-backup/chapters/appH-microscopic-proofs.tex` hashes to 498748e8…/1728213, which matches the pin. A difflib comparison shows a single pure insertion at L3088–3124, the item-217 paragraph. I read it in full.
- I re-read in full:
  - appH: L1–100 (Ledger label, free/Poisson lemma, General sector); L640–647 (printed left action); L1430–1438; L3056–3153 (item 216, item 217, Missing step); L7840–7866 (Section E Ledger label and definition (A)); and the grep hits at L7738, L7879, L8012–8017 and L8366–8373.
  - ch03: L128–242 and L274–373.
  - ch04: L325–335 (`ass:lorentzian`).
  - ch17: L383–412 and L714–742.
  - appA: L158–168.
  - The ledger: L9745–9770 (author decisions on 302 and A-303-1; items 216 and 217).
  - 302 proposal r1–r3 and review-r3, the (Φ) passages.
  - 304 review-r1 ("Stale-text routing") and review-r2 (disposition, item 5).
- No files were unreadable.

## Claim under review
The package makes corrections and adds pointers. It contains no new mathematics. The target is Problem A. Its Ledger label (appH L16–17) reads verbatim: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." The current critical-path set, re-derived from ch17 L714–742, is A, B, C, D1, E, F, G-derived and N. I found no discrepancy.

## Checks performed
**Reproduction pack and kit**
- `payload_kit.py selftest`: SELFTEST PASS, 23 controls fired.
- `make_payload_r1.py`: rc 0. Its output is byte-identical to the shipped `make_payload_r1.out`. 133 CTRL-FIRED, 0 DEAD, ALL GUARDS PASS.

**Independent splice**
- I parsed the six Replace/with blocks from the proposal markdown, not from `edits_src_r1.txt`, and converted them from LF to CRLF.
- Each OLD occurs exactly once in PRE, and each NEW occurs exactly once in POST.
- Results:
  - appH: `ab76fe24103005ab13ad05f3ff5245a7d792f54d` / 1737327;
  - ch03: `cc0ae669c8eff6814c459e37e9053ca336fec04f` / 38951.
- Both are byte-equal to the shipped spliced files: pure CRLF, no BOM.

**Certificate (re-run out of repo with both spliced files)**
- CERT PASS. rc = [0, 0, 0, 0]. 0 undefined, 0 multiply defined.
- Overfull hbox: 0 total, 0 above 2pt. 690 pages.
- 5 probes found once each. The `git diff --check` control fired.

**Status lines**
- With my own pattern, the 113 strict status-bearing lines in appH (Status:/Priority:/Completion:/CRITICAL PATH/PROGRAMME CONDITIONAL) are identical before and after the splice.
- In a broader case-insensitive scan, the only changed line is L50, "is not derived here", which is now followed by the A2a pointer. Its wording is intact.
- In ch03, 17 lines are identical.

**Hunks**
- appH: L35, L50, an insertion after L58, L79 and L3130.
- ch03: L158.
- Nothing else changed.

**Part 2 against item 217 (L3089–3124)**
- **A1.** It matches L3117 ("adjoint action of no operator … not the diamond conformal Killing charge"), scoped to constant Θ, the adjoint action and the 217 class.
- **A2a.** It is a pointer only. "Nor is the statement…" still reads correctly.
- **A2b.** It is placed after "Its error … unproved estimate.", so "Its" keeps its antecedent. "Holds in Euclidean continuation … with the inputs stated there" matches L3114 together with L3092 and L3121 (OS reconstruction and the time-zero/wedge equality as inputs).
  - "The diamond antecedent … fails in that class" follows correctly: step 1's diamond branch is impossible, so the conjunction of the two steps fails.
  - The lemma's closing sentence ("the two steps not derived here") stays true outside the class.
- **A3.** It says "An exception", not "the only exception". It carries the `ass:emergent-op` caveat of L3123 and the qualifiers for Euclidean continuation, Gaussian order and inputs. It does not claim a diamond.
- **Routing.** All of this matches the 304 review-r1 Stale-text routing items 1–3.
- **Other text.** L1434 ("which charge K_0 equals, is the question of which H_quad is used") is still consistent.

**Part 3 sign chain, re-derived**
- S_φ = −(1/2g²)η_{μν}Tr([X̄^μ,φ][X̄^ν,φ]) = +(1/2g²)Σ η_μμ‖[X̄^μ,φ]‖²_HS, because the commutator is anti-Hermitian.
- With [X̄^μ,W(f)] = iW(Θ̄^{μβ}∂_β f) and the trace pairing, this gives +(8π²g²)⁻¹∫ρK∂f∂f, where K = Θ̄η Θ̄ is congruent to η with signature (1,3).
- The positive-energy form on the cone of K is the analogue of −η^{μν}∂f∂f, which is −ρK∂f∂f.
- So S_φ = −(8π²g²)⁻¹ × (positive-energy form), a negative multiple. Then e^{iS_φ} = e^{−icS_pos} with c > 0, which is the complex conjugate of the e^{iS_L} orientation.
- This sign chain is correct. It matches item 216 (L3071–3084) and appA L162 (S_E = −iS_L).

**Part 3 text**
- C1 does not flip the printed sign.
- It names its source as "direct computation" and cites the item-216 paragraph, whose name exists at L3061. It carries no literature attribution and no `\cite`.
- The Section E paragraph name exists at L7864. Definition (A) at L7865 uses e^{iS_b}, with S_b the printed quartic term. "the weight used for the quartic term" is therefore scoped accurately.
- "does not supply the sign required by Assumption~\ref{ass:dictionary}" is correct. The sign is matched only in the reversed orientation. It is also consistent with ch03 L233–237 and with the sign clause of `ass:dictionary` at L362 ("an independent datum").
- Removing "reduced-Yang--Mills kinetic term" is accurate, per 303-r1 n1: under e^{iS} it is not the positive-energy orientation.
- "Commutator-squared" describes the form of the term.
- A weight grep found no conflicting weight for eq:Smatrix anywhere. The Euclidean measures at L6561, L7738 and L7879 are inputs to, or a separate route, and are not stated as the weight of eq:Smatrix.

**Authorisations**
- Ledger "AUTHOR DECISION on 302", A-302-2: add "(Phi) (the Presentation-A matrix origin of Phi^I_A)".
- 302 r3 definition of (Φ): "the Presentation-A carrier of Φ^I_A and of its left action".
- A-303-1 items (1)–(3): matched by C1.

**Other checks**
- No process language.
- Labels: eq:Dmu-Phi, eq:Phi-transform, eq:Smicro, ass:emergent-op, ass:dictionary, sec:status-A, sec:status-E and app:seeley-dewitt are all defined. The cert shows 0 undefined references.

## Findings
**F1. Severity: major.**

- **Location.** A4, appH L3130 (route (a) of A's Missing step).
- **Finding.** The NEW text reads:
  ```latex
  left action in Equation~\eqref{eq:Dmu-Phi} and its transformation law,
  Equation~\eqref{eq:Phi-transform}, which Presentation~B puts in by
  hand; or (b)~a
  ```
- **Why this is a problem.**
  - eq:Phi-transform is Φ ↦ ΩΦΛ. Its right factor Λ is the local-Lorentz transformation that ch03 L285–289 calls a by-hand choice made "so that a vierbein can exist". Deriving it from the matrix algebra is D1 content (ch17 item 4: "an SO(3,1) gauge symmetry is derived from the matrix algebra and condensate").
  - Neither `ass:dictionary` (L345–364, whose relation eq:dictionary involves only D^ν, acting on I) nor the accepted 302 r3 definition of (Φ) ("carrier of Φ^I_A and of its left action") nor the author decision includes it.
  - Writing it into route (a) therefore adds a requirement and an A→D1 dependency that are not recorded. This contradicts the package's own premise ("adds no new requirement") and the "must not narrow" condition.
  - The left action in eq:Dmu-Phi already needs the Ω covariance of the I index, so nothing in the assumption is lost by dropping the clause.
- **Required action.** Replace the A4 NEW text with the version under "Corrected snippet", regenerate and re-pin, and re-certify.
  - Indicative appH pin, which I computed by applying the corrected A4 to the r1 POST: `29a4deabb3974a59be67bb13c6a679c756ceb59c` / 1737225.
  - The ch03 pin is unchanged: `cc0ae669…` / 38951.
  - In the pack, update the A4 description and the keep-text/DROP guard.

**F2. Severity: minor, optional.**

- **Location.** C1, the phrase "on a constant background".
- **Finding.** Item 216's class is also non-degenerate Θ̄ with the transverse background zero. C1 cites that paragraph, so the scope can be recovered from it.
- **Optional action.** Write "on a constant non-degenerate background". This is not required.

**Re-verification of the author-specified checks:** A1, A2a, A2b, A3 and C1 pass; A4 fails only on F1. I found no other issues.

## Scope of what is established
- **Part 2: established restatements, with no new content.**
  - The diamond branch is excluded for the adjoint action of −iK_0 at constant Θ in the 217 class. This is exact within that class.
  - Step 1 holds for R_a with the wedge charge in Euclidean continuation. This is PROGRAMME-CONDITIONAL on OS reconstruction and the time-zero/wedge equality.
  - Identification with the emergent geometry is conditional on `ass:emergent-op`.
- **Part 3.**
  - Recording e^{iS_matrix} is a convention as used by Section E.
  - The conjugate-orientation statement is an established tree-level, second-order identity in item 216's class.
  - "Does not supply the sign" is an established negative scope statement.
- **Part 1, after F1.** It makes explicit an obligation that is already in the existence clause of `ass:dictionary`.
- **Nothing is DERIVED.** Problem A remains Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL. No label change.

## ch17 routing
ch17 L400–402 ("A derivation must specify the Hilbert space, Weyl map, continuum limit, and error at each order in Θ") lists required specifications and does not claim the list is complete. Once F1 is fixed, the appH clause follows from `ass:dictionary` itself, which ch17 quotes as eq:dict-again. So there is no inconsistency and no ch17 edit is required.

A ch17 mirror is optional. If wanted, it should be batched with any later ch17 Problem A edit, and it must name only the carrier and the left action, not eq:Phi-transform. Under the "AUTHOR DECISION on 302" it is not owed.

## Recommended disposition
Revise to r2 with only the corrected A4. Keep A1, A2a, A2b, A3 and C1 byte-identical, regenerate, and re-certify. On r2, I will re-verify F1, the pins and the cert. The carried-forward 3(c) scan remains valid if the manifest is still unchanged.

**Integrator instructions (only after an r2 ACCEPT).**
- `chapters/appH-microscopic-proofs.tex`: live PRE `8cab784b…` / 1735660, POST per the r2 pin (indicative 29a4deab… / 1737225). Apply the five edits A4, A1, A2a, A2b and A3.
- `chapters/ch03-matrix-action.tex`: live PRE `97f4fd9c…` / 38011, POST `cc0ae669c8eff6814c459e37e9053ca336fec04f` / 38951. Apply C1.
- Then run `build_check`.

**Draft ledger wording:** "218 (305 r2): corrections bundle. appH Problem A: A's Missing step, route (a), now names the Presentation-A carrier of Φ^I_A with its left action (A-302-2); pointers from the free/Poisson lemma and General sector to the item-217 paragraph (diamond branch excluded for ad(−iK_0) at constant Θ; step 1 holds for R_a with the wedge charge in Euclidean continuation, with inputs; diamond antecedent fails in that class) (304 routing). ch03 at eq:Smatrix: weight e^{iS_matrix} at the printed sign, as Section E uses it; this weight is the complex conjugate of the e^{iS_L} orientation by direct computation (item 216), with no literature attribution; 'IKKT / reduced-Yang--Mills kinetic term' replaced (A-303-1). No status change; Problem A OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL."

## Corrected snippet
A4, NEW text only. It adds no new physics and no new assumption:
```latex
limit and the error at each order in \(\Theta\), and that supplies the
Presentation-A carrier, that is the origin in the matrix model, of the
field \(\Phi^I{}_A\) whose existence that assumption asserts, with its
left action in Equation~\eqref{eq:Dmu-Phi}; or (b)~a
```

Files:
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\305-a-corrections-bundle\proposal-r1.md`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\305-a-corrections-bundle\review-journal-r1.md`
- `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk305-manifest.txt`
