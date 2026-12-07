# Proposal 176-a-rank4-dm-second-quantization, round 2

## Changes from r1

Wording and domain qualifiers only. No mathematics, citation, label, placement or bib change. Every r1 file is untouched (make176.py still hashes to b2bb4077590f1c006318af118db7e69904c766a1); `fix176_r1.py` was not re-run.

| Review-r1 finding | Action | Payload line |
|---|---|---|
| 1 (minor, required): ln Δ_{𝓛_{(0,1)}} formula and sl(2,ℝ) relations stated without domain | L59 and L67 replaced by the gatekeeper's corrected snippets **verbatim**. The display after L67 (L68–71) is kept. Note: the gatekeeper's "L67–68" covers L67 (text) and L68 (`\[`, the display opener). The snippet ends "and satisfy on it", which is followed by the kept display, so only the text line L67 changes and `\[` stays. | L59, L67 |
| 2 (recommended): C_{(0,1)} as a function of the matrices | Adopted. Clause ", fixed by \(\mathcal L\) and \(\mathcal U_a\) through the kernel above," inserted after "on \(\mathcal H_-\)". The existing comma before "but" now closes the clause, so no other punctuation changes. | L72 |
| 3 (optional): "second quantization" ambiguity | Adopted. "is the second quantization of \(2\pi\) times" becomes "is \(\mathrm d\Gamma_{\mathrm F}\) of \(2\pi\) times". The sentence still parses: subject, "is", object dΓ_F, "of" its argument. | L43 |
| 4 (note) | No edit, as the review concludes. | — |

**Exact r1 → r2 payload diff** (`diff payload_src_r1.tex payload_src_r2.tex`; nothing else differs):

```diff
43c43
< The modular Hamiltonian \(-\ln\Delta_{\mathcal M_0}\) is the second quantization of \(2\pi\) times the Weyl quantization of \(\zeta\cdot p\) on \(\mathcal H_-\).
---
> The modular Hamiltonian \(-\ln\Delta_{\mathcal M_0}\) is \(\mathrm d\Gamma_{\mathrm F}\) of \(2\pi\) times the Weyl quantization of \(\zeta\cdot p\) on \(\mathcal H_-\).
59c59
< On \(\mathcal H_-\), where \(X_2\) is invertible,
---
> On the \(g_f\) with \(f\) supported in \((0,1)\times\mathbb R\), which the modular group leaves invariant and which therefore form a core for its generator, and with \(X_2\) invertible on \(\mathcal H_-\),
67c67
< With \(C_{(0,1)}=X_2^{-1}X_0(X_0-\mathrm i\ell)\), which is formally symmetric, the operators \(X_0\), \(X_2\) and \(C_{(0,1)}\) satisfy
---
> With \(C_{(0,1)}=X_2^{-1}X_0(X_0-\mathrm i\ell)\), which is formally symmetric, the operators \(X_2\), \(X_0\) and \(C_{(0,1)}\) leave the span of the \(g_f\) invariant, act there on \(f\) as \(-\mathrm i\ell\,\partial_\varsigma\), \(-\mathrm i\ell\,\varsigma\partial_\varsigma\) and \(-\mathrm i\ell\,\varsigma^2\partial_\varsigma\), and satisfy on it
72c72
< The operator \(C_{(0,1)}\) is a function of the matrices on \(\mathcal H_-\), but it is not in the span of the \(X_k\), whose Lie algebra is solvable.
---
> The operator \(C_{(0,1)}\) is a function of the matrices on \(\mathcal H_-\), fixed by \(\mathcal L\) and \(\mathcal U_a\) through the kernel above, but it is not in the span of the \(X_k\), whose Lie algebra is solvable.
```

**Consistency of the new wording with r1 derivations (no new mathematics).**
- L59: the core statement is r1 §5 ("The dense set {g_f: supp ⊂ (0,1)} is invariant, so it is a core"); the modular group in question is that of 𝓜(𝓛_{(0,1)}) named on the preceding line L58, whose generator is the displayed ln Δ_{𝓛_{(0,1)}}.
- L67: the actions on f (−iℓ∂_ς, −iℓς∂_ς, −iℓς²∂_ς for X₂, X₀, C) were confirmed by the gatekeeper's `gk_sym.py`. They are consistent with r1 §5: with them, (2π/ℓ)(X₀ − C_{(0,1)}) acts on f as (2π/ℓ)(−iℓ)(ς − ς²)∂_ς = −i·2πς(1−ς)∂_ς, which is the gatekeeper's re-derived vector identity ln Δ_{(0,1)} g_f = −i g_{2πς(1−ς)f′} and the r1 flow generator 2πς(1−ς)∂_ς. Nothing in r2 depends on more than those checked statements.
- L72: the kernel referred to is the displayed (ς′−ς+i0)^{−2} inner-product kernel (payload L10, and again at L53; the clause at L72 comes after both).

## Result

Unchanged from r1 except for the domain qualifiers. Positive and **PROGRAMME-CONDITIONAL** on one stated input (Bose functor with the Fock vacuum Ψ_F, not matrix-derived): the item-174 pair (𝓛, 𝒰_a) second-quantizes to a half-sided modular inclusion 𝓜(𝒰₁𝓛) ⊂ 𝓜(𝓛) (Araki–Zsidó t ≤ 0 convention) with ln Δ₀ = (2π/ℓ)dΓ_F(X₀), ln Δ₁ = (2π/ℓ)dΓ_F(X₀−X₂), P̂ = dΓ_F(−X₂/ℓ) ≥ 0, ker P̂ = ℂΨ_F, J₁J₀ = Γ_F(𝒰₂); local coherent relative entropies; a standard interval subspace 𝓛_{(0,1)} with 𝓜(𝓛_{(0,1)}) ⊂ 𝓜₁′ ∩ 𝓜₀. **As of r2:** ln Δ_{𝓛_{(0,1)}} = (2π/ℓ)(X₀ − X₂^{−1}X₀(X₀−iℓ)) is asserted on the invariant core {g_f : supp f ⊂ (0,1)×ℝ}, and the sl(2,ℝ) relations of X₂, X₀, C_{(0,1)} on the invariant span of the g_f. Not established: a matrix-derived vacuum, equality with the relative commutant, any region of Ω, H_D or U_ent, mutual information, the Fermi case, fluctuations, continuum limit, error control. Problem A stays "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."

## Target and status

Unchanged from r1 (proposal-r1.md, "Target and status"). PRE re-hashed for r2: appH sha1 5ad72b56adba3b04662ad1bac6bd46b6280db95f (1,089,361 B) and bib sha1 1acf6e41562218d5eaf3053f09689bea3a2ccc37 (41,590 B), both matching; Problem A label read verbatim by the gatekeeper at appH L16–17 and ch17 L378, no discrepancy. Classification: PROGRAMME-CONDITIONAL.

## Source reading

Digest + targeted reads. For r2 I read review-r1.md in full, payload_src_r1.tex L38–83, and the r1 generator; no other manuscript passage is newly relied upon. PRE pins re-hashed (match). No unreadable files.

## Research and reasoning

Unchanged from proposal-r1.md §§0–6 and the literature list there. The r2 edits narrow two identities to the domains on which they were proved (r1 §5 core argument; S5/S6; gatekeeper's gk_sym.py) and add two wording clarifications. No new claim is made.

## Claim classification

As in r1, with rows 7 restated:

| # | Claim | Class |
|---|---|---|
| 7a | ln Δ_{𝓛_{(0,1)}} equals the closure of (2π/ℓ)(X₀ − X₂^{−1}X₀(X₀−iℓ)) restricted to the invariant core {g_f: supp f ⊂ (0,1)×ℝ} | derived (r1 §5, S5, N3; gatekeeper gk_num3) |
| 7b | X₂, X₀, C_{(0,1)} leave span{g_f} invariant, act on f as −iℓ∂_ς, −iℓς∂_ς, −iℓς²∂_ς and satisfy the sl(2,ℝ) relations there | derived (S6; gatekeeper gk_sym) |
| 7c | Statements on natural (maximal) domains, closedness/self-adjointness of the right-hand side there | unresolved (not claimed) |

All other rows unchanged (row 8 input; rows 9–10 unresolved).

## Proposed changes

**File: `chapters/appH-microscopic-proofs.tex`.** Same placement as r1: one paragraph inserted before the unique two-line anchor `\paragraph{Missing step.}` + CRLF + `An error-controlled identification of the algebraic inclusion generated`, directly after the item-174 closer "…and it closes nothing in Problem~A." Nothing replaced. Splice `post = pre.replace(anchor, INS + anchor, 1)`.

- Source: `payload_src_r2.tex` (LF, sha1 f08fa03b0ab35577d2cf7b9ec441572f88bd1247, 9,770 B, 83 lines).
- Exact bytes: `payload-r2.bin`. The full text is in the source file and not duplicated here; the only differences from r1 are the four lines in the diff above.
- Labels `def:rhoD`, `def:Uent` (verified by the generator against all chapter labels); no new label. Citations `ArakiZsido2005`, `Longo2019Coherent`.

**File: `bib/namcg.bib`.** Unchanged from r1: append `bib176.bib` after a CRLF. POST is `bib-spliced-r1.bib` (sha1 4dedf199ac2cd2cc2a27206992862d8af826d25c, 42,375 B), recomputed by make176_r2.py and asserted byte-identical; it is reused, not rewritten.

**Stale passages elsewhere:** none.

## Verification scripts

Run from the repo root.

| Script | Checks | Expected invariant output |
|---|---|---|
| `python proposals/176-a-rank4-dm-second-quantization/edit176_r2.py` | reads pinned payload_src_r1.tex (sha1 699d8f36…); applies the four line replacements each exactly once as full lines; stale text gone; 4 stale-text controls fire; only lines 43, 59, 67, 72 change; display L68–71 unchanged; backslash bookkeeping | `changed lines (1-based): [43, 59, 67, 72]`; `backslashes r1 779 -> r2 825 (+46)`; `payload_src_r2.tex sha1 f08fa03b0ab35577d2cf7b9ec441572f88bd1247 9770 B` |
| `python proposals/176-a-rank4-dm-second-quantization/make176_r2.py` | r1 generator (diff vs make176.py: filenames, SRC pin, bib-POST reuse assertion, r2 block) — all r1 guards plus: 4 r2 tokens required exactly once, 4 r1 phrases asserted absent, with controls | `make176-r2.out` (lines below) |
| `python scripts/payload_kit.py selftest` | kit self-test | `SELFTEST PASS (23 positive controls fired; …)` (`selftest176-r2.out`) |
| `python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/176-a-rank4-dm-second-quantization/appH-spliced-r2.tex bib/namcg.bib=proposals/176-a-rank4-dm-second-quantization/bib-spliced-r1.bib --probe "therefore form a core for its generator" --probe "through the kernel above" --probe "Bose second quantization of the rank"` | out-of-repo compile over the current tree | `CERT PASS` (`cert176-r2.out`) |

dm176_sym.py and dm176_num.py are unchanged (sha1 651fa685…, ea98962a…) and need no re-run: no formula changed.

**Reproduction pack (pasted lines):**

```
PRE pin OK: sha1 5ad72b56adba3b04662ad1bac6bd46b6280db95f 1089361 B
BIB pin OK: sha1 1acf6e41562218d5eaf3053f09689bea3a2ccc37 41590 B
two-line anchor unique (single-line form has 9 hits); directly preceded by the item-174 closer: OK
payload_src_r2.tex: sha1 f08fa03b0ab35577d2cf7b9ec441572f88bd1247 9770 B
bib POST byte-identical to bib-spliced-r1.bib (reused, not rewritten)
BIB PRE 41590 B -> POST 42375 B (sha1 4dedf199ac2cd2cc2a27206992862d8af826d25c); 132 keys, all unique; POST = PRE + CRLF + bib176.bib
payload guards: CLEAN   (23 kit CTRL-FIRED; 11 item CTRL-FIRED; 3 negative controls silent; 12 BCTRL)
escape-survival: CLEAN; backslash count: source 825 = payload 825 (5 escape controls fired)
required-tokens (32): CLEAN (7 controls fired)
r2 tokens (4 required once, 4 stale absent): CLEAN (stale and required controls fired)
refs ['def:rhoD', 'def:Uent'] all defined in chapters/ (control: no-such-label undefined)
notation-collision (19 new symbols vs sec:status-A of PRE): CLEAN (controls fired)
reused-symbol definitions present in sec:status-A (11): CLEAN (control fired)
PRE   sha1 5ad72b56adba3b04662ad1bac6bd46b6280db95f  1089361 B
INS   sha1 5c3527b5a3e920705410c06d82335727278511d7  9854 B  CRLF=83
POST  sha1 90965513e28a9f7c50292fdbce09c8c4dffe3717  1099215 B
anchor PRE line 1172, POST line 1255; payload POST lines 1172-1254
POST recomputed by slicing and by replace(anchor, INS+anchor): OK
SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)
CERT: rc=[0, 0, 0, 0]; undefined citations 0, undefined references 0, multiply defined 0; bibtex Warning-- 0
      Overfull hbox: total 0, > 2.0pt 0, max 0.000pt; 509 pages; probes 1/1/1; git diff --check control FIRED; CERT PASS
```

Byte accounting: INS r2 − INS r1 = 9854 − 9403 = 451 = 9770 − 9319 (source growth; no line-count change, so no CRLF change). POST − PRE = 9854 = len(INS). No display or sentence needed splitting: the certificate reports zero overfull boxes.

**Script hashes (r2):** edit176_r2.py 90a0dda807e75d9558b44c41ab0c8b81d02fbbcd; make176_r2.py fb754d88be255cfc176a2644d17c60a1c2c3623c.

## Decisions Taken

1. **Findings 2 and 3 adopted** (recommended/optional): both block a stronger reading at no cost, and the cert shows no right-margin cost.
2. **"Replace L67–68" read as L67 only.** L68 is the display opener `\[`; the snippet ends "satisfy on it" and must be followed by the kept display, so replacing `\[` would break the display. The gatekeeper's instruction "keep the display L69–71 unchanged" is honoured with its opener.
3. **Bib reused, not regenerated to a new file**, per the dispatch; the generator recomputes it and asserts byte identity.

## Milestone assessment

Routine. No trigger applies (unchanged from r1; the gatekeeper's r1 verdict recorded MILESTONE: none).

## Status-label recommendation

Critical-path set (ch17 criterion and ledger): A, B, C, D1, E, F, G-derived, N. Only A is touched; unchanged. No label change.

## Author decision needed

None.

## Remaining open step

Unchanged from r1 (ranked derivation-first): (1) a vacuum from the matrices — Gaussian fluctuations about the rank-4 background, one-particle space End(𝓗) under the ad-action, tested for this standard pair; (2) region identification of the a-line and (0,1) with a region of Ω or of the emergent geometry, prerequisite for H_D; (3) equality 𝓜(𝓛_{(0,1)}) = 𝓜₁′ ∩ 𝓜₀ by a read duality theorem; (4) K₀ vs x₀ given H_quad; (5) mutual information with a multiplicity cutoff in υ; (6) bottom: Fermi functor. Added in r2: (7c) natural-domain versions of the two identities (closedness/self-adjointness of the right-hand sides) are not claimed and are not needed by any downstream statement.

## Special instructions for the gatekeeper

- Short re-check per review-r1 §"Recommended disposition": confirm the four-line diff, that L59/L67 match your snippets byte for byte (the generator's REQ2 tokens are your snippets), and that L68–71 are unchanged.
- Re-run `edit176_r2.py`, `make176_r2.py` and the cert command; expected hashes above.
- Same prohibitions as r1: no matrix-derived vacuum, no H_D/U_ent identification, no region of Ω, no equality with the relative commutant, no derivation of the dictionary assumption.
