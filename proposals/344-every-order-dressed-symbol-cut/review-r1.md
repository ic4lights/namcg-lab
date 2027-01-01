All verification is complete. Here is the review.

VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: RESEARCHER-DECISION | PROGRESS: first | OPEN: 0/1

## Verdict

The mathematics is sound and independently reproduced (including, exactly, the two diagnostic numbers the proposal quotes), the payload is correct, self-contained, margin-compliant and makes no overclaim, but the proposal misstates the D2 end-to-end coverage in five places — including in the normative reproduction pack — and that record must be corrected before the package is closed.

## Source reading

**Digest + targeted reads. NOT a full scan.** Disclosures:

- `python scripts/make_digest.py --check` printed **`DIGEST STALE (head changed)`**, not `DIGEST CURRENT` as the dispatch stated. The digest head pointer is `e91ea18`; the actual `HEAD` is `a3ed08d`. The staleness is in the pointer, not the content: `git status --porcelain chapters/ bib/` is **empty**, the digest's appH TOC entries (L3843, L3884, L3924, L3927) are present, and the live appH byte-for-byte matches the generator's PRE pin (sha1 `a6488e6fc6a06fc63c1ee5874bcf66b7e50eee2d`, 1,841,813 B, 11,243 CRLF, 0 bare LF, 0 bare CR). Per the standing note that `--check` is vacuous on this tree, I re-hashed the pin myself rather than relying on it.
- Files read in full: `proposals/344-every-order-dressed-symbol-cut/proposal-r1.md` (50,963 B, sha1 `8046623a…` — matches the dispatch), `payload_src_344_r1.tex`, `make_payload_344_r1.py`, `verify_344_r1.py` (working tree, 44,654 B — **not** HEAD's 43,100 B pre-fix version), `output_verify_344_r1.txt`, `output_payload_344_r1.txt`, `output_cert_344_r1.txt`, `reports/import-review-every-order-cut-20261231.md`, `reports/imported-draft-every-order-cut-20261231.md` (UNTRUSTED), `MILESTONE.md`.
- Targeted reads of `chapters/appH-microscopic-proofs.tex`: L1–26, L975–988, L1079–1126, L1879–1933, L2283, L2637, L3557–3616, L3660–3729, L3782–3842, L3843–3884, L3886–3925, L3924–3932. `chapters/ch17-agenda.tex` L703–730. `reports/ledger.md` L11086–11099, L11169–11200.
- Unreadable files: none.
- **Protocol 3(c) ruling requested.** The payload *adds* a scope paragraph and a formal caveat. I judge 3(c) not engaged (no existing definition, assumption, scope statement or status passage is changed; no `\label`; Problem A's labels are restated verbatim; not a `STRUCTURAL` package). The orchestrator should confirm; if a full scan is required before integration, **it is not discharged by this review**. The protocol-3(a) literal full-scan debt recorded as UNDISCHARGED at ordinal 238 (ledger L11169–11189) also stands.
- **My independent verification code lives outside the repository**, at `C:/Users/redgi/AppData/Local/Temp/gk344chk/`: `gk344_a.py`→`a_out.txt`, `gk344_b.py`→`b_out.txt`, `gk344_c.py`→`c_out.txt` (superseded, incomplete), `gk344_d.py`→`d3_out.txt`, `gk344_f.py`→`f_out.txt`. All run with `python -u -I`. Nothing was written inside the repository.

## Claim under review

**Claim.** In the constant-θ₀ Darboux-class Presentation-A lift, with `X^μ = x^μ + εθ₀^{μα}A_α`, `E = exp_⋆(iεG)`, `σ^μ = E^{-1}⋆X^μ⋆E = y^μ + Σ_{n≥1}ε^n s_n^μ`:

1. `s_n^μ = (𝒟^{n−1}/n!)(n(θ₀A)^μ − w^μ)`, `n≥1`, `𝒟g = i[g,G]_⋆`, `w^μ = (θ₀∂G)^μ`; specializations `s₁ = v₁ = θ₀b`, `s₂ = v₂ = h`, `s₃ = (1/6)𝒟²(3θ₀A − w)`.
2. `V_m = (m+1)s_{m+1} − Σ_{k=1}^m (D_ys_k)V_{m−k}`, `V₀ = v₁`, `V₁ = 2v₂ − (v₁·∇)v₁`.
3. `d/dε Q[F] = Q[∂_εF − div(FV_ε)]`.
4. `Z₁ = −fV_ε`, `Z_{k+1} = ∂_εZ_k − (div Z_k)V_ε`, `F^{(k)} = div Z_k` for `k≥1`, and `[ε^k]I = (1/k!)∮_{∂R}Z_k(0,y)·n dσ`.
5. Correspondences: `k=1` reproduces item (ii); `(1/2!)Z₂(0) = W`, `c₂ = div W`; `θ₀^{αβ}∂_α∂_βs_n^μ = 0` for every `n`; the `ε²` split for background-dependent `f_ε`, valid only at order `ε²`.

All stated as **formal power series identities**, with no existence, convergence or self-adjointness claim.

**Original target** (`chapters/ch17-agenda.tex` L721–723, `\label{sec:ch17-done}` at L711): "Problem~A: Assumption~\ref{ass:dictionary} is derived, or the chains of the other items are re-derived without invoking it. Renaming the same map does not meet this item."

**Problem A status, quoted verbatim from the problem-ledger appendix** (`chapters/appH-microscopic-proofs.tex` L15–17, `\paragraph{Ledger label.}` under `\label{sec:status-A}`):

> "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."

with the target recorded at L17–24 as "Assumption~\ref{ass:dictionary} derived, or the chains of the other critical-path problems re-derived without invoking it. Neither is achieved; the general matrix-to-modular map, a sub-problem of the second for the chains that use the algebra of Definition~\ref{def:rhoD}, remains unproved."

`Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.` — **unchanged by this package**, which restates rather than changes it (payload L99–101). Ch17 L713–718 confirms the label requires *no remaining assumed premise*; the payload explicitly says "Assumption~\ref{ass:dictionary} is not derived" (L98). No closure.

## Checks performed

**Reproduction pack (re-run, not trusted).** `python -I proposals/344-…/verify_344_r1.py` → **86 PASS / 0 FAIL**, `ALL CHECKS PASS (86 checks)`, `EXIT 0` (6m45s); output byte-identical to the persisted `output_verify_344_r1.txt` except my appended exit line. Teeth fire in both directions: A4t1–3, B2t, C1t, C2t, D3t, D4t, D5t, E1t, F3t all produce variant failures; G1a (circle **and** disc dual tooth), G1b, G1c, G2, G3 are helper teeth. Off-default coverage confirmed live: the 4D witness carries `θ₀[0,3]=θ₀[1,2]=1` and is exercised by A1–A4, B1/B2/B2t, C1, D1, F1/F2, F3/F3t.

**Shared tooling.** `python scripts/payload_kit.py selftest` → `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`. Generator re-run byte-identical to `output_payload_344_r1.txt`: pin OK, **22 CTRL-FIRED / 0 CTRL-DEAD**, escape-survival OK, guards CLEAN, reproduces `appH-spliced-344-r1.tex` byte-for-byte (sha1 `59d37665009ce39fa9daafb7b6e82afa327491d5`, 1,847,829 B). `payload_kit.py cert` re-run byte-identical to `output_cert_344_r1.txt`: `rc=[0,0,0,0]`, 0 undefined citations, 0 undefined references, 0 multiply defined, bibtex warnings 0, **722 pages**, probes 2/1/1, `git diff --check rc=0`, negative control `rc=2 → FIRED`, `CERT PASS`. No DEAD control, no `CERT FAIL`, no hash mismatch.

**Splice and byte accounting (recomputed independently).** `POST == PRE[:i] + payload + PRE[i:]` is `True`; 1,841,813 + 6,016 = 1,847,829 ✓. The two-line anchor `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:` occurs **exactly once** in the live PRE (L3927–3928), preceded by a CRLF blank line (L3926); the bare stem occurs 9×, so the two-line form is mandatory as recorded. Payload occupies POST L3927–4028; the anchor moves to POST L4029. Backslash count 377 == 377 (escape survival); no triple CRLF; PRE is pure CRLF (11,243; 0 bare LF; 0 bare CR). All six folder files match their claimed sha1 and byte counts exactly.

**Right margin, against the recorded baseline.** The certificate reports `Overfull hbox: total 1, > 2.0pt 0, max 0.245pt`. Ledger L11179 records the baseline as "overfull hbox total 1 / max 0.25pt / none above the 2pt threshold (the single pre-existing box; the 342 baseline and the 343 certificate report the identical figure)". **The candidate introduces zero new boxes.** Pages 722 vs the 720-page baseline (+2 for 102 payload lines).

**Independent re-derivation (mine, not the pack's).** Parts A+B: 40 checks, 0 failures. I wrote my own Moyal product two ways (bivariate exponential with the truncation cap at `min(cap, deg f, deg g)`, and an independent tuple sum) and they agree; then I computed **`E^{-1}⋆X⋆E` directly** and compared to the closed form `s_n` — a *third* route beyond the pack's nested expansion (A4a) and intertwining recursion (A4b) — on all four witnesses (2D-C, 2D-Q, 3D, 4D off-default) for `n≤4` (2D) / `n≤3` (3D, 4D). Also confirmed: `σ|_{ε⁰}=y`; `n=1 → v₁=θ₀b`; `n=2 → h` (appH L3716); `n=3 → (1/6)𝒟²(3θ₀A−w)`; the 343 identity `θ₀^{ab}∂_a∂_b s_n^μ = 0`; the transport recursion against my own Neumann inverse (`m≤3` 2D, `m≤2` 4D); `V₀=v₁`, `V₁=2h−(v₁·∇)v₁`; the defining equation coefficient-wise. Teeth `(2θ₀A+w)`, `𝒟y=+w`, `2h+(v·∇)v` all fire. *Note:* my first attempt failed because I froze `nmax=4` in the star product — inexact when both factors have degree ≥5 (`E₄=G^{⋆4}` has degree 12). Fixed by the degree cap; this also confirms the pack's `moyal` is exact on its witnesses.

Part C: inverse-map residual `σ(G_ε)=z mod ε⁴` by my own substitution solve; `u₁=−v₁`, `u₂=(v₁·∇)v₁−v₂` (appH L3853–3854). The remaining exact-polar checks were superseded by part D and are not relied on.

Part D, **exact arithmetic** (no quadrature error at all): I replaced numerical quadrature with monomial Beta-function integration and validated the formulas against sympy's own integrators for all `a,b ∈ 0..5` (108 comparisons, 0 mismatches) plus divergence-theorem spot checks. **13/13 PASS on W2C and again 13/13 on W2Q** (`GKD_EXIT=0`, `GKF_EXIT=0`): induction `F^{(k)}=div Z_k` k=1..3; route B step (a) `∂_εG_ε=−V_ε∘G_ε` and step (b) Jacobi, both mod ε²; end-to-end extraction **exactly zero** at k=1,2,3 on **both disc and square**; `(1/2!)Z₂(0)==W` term by term; `c₂=div W₃₄₂` pointwise; `∮Z₁(0)·n == −∮μ(v₁·n)` (item (ii)); the `ε²` split exact; and four teeth firing (the `(j+1)`-dropping tooth at k=3 but invisible at k=1,2; the fixed-f tooth; the `+∮f₁(v₁·n)` variant).

**The two numbers the proposal quotes are reproduced exactly.** On the pack's own W2Q witness / disc, with exact monomial integration, the Reynolds oracle residual `∮Z_k(0)·n − k![ε^k]I` is `0, 0, 0` post-fix for k=1,2,3 and **`0, 0, −67π/8`** with the `(j+1)` factor dropped — matching proposal L223–224 ("at k=3 this failed by −67π/8 on the W2Q/disc witness") exactly, and matching its claim that k=1,2 pass either way. The internal relation oracle = −6×(extraction difference) also holds exactly (−6 × 67π/48 = −67π/8). The fixed-f tooth on W2C gives **−5π/16**, matching proposal L223/L615 exactly. I retract no finding here; these were the proposal's two falsifiable numbers and both survive.

**Anchors, labels, notation.** All four descriptive paragraph references in the payload resolve to live appH titles: "second-order cut of the Darboux-class lift" → L3843; "second-order dressed derivative, induced density and centre" → L3886; "second-order symbol remainder" → L3702; "operator identity of the dressed coordinate" → L3782. `def:rhoD`, `ass:dictionary`, `sec:ch17-done` confirmed live (cert: 0 undefined references; direct read). No `\label` and no `\cite` added. The `W_k → Z_k` renaming is necessary and correct: `W_k=e^{ik·X/2}` is the Weyl operator at appH L2637 and ch06 L157. No collision for bare `W` (342's own `W=` at L3858), for `Z_k` (vs `\mathsf Z` and `\mathcal Z`), or for `\mathcal D` — which the proposal correctly records at L127–128 as "new notation introduced in place"; appH already uses subscripted `\mathcal D_n` (L975–988, L1126) and `\mathcal D_0` (L1879–1933) for unrelated objects, and since the payload's is always applied or iterated (`𝒟g`, `𝒟^k`, `𝒟^{n−1}`) there is no ambiguity in context.

**Payload hygiene (re-verified).** 0 `\label`, 0 `\cite`, 2 `\ref`, 9 `\[`/9 `\]`, 61 `\(`/61 `\)` with 0 unbalanced lines, max inline body 78 B, 0 process-language tokens, 0 closure words, ASCII-only, no trailing whitespace, ends `PROGRAMME CONDITIONAL.\r\n\r\n`. All five import-review corrections 1–6 implemented as stated. Corrections 12–15 present and correct: "orbit" occurs **0** times; L30 "on polynomial symbols each \(s_n\) is a finite polynomial that retains all Moyal terms" (matching appH L3834–3835); "for \(k\ge1\)" at L57 and `k\ge1` at L61; "commuting tuple \(J^Y\)" at L92 (matching appH L2283). Draft section 3 / eqs. (4)–(5) are **not** re-recorded: the payload contains no `\tfrac12` and does not restate appH L3858's `W` or L3869–3871's `B₂`; it names both by reference. Premise restated at L3–7.

**Status/closure audit.** The payload changes no status, priority or completion classification. Its closer (L99–101) is the corpus's standard scoped closer; appH L3883–3884 (342) and L3923–3925 (343) carry the same form, so the payload will be the *third* consecutive paragraph in this sequence with that closer — conventional, not a defect. Its scope paragraph (L95–98) mirrors 342's (L3879–3883) and is strictly more precise about the order-ε³ symbol.

**Not verified.** The historical pre-fix transcript values other than the two reproduced above. `reports/imported-draft-every-order-cut-20261231.md` is UNTRUSTED and was used only as source material, never as evidence. No literature was consulted (the package cites none, correctly).

## Findings

**Finding 1 — major. D2 end-to-end coverage is misstated as "four witnesses × two regions" in five places; the pack runs it on two 2D witnesses only.**

- *Location.* `proposal-r1.md` L184, L197, L226, L428–429, L609–611.
- *Finding.* The proposal states five times that the end-to-end extraction check D2 covers four witnesses × two regions. `verify_344_r1.py` L789–796 reads `for wit in (W2C, W2Q): for region in ("disc", "square"):`, and `output_verify_344_r1.txt` L59–66 contains exactly 8 D2/D2r lines tagged `2D-C cubic` and `2D-Q quadratic`. W3 and W4 receive D1 (induction) only.
- *Reason.* This is not a harmless slip. L427–429 is the **normative instruction to the gatekeeper** ("Key invariants the gatekeeper should re-check off default: D2 … witnesses W2C/W2Q/W3/W4 × disc/square"), and L609–611 gives advice that is **not executable as written**: "Re-run it off default (e.g. the 4D witness with θ₀₃=θ₁₂=1 …)" cannot be done without editing the script, because the D2 loop is hard-coded to `(W2C, W2Q)` and the region helpers `poly_circle_int` / `poly_square_boundary_int` (verify L782–785) are 2D-only, so "W3/W4 × disc/square" is not even constructible. A future reader who trusts L428–429 will believe the end-to-end cut extraction is verified in 3D and 4D when it is not. Note the internal inconsistency: L193 states D1's coverage correctly ("all four witnesses"), so the author distinguished D1 from D2 and mis-stated only D2.
- *Mitigation already present, which is why this is major and not blocking.* The extraction formula `[ε^k]I = (1/k!)∮Z_k(0)·n` is the divergence theorem and is dimension-independent — it contains no witness-dependent structure. D1 verifies the *witness-dependent* content (`F^{(k)}=div Z_k` over the full determined range) on all four witnesses, and the 4D off-default witness is exercised by A1–A4, B1/B2/B2t, C1, F1/F2, F3/F3t. G1a–G1c verify the 2D helpers against sympy. The payload itself makes no verification claim, so no manuscript text is affected.
- *Required action.* Correct the five statements to "the two 2D witnesses (W2C, W2Q) × two regions (disc, square)", and state explicitly which blocks the 3D/4D witnesses do and do not cover. Alternatively extend D2 to 3D/4D with ball/sphere boundary helpers — the smallest accurate record is the correction. Corrected sentences are given below. I have independently closed the gap for the two 2D witnesses by exact arithmetic, so the corrected claim may fairly read "verified end-to-end exactly on two 2D witnesses × two regions by two independent implementations (the pack's closed-form helpers and the gatekeeper's exact monomial integration)".

**Finding 2 — minor, researcher's choice. The payload's 343 corroboration display is a verbatim duplicate of already-integrated text.**

- *Location.* `payload_src_344_r1.tex` L71–75, against `chapters/appH-microscopic-proofs.tex` L3894–3896.
- *Finding.* Payload L73 `\[\operatorname{div}X_\epsilon^\mu=\theta_0^{\alpha\beta}\partial_\alpha\partial_\beta\sigma^\mu=0,\]` is byte-identical to appH L3894 modulo a trailing comma (verified by comma/space-insensitive comparison). Payload L74–75 ("that is … for every \(n\), the antisymmetric θ₀ against the symmetric Hessian") restates appH L3895–3896 ("at every order in ε: the antisymmetric θ₀ is contracted with the symmetric Hessian of σ^μ"). Since `σ^μ = y^μ + Σ_{n≥1}ε^n s_n^μ` and `θ₀^{αβ}∂_α∂_β y^μ = 0`, the two statements are equivalent; the payload's only new element is the framing that the *symbol data* carry it.
- *Reason.* Import-review correction 1 exists to stop the payload re-recording already-integrated text. The review's duplication map was made at `e91ea18`, **before 343 was integrated**, so it could not map this collision — this is not a violation of the review, it is a duplication against the current tree, and CLAUDE.md's "smallest text that accurately records the result" plus the corpus's own consume-by-reference discipline (the 341 and 342 ledger records both stress "consumed not re-derived") apply.
- *Required action.* RESEARCHER-DECISION. Recommended minimal edit below (it makes the display carry the *new* coefficient-wise content instead of the duplicate, preserves the paragraph's display-per-identity style, and is strictly narrower than appH L3894's display, so it cannot add an overfull box). If the researcher keeps it as-is, record the duplication in the ledger so the next duplication review does not re-flag it.

**Finding 3 — minor, no action required.** `n` serves as both the symbol order index (payload L25–26, `s_n^\mu`, `n\ge1`) and the outward normal (L33, L60) within one paragraph. The corpus does the same (appH L3894 normal `n`; L3733 "Every term of order n"), the roles are separated by seven lines and by context, and no reading is ambiguous. Noted for the record only.

**No blocking findings.** In particular I found no error in the central derivation, no circularity, no hidden assumption, and no overclaim in the payload.

## Scope of what is established

**DERIVED relative to the corpus** (not merely consumed), as **formal power series identities** in the constant-θ₀ Darboux class:

- The every-order symbol formula `s_n^μ = (𝒟^{n−1}/n!)(n(θ₀A)^μ − w^μ)`, `n≥1`, with `s₁=v₁`, `s₂=h`, `s₃=(1/6)𝒟²(3θ₀A−w)`. Verified by three independent routes on four witnesses. This extends the corpus's recorded second-order symbol (appH L3702–3729) to every order; the every-order statement is new.
- The transport recursion for `V_ε` with `V₀=v₁`, `V₁=2v₂−(v₁·∇)v₁`.
- The `Q[F]` transport identity, the boundary recursion `Z₁=−fV_ε`, `Z_{k+1}=∂_εZ_k−(div Z_k)V_ε`, the induction `F^{(k)}=div Z_k` (`k≥1`), and the cut extraction `[ε^k]I=(1/k!)∮_{∂R}Z_k(0)·n dσ`. End-to-end verified **exactly** at k≤3 on two 2D witnesses × two regions by two independent implementations; the induction at k≤3 on all four witnesses.
- The coefficient-wise 343 correspondence `θ₀^{αβ}∂_α∂_βs_n^μ=0` for every `n`.
- The `ε²` split for a background-dependent density, **together with the honest negative** that the boundary recursion and extraction require `∂_εf=0` (`F^{(k)}≠div Z_k` otherwise) and that the split is an order-ε² statement, not an every-order recursion. Verified with a firing tooth.
- The `(j+1)` extraction factor for a literal partial derivative, and the Reynolds oracle that detects its omission — independently reproduced exactly (−67π/8 on W2Q/disc).

**Conditional / assumed, not derived:** the constant-θ₀ Darboux class; polynomial `A,G` for the finiteness phrasing (smooth formal data otherwise); `R` with smooth boundary; `f` smooth, fixed, compactly supported. Route A's justification of the `Q[F]` identity ("integration by parts and approximation of the indicator") is *stated*, not derived, in the payload; route B exists only in the proposal and its two intermediate steps are verified only mod ε². `u₃` is derived here and matched against a substitution solve — explicitly **not** a corpus record.

**Open, and explicitly not closed by this package:** existence, convergence and self-adjointness of any operator or symbol; the order-ε³ symbol is a formal coefficient whose realization is not established; `Assumption~\ref{ass:dictionary}` is not derived; the identification sub-problem is not addressed; the momenta, state and centre are not extended beyond first order; the cut of the bare noncommuting coordinates `X` is not extended and the difference between the two operators recorded at appH L3782–3842 is not controlled. The end-to-end extraction is not verified in 3D/4D (Finding 1). **Problem A remains `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.`** — PROGRAMME-CONDITIONAL, still OPEN.

**Avenues that could still favour the infrared / full-GR derivation, ranked as I judge them:**

1. **Carry the same every-order machinery to the momenta and state ingredients** (items (iii)–(v) of the constant-block lift, appH L3589–3616). Most promising for the mission: the symbol formula now gives `s_n` at every order and the recursion gives `V_m` at every order, so the binding constraint on the identification sub-problem has moved from "no every-order symbol" to "no every-order momenta/state". This is exactly avenue (2) of the ledger's list at L11086–11099, of which this package completes only the symbol half.
2. **Extend D2/D2r to 3D and 4D** (ball/sphere and 4D ball/sphere boundary helpers). Cheapest and closest: it converts Finding 1's misstatement into real coverage, and because the divergence-theorem step is dimension-independent the main risk is discovering genuinely dimension-dependent bookkeeping error — which is worth knowing.
3. **Push the extraction to k=4 and the symbol to n≥5** on at least one witness, guarded by the `(j+1)` factor and the Reynolds oracle. Tests whether k=3 correctness was structural or lucky.
4. **Verify route B's intermediate steps at higher order** (mod ε³) and record route B in the corpus as the second derivation of the `Q[F]` identity; currently only route A is in the payload.
5. **Promote `u₃` (and `u₄`) to a corpus record** next to the 342 inverse-map coefficients, giving the every-order continuation a second anchor beyond the substitution solve.

## Recommended disposition

**Revise the proposal record, then integrate the payload unchanged.**

- The payload (`payload_src_344_r1.tex`, sha1 `4ffc2f1a…`, 6,016 B, 102 CRLF) is correct as it stands: complete, self-contained, label-safe, margin-compliant against the recorded baseline, formally caveated in both required locations, and making no existence, convergence, self-adjointness or closure claim. **No payload change is required by Finding 1.** Finding 2's edit is optional and the researcher's call; if taken, the payload sha1, the generator's INS pin and the certificate must all be re-run, and the superseded sha1 recorded per Decision 17's precedent.
- Finding 1 **must** be corrected in `proposal-r1.md` before the package is closed, because L427–429 is the normative reproduction-pack instruction and L609–611 gives non-executable advice. The ledger entry for 344 must record the D2 coverage as two 2D witnesses × two regions, not four.
- Do not integrate before the digest is refreshed and the PRE pin re-checked: the tree is clean at `a3ed08d` now, but the integrator re-verifies anchors against the current tree at integration time, and the digest's head pointer is already stale.
- No `LABEL-CHANGE-PROPOSED`. No status, priority or completion classification is touched.

## Corrected snippet

**Finding 1 — proposal prose (no new physics, no new assumptions).** Five replacements:

L184:
```
(C2), and the composed identity end-to-end through D2 (\(k\le3\), two 2D witnesses, two
regions, exact integrals); it does not check route B's intermediate Jacobi step pointwise at every order.
```

L196–198:
```
D2r checks the inverse-map residual \(\sigma_\epsilon(G_\epsilon)=z\bmod\epsilon^4\); D2 checks the
extraction end-to-end for \(k=1,2,3\) on the two 2D witnesses (W2C, W2Q) \(\times\) two regions
(disc, square), with the left side computed by exact pullback integration (independent of the
recursion). The 3D and 4D witnesses are covered for the symbol formula (A4a/A4b), the transport
recursion (B1/B2/B2t), the chain rule (C1), the induction (D1), the 343 correspondence (F1/F2) and
the inverse map (F3/F3t), but not for the end-to-end extraction, whose region helpers are 2D.
```

L226:
```
tie. After the fix, D2 passes for both 2D witnesses \(\times\) two regions \(\times\) \(k=1,2,3\)
(the 3D and 4D witnesses pass D1, the induction, over the full determined range).
```

L428–429:
```
   default: D2 (end-to-end \([\epsilon^k]I=\frac{1}{k!}\oint Z_k(0)\cdot n\), \(k\le3\), witnesses
   W2C/W2Q \(\times\) disc/square; W3/W4 are covered by D1 only, the region helpers being 2D);
   D4a (\((1/2!)Z_2(0)=W_{342}\) term by term); D5t (fixed-f tooth, difference \(-5\pi/16\)); ...
```

L609–611:
```
- **D2 is the key end-to-end check** (recursion vs exact pullback integration, \(k=1,2,3\), the two
  2D witnesses \(\times\) disc/square). To re-run it off default you must add a witness to the loop
  at `verify_344_r1.py` L789 and, for a 3D/4D witness, ball/sphere region helpers; the square region
  is already in the default pair. The teeth A4t1-3, B2t, C1t, C2t, D3t, D4t, E1t, F3t must fire ...
```

**Finding 2 — payload LaTeX (no new physics, no new assumptions; optional).** Replace payload L71–75:

```latex
The symbol data also carry the every-order
identity of the second-order dressed derivative paragraph,
\[\theta_0^{\alpha\beta}\partial_\alpha\partial_\beta s_n^\mu=0,\qquad n\ge1,\]
the antisymmetric \(\theta_0\) against the symmetric Hessian.
```

This keeps the paragraph's display-per-identity style, keeps the new coefficient-wise content, and removes the verbatim duplication of appH L3894. It is strictly narrower than the display it replaces (drops `\operatorname{div}X_\epsilon^\mu=`, adds `\qquad n\ge1`), and appH L3894 compiles with no overfull box, so this cannot introduce a right-margin breach — but the certificate must still be re-run after the edit, since the payload sha1 changes. The stricter alternative is to drop the display entirely and keep only "The symbol data also carry, coefficient by coefficient, the every-order divergence identity recorded in the second-order dressed derivative paragraph."

Part C's single FAIL is resolved: it is a bug in my own verification script, not in the proposal. Addendum follows; the verdict is unchanged.

VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: RESEARCHER-DECISION | PROGRESS: first | OPEN: 0/1

## Addendum to review-r1 (post-submission completion of my independent part C)

Part C (`C:/Users/redgi/AppData/Local/Temp/gk344chk/gk344_c.py` → `c_out.txt`) finished after my review was issued: **15 PASS, 1 FAIL**, on the same witness as part D's default (W2C: `G=y0²y1+y1³/3`, `A=[y0³, y0y1²]`, `μ=2+y0y1+y0²`, `TH2`). The single FAIL was **C1b route B Jacobi**, which contradicted part D's **D3gk route B Jacobi PASS** on the identical witness. I isolated the discrepancy before closing rather than leaving two of my own scripts in conflict.

**Resolution — the FAIL is a scrambled convolution index in part C, not a mathematical failure.** `gk344_c.py` L126–129 forms the product coefficient as `[ε^k]detM · [ε^{1−k}]divVg`; the correct Cauchy product is `[ε^k](det·divVg) = Σ_{p=0}^{k}[ε^{k−p}]detM · [ε^p]divVg`. I re-ran both combinations on the same witness in a truncated script (`gk344_g.py` → `g_out.txt`, `GG_EXIT=0`):

- correct convolution: residual **exactly 0** for k=0,1 → `∂_ε det(∇G_ε) = −det·div V_ε(G_ε)` mod ε² **holds**;
- part C's scrambled form: residual `y1(16y0³ − y1³ − y1)` at k=0 and `y1(−16y0³ + y1³)` at k=1 — visibly nonzero, as expected from the wrong index pair.

Part D's D3gk already implemented the convolution correctly and passed on **both** W2C and W2Q. Route B's Jacobi step is therefore confirmed, and the identity I re-derived by hand (`∂_εM = −(∇V_ε∘G_ε)M`, then `∂_ε det M = det M·tr(M^{-1}∂_εM) = −det M·div V_ε(G_ε)`) stands. **No finding against the proposal arises from part C.** The payload does not claim route B's Jacobi step in any case (it records route A only; route B lives in the proposal, which itself records at L184–185 that the pack does not check route B's intermediate step pointwise at every order).

**Part C's other 15 checks all PASS and independently corroborate the review.** Notably, with *exact symbolic polar/circle integrals* (a third integration route beyond the pack's closed-form helpers and my part D monomial Beta functions): C3 disc end-to-end `(1,0),(2,0),(3,0)`; **C3t the `(j+1)`-dropping tooth fires at k=3 with diff `−67π/24`** — matching part D's W2C value exactly; C3t2 invisible at k=1,2; C4 `(1/2!)Z₂(0)==W` term by term; C4t the `v₂`-sign tooth fires; C4b `c₂=div W₃₄₂`; C5 item (ii); **C6 the fixed-f tooth at `−5π/16`** — matching part D's W2C value and the proposal's L430/L615 number exactly; C7 the `ε²` split; C7t its tooth; C8 square end-to-end exact 4-edge.

**Transparency note on my own tooling.** `gk344_c.py` printed `GKC_EXIT=0` while reporting `failures: 1` — its exit status does not propagate the failure count. Anyone reading `c_out.txt` must read the PASS/FAIL lines, not the exit code. This is a defect in my temporary script only; the repository's own pack (`verify_344_r1.py`) does propagate correctly, which I verified earlier by its `EXIT 0` on a genuine 86/86 run and by the pack's documented `EXIT 1` on failure.

**Net effect on the review.** The verification record is strengthened, not weakened: route B's two intermediate steps are now confirmed by two independent implementations on two witnesses; the end-to-end extraction is confirmed by three independent integration routes (the pack's closed-form helpers verified against sympy by G1a/G1b, my part D exact monomial Beta integration, and part C's exact symbolic polar integrals); and the proposal's two quoted diagnostic numbers (`−67π/8` on W2Q/disc, `−5π/16` on W2C/disc) are each reproduced exactly. Findings 1 (major, D2 coverage misstated in five places), 2 (minor, the 343 display duplicates appH L3894) and 3 (minor, no action) stand as written. `OPEN: 0/1`. Recommended disposition unchanged: correct the five coverage statements in `proposal-r1.md`, then integrate the payload unchanged.
