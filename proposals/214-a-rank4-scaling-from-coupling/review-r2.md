VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
I accept the r2 payload, provisional on the split full-scan passes. Both required r1 corrections (F1, F2) went in verbatim and both optional ones (F3, F4) are correct. Undoing the four replacements turns the r2 source back into the r1 source byte for byte, so nothing else changed. Every pin, guard, control and the compile certificate reproduced independently. The new checks V6c/V6d/V6e are sound and have working controls.

## Source reading
- **Method:** digest + targeted reads. I did not do a full scan myself. The protocol 3(a) scan for ordinal 138 runs as the separate passes A, B1 and B2 on the r2 payload, and this verdict depends on them.
- **Live appH:** re-hashed directly. sha1 d10cee0251cc955ae38193bc305f00ff68dfe036, 1,291,111 B, as dispatched. It was unchanged after all my runs. `chapters/` is dirty only from items 211-213, as expected.
- **Passages read again:**
  - appH L2113: definition of n(f) = T(X+f) − X.
  - L2128-2155: the item-213 commutant argument, the m_3 certificate, the summary, the scope sentence and the Missing-step anchor.
  - eq:Smatrix (ch03 L143) and def:rhoD (ch06 L133): label definitions confirmed unique.
- My r1 reading of the Problem A ledger and ch17 still applies; none of that text changed.

## Claim under review
- **Claim (unchanged from r1):**
  - The input (S) is replaced by the weaker input of uniform gauge covariance in the coupling, with one implementing U on an open interval.
  - Under it, T = T_c + κ with σ arbitrary, and the converse holds.
  - (S) holds modulo constant shifts, and holds exactly when σ is homogeneous.
  - Item 213's T_s is excluded.
  - Truncation removes κ only if σ is continuous; the arctan map is the counterexample.
- **Target:** Problem A, Assumption~\ref{ass:dictionary}. The ledger entry, verbatim: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." The package proposes no label change.

## r1 findings re-verified
- **F1 (required): closed.** The sentence now ends "…gauge covariant, with one unitary or antiunitary \(U\), on an open interval." This is the corrected snippet verbatim. The claim now matches what is proved: the differences step uses the same W at t and t′.
- **F2 (required): closed.** The clause "That independence alone is no condition, as \(S_g=g^{-2}S_1\) … is one at every coupling; uniformity in the coupling together with that independence is the scaling property, while uniformity alone is strictly weaker:" is the snippet verbatim.
- **F3 (optional): applied and correct.** The text now reads "for \(s\neq0\), as \(\mathsf m_3(u)\neq0\) for some \(u\), it is not affine…".
  - This matches item 213 at L2151 ("any u with m_3(u)≠0").
  - Item 213's summary at L2152 asserts outright that T_s is not affine modulo constant shifts, which presupposes such a u exists.
  - So the wording records an integrated claim and adds nothing new.
- **F4 (optional): applied and correct.** The text adds ", and \(T(X)=X+c_*\)". By L2113, n(0) = T(X) − X, so n(0) = c_* gives T(X) = X + c_*.
- **No other change.** My inverse-replacement script reverses the four r2 edits (each found exactly once) and the result equals payload_src_r1.tex byte for byte. Backslashes go 459 → 470 (+11), all from the inserted inline math.
- **F5 (observation): unchanged.**

## Checks performed
1. **Independent byte script** (my own, using bytes([92]), not a heredoc). All of the following matched the expected values:
   - SRC f656799896cf04b7b865c73282c62ad466c5e3bd, 8,310 B, 34 LF, 0 CR.
   - INS 0706c4da4e5730c51c1563ac764584cb2b78b975, 8,346 B, 35 CRLF.
   - The two-line anchor (blank line + `\paragraph{Missing step.}`) occurs once, at PRE L2155, with a blank line before it.
   - POST 36c529d76d2961804a2dba2e95457b0da177fa66, 1,299,457 B, identical to appH-spliced-r2.tex. The anchor moves to POST L2190.
   - The closer "and close nothing in Problem~A." goes 30 → 31.
   - Backslashes 470 in both SRC and INS; no doubled backslashes, no control bytes, no non-ASCII bytes.
   - No status tokens and no `\label` or `\cite`. The only refs are def:rhoD and eq:Smatrix, and both resolve.
   - The proposal-r2.md LaTeX block equals SRC.
2. **`payload_kit selftest`:** SELFTEST PASS (23 controls).
3. **`make214_r2.py`:** rc 0. The output is identical to the recorded make214_r2-output.txt apart from the recorder's "rc 0" line. Every CTRL fired, including the replaced-wording guard (which fires on each of the 4 r1 wordings) and the backslash 459 → 470 guard.
4. **`verify214_r2.py` default (5 214 1.7):** PASS, 0 failures.
   - V6c: a fixed U with ‖U−1‖ = 3.17 gives covariance defects of 9.56, 7.91 and 11.33 at λ = 0.5, 1 and 1.7. The λ = 1 failure is expected, because there the correct W is V and not UVU*.
   - V6d positive controls are solvable: T_s at λ = 1 (W = V) gives 6e-16, and the uniform witness with non-trivial U (W = UVU*) gives 4e-16.
   - V6e: the relative smallest singular values are 0.48 and 0.36 at λ = 0.5 and 1.7. So in the finite analogue, no linear W at all makes those members covariant. Since UVU* is a linear unitary for unitary and for antiunitary U, both cases are covered.
5. **Off-default runs:**
   - `6 31 0.23`, `3 5 9.0` and `7 2026 0.61`: PASS.
   - `4 99 1.0`: FAIL ['CTRL-V6 lam=1.00', 'CTRL-V6e lam=1.00']. This is expected: T_s is covariant at λ = 1, which shows the controls have teeth.
6. **`test_pins_r2.py`:** ALL PINS VERIFIED.
7. **`cert214_r2.py` (my re-run):** CERT214-R2 PASS.
   - rc [0,0,0,0]; 0 undefined, 0 multiply defined; Overfull total 0 (0 above 2pt, maximum 0.000pt); 561 pp.
   - Closer count 31 in both the PDF and the source; all 16 positive probes found once; all negative probes 0 (including both replaced r1 wordings); git diff --check control fired; scratch directory removed.
   - **Probe shortening is legitimate.** The F1 probe stops before "U ," because of pdftotext's spacing. The F2 probe drops "property" because of a page break. Each probe is still unique to r2 text and still exercises the changed wording. The replaced r1 wordings are negative probes, and all of them count 0.
8. **Finite-model observation kept out of the payload: confirmed.**
   - V6e suggests no coupling-dependent U_g would work either, but this appears only in the proposal (§ "Why the one-U argument suffices", r2 notes, avenue 2), labelled as numerics only.
   - The payload's scope sentence still says it does not treat "an implementing operator that depends on the coupling".
9. **Re-derivations:** my r1 re-derivations still hold. The changed text touches only scope wording, the vacuity clause (S_g = g⁻²S_1, checked in r1) and T(X) = X + c_*, all checked above.
10. **Literature:** none cited, so citecheck does not apply.

## Findings
None. All r1 findings are closed.

## Scope of what is established
- **Established identities:**
  - the expansion s_2 + g s_3 + g² s_4 at the stationary point;
  - a dilation by λ is the same as changing the coupling to λg (factor λ²);
  - gauge transformations act on canonical fluctuations in a way that depends on g.
- **Conditional results** (one U, open interval, C = 0, no matter, ΔS at one coupling):
  - T = T_c + κ with σ arbitrary, and T(X) = X + c_*;
  - the converse;
  - (S) holds modulo constant shifts, and the recorded uses survive via the item-212 audit;
  - (S) holds exactly when σ is homogeneous, and coupling-independence on its own is no condition;
  - T_s is excluded for families with one U;
  - truncation plus continuity gives κ = c_*, and without continuity the arctan map is a counterexample.
- **Inputs, not derived:** uniformity, gauge covariance with one U, truncation, continuity.
- **Status:** PROGRAMME-CONDITIONAL. Problem A stays OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL. No label change. The Missing step (identifying K_0 with H_D) is untouched and still gates A.

## Open avenues (ranked)
1. Derive uniform covariance from the background-field gauge-fixed matrix integral, for example through Slavnov-Taylor identities that give a g-independent τ at each order. This would remove the last input of the sub-chain.
2. Coupling-dependent U_g: try to recover the result from continuity of g ↦ U_g, or from U_gU_{g′}* lying in the commutant. V6e's finite-matrix result for T_s is evidence for this, not proof.
3. Covariance on a discrete set of couplings, or at one coupling plus smoothness modulo U_0-orbits.
4. Automorphisms not implemented by a unitary or antiunitary, or homomorphisms that are not onto.
5. Cubic or matter terms. These break the uniform g⁻² scaling and could carry information about σ.

**Derivation-first note:** the marginal value of further work on this symmetry sub-chain is low, apart from avenue 1. The gating Missing step should take priority.

## Recommended disposition
Integrate as-is, provided the full-scan passes A, B1 and B2 on the r2 payload find no contradiction. Pins:
- PRE: d10cee0251cc955ae38193bc305f00ff68dfe036, 1,291,111 B.
- SRC: f656799896cf04b7b865c73282c62ad466c5e3bd, 8,310 B, 34 LF.
- INS: 0706c4da4e5730c51c1563ac764584cb2b78b975, 8,346 B, 35 CRLF plus a trailing blank line.
- Splice: insert immediately before the unique two-line anchor at PRE L2155 (blank line + `\paragraph{Missing step.}`). The payload lands at POST L2155-2189 and the anchor moves to POST L2190.
- POST: 36c529d76d2961804a2dba2e95457b0da177fa66, 1,299,457 B, equal to `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/214-a-rank4-scaling-from-coupling/appH-spliced-r2.tex`.
- Closer count 30 → 31; no status-label change.

My independent check script is `C:/Users/redgi/AppData/Local/Temp/claude/s/770595257545/scratchpad/indep214_r2.py`.

## Corrected snippet
None needed.

END OF REVIEW 214-r2 MAIN
