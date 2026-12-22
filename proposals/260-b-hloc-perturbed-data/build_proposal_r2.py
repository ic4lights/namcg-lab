#!/usr/bin/env python3
"""Build proposal-r2.md from proposal-r1.md by exact, counted replacements (each old text must occur once) and by
inserting the bytes of payload_src_r2.tex as the LaTeX block. Run from the proposal folder."""
s = open('proposal-r1.md', encoding='utf-8').read()


def rep(a, b):
    global s
    n = s.count(a)
    assert n == 1, (n, a[:80])
    s = s.replace(a, b)


APPH = 'chapters/' + 'appH-microscopic-proofs.tex'

rep('# Proposal 260-b-hloc-perturbed-data, round 1\n\n## Result\n', r'''# Proposal 260-b-hloc-perturbed-data, round 2

## Result

### Round-2 revision (r1 -> r2)

Review-r1 verdict: ACCEPT WITH REQUIRED REVISIONS (F1-F3 major, F4 minor; no new mathematics required). All four
snippets A-D are applied verbatim (whitespace-normalised match asserted by `make_src_r2.py`). The only other change
to the payload source is a whitespace-only reflow of the edited text runs; the script asserts that the
non-whitespace byte stream equals the one after the snippet edits. The mathematics, scripts and numerical outputs
of r1 are unchanged.

| # | Finding | Location (r1) | r2 change | Where |
|---|---|---|---|---|
| 1 | F1 (major): headline tier stronger than item 259's | payload sentence "At first order about the constant block the local expansion ... is derived through the order \(s^{-1/2}\) ... only the proper-time limits remain." | snippet A: "the coefficients of the local expansion ... are thus obtained through the order \(s^{-1/2}\) ... only the proper-time limits remain once the remainder of the parametrix is bounded." | payload; Result (s^{-1} bullet, Consequence, Tier); Target-and-status classification; claims 3, 4, 7, 8; fork list; Milestone; Remaining open step |
| 2 | F2 (major): constant-ρ any-amplitude sentence not scoped to smooth data on the cover | payload "For such smooth \(G\), of any amplitude, the torus"; scope sentence "for smooth \(G\) with constant \(\rho\)" | snippet B, both places: "For such \(G\), of any amplitude, with data on the cover smooth across \(\Pi\), the torus"; "for \(G\) with constant \(\rho\) and data on the cover smooth across \(\Pi\)" | payload (2 places); Result "Beyond first order"; claims 5, 6; §5 scope note |
| 3 | F3 (major): region tied to the Jordan cut; ass:dictionary omitted | payload "The region is a region of the joint spectrum of the \(J_\mu\) ... uses Assumption~\ref{ass:emergent-op}," | snippet C: the region is a region of the chart of the Poisson limit, which uses `ass:dictionary`, since the Jordan cut is not constructed away from the constant block; G with the emergent metric via `ass:emergent-op` | payload; label-verification list (generator `USED` now includes `ass:dictionary`, verified defined at ch03 L346); Consequence; claim 8; fork list item 6 |
| 4 | F4 (minor): weight/E sentence false for kinked data | payload "The weight and \(E\) enter at order \(s^0\), ... this holds for every reading." | snippet D: weight and E do not enter the s^{-1} coefficient; for data smooth across Π they enter at s^0; the s^{-1} coefficient is the same for every reading | payload; Result s^{-1} bullet; claim 3 |
| - | tooling | r1 artifacts | New files only: `make_src_r2.py`, `payload_src_r2.tex`, `gen_payload_260_r2.py` (adds the `ass:dictionary` label check, 8 NEED_WS wording pins, 7 FORBID_WS withdrawn-wording guards and 8 new injected controls), `payload_r2_crlf.tex`, `appH-spliced-r2.tex`, `post_recompute_r2.txt`, `cert_260_r2_output.txt`, `check_quoted_260_r2.py`/`.out` and `build_proposal_r2.py`. r1 files are byte-unchanged (hashes in Verification). | Verification scripts |

### Result (as revised)
''')

rep('''  - The weight, E and the connection enter only at order s^0, or not at all.
  - It holds for all three readings of item 257's ρ_D. The doubled metric is continuous at ∂D, so the kinked doubled
    data give the same δA_G.''',
'''  - The weight, E and the connection do not enter it.
    - For data smooth across Π, the weight and E enter at order s^0, with E through the constant-endomorphism term
      recorded at L4059ff.
    - For kinked doubled data, the weight already enters at order s^{-1/2}, through the κ_σ term of item 259's
      functional (F4).
  - The s^{-1} coefficient is the same for all three readings of item 257's ρ_D. The doubled metric is continuous at
    ∂D, so the kinked doubled data give the same δA_G.''')

rep('''- **Beyond first order.** Take ρ constant, so that √G = ρ² is constant and E = 0. The scalar and ghost operators are
  then the Laplacian of G. For smooth G of any amplitude, the expansion exists (Mazzeo-Vertman, as in item 259), with
  C_0 = (1/12)(1/n − n) A_G/4π, G_0 = 0 and C_1 = 0.''',
'''- **Beyond first order.** Take ρ constant, so that √G = ρ² is constant and E = 0. The scalar and ghost operators are
  then the Laplacian of G.
  - *Covered.* G of any amplitude **with data on the cover smooth across Π**. This means reading R3 for any smooth G,
    and R1/R2 only when the doubled metric is smooth. In that case the expansion exists (Mazzeo-Vertman, as in item
    259), with C_0 = (1/12)(1/n − n) A_G/4π, G_0 = 0 and C_1 = 0.
  - *Not covered.* R1/R2 with G not P-invariant. There the doubled metric is kinked, so MV's smooth/polyhomogeneous
    hypothesis fails, and item 259's functional gives C_1 ≠ 0 through tr k_∥ and k_νν (F2).''')

rep('''**Consequence.**
- With constant proper-time limits, δS_D|_{Λ_UV²} = δA_G(∂D) Σ w_s tr I_s Λ_s²/48π. This holds for every reading and
  every smooth bounded D.
- At first order about the constant block, item 257's local expansion (H_loc) is therefore derived through s^{-1/2}.
- Item 256's small-ball fixed-volume equivalence at order Λ_UV² (stationarity ⇔ the linearised tree-level equation,
  on δρ = 0) now rests, of item 257's two hypotheses, only on the proper-time limits (H_Λ). It still also rests on the
  identifications ass:dictionary, ass:emergent-op and ass:lorentzian, and the E/F gates remain.''',
'''**Consequence (revised per F1 and F3).**
- With constant proper-time limits, δS_D|_{Λ_UV²} = δA_G(∂D) Σ w_s tr I_s Λ_s²/48π, at the parametrix tier. This holds
  for every reading and every smooth bounded D.
- At first order about the constant block, the **coefficients** of item 257's local expansion (H_loc) are thus
  obtained through s^{-1/2}, at the level of the frozen-model parametrix.
- No existence or remainder statement is given for dT_n/dε. This applies to the connection sector, nonconstant
  weight, E and kinked doubled data. It applies even to the smooth scalar sector, because differentiating the MV
  expansion in ε is not licensed (Decision D1).
- Item 256's small-ball fixed-volume equivalence at order Λ_UV² (stationarity ⇔ the linearised tree-level equation,
  on δρ = 0) therefore rests, of item 257's two hypotheses, only on the proper-time limits (H_Λ), **once the
  remainder of the density parametrix is bounded**.
- The equivalence also still rests on three assumptions, and the E/F gates remain:
  - ass:dictionary: the region is a region of the chart of the Poisson limit, because the Jordan cut is not
    constructed away from the constant block (appH L2997-3001);
  - ass:emergent-op: the diamond and emergent-metric identification;
  - ass:lorentzian: Π read as a time slice.
- Through ass:dictionary, Problem A gates the DERIVED label of this chain (ch17 L671-676).''')

rep('''- No bound is given here on the remainder of that parametrix.''',
'''- No bound is given here on the remainder of that parametrix.
- No existence statement is given for the expansion of dT_n/dε. Only its parametrix coefficients are derived (F1).''')

rep('''- **Classification.**
  - The H_loc first-order sub-lemma is DERIVED within the class, at the same tier as item 259.''',
'''- **Classification.**
  - The first-order coefficients of H_loc are derived within the class at the parametrix level. No remainder bound
    and no existence statement at first order are given.
  - The constant-ρ scalar/ghost statement, with data on the cover smooth across Π, is at item 259's tier: MV
    existence plus parametrix values.''')

rep('''**Pins.**
- `make_digest.py --check` printed DIGEST CURRENT''',
'''**Round 2.**
- *Pins, re-hashed live this round:* appH `dbfa6d127e668d5bc656860e80401b7c79dd1d72` (1,470,640 B) and bib
  `184f5bf78fc2629cce5652ed874ceb6d59ee7423` (43,674 B), both equal to PRE.
- *Additionally read for F3:*
  - `label_index.py ass:dictionary`: defined at ch03-matrix-action.tex L346;
  - appH L2795-2800, item 256's scope sentence: "The balls are regions of the chart of the Poisson limit, which uses
    Assumption~\\ref{ass:dictionary}";
  - appH L2900-2904, item 257's identical wording;
  - appH L2995-3002, where the Jordan cut "is not constructed here" when C^{μν} is not central.
- Snippet C matches the wording of L2798 and L2902-2903.

**Pins (round 1).**
- `make_digest.py --check` printed DIGEST CURRENT''')

rep('''**Label index.** I ran `python scripts/label_index.py` for ass:EE (defined ch06 L71), ass:emergent-op (ch08 L288) and
ass:lorentzian (ch04 L328). The payload uses them exactly as items 256-259 do.''',
'''**Label index.** I ran `python scripts/label_index.py` for ass:EE (defined ch06 L71), ass:emergent-op (ch08 L288),
ass:lorentzian (ch04 L328) and, in round 2, ass:dictionary (ch03 L346). The payload uses them exactly as items 256-259
do.''')

rep('''### 5. Beyond first order: constant ρ, scalar and ghost (imported existence, same tier as item 259)''',
'''### 5. Beyond first order: constant ρ, scalar and ghost (imported existence, same tier as item 259)

*Round-2 scope (F2).* Everything in this section requires the metric on the cover to be smooth across Π: reading R3
for any smooth G, and R1/R2 only for doubled metrics that are smooth. For a kinked doubled metric, MV's hypothesis
(h smooth or polyhomogeneous) fails, and item 259's functional gives C_1 ≠ 0.''')

rep('''1. **H_Λ, the proper-time limits from the matrix algebra.** This is now the only in-class hypothesis left under the
   Λ_UV² small-ball statement.''',
'''1. **H_Λ, the proper-time limits from the matrix algebra.** Together with the parametrix remainder (item 3 below),
   this is the in-class hypothesis left under the Λ_UV² small-ball statement.''')

rep('''3. **The remainder bound for the density parametrix.** An analytic upgrade of the tier, not a new direction.''',
'''3. **The remainder bound for the density parametrix.** An analytic upgrade of the tier, not a new direction. After
   F1 it is the second premise under the "only H_Λ remains" statement, so its practical importance rises.''')

rep('''5. **Second order, Dirac fields, Moyal corrections.** These change coefficients only. They are recorded, not proposed.''',
'''5. **Second order, Dirac fields, Moyal corrections.** These change coefficients only. They are recorded, not proposed.
6. **Jordan cut for perturbed or nonconstant Θ (added in round 2, F3).** It would replace the chart region, and with it
   the ass:dictionary dependence, by a region of the joint spectrum. It touches Problem A, which gates the DERIVED
   label.

I adopt review-r1's ranking as the derivation-first order:
1. H_Λ;
2. the remainder bound;
3. reading selection;
4. the Jordan cut for perturbed Θ;
5. the connection sector and nonconstant ρ beyond first order, and the rest.''')

rep('''| 3 | The s^{-1} coefficient of the first variation is m_0 tr I δA_G/4π; normal components of g, the weight and E do not enter it; same for all readings | derived (frozen model, exact contraction), given localisation as in item 259 |
| 4 | No s^{-1/2} at first order for data smooth across Π; the kink term for doubled R1/R2 data | derived at the first-order parametrix level (parity), same tier as item 259's C_1 = 0; remainder bound not proved |
| 5 | Constant ρ, smooth G of any amplitude: the expansion exists with O(\\|ln s\\|) remainder (scalar, ghost) | input: MV Thm 1.3/4.2, hypotheses checked at statement level |
| 6 | Same setting: C_0 = m_0 A_G/4π, G_0 = 0, C_1 = 0 | derived (frozen model, universality, parity), as item 259 |
| 7 | δS_D\\|_{Λ²} = δA_G Σ w tr I Λ²/48π for every reading, first order | conditional (constant proper-time limits; replica continuation) |
| 8 | Item 257's H_loc holds at first order through s^{-1/2}; of item 256's small-ball equivalence hypotheses only H_Λ remains | conditional (as 7; plus ass:dictionary, ass:emergent-op, ass:lorentzian for the reading) |''',
'''| 3 | The s^{-1} coefficient of the first variation is m_0 tr I δA_G/4π. The normal components of g, the weight, E and the connection do not enter it, and it is the same for all readings. For data smooth across Π the weight and E enter at s^0; for kinked doubled data the weight enters at s^{-1/2} (κ_σ) | derived at the parametrix level (frozen model, exact contraction), given localisation as in item 259 |
| 4 | No s^{-1/2} at first order for data smooth across Π; the kink term for doubled R1/R2 data | derived at the first-order parametrix level (parity), same tier as item 259's C_1 = 0; remainder bound not proved; existence at first order not established |
| 5 | Constant ρ, G of any amplitude, data on the cover smooth across Π: the expansion exists with O(\\|ln s\\|) remainder (scalar, ghost) | input: MV Thm 1.3/4.2, hypotheses checked at statement level; does not cover kinked doubled metrics |
| 6 | Same setting: C_0 = m_0 A_G/4π, G_0 = 0, C_1 = 0 | derived (frozen model, universality, parity), as item 259 |
| 7 | δS_D\\|_{Λ²} = δA_G Σ w tr I Λ²/48π for every reading, first order | conditional (constant proper-time limits; replica continuation; parametrix tier, with the remainder of the density parametrix not bounded) |
| 8 | The coefficients of item 257's H_loc are obtained at first order through s^{-1/2}; of item 256's small-ball equivalence hypotheses only H_Λ remains once the parametrix remainder is bounded | conditional (as 7; plus ass:dictionary for the chart region, the Jordan cut not being constructed away from the constant block; ass:emergent-op for the diamond and emergent-metric identification; ass:lorentzian for Π as a time slice) |''')

i0 = s.index('### E1: `' + APPH + '`, new paragraph (insert; nothing replaced)')
i1 = s.index('**Stale passages elsewhere.**')
pay = open('payload_src_r2.tex', encoding='ascii').read()
s = s[:i0] + '### E1: `' + APPH + '''`, new paragraph (insert; nothing replaced)

- **Anchor.** Insert immediately before the unique line
  `\\paragraph{The interface-deformed cone operator (model classification; not closure).}` (PRE L3126, count 1). The
  anchor is at a line start and is preceded by a blank line. The new paragraph then sits directly after item 259's
  paragraph (PRE L3015, "The relative heat trace at the constant block for a closed entangling surface…").
- **Byte source.**
  - `payload_src_r2.tex`: LF, sha1 c8810ac4f75caa5a60c75b6ba08382e1e96d8698, 8,177 B.
  - Converted to CRLF as `payload_r2_crlf.tex`: sha1 9f35d138f1047579a7e900541e88ce900fbbd4a7, 8,271 B, 93 CRLF,
    0 bare LF, 0 bare CR, ASCII, no BOM, 391 backslashes, ending with a blank line.
  - The file is authoritative; the block below is its content.
- **Changes from r1.** Only snippets A-D of review-r1 (table in Result), plus the whitespace-only reflow of the
  edited runs. Everything else is byte-identical to r1's source.
- **Other files.** No other passage is edited, and there is no bib change.
  - The only citation is the existing `MazzeoVertman2012`.
  - Labels referenced: `ass:EE`, `ass:emergent-op`, `ass:lorentzian` and `ass:dictionary`, all verified defined.
  - No new label.

```latex
''' + pay + '''```

''' + s[i1:]

rep('''| `python check_quoted_260.py` | 32 quoted tokens found verbatim in the saved outputs; 4 kink predictions from closed forms; CTRL1-3 | `QUOTE-CHECK ALL OK` (36 OK, CTRL1/2 FIRED, CTRL3 no payload decimals) |''',
'''| `python make_src_r2.py` (folder) | applies snippets A-D to `payload_src_r1.tex` (each old text count 1); whitespace-only reflow of edited runs; each snippet found verbatim (whitespace-normalised) exactly once; CTRL-SNIP | 5 lines `snippet A..D verbatim ... count 1`; `reflow of edited runs: whitespace-only change verified`; `CTRL-SNIP FIRED`; `wrote payload_src_r2.tex sha1 c8810ac4f75caa5a60c75b6ba08382e1e96d8698 8177 B` (saved: `make_src_r2.out`) |
| `python check_quoted_260_r2.py` (folder) | all r1 quoted tokens plus r2 hashes/cert lines found verbatim in saved outputs; 4 kink predictions from closed forms; CTRL1-3 (CTRL3 on `payload_r2_crlf.tex`) | `QUOTE-CHECK ALL OK` (43 OK, 0 MISS, CTRL1/2 FIRED, CTRL3 no payload decimals) |''')

rep('''| `python proposals/260-b-hloc-perturbed-data/gen_payload_260.py` (repo root) | PRE pins; anchor unique; kit guards; extra guards with 9 injected positive controls (backslash survival, decimals, NEED, FORBID, env, display balance, doubled backslash, status count, label text); POST by slicing | `payload guards: CLEAN`; every kit `CTRL-FIRED`; 9 `XCTRL-FIRED`; `POST recomputed independently by slicing: equal`; counts 17/11/11/11 |''',
'''| `python proposals/260-b-hloc-perturbed-data/gen_payload_260_r2.py` (repo root) | PRE pins; anchor unique; labels including `ass:dictionary`; kit guards; extra guards with 17 injected positive controls (r1's 9 plus `ws-missing`, `ws-withdrawn`, and one per withdrawn r1 wording: F1, F1b, F2a, F2b, F4a, F4b); POST by slicing | `payload guards: CLEAN`; 23 kit `CTRL-FIRED`; 17 `XCTRL-FIRED`, 0 DEAD; `POST recomputed independently by slicing: equal`; counts 17/11/11/11 (saved: `gen_output_r2.txt`) |''')

rep('''| `python scripts/payload_kit.py cert <scratch-outside-repo> ''' + APPH + '''=proposals/260-b-hloc-perturbed-data/appH-spliced-r1.tex` | compile certificate | `CERT PASS` |''',
'''| `python scripts/payload_kit.py cert <scratch-outside-repo> ''' + APPH + '''=proposals/260-b-hloc-perturbed-data/appH-spliced-r2.tex` | compile certificate | `CERT PASS` (saved: `cert_260_r2_output.txt`) |
| `python scripts/payload_kit.py selftest` | kit controls | `SELFTEST PASS (23 positive controls fired; ...)` |
| r1 generator / r1 quote-check (`gen_payload_260.py`, `check_quoted_260.py`) | still reproduce the r1 artifacts; kept for audit only | as in round 1 |''')

i0 = s.index('**Generator output (`gen_output_r1.txt`):**')
i1 = s.index('**Counterexample teeth.**')
s = s[:i0] + '''**Generator output (`gen_output_r2.txt`):**
- `PRE sha1 dbfa6d127e668d5bc656860e80401b7c79dd1d72 1470640 B`;
- the anchor is unique at PRE L3126, preceded by the item-259 paragraph at PRE L3015;
- `labels verified: ass:EE ass:emergent-op ass:lorentzian ass:dictionary`;
- `INS sha1 9f35d138f1047579a7e900541e88ce900fbbd4a7 8271 B CRLF=93`;
- `POST sha1 4da99e2b7bcf311439c8d0853b28e1a3f3f15f12 1478911 B`, which is 1,470,640 + 8,271;
- the payload sits at POST L3126-3218, and the anchor at POST L3219.

**Independent POST recompute (`post_recompute_r2.txt`, by plain slicing outside the kit):**
- `PRE sha1 dbfa6d127e668d5bc656860e80401b7c79dd1d72 1470640 anchor count 1`, with the anchor preceded by
  `\\r\\n\\r\\n`;
- `INS sha1 9f35d138f1047579a7e900541e88ce900fbbd4a7 8271 B CRLF 93 bareLF 0 bareCR 0 nonascii 0 BOM False
  backslashes 391 ends CRLF CRLF True`;
- `POST (independent slice) sha1 4da99e2b7bcf311439c8d0853b28e1a3f3f15f12 1478911 == spliced file: True == PRE+INS
  bytes: True`;
- `src->payload: LF->CRLF only: True`.

**Certificate (`cert_260_r2_output.txt`):**
- input `4da99e2b7bcf311439c8d0853b28e1a3f3f15f12 ''' + APPH + ''' (1478911 B)`;
- rc = [0, 0, 0, 0];
- `undefined citations: 0, undefined references: 0, multiply defined: 0`, and bibtex 0 warnings;
- `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`;
- 611 pages;
- the diff-check control FIRED, and the scratch trees were removed;
- `CERT PASS`.

**Artifact hashes (sha1).**
- *r1, byte-unchanged:*
  - `payload_r1_crlf.tex` 698686f8…;
  - `appH-spliced-r1.tex` 39470856…;
  - `gen_payload_260.py` 2f8a262d…;
  - `check_quoted_260.py` 682a3ed7…;
  - `payload_src_r1.tex` e09e8a15….
- *r2:*
  - `make_src_r2.py` 52d45176…;
  - `payload_src_r2.tex` c8810ac4…;
  - `gen_payload_260_r2.py` 1e55d262…;
  - `check_quoted_260_r2.py` efa61f98…;
  - `payload_r2_crlf.tex` 9f35d138…;
  - `appH-spliced-r2.tex` 4da99e2b….

''' + s[i1:]

rep('''## Milestone assessment''', '''- **D6 (round 2). Apply snippets A-D verbatim.** I checked each against the source and found none wrong:
  - A matches the tier actually supported: parametrix coefficients, with no first-order existence or remainder.
  - B is needed because the R1/R2 doubled metrics of a non-P-invariant G are kinked, which violates MV's smoothness
    hypothesis.
  - C matches the integrated wording of items 256/257 (L2798, L2902-2903) and the Jordan-cut caveat at L2997-3001.
  - D is required by the κ_σ term of item 259's functional.

  *Rejected:* re-deriving a first-order remainder bound in this round to keep the r1 headline. That lies outside the
  "no new mathematics" scope of the revision, and it is recorded as open avenue 3.
- **D7 (round 2). New r2 files only.**
  - The r1 artifacts are kept byte-unchanged for audit.
  - `make_src_r2.py` builds the r2 payload source mechanically from r1's, with a whitespace-only reflow (asserted).
  - Source lines stay ≤ 118 characters, except the `\\paragraph` line and one display line, both unchanged from r1.

## Milestone assessment''')

rep('''- *What it is.* A derivation-grade input: H_loc at first order, which item 256/257's Λ_UV² small-ball statement
  consumes.''', '''- *What it is.* A derivation-grade input at the parametrix tier: the first-order coefficients of H_loc, which item
  256/257's Λ_UV² small-ball statement consumes. No remainder bound is given.''')

rep('''- *Not M1.* B's missing step, fixed-volume tensor-block stationarity derived from the microscopic dynamics with
  ass:EE removed, still needs H_Λ, the identification with ass:EE (E-gated) and the coefficient value (F-gated).''',
'''- *Not M1.* B's missing step is fixed-volume tensor-block stationarity, derived from the microscopic dynamics with
  ass:EE removed. It still needs:
  - H_Λ;
  - the parametrix remainder bound;
  - ass:dictionary removed (A-gated);
  - the identification with ass:EE (E-gated);
  - the coefficient value (F-gated).''')

rep('''- **For Problem B on this route.**
  - H_Λ: proper-time limits supplied by the matrix algebra, with the value F/N-gated.''',
'''- **For Problem B on this route.**
  - H_Λ: proper-time limits supplied by the matrix algebra, with the value F/N-gated.
  - The remainder bound of the density parametrix (also listed under H_loc). It is now an explicit premise of the
    "only the proper-time limits remain" sentence.''')

rep('''  - Nonconstant Θ for the Jordan cut.''',
'''  - The Jordan cut for perturbed or nonconstant Θ, which would remove the ass:dictionary dependence of the region.''')

rep('''- **Must not be asserted:**
  - that H_loc is proved beyond first order outside the constant-ρ scalar and ghost class;''',
'''- **Round 2: re-check** that:
  - snippets A-D appear verbatim (`make_src_r2.out`, and the generator's `ws-missing` guard);
  - no withdrawn r1 wording survives (the `ws-withdrawn` guard, with six per-wording controls);
  - the Consequence and claims 3-8 above match the payload tier.
- **Must not be asserted:**
  - that the expansion of dT_n/dε exists at first order, or that H_loc is derived (rather than its coefficients
    obtained at the parametrix level);
  - that the constant-ρ any-amplitude statement covers kinked doubled metrics;
  - that the region is a region of the Jordan cut away from the constant block, or that the chain avoids
    ass:dictionary;
  - that H_loc is proved beyond first order outside the constant-ρ scalar and ghost class;''')

rep('''  - Insert the bytes of `payload_r1_crlf.tex` (sha1 698686f8…, 7,902 B) immediately before the unique anchor line.
  - Verify POST `39470856f5f03f48e7b662c14c43e3024a45956b` (1,478,542 B).
  - Equivalently, copy `appH-spliced-r1.tex` after confirming the PRE.''',
'''  - Insert the bytes of `payload_r2_crlf.tex` (sha1 9f35d138f1047579a7e900541e88ce900fbbd4a7, 8,271 B) immediately
    before the unique anchor line. Do not use the r1 payload.
  - Verify POST `4da99e2b7bcf311439c8d0853b28e1a3f3f15f12` (1,478,911 B).
  - Equivalently, copy `appH-spliced-r2.tex` after confirming the PRE.''')

rep("**Tier.** The tier is the same as item 259's.", "**Tier (revised per F1).** For the coefficient values the tier is item 259's. It is weaker for existence: item 259\nhad MV existence with an O(|ln s|) remainder, while here only the constant-ρ class with data on the cover smooth\nacross Π has it.")
assert 'payload_r1_crlf.tex` (sha1' not in s
open('proposal-r2.md', 'w', encoding='utf-8', newline='\n').write(s)
print('wrote proposal-r2.md', len(s.encode()), 'B')
