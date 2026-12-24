VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/1

## Verdict
The central derivation is correct and I re-derived it independently. Within its stated hypotheses `prop:mT-onshell` is non-vacuous and non-circular. One sentence in the scoping paragraph claims more than is shown: it treats the proof's variation class as if it were the state-variation class of Assumption EE, which is the open STRUCTURAL question. Two minor wording defects also need fixing before integration.

## Source reading
**Coverage: digest + targeted reads, with ch07 read in full. This is not a new literal full scan.**

- **Digest.** `make_digest.py --check` printed DIGEST CURRENT. On this permanently dirty tree that check proves nothing, so I re-hashed every `chapters/*.tex` against `scratch/gk267/manifest-sha1.txt`. 27 files are unchanged. Three differ:
  - appB `0ad481d1d81b5f1c42b09a370c33728f50986423` / 8887 B (item 267, ledger L9372);
  - ch06 `d56f4bf75de4cf42c4ac94b77ee205cf2f5f679d` / 23022 B;
  - ch07 `e7f71f3156641e3b8f7573992653303fc8915962` / 23116 B (items 267/268, ledger L9396).
- **Correction to the dispatch note.** appB also differs from the ordinal-182 manifest, not only ch06/ch07. The appB change is item 267's single edit. This payload does not rely on appB, and I did not re-read it.
- **Read in full:**
  - ch07 live (all 528 lines, the item-268 POST);
  - ch06 L60–459 (ass:EE, eq:vol-exp, eq:HD-boost, eq:first-law, eq:ball-moment, the δA|_V display, eq:first-law-zero, def:allowed, sec:ch6-does-not, prop:ward/eq:ward) and L495–513 (the bridge);
  - ch17 L19–45 and L115–140;
  - appH L2195–2216 (Problem B head) and L2278–2305 (the lem:arbitrary use site);
  - every `thm:mT` / `lem:arbitrary` / `eq:Top-norm` use site found by grep across chapters.
- **Unreadable files:** none.
- **3(c) assessment: not triggered.** The package adds a new proposition with its own hypotheses and a scoping paragraph. It does not change def:allowed, prop:ward, thm:mT, ass:EE or any status, scope or definition passage. I confirmed this from the diff: it is 87 inserted lines and 0 deleted. Its closing sentence ("Problem B … remains open") repeats the existing status without changing it. The next 3(a) rotation is at ordinal 187.

## Claim under review
- **The claim.** Assume Hypotheses 1–3 and 5 of thm:mT and eq:deltaA-G with c ≠ 0, without eq:Top-norm. Let the stress response be λ(E − m²T) mod η for any λ. Let one allowed tensor variation solve eq:FP-eom (or its traceless projection) near p, with T(p) ≠ 0, and satisfy eq:ward on the small diamonds at p, up to O(ℓ⁶) and an axis-independent term. Then m_T² = 0. A witness, a cut-off transverse-traceless plane wave, exists for every real m_T².
- **Context target.** Problem B, quoted verbatim from appH L2201–2204: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived." ch17 L124 reads "*CRITICAL PATH; OPEN.*" The two sources agree.
- **thm:mT** has no ledger label. It is listed at ch17 L34–35 as "closed as arguments from named hypotheses".
- **Critical-path set** per ch17 / app:status: A, B, C, D1, E, F, G-derived, N. Unchanged.

## Checks performed
- **Reproduction pack.** I ran `onshell_check.py` with the default seed, 777123, and an off-default 4242 that I chose. Each gives 46 PASS, 8 CTRL-FIRED, 0 FAIL, 0 DEAD, 2 INFO and ends with ALL PASS. dim TT = 5 for timelike, spacelike and null k. The ω_{m[ab]} equivariant dimension is 2 for both k types. These match the pack.
- **Independent re-derivation** (`C:/Users/redgi/AppData/Local/Temp/claude/s/392331639496/scratchpad/gk269/chk2.py`; a different method from the pack, using nullspace polarisations at new random rational momenta):
  - E[ε cos k·x] = −k² T and ∂·T = 0 for 2 timelike, 2 spacelike and 2 null k, which covers m² > 0, m² < 0 and m² = 0;
  - for a generic traceless polynomial T, tr E = 2∂∂T. So on the traceless-projection shell, E − m²T = (tr E/4)η, and the response is pure trace for every λ;
  - the ball moment of an η-term is exactly −4πκℓ⁴/15 · f(p), so X_uu = −f and the term is axis-independent.
- **Checked by hand:**
  - A quadratic form that is constant on the unit hyperboloid equals aη: Q + aη vanishes on the open timelike cone by homogeneity, so it vanishes identically. (The sympy confirmation of this step was left in the background.)
  - Taking the trace of m²T(p) = bη with T traceless gives b = 0. With T(p) ≠ 0 this forces m² = 0, with no sign assumption on m², so the tachyonic case is included.
  - Scalar and vector sources: I enumerated the invariant tensors (k, η, ε^{abcd}) myself rather than using the pack's Schur check. Any pseudotensor contraction either meets symmetric T indices or two k's and vanishes. Every other source factors through k^a T_{aρ}. So the claim "sources … only through ∂^μT_{μν}" holds for local Lorentz-covariant bilinear couplings.
  - The ω case cannot be excluded this way; the pack's dim = 2 is consistent with that.
- **Locality and cut-off tails.**
  - eq:ball-moment and the δA|_V display are integrals over Σ∩D. Their O(ℓ⁶) remainders involve derivatives of the variation only at points inside D.
  - eq:HD-boost/eq:first-law are written as integrals over D plus H_area on 𝓑. Physically, S_D depends only on ρ_D.
  - For each axis u, a small enough ℓ puts D inside N, and the argument takes ℓ → 0 one axis pair at a time. The tails of χ therefore never enter.
  - The proposition assumes eq:ward for the witness directly rather than deriving it from prop:ward, so the question "is prop:ward's T^op the same object" is settled by hypothesis H6′. That hypothesis is stated in the proposition.
- **Is the witness allowed?** χT⁰ is smooth, compactly supported, traceless and symmetric, so lem:arbitrary as written admits it, and it satisfies def:allowed (1)–(3) by that lemma. Requiring the variation to be on-shell is an extra condition that the proposition states. It is explicitly not part of def:allowed, so no core definition is changed.
- **Non-circularity.**
  - At m = 0 a TT wave has E = 0, the response is pure trace, and δA|_V = O(ℓ⁶), so the hypotheses on the variation are satisfiable.
  - At m ≠ 0 they are unsatisfiable.
  - m_T does not appear in the hypotheses.
  - **H6′ is load-bearing.** The response must be proportional to the block's own field-equation operator. A response λ₁E − λ₂m²T with λ₁ ≠ λ₂ would bring the posit back. H6′ is exactly the form already written in sec:ch7-substitution, so it adds no new input.
- **Mechanics.**
  - Generator: rc 0, output byte-identical to `make_payload_r1.out`, 48 local+kit CTRL-FIRED, 0 DEAD. The guards pass: html-entity CLEAN, escape-survival OK, backslash-survival control FIRED.
  - `payload_kit.py selftest`: SELFTEST PASS, with 23 controls.
  - `indep_post_r1.py`: matches the spliced file.
  - **My own string-level POST** from PRE `e7f71f3156641e3b8f7573992653303fc8915962` / 23116 B is `b74026f4e76adc3c909212b87cb475700e9e82fe` / 27907 B. It equals `ch07-massless-tensor-spliced-r1.tex`, has no non-ASCII bytes, no BOM and no bare LF or CR.
  - The payload `.tex` is byte-identical to the proposal's LaTeX block.
  - Anchor `\section{Two transverse-traceless polarizations}` occurs once (PRE L382). The P2 OLD string occurs once (L48).
- **Certificate.** I ran it out of repo in my scratchpad: rc [0,0,0,0]; 0 undefined, 0 multiply-defined; bibtex 0; Overfull 0 (max 0.000pt); 627 pages; all 4 probes = 1; git diff --check control FIRED; CERT PASS.
- **Labels.** `prop:mT-onshell` is absent from every chapter before the splice and defined once after it. proposition shares the theorem counter (namcg-book7.tex L46), and every renumbered reference goes through `\ref`.
- **Citations.** None are new, so citecheck does not apply.
- **Problem N / Chapter 9 lead.** It is absent from the payload, as required.

## Findings
1. **Severity: major.**
   - **Location:** P1 scoping paragraph, "For a block whose dynamics … are those that a variation of the state produces near the diamond".
   - **Finding:** The sentence goes further than the Ehrenfest argument supports.
   - **Reason:**
     - Ehrenfest shows only one direction: one-point functions of state variations solve the linear equation, so state variations fall inside the on-shell class.
     - "The variations used here are those that a variation of the state produces" reads as an identification of the two classes. It also suggests the proof's witness is realised by a state variation in ass:EE's class ("preserve the local vacuum character"). Neither is shown. Whether that holds is exactly the STRUCTURAL question routed in R6.
     - "Away from sources" is undefined in ch07.
   - **Required action:** Use the corrected snippet below.
2. **Severity: minor.**
   - **Location:** P1 proof ("these ε form a five-dimensional space") together with the scoping paragraph ("uses neither … nor the five-polarization count").
   - **Finding:** The proof states a five-dimensional polarization space, and then the paragraph says the proof does not use "the five-polarization count". ch07 L116 and L123–124 use that phrase for the propagating-dof count of Fierz–Pauli, which is a different object. A reader will see a contradiction.
   - **Required action:** Replace the dimension clause with a bare existence statement (snippet below).
3. **Severity: minor.**
   - **Location:** P1 scoping paragraph, "For \(m_T=0\) the hypotheses are satisfied by a transverse traceless variation".
   - **Finding:** Hypotheses 1–3 and 5 are not properties of a variation. Only the conditions placed on the variation, including eq:ward, are what a TT wave meets.
   - **Required action:** Use the snippet below.
4. **Severity: note (no action).**
   - **Location:** Dispatch coverage statement.
   - **Finding:** appB also differs from the ordinal-182 manifest (item 267). It is not relied on here.

**Specific scrutiny items with no finding:**
- **Tiering of ω and D1.** The text says "excluded only by the gauge fixing in the proof of Lemma~\ref{lem:arbitrary}", which is honest. The D1 dependence correctly stays in the proposal and frontier rather than the manuscript.
- **No contradiction with existing text.** Checked against:
  - the Strategy, which stays true and gets the P2 pointer;
  - the Remark: "λ = 2/c, for which the two terms add" and "compatibility statement" both remain true;
  - Exercise 4 and Exercise 5;
  - the ch06 bridge, which is conditional on the cancellation;
  - ch17 L34–35, ch17 L124 and appH B.
- **No implied progress on B or EE.** The final sentence explicitly disclaims EE applicability, the non-conformal O(ℓ⁶) first law, and B.

## Scope of what is established
- **Proved (DERIVED algebra and geometry):**
  - on solutions of eq:FP-eom or its traceless projection, the λ(E − m²T) response is pure trace for every λ;
  - eq:ward at p then forces E(p) ∝ η, hence m_T²T(p) = 0;
  - a witness exists for every real m_T²;
  - scalar and vector blocks are not sourced by a transverse T under local covariant bilinear couplings.
- **Conditional (PROGRAMME-CONDITIONAL):** prop:mT-onshell as a whole. It rests on H1–3, H5, eq:deltaA-G (whose G_eff identification is still conditional on Problem F), H6′ (the response is proportional to the field-equation operator), and H4′ (eq:ward with an O(ℓ⁶) remainder for one on-shell variation). H4′ is weaker than Hypothesis 4, because the witness is allowed. In content it is the source-free linearized Einstein equation for h = cT. eq:Top-norm is traded for H4′'s on-shell restriction; it is not derived away.
- **Still OPEN:** Problem B (no label change), Assumption EE, the non-conformal O(ℓ⁶) first law, ω decoupling (D1), and whether ass:EE's variation class is the on-shell class.
- **Milestone: none; no BREAKTHROUGH.** The result removes a posit from a conditional theorem only by restricting the hypothesis class with a state condition that is not derived. No critical-path step is derived.
- **Routed follow-ups, ranked:**
  1. **STRUCTURAL (fundamentality agent):** the state-variation / on-shell reading of ass:EE, def:allowed and prop:ward. This is the only route by which thm:mT itself can drop eq:Top-norm. Related observation: since the witness is allowed, thm:mT's Hypothesis 4 already implies H4′ for any λ, so the posit is logically redundant there. That redundancy is vacuous, though, because Hypothesis 4 with λ ≠ −c/16πG_eff is unsatisfiable over the off-shell class (item 268).
  2. **D1-gated:** show that the 2-dimensional TT→ω_{m[ab]} coupling space vanishes after gauge fixing, or that ω is an auxiliary locked to the frame.
  3. **Problem N / Chapter 9 lead (R8):** exclusion of every massive TT pole on-shell. It holds only while eq:first-law carries the area term alone, so the next step is to add higher-curvature entropy terms. It stays out of the manuscript until then.
  4. **Upstream, unchanged:** Problem B and the non-conformal first law.

## Recommended disposition
Revise. A round-2 submission with the three snippet edits below should be acceptable. It must:
- regenerate P1 through a new-filename generator (`make_payload_r2.py`);
- recompute POST independently;
- re-run the certificate (Overfull > 2pt must remain 0) and the guards with controls;
- leave P2 unchanged.

No integration until a gatekeeper ACCEPT on the r2 bytes. At integration: ch07 only; PRE must still be `e7f71f3156641e3b8f7573992653303fc8915962` / 23116 B; then run the full build_check.

## Corrected snippet
No extra assumptions are introduced.

**(F1)** Replace:
```latex
For a block whose dynamics near the diamond
is the quadratic action~\eqref{eq:FP}, expectation values of the block
in a state solve the traceless projection of~\eqref{eq:FP-eom} away
from sources, so the variations used here are those that a variation
of the state produces near the diamond; Definition~\ref{def:allowed}
does not impose this restriction.
```
with:
```latex
If the dynamics of the block near the diamond is the quadratic
action~\eqref{eq:FP}, expectation values of the block in a state solve
the traceless projection of~\eqref{eq:FP-eom} there, so first-order
variations of the state give variations of the kind used here;
Definition~\ref{def:allowed} does not impose this restriction.
```

**(F2)** Replace:
```latex
  \(k^\mu\epsilon_{\mu\nu}=0\); for each such \(k^\mu\) these
  \(\epsilon_{\mu\nu}\) form a five-dimensional space. Then
```
with:
```latex
  \(k^\mu\epsilon_{\mu\nu}=0\); after a rotation \(k^\mu\) lies in the
  \((t,z)\)-plane, and \(\epsilon_{12}=\epsilon_{21}=1\), all other
  components zero, is such a tensor. Then
```

**(F3)** Replace:
```latex
enters. For \(m_T=0\) the hypotheses are satisfied by a transverse
traceless variation, for which \(\mathcal{E}_{\mu\nu}[T]=0\) near \(p\);
for \(m_T\neq0\) no variation satisfies them.
```
with:
```latex
enters. For \(m_T=0\) a transverse traceless variation, for which
\(\mathcal{E}_{\mu\nu}[T]=0\) near \(p\), meets the conditions placed
on the variation, \eqref{eq:ward} included; for \(m_T\neq0\) no
variation meets them.
```

Relevant files:
- `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/269-thm-mT-on-shell/proposal-r1.md`
- `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/269-thm-mT-on-shell/payload_prop_r1.tex`
- `C:/Users/redgi/Projects/namcg-lab@gpu/chapters/ch07-massless-tensor.tex`
- `C:/Users/redgi/AppData/Local/Temp/claude/s/392331639496/scratchpad/gk269/chk2.py`

---

Addendum to the round-1 review of item 269: the verdict and first line are unchanged.

The background sympy confirmation of the hyperboloid step in `chk2.py` hit its 400 s cap without finishing. That run solved for a quadratic form with square-root unit timelike axes and never completed. Everything it printed earlier is unaffected:
- the six on-shell plane-wave checks;
- tr E = 2∂∂T;
- the ball-moment value −4πκℓ⁴/15·f(p).

So in "Checks performed", read the claim that a quadratic form constant on the unit hyperboloid equals aη as checked by hand only, not by sympy.

The step does not depend on that run. It is elementary: Q + aη vanishes on the open timelike cone by homogeneity, so it vanishes identically. The proposal's own script E also confirms it, with an exact rank-1 kernel over 11 axes in all three seeds I ran.
