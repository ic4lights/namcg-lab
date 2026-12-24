VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: M3 | FLAGS: PRIOR-CLAIM-ERROR, RESEARCHER-DECISION | PROGRESS: first | OPEN: 0/3

## Verdict
The correction is right, and I re-derived it independently: the printed eq:deltaA-G is wrong in sign, coefficient and dimension, and the corrected coefficient is +c/(16πG_eff). Three things still need fixing before acceptance. First, as written, restated Hypothesis 6 contradicts the rule that Hypothesis 4 uses to define T^op. Second, the ch07 Strategy paragraph now contradicts the new Remark. Third, the proposal's report that "without the posit, m_T = 0 does not follow" holds only under some readings.

## Source reading
- **What was read:** digest, targeted reads, and a full read of every file changed since the last literal scan. The coverage is: **literal full scan at 182 + full read of every file changed since.** This is not a new literal full scan.
- **Hash check.** I re-hashed all 30 `chapters/*.tex` files and the bib against `scratch/gk267/manifest-sha1.txt`. Exactly three files differ, all at the item-267 POST hashes:
  - ch06: 54ae3e86…/22842 B
  - ch07: 95524cc0…/20739 B
  - appB: 0ad481d1…/8887 B

  The bib is unchanged.
- **Read in full:** ch06, ch07 and appB.
- **Targeted reads:**
  - ch02 eq:T-def
  - ch04 L80–98 and L285–310 (Repair II, eq:linear-frame)
  - ch05 L15–170 (eq:delta-Phi, eq:algebraic-split, eq:psi-h)
  - ch17 L19–45, L115–140, L768–780
  - appH L4196, L4198, L4404, L4415, and the contexts of L5548, L5644, L6460 and L7006 (all cite Hypothesis 5 only; the numbering is unchanged)
  - ch01 L55–66 and L170–182, ch05 L345–352, ch08 L20–26, ch11 L50–58, ch12 L386–393, ch16 L36–46, ch18 L12–26, appJ L25–34
  - ledger ## 267, and review-267-r1 F3
- No file was unreadable.

## Claim under review
- **Claim.** ch07 eq:deltaA-G is corrected to κδA|_V/(8πG_eff) = +(c/16πG_eff)∫dΣ ξ E[T] + O(ℓ⁶). The E-cancellation in eq:ward holds if and only if λ = −c/(16πG_eff), which becomes the new eq:Top-norm. Hypothesis 6 of thm:mT is restated as "geometry + posited normalisation". The Remark and Exercise 4 are rewritten. No label is changed.
- **Original target.** This is the M3 correction routed from review-267-r1 F3. It is not a ledger problem.
- **Context problem B** (appH L2203–2205, verbatim): "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL." ch17 L124 reads "CRITICAL PATH; OPEN." The two agree.
- **thm:mT** sits at ch17 L34–35, under "closed as arguments from named hypotheses".

## Checks performed
1. **Reproduction pack, default seed.** `deltaA_norm_check.py` gives rc 0 and output byte-identical to `deltaA_norm_check.out`: 18 PASS, 8 CTRL-FIRED, ALL PASS.
2. **Reproduction pack, off-default seed** (random.seed(777123), scratch copy): ALL PASS, 8 CTRL-FIRED, no FAIL or DEAD lines.
3. **Independent re-derivation** (`C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk268\indep.py`). I used a Fourier-symbol method with general amplitudes and direct spherical integrals, which is a different method from the researcher's polynomial one. Results:
   - G⁽¹⁾[cT] + (c/2)E[T] = 0 identically for traceless T. Both controls fire: the +(c/2) sign fails, and a traceful h fails.
   - The ball-moment coefficient is 4πκ/15.
   - δA|_V by direct integration: for h_xx = z², +4πℓ⁴/15, which equals −(4π/15)ℓ⁴G₀₀ with G₀₀ = −1. For h_xz = xz, −4πℓ⁴/15, with G₀₀ = +1.
   - The E-coefficient in κδA/(8πG) is c/(16πG). Cancellation requires λ = −c/(16πG).
   - λ = 1 cancels only for c = −16πG. λ = 2/c cancels only for imaginary c. λ = −2/c cancels if and only if c² = 32πG.
   - The full FP Euler–Lagrange expression at traceless h equals (E − m²T)^{ab} exactly.
   - G_T = c²/32π.
   - The renormalised mass is m²/(1 + c²/32πG).
   - D4 matter check: with δT = G⁽¹⁾/(8πG), eq:ward vanishes. This is Jacobson's sign.
4. **appH L4196 sign check.** With the eq:T-def sign (T = +2δS/δh^{μν}) and S = (1/64πG_T)∫hEh, I get T^op = −G⁽¹⁾/(8πG_T). The condition G⁽¹⁾ = 8πG_A T^op then requires G_T = −G_A. "G_T = G_A" holds only under the source-stress sign. This confirms the researcher's follow-up 1.
5. **c chain.** eq:vev-is-frame + eq:delta-Phi + eq:linear-frame give h = (2/v)(T + ¼ηψ). That contradicts eq:psi-h by a factor 2/v. Separately, eq:h-is-T (dimensionless h) is dimensionally inconsistent with eq:FP (canonical [T] = 1). Both confirmed.
6. **Generator** (scratch copy, output redirected to scratch):
   - rc 0; 131 CTRL-FIRED, 0 CTRL-DEAD.
   - CLEAN ×6 and escape-survival OK ×6, including the html-entity control and the backslash-survival control.
   - POST 95e6a66a…/22572 B, byte-equal to `ch07-massless-tensor-spliced-r1.tex`.
   - The .out file differs only in the set-iteration order of the label lines.
7. **Independent POST.** I recomputed it from PRE plus `edits_r1.txt` with my own parser: 95e6a66aad03bf72517411e12673ed843c7805c6 / 22572 B, CRLF only.
8. **Kit selftest:** SELFTEST PASS (23 controls).
9. **Certificate (my run):**
   - rc [0,0,0,0]; 0 undefined references, 0 undefined citations, 0 multiply defined; Overfull 0 (none above 2pt); 627 pages, 4410834 B; diff --check control FIRED.
   - My run printed CERT FAIL only because I chose the probe "Top-norm". That is a label, so it never appears in PDF text. The pack's own probes return 1/1, as in `cert_r1.out`. This is my own probe error, not a finding.
10. **Citations.** Jacobson2016 is unchanged; citecheck gives NO-IDENTIFIER. The attribution is the same as in the integrated ch06 text, whose body was verified in review-267-r1. I did not re-fetch it this round.

## Findings

**F1. Major (payload).**
- **Location:** E4 (Hypothesis 6) and E5 (Remark).
- **Finding:** Hypothesis 4 includes prop:ward, which says T^op is "the metric variation of the quadratic action of that block". ch07 §7.3 specifies the rule eq:T-def. Under either reading of that rule in the text, λ is fixed: 2/c through h = cT, or 0 at first order on the background metric. Neither value equals −c/(16πG_eff) for real c and G_eff > 0. So restated Hypotheses 4 and 6, as written, are jointly inconsistent, and the theorem becomes vacuously true.
- **Required action:** state explicitly that Hypothesis 6 *replaces* the eq:T-def rule for the block's stress response. Use the corrected E4 and E5 snippets below.

**F2. Major (payload, same file).**
- **Location:** ch07 Strategy, L40–45.
- **Finding:** the paragraph says the modular side "is the metric stress" and that compatibility for arbitrary T "forces m_T²=0". After this item the Remark says that for the eq:T-def stress the E-terms add, so the paragraph is now contradicted in the same chapter.
- **Required action:** add edit E7 (snippet below).

**F3. Major (proposal record, not payload).**
- **Location:** proposal Result 4 and R6 ("Without the posit, the hypotheses do not give m_T = 0"; "m_T = 0 rests on eq:Top-norm").
- **Finding:** this is reading-dependent. In the reading where the allowed variations are on-shell solutions of eq:FP-eom (E = m²T), the response λ(E − m²T) vanishes for every λ, including λ = 0 (the background-metric reading). The Ward identity then gives (c/16πG)(4πκ/15)ℓ⁴E_uu(p) = O(ℓ⁶), so E[T] = 0, and therefore m²T = 0 with no posit.
- **What still holds:** the "inconsistent" conclusion holds for the off-shell reading (lem:arbitrary). The "renormalised mass" conclusion holds only if the Ward condition *replaces* the FP equation. It does not hold if the Ward condition is imposed on FP states.
- **Required action:** correct the proposal's author-facing record in r2. The payload wording "on which the cancellation … rests, is posited" is accurate and needs no change on this point.

**F4. Minor.**
- **Location:** E3, "The bulk stress~\eqref{eq:Top-improved} has the form λ(…) … displays λ=1".
- **Finding:** the wording is muddled. Suggested text: "Write the bulk stress response in~\eqref{eq:ward} as λ(E−m_T²T); \eqref{eq:Top-improved} is the case λ=1." The rest stays as is.

**F5. Minor.**
- **Location:** E2, "The sign and the coefficient … are fixed by the geometry".
- **Finding:** suggest adding "once \(c\) is given".

**F6. Minor.**
- **Location:** Remark tail, "a Fierz–Pauli tensor block cannot sit … unless it is massless" (kept verbatim).
- **Finding:** without the posit, in the off-shell reading, the block cannot sit there at all. Consider adding "with the stress response normalised by~\eqref{eq:Top-norm}". This is optional.

**F7. Major, pre-existing, PRIOR-CLAIM-ERROR. Routed; it does not block this package once F1 is fixed.**
- **Location:** ch07 L141–147 and eq:Top-FP, "holds for that full theory".
- **Finding:** under the rule stated there (eq:T-def on the background metric), the metric stress of a quadratic action is quadratic in T, so its first-order variation about T = 0 is zero. eq:Top-FP is the Euler–Lagrange expression, not the first-order metric stress. ch11 L52–55, where the tensor stress is quadratic and of Isaacson type, corroborates this.
- **Required action:** this needs its own correction item. It must also re-check appH L4404 and L4415 (the eq:Top-FP superpotential).

**F8. Minor, routed.**
- **Location:** appH L4196.
- **Finding:** the sign convention for "metric response" is unstated. With the eq:T-def sign the requirement reads G_T = −G_A; G_T = G_A is the source-stress reading.
- **Required action:** a wording item. The appH c_T and c_A computations stay meaningful in the induced-gravity (source) reading.

**F9. Minor here, routed as STRUCTURAL.**
- **Location:** ch05 eq:psi-h and ch07 eq:h-is-T versus Repair II.
- **Finding:** this is a plain normalisation and dimensional inconsistency, not an open design choice. Repair II fixes c = 2/v. It overlaps the carried item C5. No author decision is needed: it is a pre-approved core-definition correction for the fundamentality agent. Under Repair II and the source-stress reading, eq:Top-norm becomes 8πG_eff v² = 1, which would be a posit.

**F10. Routed tier audit (existing prose).** These passages describe thm:mT as entanglement equilibrium + FP ⟹ m_T = 0 and omit the now-explicit posit:
- **Most overstated:**
  - appJ L28–30, "forces m_T=0", stated unconditionally;
  - ch16 L41–42;
  - the ch06 bridge, L504–509 ("The stress-tensor term tracks m_T²T … forces m_T=0").
- **Also:**
  - ch01 L58–61;
  - ch05 L347–349 ("separately established");
  - ch17 L34–35 (a scope statement under "named hypotheses", acceptable in kind; naming the posit is optional).
- **Acceptable as is:** ch18 L15–19 ("under those assumptions") and ch12 L390.

## Scope of what is established
- **Established derivations (DERIVED for the geometry and algebra):**
  - G⁽¹⁾[cT] = −(c/2)E[T];
  - the corrected eq:deltaA-G with coefficient +c/(16πG_eff), at first order about Minkowski, conditional on the area-prefactor identification (Problem F);
  - cancellation ⟺ eq:Top-norm;
  - λ = 2/c from eq:T-def, for which the terms add;
  - λ = −2/c as the source stress, which cancels ⟺ c² = 32πG_eff ⟺ G_T = G_eff.
- **Conditional:** thm:mT's conclusion follows under the restated Hypotheses 1–6 *once F1 makes the replacement of eq:T-def explicit*. The E-cancellation is a posit and is PROGRAMME-CONDITIONAL.
- **Labels:** Problem B stays OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL. No label change.
- **Bounded no-go.** The class is: arbitrary off-shell T (lem:arbitrary) with T^op given by eq:T-def. In that class the E-cancellation fails and the hypotheses are inconsistent.
- **Relaxations, ranked:**
  1. **On-shell formulation (F3), most promising.** Restrict the allowed tensor variations to solutions of eq:FP-eom. Then m_T = 0 follows from the Ward identity for any λ, with no eq:Top-norm. This needs a nontrivial on-shell solution at each event and a definition of allowed variations compatible with on-shell variations. The constraint structure of the NAMCG block is not established (ch07 L109–124).
  2. **Source-stress identification.** Derive that the stress entering eq:first-law is the source stress, with c² = 32πG_eff, i.e. G_T = G_A (the appH status-B programme).
  3. **Fix c** through Repair II (F9). This turns eq:Top-norm into 8πG_eff v² = 1, a testable relation.
  4. **Correct eq:Top-FP (F7)**, which removes the false λ = 1 anchor.

## Recommended disposition
Revise (r2). The core result is sound.

**RESEARCHER-DECISION.** Choose one:
- **(i)** integrate the posited-normalisation record now (with F1 and F2 fixed) and route the on-shell reformulation of thm:mT as the next item; or
- **(ii)** restate thm:mT on-shell now, dropping eq:Top-norm.

I recommend (i): it is the smaller text and records honestly what exists; (ii) needs its own verification.

**r2 must:**
- apply the E4 and E5 snippets below and add E7 (Strategy);
- optionally apply F4–F6;
- correct the record of Result 4 and R6 (F3);
- regenerate the payload with new PRE/POST pins, guards and a certificate (use probes that appear in the PDF text).

There are no integrator instructions yet, because this is not an ACCEPT.

## Corrected snippet
No extra assumptions are needed: the snippets only make the existing posit explicit.

E4 (replaces the proposal's E4 NEW):
```latex
    \item the geometric identity~\eqref{eq:deltaA-G} for small
          diamonds, and, in place of the rule~\eqref{eq:T-def}, the
          normalisation~\eqref{eq:Top-norm} of the stress response
          in~\eqref{eq:ward}.
```

E5 (replaces the proposal's E5 NEW; same OLD):
```latex
  quadratic terms; the latter return in Chapter~9. Hypothesis~6
  has two parts. The identity~\eqref{eq:deltaA-G} is the geometry of
  Jacobson's argument. The normalisation~\eqref{eq:Top-norm}, on which
  the cancellation of the Einstein-operator terms
  before~\eqref{eq:mass-identity} rests, is posited. The
  rule~\eqref{eq:T-def}, applied to the block through
  \(h_{\mu\nu}=cT_{\mu\nu}\), gives \(\lambda=2/c\), for which the two
  terms add; Hypothesis~6 therefore replaces that rule, used for
  \(T_{\mu\nu}^{\mathrm{op}}\) in Proposition~\ref{prop:ward} and
  Section~\ref{sec:ch7-stress}, by the posited normalisation. The
  opposite sign, \(\lambda=-2/c\), is the stress that
  the field equation of the block assigns to its sources when its
  action is read as the gravitational action. It
  satisfies~\eqref{eq:Top-norm} if and only if \(c^2=32\pi\Geff\), that
  is, if the Newton constant \(c^2/32\pi\) of the linearized Einstein
  form of the block equals \(\Geff\) (Section~\ref{sec:status-B}).
  Neither this sign nor this coefficient is supplied by Hypothesis~4 or
  by the identification of the area prefactor with \(\Geff\). The
```

E7 (new; OLD = ch07 L44–45, "\(m_T^2 T_{\mu\nu}\). The geometric side does not. Compatibility for" followed by the next line "arbitrary compactly supported \(T_{\mu\nu}\) forces \(m_T^2=0\)."; it occurs once):
```latex
\(m_T^2 T_{\mu\nu}\). The geometric side does not. If the
Einstein-operator terms of the two sides cancel, compatibility for
arbitrary compactly supported \(T_{\mu\nu}\) forces \(m_T^2=0\). For
the metric stress they do not cancel; the cancellation is the
normalisation~\eqref{eq:Top-norm} posited in Theorem~\ref{thm:mT}.
```

Relevant paths:
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\268-ch07-deltaA-G-normalisation\proposal-r1.md`
- `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\ch07-massless-tensor.tex`
- `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk268\indep.py`
