VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
F1, F2 and F3 are applied verbatim from my round-1 fences. They read correctly where they sit in the text, the new F2 witness checks out, and P2 is unchanged. Everything I re-ran gives the pinned bytes and passes the compile certificate. The one major finding and both minor findings from round 1 are fixed, and no new problem appears.

## Source reading
**Coverage: digest + targeted reads, with ch07 read in full in round 1. This is not a full scan.**
- **Re-hash.** I re-hashed all 30 `chapters/*.tex` files against `scratch/gk267/manifest-sha1.txt`. Exactly three differ, as expected:
  - appB `0ad481d1…` / 8887 B
  - ch06 `d56f4bf7…` / 23022 B
  - ch07 `e7f71f3156641e3b8f7573992653303fc8915962` / 23116 B
- **Coverage carries over.** The tree is byte-identical to the one round 1 read, so round 1's reads still hold for round 2. This round I additionally read the whole r2 P1 block and the spliced file around the insertion.
- **3(c) is not triggered.** The changes are wording inside the new proposition block. No definition, assumption, scope or status passage changes.
- **Unreadable files:** none.

## Claim under review
- **Claim.** Unchanged from round 1: `prop:mT-onshell` (Hypotheses 1–3 and 5, eq:deltaA-G with c ≠ 0, the response λ(E − m²T) mod η, and eq:ward for one allowed on-shell variation with T(p) ≠ 0) implies m_T² = 0. A witness exists for every real m_T².
- **Context target.** Problem B, quoted verbatim from appH: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **thm:mT** stays "closed as arguments from named hypotheses" (ch17).

## Checks performed
**F1/F2/F3 applied verbatim (protocol 5).**
- My own parser took the six `latex` fences after "## Corrected snippet" in `review-r1.md` (sha1 `f8cd21a1…`). It applied each OLD→NEW pair to `payload_prop_r1.tex` with the closing newline of each fence dropped. The result is byte-equal to `payload_prop_r2.tex` (`d794d0ae…`).
- **Dropping that newline was right:**
  - With the newline kept, F1 OLD and F3 OLD occur 0 times. Without it, each occurs once.
  - F2 OLD occurs once either way.
  - The characters after each replaced span are:
    - F1: `" Proposition~\ref{prop:mT-onshell}\ndoes"`
    - F2: `"\n  \(T^0_{…"`
    - F3: `" The variation\n…"`
  - So the joins read "…restriction. Proposition…", "…is such a tensor. Then\n…" and "…meets them. The variation…". No words are joined, no line break that carries meaning is lost, and the space before each following sentence is kept. The text F1 now follows ("Lemma~\ref{lem:arbitrary}. If the dynamics…") was already mid-line in r1.
- **Long source lines.** The new lines over 80 characters in POST are L460 (89 chars) and L464 (96 chars). L304 (117 chars) was already there. Over-long source lines don't matter for typesetting. The certificate shows Overfull total 0 (max 0.000pt), so they are acceptable.

**F2 witness.**
- **By hand.** Take k = (w,0,0,q) and ε₁₂ = ε₂₁ = 1.
  - ε is traceless because it has no diagonal entry.
  - k^μ ε_{μν} = 0 because k¹ = k² = 0.
  - For T⁰ = ε cos(k·x), the divergence vanishes, so E[T⁰] = □T⁰ = −k·k T⁰ = m²T⁰. This solves eq:FP-eom, and its traceless projection is trivially zero.
  - E(0)_uu = 2m²u¹u². This is 0 for u_a = (1,0,0,0) and 8m² for u_b = (3,2,2,0), where u_b·u_b = −9 + 4 + 4 = −1.
  - So the contraction depends on the axis exactly when m ≠ 0.
- **The rotation step is legitimate.** A spatial rotation about p = 0 does not affect T(p) ≠ 0, allowedness, or eq:ward, since eq:ward is required for every axis.
- **The script uses the right operator.** `onshell_check_r2.py` (sha1 `74496fe4…`) builds `E_op` as □T − ∂∂·T − ∂∂·T + η∂∂T, which is the full ch07 eq:einstein-op, not just □.
- **Runs.**
  - Default seed: output identical to `onshell_check_r2.out`.
  - Seed 90817 (my own choice): 91 PASS, 7 CTRL-FIRED, 0 FAIL, ALL PASS. Contraction differences are 32, −72, 0, 1752/25, −21/2, 0, 749/10, −360, 0. Each equals 8m², and the null cases give 0.

**Proof text.** The F2 clause now asserts existence only ("is such a tensor"). That removes the apparent clash with the "five-polarization count" sentence.

**Mechanics.**
- **Generator.** `make_payload_r2.py` (sha1 `ed89fb1d…`): rc 0, output byte-identical to `make_payload_r2.out`.
  - F1/F2/F3 found once and NEW byte-equal.
  - Three drift controls FIRED, and five controls confirming r1-only wording is absent FIRED.
  - html-entity CLEAN; escape-survival OK; backslash-survival controls FIRED for P1 and P2.
  - 56 CTRL-FIRED, 0 CTRL-DEAD. The single "CTRL-DEAD" grep hit is the summary line "0 CTRL-DEAD".
  - GENERATOR OK. Artifact hashes are unchanged after the re-run.
- **Independent POST.** `indep_post_r2.py`: rebuild True, POST equals spliced-r2 True. `check_block_r2.py`: True.
- **Kit.** `payload_kit.py selftest`: SELFTEST PASS (23 controls).
- **My own string-level POST.** Starting from live PRE `e7f71f3156641e3b8f7573992653303fc8915962` / 23116 B, I did the following:
  - CRLF-converted the r2 payload;
  - inserted it at the anchor `\section{Two transverse-traceless polarizations}` (occurs once), followed by one CRLF so the blank line before the anchor stays;
  - replaced the P2 OLD (occurs once) with P2 NEW.

  The result is `0f94c11d25654e6c1f33da7a9be830f8cb9f31bb` / 27976 B, equal to `ch07-massless-tensor-spliced-r2.tex`. Omitting the separating CRLF gives `78959f03…` / 27974 B, so the pinned POST keeps the blank line.
  - The file is ASCII with no BOM, no bare LF and no bare CR.
  - `\label{prop:mT-onshell}` is defined once and `\ref`'d twice.
  - P2 is unchanged: its +127 B delta matches round 1.
- **Certificate.** Run out of repo: rc [0,0,0,0]; 0 undefined, 0 multiply-defined; bibtex 0; Overfull 0 (max 0.000pt); 627 pages; all six probes = 1; diff-check control FIRED; CERT PASS.
- **Citations.** None new.

## Findings
- **Round-1 F1 (major): resolved.** The text now states only the Ehrenfest direction. It no longer identifies the two variation classes, and "away from sources" is gone.
- **Round-1 F2 (minor): resolved.** The proof gives an explicit witness, verified above, and no longer states a dimension.
- **Round-1 F3 (minor): resolved.** The sentence now says the conditions are placed on the variation.
- **Round-1 F4 (note): acknowledged.**
- **New findings:** none.

## Scope of what is established
Unchanged from round 1.
- **DERIVED (the algebra and geometry):**
  - on the on-shell class, the response is pure trace for every λ;
  - eq:ward at p then forces m_T²T(p) = 0;
  - an explicit witness exists for every real m_T²: timelike, spacelike and null k.
- **PROGRAMME-CONDITIONAL:** `prop:mT-onshell` as a whole. It rests on H1–3, H5, eq:deltaA-G (whose G_eff identification is conditional on Problem F), H6′, and H4′, the on-shell restriction, which is not derived.
- **Still OPEN, with no label change:** Problem B, Assumption EE, the non-conformal O(ℓ⁶) first law, D1 (ω decoupling), and whether ass:EE's variation class is the on-shell class.
- **Open avenues, ranked:**
  1. STRUCTURAL: a state-variation / on-shell reading of ass:EE, def:allowed and prop:ward, including whether some admissible δρ produces the cut-off TT wave.
  2. D1-gated: the two-dimensional space of TT→ω couplings.
  3. The Problem N lead with higher-curvature entropy terms. It stays out of the manuscript.
  4. Upstream: Problem B and the non-conformal first law.
- **Milestone and breakthrough.** No milestone and no BREAKTHROUGH: no critical-path step is derived.

## Recommended disposition
Integrate as-is.

**Integrator instructions:**
- **File:** `C:/Users/redgi/Projects/namcg-lab@gpu/chapters/ch07-massless-tensor.tex`, the only file touched.
- **PRE:** first confirm the live sha1 is `e7f71f3156641e3b8f7573992653303fc8915962` and the size is 23116 B. If either differs, stop and do not integrate.
- **Method:** a byte copy of `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/269-thm-mT-on-shell/ch07-massless-tensor-spliced-r2.tex` over the chapter file. This is equivalent to the canonical splice:
  - the CRLF-converted `payload_prop_r2.tex` plus one CRLF, inserted immediately before `\section{Two transverse-traceless polarizations}`;
  - then the P2 replace-once at the `normalisation~\eqref{eq:Top-norm} posited in Theorem~\ref{thm:mT}.` line.
- **POST:** confirm the sha1 is `0f94c11d25654e6c1f33da7a9be830f8cb9f31bb`, the size is 27976 B, CRLF throughout, and there is no BOM.
- **Labels:** the only new label is `prop:mT-onshell`. There is no status-label change.
- **After integrating:** run `python scripts/build_check.py`. It requires 0 undefined and 0 multiply-defined references and no Overfull \hbox above 2pt. Then refresh the digest.

## Corrected snippet
None needed.

Relevant files:
- `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/269-thm-mT-on-shell/proposal-r2.md`
- `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/269-thm-mT-on-shell/payload_prop_r2.tex`
- `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/269-thm-mT-on-shell/ch07-massless-tensor-spliced-r2.tex`
- `C:/Users/redgi/AppData/Local/Temp/claude/s/392331639496/scratchpad/gk269r2/mine.py`
