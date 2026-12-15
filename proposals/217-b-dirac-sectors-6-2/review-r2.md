VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
I am accepting r2. It makes every required r1 change exactly, the mathematics verified in r1 is unchanged, and the full reproduction pack, my independent byte recomputation and the out-of-repo compile certificate all pass. The P_*-defined ρ_D is now stated as a condition throughout.

## Source reading
- **Method:** digest plus targeted reads. No full scan was done.
  - Ordinal 141 is not a 3(a) ordinal; the next full scan falls at 143.
  - r2 changes no definition, assumption, scope statement or status passage, so 3(c) does not fire.
  - The added M1 sentence records a condition on the package's own new construction. It leaves the recorded bosonic P definition at appH L2701 as it is. My r1 answer (b) stands.
- **appH:** re-hashed `a3865d5627f1a11570622a5d6f652ca6f6ad0bd4`, 1,317,914 B, which equals PRE. The only dirty file under chapters/ or bib/ is appH, from items 211-216 as expected.
- **Unreadable files:** none.
- **Read this round:**
  - review-r1.md
  - payload_r1_r2.diff
  - proposal-r2.md: Decisions, the m3 notes, the pack table and the ledger wording
  - payload_src_r2.tex in full
  - JOURNAL.md, round-2 entries
  - the PRE anchor context at L2928, with the preceding item-216 closer
  - the label definitions: ass:dictionary at ch03:346, ass:EE at ch06:71, ass:emergent-op at ch08:288

## Claim under review
The claim is the same as in r1. In the stated class (Poisson limit, Gaussian order, one loop, α=1, radial block, first order in t, Yukawa couplings dropped, recorded replicas at integer n):
- **P no-go.** P does not preserve the background Dirac kernel.
- **P_*.** P_* is the unique symmetry of the background whose chart part is x²→−x².
- **Lifts.** The doubled data do not depend on the spinor lift.
- **H1.** With ρ_D *defined with P_\** (now an explicit condition), H1 is derived along rotation-invariant directions for every n_D. At (6,2), given H2, −4Y/24π is the response of the fixed-state replica.
- **Inversion count.** Under L, the (−,−) combination has no Λ²_UV term and no log term.

**Target:** Problem B, quoted verbatim from appH L2203-2205: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived." This matches ch17 L121, "CRITICAL PATH; OPEN". There is no discrepancy.

## r1 findings re-verified

**M1 (major): CLOSED.**
- My r1 snippet appears verbatim, once, right after "…and it also preserves the bosonic coefficient fields." I checked this byte-exactly: 392 B, built with bytes([92]).
- The researcher's extra edit, "With \(\rho_D\) defined with \(P_\ast\), the first of the two hypotheses…", is correct, and with it the change is sufficient. Without it, that sentence would read as H1 being derived for every n_D on the strength of the pairing alone. Now it carries the condition locally.
- I checked every remaining sentence:
  - None calls P_* the conjugation. "is the conjugation", "the conjugation of the" and "derived rather" all occur 0 times.
  - None makes H1 unconditional for n_D>0.
  - "applies … with P_* in place of P" and "c_{--}=0 for the whole content" are statements about P_*-built objects inside that sub-paragraph.
  - The (6,2) sentence already said "ρ_D defined with P_*".
  - The closing scope paragraph lists "the pairing P_*" among the conditions.
- The proposal text now uses "forced among background symmetries with chart part x²→−x²; its identification with the conjugation of the half-space state is not derived" (L30, L50, L64, L253, L296). "derived rather than chosen" survives only where L24 and L30 describe its removal.
- I re-checked the substance of the snippet's last clause. Where c_{--}=0 for a pairing, its image of the direction equals the direction, so the doubled data are δ itself under either P or P_*. The first-order replica data therefore coincide.

**m1: CLOSED.** The payload now reads "in each of the three recorded replicas"; the old wording is absent.

**m2: CLOSED.** The payload now reads "In the four-dimensional Clifford algebra a Dirac mass…".

**m3: not bundled, accepted.** The package stays insert-only. The L2748 phrase repair ("…of the bosonic sectors") is queued as a separate replace-type package with its own pins. This is a reasonable split: it is a tier-audit repair of existing prose, not a correctness issue in this payload.

**Inverse replacement.** I removed the snippet from payload_src_r2.tex and reversed the three wording edits (each matched exactly once). The result is byte-identical to payload_src_r1.tex, so nothing else changed.

## Checks performed

**Reproduction pack, re-run by me:**

| Script | sha1 prefix | Result |
|---|---|---|
| make217_r2.py | be58e7c2 | rc 0. Guards CLEAN; 25 content pins; replaced-wording guard (7 tokens); M1-condition guard. All controls fired: escape survival, label, anchor uniqueness, blank-line join, idempotence, plus the kit's 23 controls. It regenerated pins_r2.txt and splice-r2.txt byte-identical to the submitted ones, and appH-spliced-r2.tex = 30fc1acf…. |
| test_pins_r2.py | 3aac9ece | ALL PINS VERIFIED; the mutation controls fire. |
| cert217_r2.py | 52bffcdb | CERT217-R2 PASS. pdflatex, bibtex, pdflatex, pdflatex: rc all 0. 0 undefined citations or references, 0 multiply defined. Overfull: 0 in total, 0 above 2pt, max 0.000pt. 569 pp. The diff-check control fired. 14 probes each occur once in the PDF; 7 negative probes occur 0 times; closer count 15 in both PDF and source. |
| payload_kit.py selftest | — | SELFTEST PASS (23). |

**Independent byte recomputation** (my own script, scratchpad `gk2/chk.py`):

| Item | Value |
|---|---|
| SRC | a07099dd53be8c3478dd3130815baaf7c4442557, 7,255 B, 0 CR |
| Backslashes (counted with bytes([92])) | 328 in r1, 347 in r2 |
| Control bytes | 0 |
| INS | b75ea0244e0af6fc7722fbcb0acfc0c3952f5162, 7,271 B, 15 CRLF |
| Anchor | two-line "\paragraph{Nearest published statements…" + "The nearest published analogues compute entanglement", unique, at PRE L2928, directly after the item-216 closer and blank line |
| POST | `pre[:i]+INS+pre[i:]` = 30fc1acf7da877a93f1a4fdc0c39f9015a86a272, 1,325,185 B, byte-equal to appH-spliced-r2.tex |
| Closer "Problem~B remains open and PROGRAMME CONDITIONAL." | 14 → 15 |
| Status tokens (OPEN, CRITICAL, DERIVED), \label, \cite | none |
| \ref targets | ass:dictionary, ass:emergent-op, ass:EE, each defined once |
| New probe strings in live chapters and top-level .tex | 0 hits |

**Mathematics.** The r1 re-derivation (explicit Cl(4) check, uniqueness of P_1, lift independence, gluings, the I count) and sym217 (61/61) and lattice217 (48/48 at two seeds, plus my seed 55123) still apply: r2 changes no mathematical statement. No citations were added, so citecheck does not apply.

## Findings
None blocking, major or minor.

Note for the integrator: the ledger ## 217 entry must use the M1 wording given at proposal L296 and must not use "derived rather than chosen".

## Scope of what is established
**Proved, exactly, within the class:**
- the P no-go at zeroth order, for every Clifford lift;
- uniqueness of P_*;
- invariance of the coefficient fields under P_*, R_π, the rotations and I;
- lift independence (linear, antilinear and adjoint lifts);
- action of the scalar-monodromy maps on the cover;
- the Dirac version of the lemma with P_*;
- Clifford-graded inversion parity;
- the 10d paired lift.

**Conditional:**
- H1 along rotation-invariant directions for every n_D. This needs ρ_D defined with P_*, ass:dictionary and ass:emergent-op.
- −4Y/24π at (6,2), which additionally needs H2.
- The absence of Λ² and log terms, which needs L.

The status is PROGRAMME-CONDITIONAL.

**Not established:**
- which pairing conjugates the half-space state;
- replica selection (gated on A);
- the d=1 and finite terms;
- second order in t, non-radial backgrounds, edge modes, Moyal corrections, the measure, the modular flow;
- stationarity and Assumption EE.

Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. There is no label change.

**No-go class (P):** the pairing acts on the chart and the matrix index with the same reflection; the kernel is linear in Θ; Θ^12≠0 on the slice; Yukawa couplings dropped.

## Open avenues (ranked)
1. Derive the conjugation of the half-space state from the matrix theory or from the emergent tangent-frame reflection. ΘP_2Θ^{-1}=P_1 points to P_*. This would discharge the M1 condition and is the top avenue not gated on A.
2. Replica selection at (6,2), 0 versus −4Y (gated on A).
3. Prove L, now including the Dirac part.
4. The d=1 Σ-datum along (−,−) directions.
5. Second order in t, where Clifford-even structures enter.
6. The m3 follow-up: a byte-safe scope repair of the L2748 "Pairing" sentence.
7. (Bottom) The recorded P for Dirac fields, a transition-type object.

## Recommended disposition
Integrate as-is: insert-only, before the unique anchor. Pins:

| Pin | Value |
|---|---|
| PRE | a3865d5627f1a11570622a5d6f652ca6f6ad0bd4 (1,317,914 B) |
| SRC | a07099dd53be8c3478dd3130815baaf7c4442557 (7,255 B) |
| INS | b75ea0244e0af6fc7722fbcb0acfc0c3952f5162 (7,271 B, 15 CRLF including the trailing blank line) |
| POST | 30fc1acf7da877a93f1a4fdc0c39f9015a86a272 (1,325,185 B) |
| Anchor | PRE L2928; payload at POST L2928-2942 |
| B closer | 14 → 15 |

The integrator must re-hash PRE before splicing.

Relevant files:
- C:/Users/redgi/Projects/namcg-lab@gpu/proposals/217-b-dirac-sectors-6-2/payload_src_r2.tex
- C:/Users/redgi/Projects/namcg-lab@gpu/proposals/217-b-dirac-sectors-6-2/appH-spliced-r2.tex
- C:/Users/redgi/Projects/namcg-lab@gpu/proposals/217-b-dirac-sectors-6-2/pins_r2.txt
- C:/Users/redgi/AppData/Local/Temp/claude/s/770595257545/scratchpad/gk2/chk.py

## Corrected snippet
None needed.

END OF REVIEW 217-r2
