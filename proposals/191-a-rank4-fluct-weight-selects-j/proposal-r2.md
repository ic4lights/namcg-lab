# Proposal 191-a-rank4-fluct-weight-selects-j, round 2

Revision round on `review-r1.md` (VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none |
FLAGS: RESEARCHER-DECISION | PROGRESS: first | OPEN: 0/0). Both required findings F1 and F2 are
applied with the gatekeeper's verbatim corrected text. **No mathematics changed**: claims C1–C9
keep their r1 classification, the honest narrowing is byte-identical, and the payload differs from
r1 in exactly two sentences (+44 B).

## Result

The r1 bounded negative is unchanged and now carries the two prescribed wording tightenings:

1. **F2 (payload line 8).** The comparison-side conclusion is limited to the left-hand side and
   the charge it carries. The r1 tail "so it selects none." asserted a conclusion about the modular
   comparison *as a whole*, which would additionally require the right-hand side `−ln Δ_M` not to
   single out a member — that is claim **C9, recorded UNRESOLVED and not claimed**. The corrected
   tail is "so the charge on that side selects no member.", which asserts only what C6 verifies.
2. **F1 (payload line 9).** The subject is qualified to match the "because" clause. The r1 subject
   "a matrix-integral weight on the fluctuation space" was broader than the verified claim, because
   the Gaussian weight `exp(−cS_2)` **is** a definable matrix-integral weight — the payload's own
   line 4 says so (definable but blind). The corrected subject is "a matrix-integral weight built
   from traces of transferred operators", which is exactly the class the divergence argument covers.

Everything else — the tensor-factor separation, the recorded-degeneracy citation, the trace
divergence, the item-155 class distinction, the "In sum" conclusion, the exact-determination
sentence and the scoped closer "and close nothing in Problem~A." — is byte-identical to r1.

**This closes nothing in Problem A.** No input is removed. Problem A stays
`OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL`.

## Target and status

Unchanged from r1 (re-read live this round; the tree has not moved since the r1 pins).

- **Problem.** Problem A: matrix-to-modular map (appH `sec:status-A`, L12–20).
- **Current status, re-read live at PRE L15–20:** `Status: OPEN. Priority: CRITICAL PATH for the
  matrix-derived label. Completion: PROGRAMME CONDITIONAL.`
- **Chapter 17 gating.** ch17 L671–676: Problems A and E are not placed in the critical-path
  sequence; each removes a premise (`ass:dictionary`, `ass:lorentzian`) that several items use.
  ch17 L693–710: the label *Completed infrared derivation (matrix-derived)* applies only if all
  critical-path problems are DERIVED.
- **Original target of this edge** (frontier `A.map.rank4-fluct-weight-selects-j`, rank 4,
  chain-4 head, state `untried`): review-182-r1 avenue 2, verbatim at review-r1.md L152 — "A
  matrix-integral weight about this point that selects j_P, or some other j_V. This would replace
  input (a)."
- **Dependencies.** Downstream of items 188–190; constrained by the item-155 measure-triple bounded
  class (appH L376–399) and by the adversary-P A4 divergent-trace hazard.
- **Classification: PROGRAMME-CONDITIONAL.** A sub-lemma of the Missing step (appH L1605–1612), not
  the Missing step. DERIVED only in the sense of a bounded negative with a stated hypothesis class.

## Source reading

**Digest + targeted reads.** `scratch/digest.md` header read (head `d50e162`, tree-hash
`c6ea7360759dbb18`, chapters-hash `704ea7bbf0556f6d`, `dirty-chapters: yes`, 30 files). Its appH
entry (`a3d636ceb300`) matches neither the live raw bytes (`a003755ca56f`) nor any normalised form,
so **the digest is stale for appH**, exactly as recorded in review-r1.md. I did not regenerate it
(that would write `scratch/`, outside this proposal folder). The neutralisation is the one the
gatekeeper used and the one this round repeats: **every load-bearing pin was re-hashed against the
live working tree before use, and every passage relied on was read from the live tree.**

Read in full this round: `CLAUDE.md`; `review-r1.md` in full (all findings, the recommended
disposition and both Corrected-snippet blocks); `proposal-r1.md` in full; the nine r1 artifacts other than the 1,166,979 B
`appH-spliced-r1.tex` and the two saved script-output files, which were hashed and
byte-compared rather than read line by line;
`scripts/payload_kit.py` in full (guard, splice and certificate semantics); the item-189 r2
supersession precedent (`apply_f1_r2.py` and `splice-r2.txt` in full, and the r1/r2 payload
sources as a byte diff); the live PRE anchor region L1601–1611 read in full, and the
protected lines L1566, L1569, L1590, L1592, L1602–1604 byte-compared line-by-line
against the r2 POST rather than re-read (they are unchanged, which is the property under test).

**Live pins, re-hashed before any use** (the tree is dirty since the author's commit `d50e162`):

| file | sha1 | bytes | CRLF lines |
|---|---|---|---|
| `chapters/appH-microscopic-proofs.tex` (PRE) | `a003755ca56f31bee5e49fb0fc8678d1def67197` | 1,162,614 | 5,944 |
| `bib/namcg.bib` (untouched) | `998b517f4569af2a6923c067ed5ec48f603ab4f3` | 42,597 | — |

Both match the dispatch pins and the r1 pins exactly. The PRE was re-hashed a third time after the
last run and is still `a003755ca56f…` / 1,162,614 B / 5,944 CRLF: **nothing outside this proposal
folder was written.** Protocol 3(c) does not fire: the payload is insert-only, adds no `\label`, no
definition, no assumption, no scope statement and no status passage (verified by the negative pins
and the kit guards). No full scan is claimed.

## Research and reasoning

### The two findings and what each correction does

**F2 (payload line 8) — the comparison side.** The r1 sentence ended

> …and the modular comparison therefore has a left-hand side that does not depend on the member,
> **so it selects none.**

The first clause is C6 and is solid: the charge acts on the `H` factor alone (appH L1589), is
independent of the measurable field `υ ↦ e_υ` (L1469, L1500), and the transfer identity, the
content of the lifting rule on the transfer form and the item-190 confinement are statements about
the `H` factor. The second clause is a conclusion about the comparison **as a whole**. To assert
it one would also need the right-hand side `−ln Δ_M` not to single out a member, and that is C9,
which proposal-r1 records as **UNRESOLVED and explicitly not claimed** (the algebra `M` and the
state `Ψ_F` are not analysed for the `V`-twisted spaces). The correction removes the
comparison-wide conclusion and keeps the left-hand-side conclusion:

> …and the modular comparison therefore has a left-hand side that does not depend on the member,
> **so the charge on that side selects no member.**

C6's verified content is exactly preserved; C9 stays honestly open. No new assumption is imported.

**F1 (payload line 9) — the definability obstruction.** The r1 sentence began

> **A matrix-integral weight on the fluctuation space** is moreover not definable from the recorded
> data, because the Hilbert--Schmidt trace of a transferred operator is `Tr(A) dim K`, which
> diverges…

The subject is broader than the verified claim: the Gaussian weight `exp(−cS_2)` is a definable
matrix-integral weight, and the payload's own line 4 says the Gaussian weight is definable and
blind. The "because" clause and the proposal-r1 C5 narrative both scope the non-definability to
**trace-built** weights. The correction aligns the subject with the clause:

> **A matrix-integral weight built from traces of transferred operators** is moreover not
> definable from the recorded data, because the Hilbert--Schmidt trace of a transferred operator is
> `Tr(A) dim K`, which diverges as `dim K = ∞`, and no regulated trace on the fluctuation space is
> defined in this appendix.

This also removes the literal tension between line 9 and line 4 that F1 identified. The divergence
argument, the eight closers recording that no regulated trace is treated, and the independence of
this component from components 1–2 are untouched.

### Wording decision (the RESEARCHER-DECISION flag)

**Both corrections use the gatekeeper's verbatim snippets.** This is not a paraphrase decision:
`apply_f1f2_r2.py` extracts the two corrected sentences programmatically from `review-r1.md`
(line 95 for F1, line 100 for F2, with the review file pinned to
`0b3b2c9307972893a8856ee94a5273fe982d5ea5`), applies them as minimal fragment replacements to the
r1 source, and then **asserts that the resulting lines 8 and 9 are byte-identical to those
snippet lines**. Fidelity to the review is therefore machine-checked, not asserted.

- **F1 → payload line 9** (review-r1.md L95). **F2 → payload line 8** (review-r1.md L100).
- **Rejected alternative 1 — keep the r1 wording.** The gatekeeper strongly discourages it and it
  is right: it overstates the verified content on both sides (a comparison-wide "selects none"
  requiring unresolved C9, and a definability claim about a class that includes a definable
  weight).
- **Rejected alternative 2 — the "equally-accurate alternative" for F2** ("…so that left-hand side
  carries no selection of the member."). It is accurate and would satisfy F2, but the verbatim
  snippet is preferred, and using it removes any question of paraphrase fidelity at zero cost.

### The exact r1 → r2 payload byte diff

`payload_src` is pure LF on disk, 13 lines, no trailing newline, ASCII, no BOM — the same form in
both rounds. The diff is **lines 8 and 9 only**; every other line is byte-identical (asserted by
`apply_f1f2_r2.py`, which reports `changed lines [8, 9]`).

```diff
--- payload_src_r1.tex
+++ payload_src_r2.tex
@@ -8 +8 @@
-The same blindness holds on the comparison side: the charge does not depend on the multiplicity,
-the transfer identity and the content of the lifting rule on the transfer form are statements about
-the \(\mathcal H\) factor, and the modular comparison therefore has a left-hand side that does not
-depend on the member, so it selects none.
+The same blindness holds on the comparison side: the charge does not depend on the multiplicity,
+the transfer identity and the content of the lifting rule on the transfer form are statements about
+the \(\mathcal H\) factor, and the modular comparison therefore has a left-hand side that does not
+depend on the member, so the charge on that side selects no member.
@@ -9 +9 @@
-A matrix-integral weight on the fluctuation space is moreover not definable from the recorded data,
-because the Hilbert--Schmidt trace of a transferred operator is \(\operatorname{Tr}(A)\dim\mathfrak
-K\), which diverges as \(\dim\mathfrak K=\infty\), and no regulated trace on the fluctuation space
-is defined in this appendix.
+A matrix-integral weight built from traces of transferred operators is moreover not definable from
+the recorded data, because the Hilbert--Schmidt trace of a transferred operator is
+\(\operatorname{Tr}(A)\dim\mathfrak K\), which diverges as \(\dim\mathfrak K=\infty\), and no
+regulated trace on the fluctuation space is defined in this appendix.
```

(The diff above is re-wrapped for readability; each side is ONE physical line in the source. The
machine-checked diff is two changed lines out of 13.)

**Byte delta: +44 B total** — F2 tail `so it selects none.` (19 B) → `so the charge on that side
selects no member.` (45 B), **+26 B**; F1 subject `on the fluctuation space` (24 B) → `built from
traces of transferred operators` (42 B), **+18 B**. Line counts unchanged (13 LF lines, 14 CRLF
lines after normalisation).

### What did NOT change

- No mathematics. The tensor-factor commutation `U_V O = O U_V`, the functional invariance
  `F(U_V a) = F(a)`, the trace factorisation `Tr(Y(A⊗1)Y*) = Tr(A)·dim K` and its divergence are
  the r1 derivations, verified by the same unchanged scripts (whose outputs are byte-identical).
- No claim reclassification. C1–C9 below are reproduced verbatim from proposal-r1.md.
- The honest narrowing (payload line 13: "They do not derive the selection, remove the symmetry
  input, re-derive the recorded invariance of `S_2` from the factorization, treat a regulated
  trace, interactions or symbols of higher degree, select `o` or the vacuum, identify
  `−iK_0` or `dΓ_F(k)` with `H_D` … or with `U_ent`, derive the dictionary assumption, and close
  nothing in Problem~A.") is byte-identical.
- The "In sum" conclusion (line 11), the exact-determination sentence (line 12), the heading
  (line 1), the keep-list (line 2), the recorded-invariance citation (line 3), the definable-but-
  blind line (line 4), the tensor-structure lines (5–7) and the measure-class distinction (line
  10) are byte-identical.
- No new citation, no new number (rule 7): the corrected sentences introduce none. The only
  references used remain `def:rhoD` and `def:Uent`, both verified to exist (ch06 L133, L293).
- No status, priority or completion language; no process language; no `\label`; no `\cite`.

### Comparison with the original target

Unchanged from r1. The original target asked for a weight that **selects**; the result is that no
recorded weight **can** select, with the hypothesis class stated exactly. The target is not met; it
is bounded, and the ranked relaxations are listed under "Remaining open step".

## Claim classification

Identical to proposal-r1.md. **No claim changes class in r2**; the two corrections narrow wording
to match the class already assigned.

| # | Claim | Class |
|---|---|---|
| C1 | The family `Y(1⊗V)Y*` leaves `S_2` invariant; `j_P` is selected only by the stabilizer symmetry | **Established, cited** (appH L1374; not re-derived here) |
| C2 | Recorded operators act on the `H` factor, the family on the `K` factor; they commute | **Established derivation** from recorded structure (L1349, L1374, L1476–1487, L1538, L1589); verified |
| C3 | Every functional of the fluctuation built from the recorded operators is family-invariant; a separating functional would have to see `K` | **Conditional** on C2; verified in a finite-dimensional tensor model |
| C4 | `Tr_HS(Y(A⊗1)Y*) = Tr(A)·dim K` diverges; no regulated trace is defined | **Established, cited** (L1502–1506) + **verified** consistency |
| C5 | A matrix-integral weight on the fluctuation space is not definable from the recorded data | **Conditional** on C4 and on the absence of a regulated trace |
| C6 | The comparison's left-hand side is member-independent; the comparison selects none | **Conditional** on C2/C3 and on the charge paragraph |
| C7 | The item-155 bounded class covers a different selection and does not cover `j_V` | **Established, cited** (L376–399, read in full) |
| C8 | appH's trace-form `S_2` and the tensor inner product identify on the fluctuation space | **Unresolved** — recorded as a remaining step, not claimed |
| C9 | The right-hand side `−ln Δ_M` is member-independent | **Unresolved** — not claimed |

Two notes on how r2 interacts with this table, both in the direction of honesty:

- **C5.** The r1 payload sentence stated C5 with an unqualified subject. The r2 payload states it
  for the trace-built class, which is the class C5's own "because" clause covers. The *table row*
  for C5 is unchanged; the payload now records the claim at exactly the scope the row describes.
- **C6.** The r1 payload sentence extended C6 to "the comparison selects none". The r2 payload
  states only the left-hand-side / charge conclusion, which is the first half of the C6 row. The
  second half ("the comparison selects none") is **conditional on C9** and stays out of the
  payload, as C9's row already says.

No claim is a phenomenological input or a fit.

## Proposed changes

One file, one insert-only hunk, the same anchor and the same insertion point as r1. **No existing
sentence is edited, removed or replaced.**

### `chapters/appH-microscopic-proofs.tex`

- **Anchor** (unique two-line; the heading alone occurs **9** times raw and must never be used):
  - first line: `\paragraph{Missing step.}`
  - second line begins: `An error-controlled identification of the algebraic inclusion generated`
  - live at **PRE L1605–1606**; the two-line anchor occurs exactly once (re-verified this round).
- **Insertion point:** immediately before the anchor, consuming the anchor's preceding blank line
  per the canonical join. The payload ends `CRLF CRLF`.
- **What is kept:** everything outside the payload byte-identical. appH L1566, L1569, L1590,
  L1592, L1602–1604 were re-compared line-by-line against the r2 POST and are byte-identical.
- **Payload:** `payload_src_r2.tex` (LF on disk), 13 lines, one paragraph, 14 CRLF lines after
  normalisation. Same heading as r1. Same scoped closer. No `\label`, no `\cite`, no status or
  priority language, no fixed critical-problem list, no process language.
- **Byte chain:** PRE `a003755ca56f31bee5e49fb0fc8678d1def67197` (1,162,614 B, 5,944 CRLF lines) →
  POST `068856a96b40b2618e7d4c11cbcccf3605100635` (1,167,023 B, 5,958 CRLF lines). INS (CRLF;
  splice this form, never the LF source) `0846dc582f9e605db898bdb958570aacb854a5cd` (4,409 B,
  CRLF 14). LF source `209a52f7a81e6894114fda08d831d3572060d9bb` (4,393 B, 13 lines). Anchor moves
  PRE L1605 → POST L1619; payload occupies POST L1605–1618. `POST − payload == PRE` byte-exact
  (insert-only, re-proved by slicing this round).
- **Stale passages elsewhere:** none. The payload refines no existing sentence.

### Supersession (item-189 precedent)

The r1 artifacts are **byte-untouched**: `make191_r2.py` hashes all nine of them before the run and
re-verifies them after, and the folder listing confirms it. Every r2 artifact uses a new filename.

## Verification scripts

All in `proposals/191-a-rank4-fluct-weight-selects-j/`. Re-run commands and expected invariant
outputs. **Every number below was measured fresh this round; saved r1 outputs were not trusted**
(the r1 outputs were only compared against, never reused).

### Reproduction pack

```
# 1. live PRE pin
python -c "import hashlib;b=open('chapters/appH-microscopic-proofs.tex','rb').read();print(hashlib.sha1(b).hexdigest(),len(b),b.count(b'\r\n'))"
#    expected: a003755ca56f31bee5e49fb0fc8678d1def67197 1162614 5944

# 2. the two wording corrections (writes payload_src_r2.tex; r1 source not written)
python -X utf8 proposals/191-a-rank4-fluct-weight-selects-j/apply_f1f2_r2.py
#    expected: r2 payload_src sha1 209a52f7... 4393 B; delta +44 B (F2 +26, F1 +18);
#              changed lines [8, 9] only; line 8 == verbatim F2 snippet; line 9 == verbatim F1 snippet

# 3. the selection degeneracy (mathematics unchanged)
python -X utf8 proposals/191-a-rank4-fluct-weight-selects-j/s191_family.py
#    expected final line: ALL CHECKS PASS ; checks run: 24   controls: 20   failures: 0

# 4. the definability obstruction (mathematics unchanged)
python -X utf8 proposals/191-a-rank4-fluct-weight-selects-j/s191_trace.py
#    expected final line: ALL CHECKS PASS ; checks run: 11   controls: 2   failures: 0

# 5. generator: guards, pins, splice, splice-r2.txt, appH-spliced-r2.tex
python -X utf8 proposals/191-a-rank4-fluct-weight-selects-j/make191_r2.py
#    expected: SELFTEST PASS (23 positive controls); PRE a003755... 1162614 B;
#              POST 068856a9... 1167023 B (PRE + 4409); 9 CTRL lines + 23 kit = 32 fired, 0 DEAD;
#              598 labels; 9 content pins; all 9 r1 artifacts byte-untouched

# 6. out-of-repo compile certificate
python -X utf8 proposals/191-a-rank4-fluct-weight-selects-j/cert191_r2.py
#    expected: CERT PASS ; 527 pages ; 0 Overfull > 2pt ; 0 undefined ; probes 1/1/1/1/11
```

### `apply_f1f2_r2.py` — the two corrections (new in r2)

Pins `payload_src_r1.tex` (`1dac1a4b…`, 4,349 B) and `review-r1.md` (`0b3b2c93…`), extracts the two
verbatim snippet lines, applies the two fragment replacements with byte accounting, and asserts:
the resulting lines 8 and 9 are **byte-identical to the verbatim snippets**; the changed-line set is
exactly `[8, 9]`; the output is pure LF, no trailing newline, ASCII, no BOM; the corrected fragments
occur once and the flagged fragments zero times; the F1 "because" clause, the definable-but-blind
line 4 and the scoped closer survive. Output: `payload_src_r2.tex`.

### `s191_family.py` — the selection degeneracy (unchanged from r1)

`checks run: 24   controls: 20   failures: 0`, `ALL CHECKS PASS`. Finite-dimensional model of the
recorded tensor structure (`H = C^m`, `K = C^n`, `D = kron(D_H, I_n)`, `U_V = kron(I_m, V)`) over
`(m,n) ∈ {(2,2),(3,2),(3,3),(4,3)}`. The script hard-codes **no payload pin** (only recorded appH
line numbers, which are unchanged because the payload is insert-only), so it was **not** copied or
edited; it was re-run as-is. Fresh output saved to `s191_family-r2-out.txt` and **byte-identical to
the r1 output** (`034569d5…`, 2,714 B) — direct evidence that no mathematics changed.

### `s191_trace.py` — the definability obstruction (unchanged from r1)

`checks run: 11   controls: 2   failures: 0`, `ALL CHECKS PASS`. Same reason as above: re-run as-is,
no payload pin. Fresh output saved to `s191_trace-r2-out.txt`, **byte-identical to the r1 output**
(`e5668209…`, 1,141 B).

### `make191_r2.py` — generator

Same guard suite as r1, with the pin updates the review required:

| guard / control | result |
|---|---|
| `payload_kit.selftest()` first | `SELFTEST PASS (23 positive controls fired)` |
| PRE pin (sha1 + length) | `a003755… 1162614 B` |
| r2 source pin (sha1 + length) | `209a52f7… 4393 B` |
| independent CRLF re-derivation (without the kit) | matches the kit payload |
| r1 INS recovered from the r1 POST by slicing | `a3b96766… 4365 B` |
| escape-survival (item 144) + injected control | **CTRL FIRED** |
| 9 content pins, each with a mutation control | all present exactly once |
| closer-presence control | **CTRL FIRED** |
| **updated** `comparison-blindness` pin (`so the charge on that side selects no member.`) | present once; **CTRL FIRED on the r1 text** (r1 INS lacks it) |
| **new** `definability-subject` pin (`A matrix-integral weight built from traces of transferred operators`) | present once; **CTRL FIRED on the r1 text** (r1 INS lacks it) |
| flagged-fragment control | **CTRL FIRED**: both r1 fragments occur once in r1 INS, zero times in r2 |
| `definability-obstruction` pin (`which diverges as`) | unchanged, still present once on the corrected line 9 |
| negative pins (no closure language, no minted macro, no `\label`, no `\cite`) | pass |
| kit payload guards | all pass, 598 chapter labels |
| label guard + injected control | **CTRL FIRED** |
| anchor-uniqueness control | **CTRL FIRED** |
| blank-line-join control | **CTRL FIRED** |
| idempotence control | **CTRL FIRED** |
| POST byte accounting | `POST − PRE = 4409 = len(INS)` |
| insert-only, proved by slicing | `POST − payload == PRE` byte-exact |
| written-file content pin | matches the computed POST |
| r1 artifacts re-hashed after the run | all 9 byte-untouched |

**Guard counts: 9 generator CTRLs + 23 kit selftest positive controls = 32 fired; CTRL DEAD = 0.**
(r1 had 6 + 23 = 29; the three added are the cross-round teeth controls.)

### `cert191_r2.py` — out-of-repo compile certificate

Result **CERT PASS** (saved to `cert191_r2-out.txt`):

- `rc = [0, 0, 0, 0]` for pdflatex; bibtex; pdflatex; pdflatex
- undefined citations **0**, undefined references **0**, multiply defined **0**
- bibtex `Warning--` **0**
- **Overfull hbox: total 0, > 2.0pt 0, max 0.000pt** (right-margin discipline satisfied)
- **527 pages**, 3,806,146 bytes
- probes: payload heading **1**, `The two act on different factors of` **1**,
  **`so the charge on that side selects no member.` 1** (the F2 correction reached the typeset
  text), **`built from traces of transferred operators` 1** (the F1 correction reached it),
  closer `and close nothing in Problem A.` **11** (10 pre-existing occurrences in the live
  appH plus the closer of the new payload; the r1 certificate reported the same 11). Probes avoid
  hyphenated compounds on purpose: TeX may break a line at a hyphen and the
  kit's flattening then joins the halves without the hyphen.
- `git diff --check` rc=0 in a throwaway repository, with the injected trailing-space control
  **FIRED** (rc=2); scratch trees removed
- the certificate additionally asserts that both flagged r1 fragments are **absent** from the
  spliced file

**Page count.** 527, the same as r1. The live-tree baseline is 525 pages (measured by the
gatekeeper in review-r1.md); the **+2 is pagination/reflow, not content** — `POST − payload == PRE`
is byte-exact, so the only content change is the single ~600-word paragraph, and the second page is
the reflow cascade, the same +2 effect adjudicated for items 189 and 191-r1. Reported, not a
defect. PDF bytes 3,806,146 vs r1's 3,806,085 (+61), consistent with the +44 B payload plus
reflow.

### Pins, both rounds

| artifact | round | sha1 | bytes | lines |
|---|---|---|---|---|
| PRE `chapters/appH-microscopic-proofs.tex` | both | `a003755ca56f31bee5e49fb0fc8678d1def67197` | 1,162,614 | 5,944 CRLF |
| LF payload source | r1 | `1dac1a4ba1696a5ec61f6d72fab953441b66717c` | 4,349 | 13 |
| LF payload source | r2 | `209a52f7a81e6894114fda08d831d3572060d9bb` | 4,393 | 13 |
| CRLF INS (splice this form) | r1 | `a3b9676692d67926f9326edbaf10429aaf0e88a5` | 4,365 | 14 CRLF |
| CRLF INS (splice this form) | r2 | `0846dc582f9e605db898bdb958570aacb854a5cd` | 4,409 | 14 CRLF |
| POST `appH-spliced-r*.tex` | r1 | `fa0c7fbeb6d87a07101b950c44b67e7a41657ebb` | 1,166,979 | 5,958 CRLF |
| POST `appH-spliced-r*.tex` | r2 | `068856a96b40b2618e7d4c11cbcccf3605100635` | 1,167,023 | 5,958 CRLF |

Deltas r1 → r2: LF source **+44 B**, INS **+44 B**, POST **+44 B**; line counts unchanged.
`splice-r2.txt` records both payload forms and this full supersession block.

## Decisions Taken

1. **Wording: the gatekeeper's verbatim snippets for both F1 and F2** (the RESEARCHER-DECISION
   flag). Reasons: they are the prescribed text; they map 1:1 onto the verified content (F2 → C6's
   left-hand-side conclusion only, F1 → the trace-built class the divergence argument covers); they
   introduce no new physics, no new assumption, no citation and no number. Fidelity is
   machine-checked by extracting the snippets from the pinned review file and asserting byte
   equality with the resulting lines. **Rejected:** keeping the r1 wording (overstates the verified
   content, strongly discouraged); the review's "equally-accurate alternative" for F2 (accurate but
   a paraphrase, with no compensating benefit).
2. **Minimal fragment replacement, not a whole-line rewrite.** It makes the r1 → r2 diff exactly
   two lines and the byte delta exactly +44 B, and the verbatim-equality assertion removes any risk
   that a fragment edit silently diverged from the prescribed sentence. **Rejected:** authoring the
   r2 source from scratch (same result, larger unauditable diff).
3. **Pin updates exactly as the review prescribed.** The `comparison-blindness` pin moves from
   `b'so it selects none.'` to the new line-8 tail; a new `definability-subject` pin is added for
   the corrected line-9 subject; the `definability-obstruction` pin `b'which diverges as'` is
   unchanged and was verified still present on the corrected line. Each updated pin carries a
   control proving it fires on the r1 text, so neither pin is vacuous.
4. **Supersession by new filenames; r1 artifacts read-only.** The generator hashes all nine r1
   artifacts before and after the run and asserts they are unchanged. **Rejected:** editing r1 files
   in place (destroys the auditable r1 record; violates the item-189 precedent).
5. **The two verification scripts were re-run as-is, not copied.** They hard-code no payload pin,
   so copying them would have created redundant artifacts. Their fresh outputs are byte-identical
   to r1's, which is the strongest available evidence that no mathematics changed. **Rejected:**
   creating `s191_*_r2.py` copies (unnecessary; would imply a pin had changed).
6. **Certificate probes avoid hyphenated compounds.** A probe containing `matrix-integral` could
   report 0 for a purely typographic line break at the hyphen; the F1 probe therefore uses the
   post-compound fragment `built from traces of transferred operators`, which is unique to the
   corrected line and absent from r1.
7. **No scope, label or structural change of any kind.** The payload stays insert-only before the
   unique two-line anchor; the scoped closer survives; Problem A stays open.

## Milestone assessment

**Routine. No milestone code fires.** This round changes no mathematics, derives no critical-path
step, closes no Missing step, removes no input and changes no label; it applies two wording
tightenings that narrow the payload to content the r1 package had already verified. Against
`MILESTONE.md`: not a BREAKTHROUGH; no M1–M5 trigger. The gatekeeper decides.

## Status-label recommendation

Re-derived from the current sources: Chapter 17 (L693–710) requires A, B, C, D1, E, F, G-derived
and N for the matrix-derived label; the problem-ledger appendix records Problem A at appH L15–20 as
`OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL`. **Affected labels:
none. No label change is proposed or made.** The r2 payload is byte-identical to r1 outside lines
8–9, and neither line carries status, priority or completion language.

## Author decision needed

**None.** No structural change, no scope change, no label change. The RESEARCHER-DECISION flag from
review-r1.md (the wording choice) is resolved above in "Decisions Taken" item 1. The research-
priority question of whether to spend a future package on the C8 identification is an orchestrator
call, not an author decision.

## Remaining open step

To close the original target (a matrix-derived selection of the complex structure) the following
would be needed, in ranked order — unchanged from r1, since r2 changes no mathematics:

1. **A regulated trace on the fluctuation space that is not conjugation-invariant.** The only
   recorded-data route that could break the tensor-factor degeneracy, because the degeneracy is
   exact for every trace-built functional. No source defines such a trace (eight closers record it
   as not treated). **Most positive-aimed avenue.**
2. **State or defect data.** appH L438–441 records that the background supplies no state whose
   defect components are known, so this route imports data the measure triple does not carry.
3. **The full interacting action.** Not recorded (L1393, L1521, L1546); the mixed
   background-fluctuation terms are not family-invariant, so they are the only recorded-form
   objects that could in principle separate the members, but they are not derived.
4. **Elevating the stabilizer-symmetry principle (input (a)) to a derivation** from the matrix
   integral, rather than stating it as the selection principle.
5. **(Sub-step, not an avenue.)** Pin down C8: whether appH's trace-form `S_2` and the tensor inner
   product identify on the fluctuation space. This would upgrade C1 from cited to derived but would
   not change the conclusion.
6. **(Sub-step, not an avenue.)** Settle C9: the member-dependence of the right-hand side
   `−ln Δ_M` for the `V`-twisted spaces. **Note for r2:** the F2 correction removed the payload's
   comparison-wide claim, so C9 is now the only thing standing between C6 and any statement about
   the comparison as a whole. It remains unresolved and unclaimed.

Avenues whose only plausible outcome is the same no-go in a wider class are recorded here and are
**not** proposed as the next package while anything positive-aimed is open.

## Special instructions for the gatekeeper

- **What changed and what must not be asserted to have changed.** Only payload lines 8 and 9
  differ from r1 (+44 B). Do not re-audit the mathematics as new: the two verification scripts are
  byte-unchanged and their fresh outputs are byte-identical to r1's. The honest narrowing, the
  C1–C9 classifications and the scoped closer are unchanged.
- **What to re-check.** (i) That lines 8 and 9 of `payload_src_r2.tex` are byte-identical to
  review-r1.md L100 and L95 respectively (`apply_f1f2_r2.py` asserts this; re-run it); (ii) that
  the changed-line set is exactly `[8, 9]`; (iii) the r2 byte chain PRE `a003755…` + INS 4,409 B =
  POST `068856a9…` 1,167,023 B, and `POST − payload == PRE`; (iv) that appH L1566, L1569, L1590,
  L1592, L1602–1603 are byte-identical; (v) the certificate's 0 Overfull > 2pt, 0 undefined, 0
  multiply-defined and the five probes; (vi) that the nine r1 artifacts are byte-untouched.
- **Scope limits.** The payload is still a bounded negative. It must not be read as closing Problem
  A, as removing the symmetry input, or as deriving the selection. The integrated closer says so
  explicitly; check that it survives.
- **What must not be asserted.** That appH's trace-form `S_2` was re-derived from the factorization
  (C8 unresolved); that the right-hand side `−ln Δ_M` is member-independent (C9 unresolved, and
  after F2 the payload no longer implies it); that the item-155 class was extended (it was not).
- **F1/F2 residual risk I considered and rejected.** The "In sum" line 11 still says "no weight,
  measure or functional built from the recorded matrix data selects a member". I did **not** touch
  it: it is scoped to weights built from the recorded data, which is exactly the class the two
  verified components cover (definable ones are family-invariant by C3; trace-built ones are not
  definable by C4/C5), and the gatekeeper did not flag it. If the gatekeeper reads it as needing
  the same narrowing, that is a third finding for r3, not something to be edited here on my own
  initiative.
- **Anchor discipline.** The heading `\paragraph{Missing step.}` occurs 9 times raw; never anchor on
  it. The two-line anchor is unique (re-verified).
- **Honest narrowing, stated for the record (unchanged).** This package does **not** derive: the
  selection; the removal of the symmetry input; a re-derivation of the recorded `S_2` invariance; a
  regulated trace; interactions; higher-degree symbols; the order weight `o`; the vacuum; the
  identification of `−iK_0` or `dΓ_F(k)` with `H_D` or `U_ent`; the dictionary assumption. It closes
  nothing in Problem A.