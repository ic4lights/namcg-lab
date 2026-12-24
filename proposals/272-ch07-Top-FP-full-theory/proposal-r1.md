# Proposal 272-ch07-Top-FP-full-theory, round 1

## Result

This is an M3 PRIOR-CLAIM-ERROR correction, routed from review-268-r1 F7, with F8 bundled because it uses the same derivation.

**The error.** ch07 `sec:ch7-stress` says that eq:Top-FP, δ⟨T^op⟩ = E[T] − m_T²T + ∂^ρΣ_ρμν, "holds for that full theory" as the stress given by the eq:T-def rule. That is false under both readings of eq:T-def that the chapter uses:

- **(R-bg) Background-metric reading.** Take the covariantised full Fierz–Pauli action as a matter action on the background metric, with T_μν held fixed. The density √−g L(g, T, ∇T) is homogeneous of degree 2 in T at every order in the metric perturbation. So the metric stress is quadratic in T, and its first-order variation about T = 0 vanishes (λ = 0). Chapter 11's Isaacson-type quadratic tensor stress is the same object.
- **(R-h) Reading through h = cT**, the reading used by the item-268 Remark. Here −2δS/δg^μν = +2δS/δh^μν = (2/c)·δS_FP/δT^μν. At vanishing trace, the Euler–Lagrange (EL) expression of the full FP action is exactly E[T] − m_T²T, the left-hand side of eq:FP-eom. So λ = 2/c, which is the value in the Remark, and the two statements are consistent.

**What eq:Top-FP actually is.** It is the EL expression with unit coefficient (R-h at c = 2) plus a superpotential term. That is a posited form of the response, not a consequence of eq:T-def.

**The superpotential sentences were also wrong.** The paragraph said Σ "contributes only at the edge B" and is "absorbed into the area term". In fact:
- On traceless T, any parity-even, constant-coefficient Σ that is antisymmetric in (ρ,μ) and has a symmetric divergence has ∂^ρΣ_ρμν = a·E[T]. This is derived here and agrees with appH's "Superpotential of the stress" paragraph.
- The diamond's conformal Killing vector (CKV) vanishes on the edge, so this term is a bulk E-term. It changes the E-coefficient relative to m_T²T.

**The correction.**
- E2 rewrites the `sec:ch7-stress` body. It keeps both displayed equations and their labels byte-identical and states the two readings.
- E1 makes the Strategy sentence specify reading R-h.
- E3 makes the sign convention in the appH G_T-versus-G_A paragraph explicit (F8). G_T = G_A holds for the source-stress sign (λ = −2/c). With the eq:T-def sign the requirement reads G_T = −G_A, which has no solution with both positive.

**Consistency.** The result is consistent with the item-268 Remark and Exercise 4, with Hypothesis 6, with prop:mT-onshell (both readings give a response of the form λ(E − m²T): λ = 0 or 2/c), and with appH L4457 and L4468. Neither appH site becomes false, and neither needs an edit.

**Not changed.** No status, priority or completion label changes. No label is added or removed. No core definition changes, so this is not STRUCTURAL.

## Target and status

- **Target.** The correction of a false claim in integrated text (M3 PRIOR-CLAIM-ERROR, review-268-r1 F7; ledger ## 268 ROUTED F7; ## 269 ROUTED (4); frontier edge `CORR.268-F7.ch07-Top-FP-full-theory`, chain 11, rank 2). F8 (review-268-r1 F8, frontier `CORR.268-F8.appH-L4196-sign-convention`) is bundled because it rests on the same derivation, C3/C4 below.
- **Context problem.** Problem B. appH L2203 reads "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL". ch17 L122 reads "CRITICAL PATH; OPEN". They agree; there is no discrepancy.
- **Consumer.** thm:mT, listed at ch17 L34–35 under "closed as arguments from named hypotheses". The correction does not change its hypotheses or conclusion.
- **Classification of this package.** DERIVED for the algebra (C1–C6). It is a correction, not a derivation of any missing step.
- **Dependencies.**
  - eq:T-def (ch02 L177): T_μν = −(2/√−g) δS_m/δg^μν.
  - prop:ward (ch06 L434): T^op is "the metric variation of the quadratic action of that block".
  - The item-268 Remark and Exercise 4; prop:mT-onshell (item 269); ch11 L52–58.

## Source reading

**Coverage:** digest + targeted reads. This is not a full scan, and none is required: the package changes no definition, assumption, scope or status passage. The `sec:ch7-stress` body is explanatory text about the response, not a definition. prop:ward, which defines T^op, is untouched.

**Digest.** `scratch/digest.md` reports DIGEST CURRENT. That check is vacuous on this dirty tree, so I re-hashed the pins live at both the start and the end of the work:
- ch07 `0f94c11d25654e6c1f33da7a9be830f8cb9f31bb` / 27976 B;
- appH `c1a420e0758fbd852f11d827b71462e728be3045` / 1529435 B;
- ch02 `955f856b…`;
- ch11 `77c88538…`.

**Read in full:** chapters/ch07-massless-tensor.tex.

**Targeted reads:**
- ch02 L160–185 (eq:T-def);
- ch11 L40–62;
- ch06 L210–235 (eq:first-law), L385–455 (prop:ward), L495–512 (bridge);
- appH L4248–4249 (the normalisation paragraph, read in full), L4457 and L4468 (both eq:Top-FP use sites, read in full), L2199–2205;
- ch17 L30–36 and L120–126;
- review-268-r1 (full), review-268-r3 (F7 lines);
- ledger ## 268 and ## 269;
- the frontier entries for CORR.268-F7.

**Label use sites.** `scripts/label_index.py` was run for eq:Top-FP, eq:Top-improved, sec:ch7-stress, sec:ch7-area, sec:status-B, ch:conservation, thm:mT, eq:T-def, eq:FP-eom and prop:ward; output in `label_index_r1.out`. The only use sites of eq:Top-FP are appH L4457 and L4468. The use sites of eq:Top-improved are appH L4249 and ch07 L229.

No file was unreadable.

**Resume note.** I was resumed after a rate limit. The proposal folder was empty on resume, so nothing was reused and every step was run fresh.

## Research and reasoning

Conventions: signature (−,+,+,+); g_μν = η_μν + h_μν, so g^μν = η^μν − h^μν + O(h²) and δg^μν = −δh^μν. E is as defined in eq:einstein-op, and G^(1) is the linearised Einstein tensor.

**R1. Background-metric reading (λ = 0).** Covariantise the full FP Lagrangian: ∂ → ∇, η → g, with T_μν held fixed as a lower-index tensor field. Each term is a product of two factors, each linear in T (either T or ∇T, and ∇T is linear in T for any g), contracted with g^{..} and multiplied by √−g. So the density is exactly homogeneous of degree 2 in T for every g. Then δS/δg^μν is homogeneous of degree 2 in T, and its derivative with respect to T at T = 0 vanishes. The first-order stress about the vacuum T = 0 is therefore zero, whatever the metric.
- **Check C2.** With an O(ε) random metric perturbation, the O(ε) coefficient of the density is a pure s² polynomial under T → sT.
- **Control.** Adding a source term J g^μν T_μν √−g produces an s¹ term, and the check fires.
- **Consequence.** This is the "first-order metric stress of a quadratic action vanishes" statement of F7. ch11 L52–58 is the same object at second order: the tensor stress "is the metric stress of the quadratic action eq:EH-lin … of the Isaacson type".

**R2. Reading through h = cT (λ = 2/c).** Regard the block action as a functional of the metric through its perturbation: S[h] = S_FP^full[h/c]. Then
−2 δS/δg^μν = +2 δS/δh^μν = (2/c) (δS_FP^full/δh^μν)|_{h=T}.
- **Check C1.** Symbolically, with sympy `euler_equations`-style EL on 10 polynomial component fields and the factor 2 for off-diagonal components handled: the EL expression of the full FP action (all trace terms included), evaluated at a traceless h = T, equals E[T] − m_T²T in every component.
- **Control.** A traceful h breaks this identity, and the check fires.
- **Result.** λ = 2/c. This is exactly the value the item-268 Remark and Exercise 4 attribute to "the rule eq:T-def applied to the block through h = cT".

**R3. Tension check: none.** The two statements use different readings, and each is correct for its reading:
- The Remark (item 268) uses R-h and gets λ = 2/c.
- The current `sec:ch7-stress` sentence names R-bg ("matter action on the background metric") but asserts the R-h-type EL expression, and with λ = 1. That is wrong for R-bg (λ = 0) and wrong for R-h unless c = 2.

So the only error is the `sec:ch7-stress` claim, and the fix is to state both readings. The Strategy paragraph's "metric stress … contains a piece proportional to m_T²T" is true only for R-h, so E1 names that reading. Its next sentences stay correct: "For the metric stress they do not cancel" holds for R-h, where λ = 2/c and the terms add, and also for R-bg, where λ = 0 ≠ −c/16πG_eff.

**R4. Superpotential.**
- **Check C5 (Fourier symbol).** Write Σ_ρμν with constant coefficients, linear in ∂T, parity-even, on traceless T. A basis is k_ρA_μν, k_μA_ρν, k_νA_ρμ, η_ρμ(kA)_ν, η_ρν(kA)_μ, η_μν(kA)_ρ. Imposing antisymmetry in (ρ,μ), then a symmetric divergence, leaves one free constant, and the divergence is (−s₅)·E[T].
- **Control.** Without the symmetric-divergence condition, a non-E piece remains, and the check fires.
- **Agreement with appH.** This is the parity-even part of appH L4468's classification ("On traceless T the superpotential term of eq:Top-FP is therefore λE[T]"). I did not check parity-odd (ε-tensor) structures. The manuscript statement relies on appH's classification, which is already integrated text, and the new ch07 sentence cites `sec:status-B`.
- **Check C6.** At t = 0, ξ⁰ = (κ/2ℓ)(ℓ² − r²) vanishes on r = ℓ. So for the diamond's CKV the edge term ξ·Σ is zero, and the whole contribution is bulk. For the sample T_xz = xz (E₀₀ = −2), ∫_ball ξ⁰E₀₀ = −8πκℓ⁴/15 ≠ 0. This matches the ball-moment coefficient 4πκ/15.
- **Consequence.** The old sentences "contributes only at the edge B … absorbed into the area term" are not correct as stated. In substance the term changes the E-coefficient, and appH L4468 says the same ("its edge contribution changes the coefficient of E and is not independent of it"). E2 replaces those sentences with the correct statement.

**R5. F8: same derivation.**
- **Massless action.** The massless block action is ½∫T E T = (1/2c²)∫h E h. The linearised EH action on traceless h is (1/64πG)∫h E h, from δS_EH/δh^μν = −(1/16πG)G^(1) and G^(1)[h] = −½E[h]. So G_T = c²/32π (C3, and C3's G^(1)[cT] = −(c/2)E[T]).
- **eq:T-def sign (R-h).** T^op = (2/c)E[T] = −G^(1)[h]/(8πG_T) (C3). The appH condition G^(1) = 8πG_A T^op then gives G_T = −G_A.
- **Source-stress sign** (λ = −2/c, the stress that the block's field equation assigns to its sources): T^op = +G^(1)/(8πG_T), which gives G_T = G_A (C4).
- **Consequence.** appH L4249's "G_T = G_A" is therefore the source-stress convention. E3 states it and records the eq:T-def alternative. The c_T and c_A computations in the later appH paragraphs use the source reading and are unaffected. Their phrase "the requirement G_A = G_T of the paragraph on the normalisation" now points at a paragraph whose convention is explicit.

**R6. appH use sites of eq:Top-FP, re-checked after the edit.**
- **L4457** ("edge terms of the boost generator of T_η, of the type of the superpotential of eq:Top-FP") still holds: eq:Top-FP still displays the Σ term, and the statement concerns the boost (Killing) generator, for which appH L4468 shows the current reduces to an edge term.
- **L4468** ("On traceless T the superpotential term of eq:Top-FP is therefore λE[T] …") is the result the new ch07 sentence cites. It is consistent with it.
- **L4249** ("Fierz–Pauli structure of eq:Top-improved") still holds. eq:Top-improved is unchanged and is now explicitly the Σ = 0 posited form.

No use site becomes false.

**R7. Consistency with prop:mT-onshell.** prop:mT-onshell assumes the response is λ(E − m²T) modulo η, for any λ including 0. Both readings fall in this class (R-bg: λ = 0; R-h: λ = 2/c). A Σ term with a ≠ 0 does not, and the new text says so ("changes the coefficient of E relative to m_T²T"). This makes hypothesis H6′ of the proposition visibly load-bearing, as ledger ## 269 already records. The proposition is not changed.

**Literature.** None needed. The statements are elementary variational identities, and no citation is added.

## Claim classification

- **Established derivation.**
  - The R-bg first-order stress about T = 0 vanishes (homogeneity; C2).
  - The full-FP EL expression at traceless h equals E − m_T²T (C1).
  - R-h gives λ = 2/c (C1 + chain rule).
  - G^(1)[cT] = −(c/2)E[T] and G_T = c²/32π (C3).
  - With the eq:T-def sign the condition reads G_T = −G_A; with the source sign, G_T = G_A (C4).
  - The parity-even symmetric divergence of an antisymmetric Σ is a·E[T] (C5).
  - The CKV vanishes on the edge, and the Σ-term is bulk (C6).
- **Conditional / posited (unchanged by this package).** eq:Top-FP and eq:Top-improved as forms of the response. eq:Top-norm (Hypothesis 6). H6′ of prop:mT-onshell.
- **Relied on, not re-derived here.** The parity-odd part of appH L4468's superpotential classification. It is already integrated and gatekeeper-reviewed in its own item.
- **Unresolved (unchanged).** Which reading, if any, Assumption EE / prop:ward fixes for T^op. The stress-sign question (R-h versus the source stress), which is the appH status-B G_T = G_A programme. F9 (STRUCTURAL: c = 1 versus Repair II's c = 2/v). Problem B.

## Proposed changes

All three edits are replace-once. Each OLD occurs exactly once in the pinned PRE; the generator asserts this. In the blocks below the text is LF; the generator converts it to CRLF.

### chapters/ch07-massless-tensor.tex (PRE `0f94c11d25654e6c1f33da7a9be830f8cb9f31bb` / 27976 B)

**E1: Strategy, at PRE L41–43.** It replaces the three lines quoted as OLD. The text before them ("…The modular side,") and after them ("\(m_T^2 T_{\mu\nu}\). The geometric side does not. If the…") is kept.

OLD:
```latex
\(\delta\langle T_{\mu\nu}^{\mathrm{op}}\rangle\), is the metric
stress of the quadratic tensor action. If that action contains a
mass term, the modular side contains a piece proportional to
```
NEW:
```latex
\(\delta\langle T_{\mu\nu}^{\mathrm{op}}\rangle\), is the metric
stress of the quadratic tensor action, read through
\(h_{\mu\nu}=cT_{\mu\nu}\) as in Section~\ref{sec:ch7-stress}. If
that action contains a mass term, the modular side contains a piece
proportional to
```

**E2: `sec:ch7-stress` body, at PRE L146–170.** It replaces everything from "The operator \(T_{\mu\nu}^{\mathrm{op}}\) in" through the `\end{equation}` of eq:Top-improved. The section heading and label (L143–144) are kept. The next section (L172 onward) is kept. Both displayed equations, and their labels eq:Top-FP and eq:Top-improved, are kept byte-identical.

OLD: PRE L146–170 verbatim. It is in `edits_r1.txt`, block 2.

NEW:
```latex
The operator \(T_{\mu\nu}^{\mathrm{op}}\) in
Proposition~\ref{prop:ward} is defined by the same rule
as~\eqref{eq:T-def}. For the tensor block that rule has two readings.
Applied to the full Fierz--Pauli action treated as a matter action on
the background metric that defines the diamond, with \(T_{\mu\nu}\)
held fixed, it gives a stress quadratic in \(T_{\mu\nu}\), as for the
tensor stress of Chapter~\ref{ch:conservation}; its first-order
variation about \(T_{\mu\nu}=0\) vanishes. Applied to the block through
the metric perturbation \(h_{\mu\nu}=cT_{\mu\nu}\) of
Section~\ref{sec:ch7-area}, it gives \(2/c\) times the Euler--Lagrange
expression of the full Fierz--Pauli action at vanishing trace, the
left-hand side of~\eqref{eq:FP-eom}. The first-order response
\begin{equation}
  \label{eq:Top-FP}
  \delta\langle T_{\mu\nu}^{\mathrm{op}}\rangle
  =\mathcal{E}_{\mu\nu}[T]-m_T^2 T_{\mu\nu}
   +\partial^\rho\Sigma_{\rho\mu\nu}
\end{equation}
is therefore not a consequence of~\eqref{eq:T-def} for the full
theory. It is a posited form: the Euler--Lagrange expression with unit
coefficient, plus the divergence of a superpotential
\(\Sigma_{\rho\mu\nu}\) that is linear in \(\partial T\), antisymmetric
in \((\rho,\mu)\) and has a symmetric divergence. On traceless
\(T_{\mu\nu}\) that divergence is a constant multiple of
\(\mathcal{E}_{\mu\nu}[T]\) (Section~\ref{sec:status-B}). It is not
confined to the edge \(\mathcal{B}\), where \(\xi^\nu\) vanishes; it
changes the coefficient of \(\mathcal{E}_{\mu\nu}[T]\) relative to that
of \(m_T^2T_{\mu\nu}\). The case \(\Sigma_{\rho\mu\nu}=0\), which the
second reading gives for \(c=2\), is the bulk response
\begin{equation}
  \label{eq:Top-improved}
  \delta\langle T_{\mu\nu}^{\mathrm{op}}\rangle_{\mathrm{bulk}}
  =\mathcal{E}_{\mu\nu}[T]-m_T^2 T_{\mu\nu}.
\end{equation}
```

**Sentences removed, and why:**
- "The following relation holds for that full theory; it is not established here for the NAMCG tensor block." This is the F7 claim, and it is false.
- "To first order about Minkowski spacetime, evaluated on the full-theory constraint surface," The constraint-surface qualifier is not needed. The EL identity holds off-shell at vanishing trace.
- "where Σ … coming from the fact that the canonical and metric stress tensors differ by an improvement." The canonical/metric improvement is a statement about the quadratic stress, not the first-order response.
- "On a diamond the superpotential contributes only at the edge B. That edge contribution is absorbed into the area term …" This is false for the CKV (C6).
- "What remains in the bulk integral is the improved stress".

**Kept downstream unchanged:**
- sec:ch7-substitution L225–229 ("λ depends on the definition of T^op …; eq:Top-improved is the case λ = 1") is accurate as is.
- The Remark ("The rule eq:T-def, applied to the block through h = cT, gives λ = 2/c …; Hypothesis 6 therefore replaces that rule, used for T^op in prop:ward and Section ch7-stress") is now explicitly consistent with the section it cites.
- Exercise 4 and prop:mT-onshell are unchanged.

### chapters/appH-microscopic-proofs.tex (PRE `c1a420e0758fbd852f11d827b71462e728be3045` / 1529435 B)

**E3 (F8): the end of the paragraph "Normalisation of the tensor kinetic term against the area coefficient", PRE L4249** (one physical line). It appends two sentences after the paragraph's last sentence. All existing text is kept.

OLD:
```latex
it equates the coefficient of the quadratic term of the block with the coefficient of the area term.
```
NEW:
```latex
it equates the coefficient of the quadratic term of the block with the coefficient of the area term. Here \(\delta\langle T^{\mathrm{op}}_{\mu\nu}\rangle\) has the sign of the stress that the field equation of the block assigns to its sources, \(\lambda=-2/c\) in the remark that follows Theorem~\ref{thm:mT}. With the sign of Equation~\eqref{eq:T-def}, applied through \(h_{\mu\nu}=cT_{\mu\nu}\), the response is \(-G^{(1)}_{\mu\nu}[h]/(8\pi G_T)\) and the requirement reads \(G_T=-G_A\), which has no solution with \(G_T\) and \(G_A\) both positive.
```

This paragraph has no separate status closer, and none is added. It sits in an existing appH paragraph that is already headed "(conditional; not closure)".

**Labels referenced and verified to exist** (`label_index_r1.out`): prop:ward, eq:T-def, ch:conservation, sec:ch7-area, eq:FP-eom, sec:status-B, sec:ch7-stress, thm:mT. No label is created or removed. The label multiset of each file is unchanged; the generator asserts this.

**Stale passages elsewhere.** None found that this package makes stale. The ch11 L52–58 tensor-stress paragraph is the R-bg object and is consistent.

## Verification scripts

All scripts are in `proposals/272-ch07-Top-FP-full-theory/` and are run from the repo root.

1. **`topfp_check.py [seed]`** checks the mathematics, C1–C6, with controls.
   - Run: `python proposals/272-ch07-Top-FP-full-theory/topfp_check.py 272`, and the same with `777`. Outputs are `topfp_check_seed272.out` and `topfp_check_seed777.out`. Each takes about 1–3 minutes.
   - Expected for both seeds: rc 0; 11 PASS lines, 5 CTRL-FIRED lines, 0 FAIL, 0 CTRL-DEAD; `C5 divergence = (-s5) * E`; `C6 … value=-8*pi*ell**4*kappa/15`; final line `ALL PASS`.
   - Invariants:
     - EL_FP|traceless = E − m²T;
     - the O(ε) metric response is degree-2 in T, with no linear piece;
     - G^(1)[cT] = −(c/2)E;
     - G_T = c²/32π;
     - λ_Tdef = 2/c, with (2/c)E = −G^(1)/(8πG_T);
     - G_T = −G_A under the eq:T-def sign, and +G_A under the source sign;
     - λ = −2/c meets eq:Top-norm iff c² = 32πG_eff, and λ = +2/c never does;
     - ∂Σ = a·E;
     - ∫ξ⁰E₀₀ = −8πκℓ⁴/15 for T_xz = xz.
2. **`make_payload_r1.py`** is the generator; output in `make_payload_r1.out`.
   - Run: `python proposals/272-ch07-Top-FP-full-theory/make_payload_r1.py`
   - Expected:
     - `PRE chapters/ch07-massless-tensor.tex 0f94c11d25654e6c1f33da7a9be830f8cb9f31bb 27976 B`
     - `PRE chapters/appH-microscopic-proofs.tex c1a420e0758fbd852f11d827b71462e728be3045 1529435 B`
     - E1, E2 and E3 each show `OLD count in PRE: 1`, `payload guards: CLEAN` and `extra guards: CLEAN`.
     - 66 CTRL-FIRED and 0 CTRL-DEAD. These include the kit controls (bare-lf, bare-cr, non-ascii, escape-tail, double-backslash-cmd, orphan-name, inline-split, process-language, closure-claim, label, cite, balance, long-inline, …) and the extra controls (html-entity, backslash-survival, label-multiset) for each edit.
     - `POST chapters/ch07-massless-tensor.tex 6ee545b259c9ee4f52b0e88ed79db082a230bb30 28697 B (delta +721)`
     - `POST chapters/appH-microscopic-proofs.tex d2fbd4d11c1d4ac2e3ab37a8712962321f6ec3ff 1529886 B (delta +451)`
     - Each POST is CRLF-only, has no BOM, and has unchanged labels. Edit locations: E1 at PRE line 41, E2 at 146, E3 at 4249. Final line `GENERATOR OK`.
   - Spliced files: `ch07-massless-tensor-spliced-r1.tex` and `appH-microscopic-proofs-spliced-r1.tex`.
   - **Byte accounting:**
     - ch07 +721 = (270 − 192) + (1863 − 1220) = 78 + 643;
     - appH +451 = 551 − 100.
3. **`indep_post_r1.py`** computes POST independently: its own line-marker parser, index-slicing splice, and reverse application.
   - Run: `python proposals/272-ch07-Top-FP-full-theory/indep_post_r1.py`
   - Expected: both files show `equal-to-generator=True reverse-to-PRE=True`, with sha1 values 6ee545b2… / 28697 B and d2fbd4d1… / 1529886 B.
4. **Kit selftest.** `python scripts/payload_kit.py selftest` gives `SELFTEST PASS (23 positive controls fired; …)`.
5. **Compile certificate** (`cert_r1.out`).
   - Run: `python scripts/payload_kit.py cert <scratch-outside-repo> chapters/ch07-massless-tensor.tex=proposals/272-ch07-Top-FP-full-theory/ch07-massless-tensor-spliced-r1.tex chapters/appH-microscopic-proofs.tex=proposals/272-ch07-Top-FP-full-theory/appH-microscopic-proofs-spliced-r1.tex --probe "For the tensor block that rule has two readings" --probe "is therefore not a consequence of" --probe "which has no solution with" --probe "as in Section"`
   - Result:
     - rc [0,0,0,0];
     - 0 undefined citations, 0 undefined references, 0 multiply defined;
     - bibtex 0 warnings;
     - Overfull hbox: 0 total (0 above 2pt);
     - 627 pages, 4434359 B;
     - each of the 4 probes found once;
     - throwaway `git diff --check` rc 0, and the trailing-space control FIRED;
     - scratch trees removed;
     - `CERT PASS`.

## Decisions Taken

1. **Keep eq:Top-FP and eq:Top-improved, and re-describe them as posited forms, rather than delete them.**
   - Why: deleting them would leave appH L4457 and L4468 and ch07 L229 dangling, and the rules forbid removing equations to simplify exposition.
   - Rejected: removing the Σ term from eq:Top-FP. That would make appH L4457 and L4468 refer to a superpotential that no longer exists.
2. **State both readings of eq:T-def explicitly, rather than choose one.**
   - Why: the Remark (R-h, λ = 2/c), ch11 (R-bg, quadratic) and prop:mT-onshell (any λ, including 0) already use both. Naming both makes the chapter internally consistent without changing any hypothesis.
   - The choice favours the infrared derivation: prop:mT-onshell covers both readings, so the on-shell route to m_T = 0 needs no reading choice.
3. **Bundle F8.** It is the same derivation, R5 (the λ = ±2/c sign dichotomy, C3/C4). The edit is one appended pair of sentences in a paragraph the orchestrator named.
4. **Replace the "absorbed into the area term" sentences as well.** They sit in the same replaced block and are false for the CKV (C6). Leaving them would keep a false claim inside the corrected text.

## Milestone assessment

M3 (correction of a materially false claim in integrated critical-path text: ch07 `sec:ch7-stress`, which feeds thm:mT and Problem B). It is not a breakthrough. No critical-path step is derived, and no label changes.

## Status-label recommendation

The current critical-path set, from ch17 and appH, is A, B, C, D1, E, F, G-derived and N. The affected context is Problem B: OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. I recommend no change. thm:mT's listing at ch17 L34–35 is unchanged.

## Author decision needed

None.

## Remaining open step

This package does not touch the following:
- Which reading (if either) Assumption EE / prop:ward fixes for T^op, and whether the stress entering eq:first-law is the source stress. This is the appH status-B G_T = G_A programme; λ = −2/c would need c² = 32πG_eff.
- F9 (STRUCTURAL: c = 1 in eq:h-is-T versus Repair II c = 2/v, and the dimensional inconsistency of eq:h-is-T); this goes to fundamentality or the author.
- The F10 tier audit (appJ L28–30, ch16 L41–42, ch01 L58–61, ch05 L347–349, and "Chapter~7" hard-coded at ch06 L504).
- Ledger ## 267 R2–R8.
- The parity-odd part of the superpotential classification, which is not re-checked here.

**Routed:** none new beyond the above. F8 is closed by E3 if accepted.

## Special instructions for the gatekeeper

- Do not read E2 as deriving eq:Top-FP or eq:Top-norm. It records that eq:Top-FP is posited, and that eq:T-def gives λ = 0 (R-bg) or λ = 2/c (R-h).
- **Re-check the EL identity C1 at an off-default seed.** This is where the trace terms of the full FP action matter. The traceful control must fire.
- **Re-check C2's premise:** T_μν is held fixed with lower indices under the metric variation. Holding T^μν fixed instead also gives degree-2 homogeneity, so the conclusion λ = 0 does not depend on that choice.
- **The E2 sentence "It is not confined to the edge B, where ξ^ν vanishes"** relies on the CKV of eq:xi-RNC vanishing on the edge and on C6. It does not contradict appH L4457, which concerns a Killing boost generator.
- **E3 cites "the remark that follows Theorem~\ref{thm:mT}"**, which has no label, and uses λ and c from ch07. Judge whether that is sufficient. Adding a remark label would be a ch07 change I avoided.
- **Integration:** two files, atomic.
  - PRE pins: ch07 0f94c11d… / 27976 B; appH c1a420e0… / 1529435 B.
  - appH is shared with chain 3 (proposals 270 and 271). If either has moved appH, re-verify the E3 OLD count (it must be 1) against the live tree before splicing.
  - Then run the full `scripts/build_check.py`.
