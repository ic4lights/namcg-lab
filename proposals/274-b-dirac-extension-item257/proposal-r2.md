# Proposal 274-b-dirac-extension-item257, round 2

## Result

The mathematics is unchanged from r1. The r1 review accepted the content (ACCEPT WITH REQUIRED REVISIONS | none | none | first | OPEN 0/1). This round applies the required revisions verbatim and nothing else:

- **R1 + m3.** The orbifold-values sentence no longer cites an unread source (`\cite{Donnelly1976fixed}` is removed and there is no bib append; `bib/namcg.bib` is untouched). It now states the leading term as the Gaussian integral of the leading parametrix term. It adds an explicit locality sentence for the noncompact chart: off-diagonal Gaussian decay for g-invariant data of bounded geometry. It is hedged as "the standard parametrix argument, not carried beyond the leading term here". m3 is folded in: "whose fixed set is ∂D".
- **m1.** The extension of the frozen model with a jump is specified: "its extension fixed by the same condition on the spin of the normal plane".
- **m2.** The payload now states explicitly that, for n_D > 0, the value supplies the premise that the preceding (item-273) paragraph takes. This holds under the local expansion and the stated extension and pairing, and not with the reflection P.

Content established (unchanged from r1 and the review's Scope):
- **Exact:** C1 (gluing and twists), C2 (weight conjugation), C3 (pairing lemma), C4 (P jump), C5 (L_0 first-order jump), and C9 (bounded domain obstruction).
- **PROGRAMME-CONDITIONAL:** C6, i.e. c_A = N_tot/6 + n_D and c_A(6,2) = 2 under H_loc, H_ext, H_pair and constant limits; and C7, which also needs H_J.
- **C8:** the orbifold s^{-1} coefficient at n = 1/N for odd N. This is now a standard parametrix leading term (locality + Gaussian model), lattice-supported, and consistency data only.

Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Target and status

The target and status are unchanged from r1; the review re-verified them.
- **Problem B, ledger sec:status-B:** `Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.`
- **ch17:** "CRITICAL PATH; OPEN".
- **Critical-path set:** A, B, C, D1, E, F, G-derived, N.
- **Target:** the item-273 qualifier for n_D > 0, "For \(n_D>0\) this also takes the local expansion …", which is in the paragraph immediately before the anchor. The generator asserts this.
- **Dependencies:** the item-257 paragraph and the fermion paragraphs, as in r1.
- **Outcome class:** PROGRAMME-CONDITIONAL.

## Source reading

Digest + targeted reads. This round needed no new manuscript reading: the change is confined to the review's snippets, and the anchor and cross-reference probes are re-asserted against the live PRE.
- **PRE re-hashed live:**
  - appH `163a735e3a604543311711d5e061d22176ccdb0b`, 1,538,056 B;
  - bib `2773ecfe179dcf7de3884ed17a9f6cba53962bec`, 45,195 B.

  Both match the pins.
- **Also read:** review-r1.md (final; sha1 `96b74d13…`, pinned in the generator), sme-consult-r1.md, and proposal-r1.md.
- **Not used:** review-r1-provisional.md, which is superseded.

## Research and reasoning

**R1 (C8 restated without an import).** The leading term is derived as follows.
- For R the rotation by θ = 2πk/N, (1−R)ᵀ(1−R) = (2 − 2cos θ)·Id = 4sin²(θ/2)·Id.
- Hence ∫_{R²} e^{−|(1−R)y|²/4s} d²y/(4πs) = 1/(4sin²(θ/2)) = 1/det(1−R). This is the normal-plane integral of the leading term of the parametrix of g^k e^{−sO_f}.
- The fibre factor is tr M^k, and the tangential integral gives A_G(∂D)/4πs.
- **Locality.** For k ≠ 0, the heat kernel decays like exp(−d²/4s) off the diagonal. With bounded geometry this localises Tr(g^k e^{−sO_f}) to a neighbourhood of the fixed set, up to O(s^∞). That is why bounded geometry is now an explicit hypothesis.
- **Dimension-one data** (connection, endomorphism, weight gradient) enter at first order in y or in ∂. In the Gaussian they produce either odd moments, which vanish, or R-invariant linear forms on the normal plane. The latter vanish because 1−Rᵀ is invertible for k ≠ 0 mod N.
- So these data shift only relative order s. Averaging over k with M = −e^{2πiσ/N} reproduces (n²−1)/(12n) at n = 1/N; at N = 3 this is −2/9. The scalar lift gives 4/9 (tooth).
- `verify_parametrix_r2.py` checks all of this symbolically, plus quadrature at three off-default (θ, s) values (P1–P6, T1–T2).
- The text says it is the standard parametrix argument and that it is not carried beyond the leading term. Existence of the full expansion is not claimed as computed. The lattice check of r1, and the reviewer's off-default run, remain the numerical support.

**Literature.** After r2 the paragraph has no literature dependence beyond the pre-existing MazzeoVertman2012 cite, which is unchanged and used as in items 260–261.
- Donnelly 1976, Donnelly–Patodi 1977, Berline–Vergne 1985 and BGV are not cited. Their content was not read by me, the SME or the gatekeeper.

## Claim classification

| # | Claim | Class |
|---|---|---|
| C1 | Integer-n Dirac monodromy central, (−1)^{n+1}; gluing for every closed ∂D; twists a_k = k/n | established (exact) |
| C2 | ρ^{-1/2} conjugation removes −½∂lnρ | established (exact) |
| C3 | Continuity ⇔ L = 1 − 2N̂N̂ᵀ; lifts; reduces to P_* on the radial block | established (exact) |
| C4 | P leaves a rotation-by-π jump on {x² = 0} for every Θ | established (exact) |
| C5 | L_0 first-order jump 1 + 2ε(N̂_0δN̂ᵀ − δN̂N̂_0ᵀ) | established (exact) |
| C6 | Dirac value (n²−1)/(6n)·A_G/4πs; +1/3, excess +1; c_A = N_tot/6 + n_D; c_A(6,2) = 2; supplies the item-273 n_D > 0 premise under these hypotheses, not with P | conditional (H_loc incl. jump-locality, H_ext, H_pair, constant limits) |
| C7 | First-order L_0 jump does not change the s^{-1} coefficient | conditional (also H_J, with the jump-model extension fixed by the normal-plane spin condition, m1) |
| C8 | Orbifold s^{-1} coefficient at n = 1/N, odd N, smooth g-invariant data of bounded geometry = frozen value at n = 1/N | standard parametrix leading term (locality + Gaussian model), lattice-supported; consistency data only, does not reach integer n or even N |
| C9 | Less-singular domain not invariant under non-conformal normal-plane maps; the items 259–261 fixed-domain / MV-Friedrichs route does not transfer | established (exact); bounded obstruction |
| C10 | Matrix-state selection of replica, pairing and extension | unresolved (not claimed) |

## Proposed changes

**`chapters/appH-microscopic-proofs.tex` only.**
- **Placement.** Insert one new paragraph immediately before the single anchor (PRE line 3857; the count is asserted to be 1):

  ```
  \paragraph{The interface-deformed cone operator (model classification; not closure).}
  ```

  The paragraph that precedes the anchor (item 273) is asserted to carry the n_D > 0 qualifier. No existing sentence is replaced or removed.
- **Payload.** `payload_r2_crlf.tex`: 10,945 B, 112 CRLF, ASCII only. Its LF source is `payload_src_r2.tex` (sha1 `c4d1831d…`, 10,832 B).
  - It is generated mechanically from `payload_src_r1.tex` (sha1 `f5e582c8…`, pinned) by applying the four fenced snippets extracted from review-r1.md.
  - Each applied snippet is asserted to occur exactly once, byte-identical, in both the LF source and the CRLF payload.
- **Diff r1 → r2:**
  - **m2:** after `\(2\) at \((N_s,n_D)=(6,2)\).` (r1 L54) the review's two-line sentence is inserted on its own lines. The rest of L54, "With \(L_0\) about the constant", follows on a new line.
  - **m1:** r1 L60–61, "frozen model with⏎a jump is differentiable in the jump,", is replaced by the review's text.
  - **R1 + m3:** r1 L75 through "surface." on L81 is replaced by the review's snippet (with its display). The remainder, "For every such background, its connection, endomorphism and weight included, …", is kept unchanged.

  Everything else is byte-identical to r1, which the gatekeeper accepted.
- **First and last lines** are unchanged:
  - first: `\paragraph{The local expansion for bounded regions of the slice with the Dirac sectors (derivation within the class; bounded obstruction; not closure).}`
  - last, a single closer: `Problem~B remains open and PROGRAMME CONDITIONAL.`
- **Labels referenced:** ass:dictionary, ass:emergent-op, ass:lorentzian and ass:EE, all existing; no new labels.
- **Cites:** MazzeoVertman2012 only (existing key).

**`bib/namcg.bib`: no change.** The Donnelly1976fixed entry from r1 is withdrawn, and the generator has no `keys_post`. The cite guard runs against the PRE keys, and Donnelly1976fixed is asserted absent from them. The bib stays at sha1 `2773ecfe…`.

**Stale passages elsewhere:** none, as in r1. The item-273 qualifier "which is not derived here" remains literally true, since H_loc is not derived. The new m2 sentence states what is now supplied and under which hypotheses.

The full r2 payload text is in `payload_src_r2.tex`. The changed passages are quoted verbatim in review-r1.md, under "Corrected snippet".

## Verification scripts

**New in r2:**
- `verify_parametrix_r2.py` (sha1 `d19a2818…`), output in `verify_parametrix_r2_out.txt` (sha1 `a3ab928b…`). It checks:
  - P1, (1−R)ᵀ(1−R) = 4sin²(θ/2)·Id;
  - P2, the Gaussian integral equals 1/det(1−R);
  - P3, quadrature at (2π/3, 0.37), (4π/5, 1.9) and (2π/7, 0.05);
  - P4, odd moments vanish;
  - P5, 1−Rᵀ is invertible for odd N = 3..41 and k ≠ 0;
  - P6, the N = 3 image sum is −2/9;
  - tooth T1, θ = 0 gives det = 0;
  - tooth T2, the scalar lift gives 4/9.
- `make_payload_r2.py` (sha1 `acd0f2ed…`), output in `make_payload_r2_out.txt`. It does the following:
  - pins PRE (appH and bib), review-r1.md and payload_src_r1.tex;
  - extracts the snippets, applies them, asserts byte equality, and runs drift controls;
  - runs the kit guards and their controls;
  - runs its own guards with positive controls: html-entity (including m2's `>` replaced by `&gt;`), replica-index-clash, donnelly (bare name and `\cite{Donnelly1976fixed}`), r1-only wording (fires on all 4 r1 phrases in the r1 payload and on each one injected), and backslash survival (`\rho` → CR, `\frac` → form feed);
  - runs a 22-quote check, with an altered-output control and an absent-variant control;
  - splices, and recomputes POST by slicing.
- `cert_r2_out.txt` is the out-of-repo compile certificate. Only appH is replaced; the bib is the live one.

**Unchanged from r1:** `verify_dirac_ext.py` (`ea9a753c…`, 30 checks) and `orbifold_lattice.py` (`4d663ec5…`).

**Reproduction pack** (run from the repository root):
```
python proposals/274-b-dirac-extension-item257/verify_parametrix_r2.py   -> PASS P1..P6, T1, T2; "ALL PASS"
      (quad 0.3333333333 / 0.2763932023 / 1.3279852776 = 1/det(1-R) at the three points)
python proposals/274-b-dirac-extension-item257/verify_dirac_ext.py       -> 30 PASS, "ALL PASS"
python proposals/274-b-dirac-extension-item257/orbifold_lattice.py       -> as r1 ("ALL PASS")
python proposals/274-b-dirac-extension-item257/make_payload_r2.py
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/274-b-dirac-extension-item257/appH-spliced-r2.tex --probe "off-diagonal Gaussian decay" --probe "with the Dirac sectors" --probe "spin of the normal plane"
```

Pasted lines from `make_payload_r2_out.txt` and `cert_r2_out.txt`:
```
PRE appH 163a735e3a604543311711d5e061d22176ccdb0b 1538056 anchor line 3857
PRE bib  2773ecfe179dcf7de3884ed17a9f6cba53962bec 45195 (read-only; no bib change in r2)
cross-referenced paragraphs present exactly once: 6
preceding paragraph carries the item-273 n_D>0 qualifier: OK
review snippets extracted: R1+m3 1390 B, m1-old 98 B, m1-new 174 B, m2 206 B
SRC r2 c4d1831d8fee9d11ba9b84e5ea3b77d8d49c4914 10832
snippet byte equality (LF source and CRLF payload): R1+m3, m1, m2 OK
CTRL-FIRED snippet-drift R1+m3 / m1 / m2
m1-old text absent from r2 source: OK
payload guards: CLEAN
CTRL-FIRED bom, bare-lf, bare-cr, control-byte, double-blank, trailing-ws, label:no-such-label-kit, display-balance,
  inline-balance, brace-balance, long-inline, non-ascii, start, closer, closer-count, closure-claim, process-language,
  cite:NoSuchKeyKit1999, new-label, escape-tail, inline-split, double-backslash-cmd, orphan-name
CTRL-FIRED html-entity (own guard); CTRL-FIRED html-entity (m2 literal > replaced by &gt;)
CTRL-FIRED replica-index-clash (own guard)
CTRL-FIRED donnelly (own guard); CTRL-FIRED cite:Donnelly1976fixed (key absent from the unchanged bib)
CTRL-FIRED r1-only-wording (on the r1 payload: 4 hits); CTRL-FIRED r1-only-wording (each r1 phrase injected)
backslash survival: OK 197 commands
CTRL-FIRED backslash-survival (\rho -> CR); CTRL-FIRED backslash-survival (\frac -> form feed)
quote-check: 22 quotes present and backed
CTRL-FIRED quote-check (altered parametrix output loses its backing); CTRL-FIRED quote-check (absent variant)
PRE   sha1 163a735e3a604543311711d5e061d22176ccdb0b  1538056 B
INS   sha1 a4e0c7a0ab2d8f8afeaed66a7471f1306dedb88f  10945 B  CRLF=112
POST  sha1 9338f06baeb6d5819aa03a6d4628c3eaa7c6d6e5  1549001 B
anchor PRE line 3857, POST line 3969; payload POST lines 3857-3968
POST recomputed by slicing: OK 9338f06baeb6d5819aa03a6d4628c3eaa7c6d6e5 1549001
bib unchanged: no BIB INS/POST in r2
cites: MazzeoVertman2012
--- independent POST (separate one-liner, not the kit): pre[:i]+INS+pre[i:] -> 9338f06b... 1549001, equals appH-spliced-r2.tex, INS ASCII
--- cert_r2_out.txt
9338f06baeb6d5819aa03a6d4628c3eaa7c6d6e5 chapters/appH-microscopic-proofs.tex (1549001 B)
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
bibtex Warning--: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
Output written: 633 pages
probe 'off-diagonal Gaussian decay': 1 ; probe 'with the Dirac sectors': 1 ; probe 'spin of the normal plane': 1
git diff --check rc=0 ; control (trailing space injected) FIRED ; scratch trees removed: True
CERT PASS
```

**Invariants:**
- 1/det(1−R_θ) = 1/(4sin²(θ/2)); N = 3 image sum −2/9 (scalar lift 4/9);
- INS `a4e0c7a0…` / 10,945 B; POST `9338f06b…` / 1,549,001 B = 1,538,056 + 10,945;
- bib sha1 `2773ecfe…` unchanged.

## Decisions Taken

- **D6 (R1: citation versus self-contained statement).** I took option (a), as the review directs. The orbifold leading term is now stated as the standard parametrix leading term, with explicit locality and the Gaussian integral, and Donnelly is cited nowhere.
  - Alternative rejected: citing Berline–Vergne or Donnelly–Patodi. Nobody has read those, so the same objection applies.
  - Alternative rejected: dropping the orbifold branch. It is the only part of the package without H_loc, and it gives positive consistency data for the analytic input that is still missing.
- **D7 (m2 placement).** The review's sentence goes on its own source lines immediately after "(6,2)\).", so that the snippet bytes appear verbatim. A newline inside a paragraph is a space, so the typeset text is identical to inline insertion.
- **D8 (m1 line length).** The m1 replacement makes one source line long (r2 L64). I kept it unwrapped so the snippet stays byte-equal to the review. TeX output is unaffected: the cert shows 0 Overfull boxes.
- D1–D5 from r1 stand.

## Milestone assessment

Routine (none). This is a conditional sub-lemma plus exact lemmas and one bounded obstruction. H_loc and H_ext are not derived, and ass:EE is not derived.

## Status-label recommendation

The critical-path set, from ch17 and the ledger, is A, B, C, D1, E, F, G-derived and N. The only affected label is Problem B, which stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label edit.

## Author decision needed

none

## Remaining open step

These are the review's ranked avenues, adopted derivation-first. Each names the hypothesis it would relax.
1. **Heat-kernel structure theorem plus a domain-variation first-variation formula** for the covariant less-singular edge condition. This relaxes H_ext and H_loc at first order, which is exactly the item-273 (6,2) premise. Positive-aimed. It transfers to item 273 at (6,2).
2. **First-order trace-free normal-plane shear on the frozen Dirac cone,** with the covariant extension (explicit Bessel data). This tests H_ext directly: C9 shows that only the shear fails to preserve the domain, and the frozen argument predicts no s^{-1} change. Positive-aimed and small.
3. **Matrix-state selection of the pairing and the extension.** This relaxes H_pair. It is gated by Problem A.
4. **Continuation from the orbifold n = 1/N to integer n.** Low priority: the points 1/N accumulate, and no uniqueness argument is available.
5. **(Bottom) Frozen model with the jump of P.** This only quantifies an obstruction for a pairing that is not used.

Still open beyond these:
- H_loc and H_ext for O_f on nonconstant backgrounds;
- order-L_UV, logarithmic and finite terms; edge modes; Moyal corrections;
- matrix-state selection;
- ass:EE.

## Special instructions for the gatekeeper

- **Snippet fidelity.** Confirm that the R1+m3, m1 and m2 bytes in `payload_src_r2.tex` equal the fenced blocks of review-r1.md (sha1 `96b74d13…`). The generator asserts this and has drift controls. Everything else should be byte-identical to `payload_src_r1.tex`, as `diff payload_src_r1.tex payload_src_r2.tex` shows.
- **Bib and Donnelly.** Confirm the bib is untouched (`2773ecfe…`) and that `Donnelly` does not occur in the payload.
- **C8.** Re-check that C8 is presented as a leading-order parametrix statement with stated locality, not as a theorem import, and that it is not read as reaching integer n.
- **Must not be asserted:** a derived H_loc or H_ext; matrix-state selection; ass:EE; any value of G_eff; closure of B.

No files outside the assigned proposals/ folder were changed.
