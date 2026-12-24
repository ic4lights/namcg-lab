VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: M3 | FLAGS: PRIOR-CLAIM-ERROR | PROGRESS: first | OPEN: 0/0

## Verdict
The correction is right and I checked it by different methods: the merged claim that eq:Top-FP "holds for that full theory" is false under both readings of eq:T-def, the superpotential rewrite is right, and F8's sign dichotomy holds. Two small wording fixes are still required. In E2, the new "not a consequence" sentence clashes with the c = 2, Σ = 0 sentence a few lines later. In E3, a sign convention is stated as fact rather than as a choice, and E3 does not say which c it means. The proposal also wrongly says eq:Top-FP stays byte-identical; the payload's comma change itself is correct.

## Source reading
- **Coverage:** literal full scan at ordinal 182, plus a full read of every file changed since. This is not a new literal full scan.
- **Digest:** `make_digest --check` prints DIGEST CURRENT, but that check proves nothing on this dirty tree, so I re-hashed all 30 `chapters/**/*.tex` files against `scratch/gk267/manifest-sha1.txt`. Exactly 4 differ: appB 0ad481d1, appH c1a420e0, ch06 d56f4bf7, ch07 0f94c11d. Everything else matches the manifest.
- **Read in full (live):**
  - ch07 (616 lines);
  - ch06 (513 lines);
  - appB (216 lines);
  - the whole appH block that is new relative to HEAD, L3663–3767. This is the only diff hunk and covers items 266 and 270, so it includes every appH change since the manifest.
- **Targeted reads:**
  - appH L2199–2206 (sec:status-B ledger), L4248–4251, L4457, L4468, L4255–4273 (headings);
  - ch17 L28–36 and L118–126;
  - ch11 L40–62;
  - ch02 L170–182;
  - ledger ## 268 (in full) and the ## 266–271 headers;
  - review-268-r1 F7/F8.
- **3(c) decision:** not triggered. E2 keeps the defining sentence ("defined by the same rule as eq:T-def") and the definition of T^op in prop:ward is untouched. E2 corrects the tier of a displayed relation (from "holds" to "posited"). It does not change a definition, an assumption, a scope statement or a status passage. I did the 3(b) delta reads anyway because of the M3 code.
- No unreadable files.

## Claim under review
- **Claim:** eq:Top-FP is not a consequence of eq:T-def under either reading:
  - **R-bg** (background-metric matter action, T held fixed): the stress is quadratic in T, so λ = 0.
  - **R-h** (through h = cT): the response is (2/c)(E − m_T²T), so λ = 2/c.
- In R-h the unit coefficient appears only at c = 2. The superpotential term is a·E[T] in the bulk, not an edge term.
- **F8:** G_T = G_A is the source-stress convention (λ = −2/c). With the eq:T-def sign the requirement is G_T = −G_A, which has no solution with both positive.
- **Context problem B:** appH L2203–2204 reads "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL." ch17 L123 reads "CRITICAL PATH; OPEN." They agree. thm:mT is the consumer (ch17 L34–35); its hypotheses and conclusion are unchanged.

## Checks performed
**Reproduction pack (all match):**
- Kit selftest: `SELFTEST PASS (23 positive controls fired…)`.
- Generator: rc 0; 66 CTRL-FIRED, 0 CTRL-DEAD. E1, E2 and E3 each show OLD count 1, payload guards CLEAN and extra guards CLEAN. The extra guards include the HTML-entity, backslash-survival and label-multiset controls.
  - PRE: ch07 0f94c11d25654e6c1f33da7a9be830f8cb9f31bb / 27976 B; appH c1a420e0758fbd852f11d827b71462e728be3045 / 1529435 B.
  - POST: ch07 6ee545b259c9ee4f52b0e88ed79db082a230bb30 / 28697 B; appH d2fbd4d11c1d4ac2e3ab37a8712962321f6ec3ff / 1529886 B.
  - `GENERATOR OK`.
- `indep_post_r1.py`: both files `equal-to-generator=True reverse-to-PRE=True`.
- `topfp_check.py` at off-default seed 9137: 11 PASS, 5 CTRL-FIRED, `ALL PASS`, rc 0; C6 value −8πκℓ⁴/15. C5 printed `(s1) * E` where the pack expected `(-s5) * E`. The name of the free constant depends on sympy's ordering; the invariant (exactly one free constant times E) holds.
- Certificate (my own out-of-repo run):
  - rc [0,0,0,0];
  - 0 undefined, 0 multiply defined, bibtex 0;
  - Overfull hbox: 0 total, 0 above 2pt;
  - 627 pages, 4434359 B;
  - each of the 4 probes found once; trailing-space control FIRED;
  - `CERT PASS`.

**My own POST recomputation (different method).** I took the five ```latex blocks from proposal-r1.md, not from edits_r1.txt, and E2's OLD as live PRE lines 146–170. After LF→CRLF conversion and a plain replace, I get the same two POST sha1/byte values as above. Further checks on the result:
- each OLD appears exactly once;
- 0 bare LF;
- ch07 has 0 non-ASCII bytes; appH has 3, all already in PRE;
- the label multisets of both files are unchanged.

**Independent maths (scripts in `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk272\`):**
- `indep.py` (seed 4242):
  - I built the Fourier kernel of the full FP action (all trace terms) on a symbolic h and differentiated it. At traceless A it gives exactly the symbol of E − m²; a factor-2 alternative fails, and a traceful control fires.
  - In position space, I computed the linearised Einstein tensor from the Christoffels of g = η + εcT with a random polynomial traceless T. It gives G^(1)[cT] = −(c/2)E[T] exactly, with E nontrivial.
- **Sign chain (by hand):**
  - δS_EH/δg^{μν} = (1/16πG)G_μν, and δg^{μν} = −δh^{μν}, so the linearised EH action on traceless h is (1/64πG)∫hEh.
  - The block action ½∫TET = (1/2c²)∫hEh, so G_T = c²/32π > 0. This is consistent with the healthy kinetic sign +½Ṫ²_ij in ch07.
  - With the eq:T-def sign, T^op = 2δS/δh = −G^(1)/(8πG_T). Then G^(1) = 8πG_A·T^op gives G_T = −G_A.
  - With the source sign (from δ(S_grav + S_m)/δg = 0: G = 8πG·T), T^op = +G^(1)/(8πG_T), which gives G_T = G_A and λ = −2/c.
  - This agrees with the item-268 Remark (L369–374) and with ch06 L296–300.
- **R-bg:** a covariantised quadratic action is homogeneous of degree 2 in T, so its metric variation has no term linear in T. This holds whether T_{μν} or T^{μν} is held fixed, and for any covariantisation that stays quadratic. Pack check C2 confirms it at an off-default seed.
- `sigodd.py`: a complete constant-coefficient classification of Σ_ρμν linear in kA, using all 15 parity-even η³ contractions and all 15 ε·η contractions, so the parity-odd terms are included. After imposing antisymmetry in (ρ,μ) and a symmetric divergence, two free constants survive, and each gives a divergence equal to 1·E. So on traceless T, ∂Σ = a·E for both parities. This independently confirms the parity-odd part that the proposal relied on appH L4468 for.
- **C6 by hand:** for T_xz = xz, E₀₀ = −2, and ∫ξ⁰E₀₀ = −(κ/ℓ)·4π(ℓ⁵/3 − ℓ⁵/5) = −8πκℓ⁴/15. ξ vanishes on B, so the Σ contribution is a bulk term. Integrating by parts on the t = 0 slice leaves −∫∂^iξ^ν Σ_{i0ν}, with zero boundary term.

**Consistency checks:**
- **L4468:** it says the Killing-field current reduces to an edge term, that for the diamond's conformal Killing vector a bulk term in ∂∂ξ remains, and that the edge contribution "changes the coefficient of E". This agrees with E2's "not confined to the edge B … changes the coefficient". Both say the Σ term is a re-normalisation of the E coefficient, not an independent edge term.
- **L4457:** this is about the boost (Killing) generator of T_η and stays true.
- **L4249:** "Fierz–Pauli structure of eq:Top-improved" is the λ(E − m²T) structure. With λ = −2/c, the requirement −(c/2) = 8πG_A(−2/c) gives c² = 32πG_A, which equals G_T = G_A. The paragraph is consistent once E3 is in. Taken literally with λ = 1 there would be no positive solution, which is why the explicit convention in E3 is needed.
- **L4251 and later c_T/c_A paragraphs:** they compare coefficient magnitudes and are unaffected. The convention E3 adds is the one under which their target G_T = G_A makes sense.
- **appH L3700 (item 266 text):** uses the eq:T-def sign "as for T^op in prop:ward" for a different object. No conflict.
- **prop:mT-onshell:** its class λ(E − m²T) with λ arbitrary (including 0) covers both readings. A Σ term with a ≠ 0 shifts the E coefficient and falls outside that class, which E2 says. No conflict.
- **Other:** ch11 L52–58 is the R-bg (Isaacson-type) object and is consistent. Exercise 4, ch07 L225–229 and the Remark at L364–368 are consistent.

**Displayed-equation identity.** eq:Top-improved and eq:Top-norm are byte-identical. eq:Top-FP is **not**: its trailing comma after `\Sigma_{\rho\mu\nu}` is removed (see F1).

**Literature:** none added; citecheck not applicable.

## Findings
**F1. Minor (record accuracy; payload correct). Location:** proposal-r1.md L19 and L148 ("Both displayed equations … byte-identical").
- **Finding:** the eq:Top-FP display changes from `\Sigma_{\rho\mu\nu},` to `\Sigma_{\rho\mu\nu}`.
- **Reason:** the change is grammatically required, because the text after the display is no longer "where Σ …". But the stated invariant is false.
- **Action:** in r2, describe it as "byte-identical except for the removal of the trailing comma in eq:Top-FP", and have the generator assert that exact difference.

**F2. Minor, required. Location:** E2, "is therefore not a consequence of~\eqref{eq:T-def} for the full theory." versus the later "The case Σ=0, which the second reading gives for c=2".
- **Finding:** as worded, eq:Top-FP is said to be not a consequence of eq:T-def, yet four lines later its Σ = 0 member is said to follow from the second reading at c = 2.
- **Reason:** the whole point of this correction is to say exactly what eq:T-def does and does not give, so the exception must be stated where the claim is made.
- **Action:** use the corrected snippet below. The probe string "is therefore not a consequence of" survives.

**F3. Minor, required. Location:** E3, first appended sentence ("Here δ⟨T^op⟩ has the sign of …").
- **Finding:** the sentence states the source-sign convention as a fact. prop:ward (ch06 L447–449) defines T^op as "the metric variation", which under eq:T-def gives the opposite sign (R-h) or zero (R-bg). The Remark (L375–376) says the sign is not supplied by Hypothesis 4.
- **Second issue:** E3 introduces c (through h = cT) but does not say which c it means. The very next appH paragraph (L4251) uses c for a different coefficient ("A term c ρR[g_ρ]").
- **Action:** say "is taken with", and identify c by its section. Snippet below.

**F4. Minor, informational. Location:** `topfp_check.py` C5 expected output.
- **Finding:** the printed name of the surviving constant depends on sympy's set ordering: it was s1 at my run, −s5 in the pack.
- **Action:** in r2, state the invariant as "one free constant times E", not the literal string. Not blocking.

**Routed (outside this payload; not blocking):**
- **R1.** ch06 prop:ward L447–449 ("T^op is the metric variation of the quadratic action of that block") is now visibly ambiguous between R-bg (first-order response zero) and R-h. This is definition-level, so send it to fundamentality together with the ledger ## 269 ROUTED (1) state-variation reading and F9.
- **R2.** ch06 bridge L505–507 ("The stress-tensor term tracks m_T²T, together with an Einstein-operator term") implicitly assumes λ ≠ 0. It is true under the posited eq:Top-norm it goes on to cite, so the tier is fine; optional tidy.
- **R3.** appH L4468 says "its edge contribution". After E2, ch07 no longer calls it an edge contribution. The substance agrees; optional wording tidy.
- **Still open from earlier items:** F9 (c = 1 versus Repair II's c = 2/v; fundamentality/author), the F10 tier audit, ledger ## 267 R2–R8.

## Scope of what is established
**Established derivations (DERIVED; verified by two methods):**
- The first-order R-bg stress about T = 0 vanishes.
- The full-FP Euler–Lagrange expression at traceless h equals E − m_T²T.
- R-h gives λ = 2/c.
- G^(1)[cT] = −(c/2)E[T], and G_T = c²/32π.
- The eq:T-def sign requires G_T = −G_A; the source sign requires G_T = G_A, which is equivalent to λ = −2/c.
- Every constant-coefficient Σ (either parity) that is antisymmetric in (ρ,μ) and has a symmetric divergence satisfies ∂Σ = a·E on traceless T.
- For the conformal Killing vector, the Σ contribution is bulk, not edge.

**Posited / conditional (unchanged):**
- eq:Top-FP and eq:Top-improved as forms of the response;
- eq:Top-norm (Hypothesis 6);
- H6′ of prop:mT-onshell;
- the source-sign convention behind the appH G_T = G_A programme.

**Status:** this is an M3 correction of merged text. No missing step of Problem B is derived. B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change is proposed.

**Avenues the correction leaves open, ranked:**
1. The on-shell route (prop:mT-onshell). It is insensitive to the reading (λ = 0 and λ = 2/c both qualify), so the infrared m_T = 0 argument needs no sign choice. Its remaining obligations d1–d3 and the STRUCTURAL state-variation reading of ass:EE are the most promising route.
2. A derivation of which stress, if any, Assumption EE or the replica first law selects for T^op. If the source stress is selected, eq:Top-norm reduces to c² = 32πG_eff, the G_T = G_A programme.
3. Fixing c structurally (F9). Under Repair II and the source sign, eq:Top-norm becomes 8πG_eff·v² = 1.

## Recommended disposition
Revise: a narrow r2 packaging round is enough.
- Apply F2 and F3 verbatim as below, regenerate and certify.
- Fix the F1 wording and assert the comma difference.
- Restate the F4 invariant.
- Report new POST sha1s and byte counts. Both are recomputable from the unchanged PRE pins: ch07 0f94c11d25654e6c1f33da7a9be830f8cb9f31bb / 27976 B, appH c1a420e0758fbd852f11d827b71462e728be3045 / 1529435 B.

If r2 is these texts verbatim with a passing certificate, I expect a bare ACCEPT. Integration should then be atomic over both files:
1. Re-verify both PRE pins against the live tree. appH is shared with chain 3; if it has moved, re-check that the E3 OLD count is 1.
2. Splice both files.
3. Re-hash against the r2 POSTs.
4. Run the full `scripts/build_check.py`.
5. Leave all Status, Priority and Completion lines untouched.

The next 3(a) rotation scan is due at ordinal 187, not this item.

## Corrected snippet
No new physics or assumptions are needed.

E2: replace the two sentences from "is therefore not a consequence" through "is the bulk response" with:
```latex
is therefore not a consequence of~\eqref{eq:T-def} for the full
theory, except for \(\Sigma_{\rho\mu\nu}=0\) in the second reading
with \(c=2\). It is a posited form: the Euler--Lagrange expression with unit
coefficient, plus the divergence of a superpotential
```
(the following lines, from `\(\Sigma_{\rho\mu\nu}\) that is linear in \(\partial T\), antisymmetric` through `of \(m_T^2T_{\mu\nu}\).`, are unchanged)
```latex
The case \(\Sigma_{\rho\mu\nu}=0\) is the bulk response
```

E3: replace the first appended sentence with:
```latex
Here \(\delta\langle T^{\mathrm{op}}_{\mu\nu}\rangle\) is taken with the sign of the stress that the field equation of the block assigns to its sources, \(\lambda=-2/c\) in the remark that follows Theorem~\ref{thm:mT}, with \(c\) as in Section~\ref{sec:ch7-area}.
```
The second E3 sentence ("With the sign of Equation~\eqref{eq:T-def}, … both positive.") is unchanged.
