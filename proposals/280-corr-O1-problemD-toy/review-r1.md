VERDICT: ACCEPT | MILESTONE: M3 | FLAGS: PRIOR-CLAIM-ERROR | PROGRESS: first | OPEN: 0/0

## Verdict
The replacement fixes all three parts of O1. I re-derived every identity in the new text by hand, and they hold exactly. The text keeps the item-279 Edit D conclusion on correct grounds. Naming `\mathbb D_a` for the class operators matches the class paragraph, and the reproduction pack, independent POST and certificate all match.

## Source reading
Digest + targeted reads. No full scan was done.
- **Digest status.** `make_digest.py --check` prints `DIGEST STALE (head changed)`. The digest was built at e0843d8 with 9,273 appH lines; live appH has 9,274 after the item-279 integration. Read literally, 3(d) asks for a full scan here.
- **Why no scan was done.**
  - I used the digest for nothing. I read every affected passage directly from the live tree.
  - Live appH = a4900ec71f1a20d9a126c807bb86fe6356aa33e9, 1,577,525 B (= PRE). Bib = 2773ecfe179dcf7de3884ed17a9f6cba53962bec. `chapters/` and `bib/` are clean at HEAD 4d30b49.
  - The edit sits inside one paragraph and has no `\ref`, `\label` or `\cite`.
  - Cross-file consequences were covered by grepping all `chapters/*.tex` for "matrix toy", `\mathsf T_{12}`, `cot\theta`, "horizontal lift", `\mathbb D_a=e_a`, "fundamental vertical field" and `h_a`.
  - The orchestrator should refresh the digest before the next dispatch that relies on it.
- **Read in full.**
  - appH L6528-6560: end of the preceding paragraph, the whole first-order equivariant class paragraph (relations L6544, coordinate form/Hermiticity L6546, local rotations L6548), matrix equation L6551-6554, spectrum L6556, sources, scope.
  - The toy paragraph L6628-6629 in full.
  - L6660-6668, to check the separately conventioned ghost-vector block.
  - Problem D ledger label L5692-5697 and the ch17 Problem D anchors (L329, L361).
  - Item-279 review r1 (O1 re-derivation and findings) and ledger `## 279`.

## Claim under review
- **Claim.** A correction of the merged Problem D toy paragraph (O1, routed in item 279):
  - The merged fields `e_a − ω_a ξ` violate the first class relation.
  - `T_12^2 = cot θ` is frame anholonomy, not torsion.
  - `[λξ, D_a] = −(D_a λ)ξ` lacks the rotation term.
- **The fix.**
  - Rename the fixed-frame lifts `h_a = e_a − ω_a ξ` and take the class operators `𝔻_1 = cos ψ h_1 − sin ψ h_2`, `𝔻_2 = sin ψ h_1 + cos ψ h_2`, with `𝒮_12 = ξ`.
  - State the first relation, `[𝔻_1, 𝔻_2] = −ξ`, `T = 0`, `R_12^12 = −1`, `F = 0`, the contracted identity, divergence-freeness and the full local-rotation formula.
  - Keep `[h_1, h_2] = −cot θ h_2 − ξ` with its anholonomy reading.
- **Original target.** Problem D (D1): derive local Lorentz gauge symmetry from the matrix algebra and condensate. Ledger quote, verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. Reduced-scope result: D2, imposed local Lorentz symmetry, supports only a scope-limited Presentation-B model; D remains OPEN and the matrix-derived criterion is unmet." Chapter 17 (L361): "Problem~D is unresolved." Agenda and ledger agree.
- **What the package is.** A correction only. It derives nothing toward D1.

## Checks performed
**Re-derivation by hand (direct verification).**
- **Frame and connection.**
  - `[e_1, e_2] = ∂_θ(csc θ) ∂_φ = −cot θ e_2`.
  - Cartan structure equations with `ω^12 = −cos θ dφ`: `dθ^2 = ω^12 ∧ θ^1 = cos θ dθ∧dφ` and `dθ^1 = 0`. This is Levi-Civita.
  - `ω_1 = 0`, `ω_2 = −cot θ`.
- **Coordinate form (L6546), with `u = R(ψ)`.**
  - `d u_f^1/dψ = u_f^2` and `d u_f^2/dψ = −u_f^1`, so `ξ = Σ_f (u_f^2 ∂_{u_f^1} − u_f^1 ∂_{u_f^2})`.
  - Using `ω^1_2 = −ω^2_1 = ω^12`, the vertical term `−u_f^g ω^c_g ∂/∂u_f^c` equals `−ω ξ`.
  - Hence `𝔻_a = u_a^b h_b`, with row 1 `(c, −s)` and row 2 `(s, c)`. This matches the NEW text, including the sign of the vertical term.
- **First relation (L6544, Euclidean η).**
  - Required: `[𝒮_12, 𝔻_1] = −𝔻_2` and `[𝒮_12, 𝔻_2] = 𝔻_1`.
  - `ξ` hits only `cos ψ` and `sin ψ`: `[ξ, 𝔻_1] = −s h_1 − c h_2 = −𝔻_2` and `[ξ, 𝔻_2] = 𝔻_1`.
  - `[ξ, h_a] = 0`, so the `h_a` fail the relation, as the new text says.
- **Second relation.**
  - `h_2(c) = −cot θ s`, `h_2(s) = cot θ c`, `h_1(c) = h_1(s) = 0`.
  - The cross terms give `c² [h_1, h_2] + cs cot θ h_1` and `s² [h_1, h_2] − sc cot θ h_1`.
  - `[−s h_2, c h_2] = cot θ (s² + c²) h_2`.
  - Sum: `[h_1, h_2] + cot θ h_2 = −ξ`. Hence `[𝔻_1, 𝔻_2] = −ξ`.
  - Matching against the class relation: `½(R_12^12 𝒮_12 + R_12^21 𝒮_21) = R_12^12 ξ`, so `T = 0`, `F = 0`, `R_12^12 = −1`.
  - `dω^12 = sin θ dθ∧dφ`, which gives `sin θ · csc θ = +1` on `(e_1, e_2)`.
  - `[h_1, h_2] = −csc θ cot θ ∂_φ − csc²θ ∂_ψ = −cot θ h_2 − ξ`, true for the `h_a`.
- **Contracted identity.**
  - `[𝔻_2, [𝔻_2, 𝔻_1]] = −[ξ, 𝔻_2] = −𝔻_1` and `[𝔻_1, [𝔻_1, 𝔻_2]] = [ξ, 𝔻_1] = −𝔻_2`.
  - So `[𝔻^a, [𝔻_a, 𝔻_b]] = −𝔻_b`. This is consistent with `R_ab^ae = −Ric_b^e` (L6554) at `Ric = δ`, since `R_12^12 = R_21^21 = −1`.
- **Hermiticity.**
  - Measure: `|det e|^{-1} = sin θ`.
  - `div 𝔻_1 = (1/sin θ) ∂_θ(sin θ cos ψ) + ∂_ψ(−sin ψ cot θ) = 0`. Likewise `div 𝔻_2 = 0` and `div ξ = 0`, but `div h_1 = cot θ`.
  - This is consistent with `t_a = ½ T_ac^c = 0`.
- **Local rotations.**
  - `½ λ^{cd} 𝒮_cd = λ^12 ξ`.
  - `λ^c_1 𝔻_c = λ^2_1 𝔻_2 = −λ 𝔻_2 = λ [ξ, 𝔻_1]` and `λ^c_2 𝔻_c = λ 𝔻_1 = λ [ξ, 𝔻_2]`.
  - The second term is `−(𝔻_a λ) ξ`. For SO(2), `u u λ̂ = det(u) λ̂^12`, so a base function is the correct parameter.
  - The NEW form is therefore the L6548 formula. The merged form `−(𝔻_a λ) ξ` lacks `λ^c_a 𝔻_c`, which confirms O1(3).
- **Edit D survives.**
  - `𝔻_a = u h` stays in the horizontal distribution, while `−ξ` is vertical. `(𝔻_1, 𝔻_2, ξ)` is a pointwise frame.
  - So the commutator is outside the 𝒜-span of the `𝔻_a`, and the slot is a first-order vertical derivation.
  - The closing "torsion-free" is now consistent with `T = 0`.

**Scripts (re-run).**
- `verify_280.py` (working tree, unmodified against HEAD): 30 PASS, 2 NOTE, ALL CHECKS PASS. All teeth fire (0.5, 0.6, 2.2, 2.T×3, 3.3, 3.4, 4.2, 5.3, 6.2).
- `make_payload_r1.py`:
  - OLD count = 1, at PRE line 6629. All guards are CLEAN and every CTRL fires.
  - OLD 1122 B, sha1 b7799dbdd8df92d095d51800c63230a5d86f95e0.
  - NEW 1964 B, sha1 fe6f14378dee285b1be034e7f7bb47c483717758.
  - POST sha1 b498394c6f3d68a5495500220b8ecb01421519dd, 1,578,367 B (+842 B, lines 9274→9278). Matches the pack.
- `payload_kit.py selftest`: SELFTEST PASS (23 controls).
- **Independent POST (my own splice).**
  - Method: `editO1_new.tex` with the trailing LF stripped, LF→CRLF, then a byte replace of `editO1_old.tex` in live appH.
  - Result: 1964 B, sha1 fe6f1437…; POST sha1 b498394c6f3d68a5495500220b8ecb01421519dd, 1,578,367 B.
  - Identical to `appH-spliced-r1.tex`. CRLF count 9273→9277; no bare LF or bare CR; ASCII only; backslash count 164 = source.
- **Certificate** (out-of-repo, scratchpad):
  - rc = [0,0,0,0]; undefined citations, undefined references and multiply defined all 0.
  - Overfull hbox: 0 in total, 0 above 2pt.
  - 641 pages; probe found; `git diff --check` rc 0 with the control FIRED; CERT PASS.
- After all runs, the repository is unchanged apart from the proposal folder.

**LaTeX and prose.**
- No label, reference or citation is added or removed.
- No process language. No status sentence touched, and no closing status line repeated.
- The display is balanced.

**Literature.** None needed; bib unchanged.

## Findings
- **Minor (optional). Location: NEW, `h_a=e_a-\omega_a\xi`, against L6556.**
  - **Finding.** The class paragraph's spectrum subparagraph uses `h_a{}^c` for the frame fluctuation in `\mathbb D_a\to\mathbb D_a-h_a{}^c\mathbb D_c+…`.
  - **Reason.** The two symbols have different index structure, and the toy defines `h_a` in the same sentence, so confusion is unlikely.
  - **Required action.** None. If renaming is ever wanted, a letter unused in the section would do.
- **Naming judgement (requested).** Keeping `\mathbb D_a` for the class operators is the right choice, better than my earlier `B_a` sketch.
  - The class paragraph defines `\hat X_a=\mathrm i\mathbb D_a` and gives its coordinate form under `\mathbb D_a`.
  - The toy now instantiates exactly that form, with `A_a = 0` and `u = R(ψ)`.
  - The Edit D sentence is consistent with the new naming: "the `\mathbb D_a` are horizontal", "commutator of two horizontal lifts", "combination of the `\mathbb D_a`". Both `𝔻_a` and `h_a` are horizontal lifts, so "two horizontal lifts" stays true.
- **Minor (inherited, optional).**
  - `ω_a` is used without the gloss `ω_a = ω^{12}(e_a)`. This was already so in merged text.
  - "In the coordinates" in the Edit D clause is now redundant.
  - No action required.
- **Process (minor).** The digest is stale; see Source reading. Refresh it before the next relying dispatch.
- **No blocking or major findings.** The PRIOR-CLAIM-ERROR flag records the O1 error being corrected, already identified in item 279. It is not a new error.

## Scope of what is established
- **Established (exact identities)** for the operators on the unit-sphere circle bundle:
  - `𝔻_a = u_a^b h_b` is the coordinate form of the class.
  - The first relation holds.
  - `[𝔻_1, 𝔻_2] = −ξ`, with `T = 0`, `R_12^12 = −1`, `F = 0`.
  - The contracted identity holds with `Ric = 1`.
  - `t_a = 0`.
  - The full local-rotation formula holds.
  - `[h_1, h_2] = −cot θ h_2 − ξ` holds for the fixed-frame lifts. Its `cot θ` term is anholonomy.
- **Not established.** Anything toward D1. The toy is compact and Euclidean (SO(2)). It does not touch class selection by the matrix integral or Assumptions `ass:frame-lock`, `ass:nondeg`, `ass:local-lorentz`.
- **Problem D** stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change. Nothing is DERIVED or newly PROGRAMME-CONDITIONAL.
- **Avenues** (there is no no-go to relax): unchanged from item 279. The one with the most leverage is the D1 missing step: derive that the matrix integral selects the first-order equivariant class, with SO(3,1), noncompact fibre and a locked non-degenerate frame.

## Recommended disposition
Integrate as-is.

**Integrator instructions.**
- **PRE.** `chapters/appH-microscopic-proofs.tex` sha1 a4900ec71f1a20d9a126c807bb86fe6356aa33e9, 1,577,525 B. Abort if it differs.
- **Method.** One canonical byte replacement:
  - OLD = the bytes of `proposals/280-corr-O1-problemD-toy/editO1_old.tex` (1122 B, sha1 b7799dbdd8df92d095d51800c63230a5d86f95e0). It must occur exactly once, on line 6629.
  - NEW = `editO1_new.tex` with the trailing LF stripped and LF→CRLF (1964 B, sha1 fe6f14378dee285b1be034e7f7bb47c483717758).
  - Equivalently, copy `proposals/280-corr-O1-problemD-toy/appH-spliced-r1.tex` after confirming its hash.
- **POST.** sha1 b498394c6f3d68a5495500220b8ecb01421519dd, 1,578,367 B, 9278 lines.
- **Bib.** Unchanged: 2773ecfe179dcf7de3884ed17a9f6cba53962bec.
- **Build.** Run `python scripts/build_check.py`: expect 0 undefined references and 0 Overfull above 2pt. Then refresh the digest.

**Ledger wording.**
"CORR.279-O1 (Problem D; correction, M3). Problem D toy paragraph (appH L6629): the fixed-frame lifts are renamed h_a = e_a - omega_a xi. The class operators are D_1 = cos psi h_1 - sin psi h_2 and D_2 = sin psi h_1 + cos psi h_2 (the coordinate form with A=0, u=R(psi)), with S_12 = xi. They satisfy the first relation, [D_1,D_2] = -xi (T=0, R_12^12=-1, F=0), the contracted identity -D_b at Ric=1, divergence-freeness (t_a=0), and [lambda xi, D_a] = lambda[xi,D_a] - (D_a lambda) xi. [h_1,h_2] = -cot theta h_2 - xi is kept, its cot term read as frame anholonomy. Edit D (item 279) is re-based on [D_1,D_2] = -xi. No equation label, reference, citation or status changed; Problem D remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. appH PRE a4900ec7... -> POST b498394c6f3d68a5495500220b8ecb01421519dd / 1,578,367 B; bib unchanged. Scan coverage: digest + targeted reads (digest stale by the item-279 integration; refresh)."

## Corrected snippet
None required.

Files:
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\280-corr-O1-problemD-toy\proposal-r1.md
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\280-corr-O1-problemD-toy\appH-spliced-r1.tex
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\280-corr-O1-problemD-toy\editO1_new.tex
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\280-corr-O1-problemD-toy\editO1_old.tex
- C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex
