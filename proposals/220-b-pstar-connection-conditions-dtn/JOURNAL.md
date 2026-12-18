# JOURNAL — item 220-b-pstar-connection-conditions-dtn, round 1

Work date 2026-12-15. Branch `local/gpu` (checked out; no git write commands run). Researcher agent.
Edge: `B.nonblock-h2-pstar-recompute-connection-conditions-dtn` (Problem B, chain-3 head).

## Pins (verified this round)

| Object | sha1 | bytes |
|---|---|---|
| PRE `chapters/appH-microscopic-proofs.tex` | `c3c1be54ee170af1ac6170a4666a02143a440f48` | 1335270 (6721 CRLF lines) |
| INS payload (after `to_crlf_payload`) | `222f7fcd869c3fb194fe72ad954772eb2e5b92c2` | 2265 (CRLF=7) |
| POST `appH-spliced-r1.tex` | `3f7c099ffbae130675450651a73239d2b54e95ff` | 1337535 (delta +2265) |
| `proposals/146-b-h4-psi-dtn/dtn_r1.py` | `0dfd521dd044dc23f9da23917962dba0ecb8735d` | (reused verbatim) |
| `proposals/144-b-nonblock-theta-deltarho0/sym_nonblock_r2.py` | `dd14b450c2c0f46d25fa574d9f9dfd9ffe71e124` | (control reference) |

Anchor (insert-before, appH L2725, count=1 verified):
`\paragraph{Order \(\LUV^2\): locality of the coupling on the replica cover and the Gauss-law edge
sector of the connection sector (conditional; not closure).}`

## Scripts run (all under this folder; run from repo root)

| Script | Result | Output file |
|---|---|---|
| `pstar_conditions.py` | **ALL PASS** (C0-C5) | `pstar_conditions_output.txt` |
| `pstar_dtn.py` | **ALL PASS** (E0-E2) | `pstar_dtn_output.txt` |
| `splice220_r1.py` | **SPLICE220 OK** (guards CLEAN, 22 CTRL-FIRED) | `splice220_r1-output.txt`, `splice-r1.txt`, `appH-spliced-r1.tex` |
| `test_pins_r1.py` | **PINS220 PASS** | `test_pins_r1-output.txt` |
| `cert220_r1.py <scratch-outside-repo>` | **CERT220 PASS** (rc=[0,0,0,0], 0 undef refs, 0 overfull hbox >2pt, 571 pages, 7/7 probes, present-control 1, absent-probes 0) | `cert220_r1-output.txt` |

## Key results

1. **Conditions recompute (exact).** Action-level invariance law
   `N^c_{n'm'}(y)=P_c L_{n'} L_{m'} N^c_{n'm'}(sigma y)`: chart Jacobian `P_c` on the derivative
   slot, index map `L` on the two `delta Theta` slots. `L=P` reproduces the recorded item-144
   `P`-conditions (C1 identical condition set; C3 recorded metric + coupling conditions).
   `L=L_*`: `P_*`-coupling conditions = `P`-conditions on block components, sign-reversed on mixed
   (factor `P_nP_m - L_*_nL_*_m` = 0 on blocks, `±2` on mixed; C4). Metric PDEs pairing-independent
   (C2). Constant relative rescaling satisfies both systems; simplest metric-only direction violates
   the coupling for both (C5 teeth).
2. **DtN recompute (exact, sampled).** `P_*` flip factor `L_*_m L_*_n`. Constant rescaling:
   `D_OS=D_OS*=D_plain=0`. Simplest metric-only: `D_OS!=0`, `D_plain=0`, `D_OS*!=0`. Fills the
   appH L2715 gap ("the comparison for the pairing P_* ... is not made here").
3. **Payload.** Insert-only conditional paragraph before the L2725 anchor; input (I) stated as a
   hypothesis; one scoped status sentence; no label changes. Compiles clean out-of-repo.

## Decisions / bugs resolved this round (for grounded resume)

- **C1 was a component-expression mismatch, not a framework failure.** The direct (fixed-background)
  law and item 144's reflected-background `img()` image differ component-wise because the S-aware
  derivative `Dx` does not commute with the `x2 -> -x2` reflection on the `x2`-slot (the `2 x_2 dS`
  term flips sign). Their **extracted condition sets are identical** (C1 now compares sets). Do not
  "fix" this by forcing component-wise equality.
- **Chart-reflection / fibre-map separation is load-bearing.** The derivative slot `c` of `N` takes
  the chart Jacobian `P`; the two `delta Theta` slots take the index map `L`. An earlier C4 check put
  `L_*` on the `c`-slot and failed; corrected to `P_c L_n L_m`. This is the site to re-check first.
- **C3 verified at numeric theta=(1,3)** (item 144's verification point); the symbolic-theta run made
  the `contains` factor test fail for bookkeeping reasons only.
- **C5 teeth directions:** constant rescaling `varpi_from(-t2/(2 t1),0,0,x3)`; simplest metric-only
  `varpi_from(a x3, (t1/t2) a x4, 0, -(t1/t2) a x3^2)`. Both give `drho=0`.
- **cert probe:** the `\paragraph`-title probe failed PDF extraction (line-break artifact); replaced
  with the robust body probe "These computations take as hypothesis the selection". The title is still
  verified indirectly (the paragraph body probes all pass).

## Grounded-resume instructions

To resume after an interruption:
1. Re-verify the PRE pin: `sha1sum chapters/appH-microscopic-proofs.tex` must be
   `c3c1be54ee170af1ac6170a4666a02143a440f48` (1335270 B). If it moved, the tree was integrated
   again — re-pin and re-anchor before any splice.
2. Re-run `pstar_conditions.py` and `pstar_dtn.py`; both must end `ALL PASS`.
3. Re-run `splice220_r1.py`, then `test_pins_r1.py` (must be `PINS220 PASS`), then
   `cert220_r1.py <fresh-outside-repo-scratch>` (must be `CERT220 PASS`).
4. The proposal is `proposal-r1.md`; the payload source is `payload_src_r1.tex`; the spliced POST is
   `appH-spliced-r1.tex`. Nothing outside this folder was modified.

## Remaining open step (recorded for the next package)

Determine the full solution space of the `P_*`-system and decide whether it forces `d varpi`
constant (the `P_*`-analogue of the recorded `P`-uniqueness consequence, appH L2706). The P_*-system is linear in the jet variables, like the P-system: \(N=\bar\Theta\,\partial\,\delta\Theta\) with \(\delta\Theta=-\bar\Theta\,\mathrm d\varpi\,\bar\Theta\) is linear in the second jets of \(\varpi\), and the coupling residuals, the two metric PDEs and \(\delta\rho=0\) are all linear differential conditions on \(A,C,B_3,B_4\). The obstruction to transferring the recorded \(P\)-uniqueness consequence is therefore not nonlinearity but that the \(P_*\)-coupling conditions are different equations (sign-reversed on mixed components), so the recorded implication chain does not apply; the solution space of the linear \(P_*\)-system must be computed. A jet-space (or polynomial-profile with degree control) linear analysis of the \(P_*\)-system is the next step. Not gated on anything upstream.

---

# JOURNAL — item 220, ROUND 2 (2026-12-15)

Review-r1 verdict: ACCEPT WITH REQUIRED REVISIONS | none | none | PROGRESS: first | OPEN: 0/1.
Payload mathematics independently re-derived and SOUND; both plan-hazards satisfied; mechanics
reproduce. Required revision = Finding 1 (record correction). Payload bytes UNCHANGED.

## What is complete (round 2)

- **Finding 1 (MAJOR, applied VERBATIM).** The false "quadratic in the jet variables" obstruction
  claim is replaced by the review's corrected snippet, verbatim (no rewording, no new physics, no
  new assumptions), in BOTH directed locations:
  - `proposal-r1.md` section "Remaining open step": the two sentences beginning "the obstruction to
    closing this ..." replaced. The preceding ";" became "." because the snippet opens a new
    sentence (mechanical punctuation join only). File sha1 `3dbfb3c89a644a71f4451166eb6ecfd95a5495f5`
    -> `77520fdc93426abde53462b9affcc11dec76f815`.
  - `JOURNAL.md` (this file) section "Remaining open step": the "Obstruction: ... is the next step."
    sentence replaced by the same verbatim snippet. File sha1
    `c9cbbacd248cd0f3aa1262de65edc3edb5d932f3` -> `2207989fd897cd8c627ae4d43687ecddbd89d5f6`.
  - Snippet source: `review-r1.md` L109, stripped of the "> " blockquote marker; extracted
    programmatically to `finding1_snippet_verbatim.txt` (sha1 `e0543fb28708ff885888e578408799a3c24fcefa`,
    775 B, 3 sentences) to guarantee verbatimness. Corrected obstruction (classification:
    established, verified by the gatekeeper): the P_*-system is LINEAR in the jet variables; the
    obstruction to transferring the recorded P-uniqueness consequence is that the P_*-coupling
    conditions are DIFFERENT EQUATIONS (sign-reversed on mixed components), NOT nonlinearity.
- **Finding 2 (MINOR, applied).** `pstar_dtn.py` E2 gate added:
  `report('E2 %s: D_OS* != 0 (P_*) for c=-2,1' % tag, not ops_zero)` inserted as new line 210,
  immediately after the existing E2 control report. Original bytes preserved FIRST (pinned-file
  supersession convention):
  - `pstar_dtn_r1-original.py` sha1 `21590f2cc78456372c92777c0185a8ebce8cf971`, 10509 B
    (byte-identical copy, `cmp` verified against the pre-edit `pstar_dtn.py`).
  - edited `pstar_dtn.py` sha1 `f515f909e460b5d3199df8ab5dbf6c72619eace9`, 10586 B (delta +77).
  - Teeth demonstrated (`e2_gate_teeth_check.py` -> TEETH-OK): gate line present exactly once in the
    source; condition `not ops_zero` is computed and takes BOTH truth values across the recorded
    families (False on the constant-rescaling direction where D_OS*=0 -> the gate WOULD fire; True on
    the simplest direction where D_OS*!=0 -> passes); the real `report()` prints FAIL and flips the
    accumulator on a deliberately false condition. Not a vacuous pass.
- **Observation (no action; checked, not tightened).** For the constant relative rescaling N==0, so
  its coupling-condition satisfaction is automatic for any L; C5's discriminating content for that
  direction is drho=0 + the metric system. Checked the corrected "Remaining open step" text and the
  claim table: neither reads C5 as evidence of teeth on the constant direction (the claim-table tag
  "(C5 teeth)" labels the direction-satisfies-systems check, which is established; review-r1 itself
  records "the proposal does not overclaim this" and takes no action). Left as-is per the review.
- **Payload untouched.** `payload_src_r1.tex`, `appH-spliced-r1.tex`, `splice220_r1.py` and its
  outputs NOT modified. The compile certificate (`cert220_r1-output.txt`) covers the spliced tex and
  is unaffected by record/script edits; NOT re-run (no manuscript-affecting byte changed).

## Pins re-verified (round 2)

| Object | sha1 | bytes | status |
|---|---|---|---|
| PRE `chapters/appH-microscopic-proofs.tex` | `c3c1be54ee170af1ac6170a4666a02143a440f48` | 1335270 | UNCHANGED |
| POST `appH-spliced-r1.tex` | `3f7c099ffbae130675450651a73239d2b54e95ff` | 1337535 | UNCHANGED |
| `pstar_dtn.py` r1 original (preserved) | `21590f2cc78456372c92777c0185a8ebce8cf971` | 10509 | kept as `pstar_dtn_r1-original.py` |
| `pstar_dtn.py` r2 edited (+E2 gate) | `f515f909e460b5d3199df8ab5dbf6c72619eace9` | 10586 | NEW |
| `proposal-r1.md` (Finding-1 edit, in place) | `3dbfb3c8...` -> `77520fdc...` | — | review-directed |
| `JOURNAL.md` (Finding-1 edit, in place) | `c9cbbacd...` -> `2207989f...` | — | review-directed |

## Scripts re-run (round 2; outputs in NEW r2 files, round-1 outputs NOT overwritten)

| Script | Result | Output file |
|---|---|---|
| `pstar_dtn.py` (edited, +E2 gate) | **ALL PASS**; two new gate lines `PASS E2 ...: D_OS* != 0 (P_*) for c=-2,1` (one per theta); every other line byte-matches the r1 run | `pstar_dtn_output_r2.txt` |
| `pstar_conditions.py` (unchanged) | **ALL PASS** (C0-C5) | `pstar_conditions_output_r2.txt` |
| `test_pins_r1.py` | **PINS220 PASS** (PRE/POST sha1+length, byte accounting, anchor/payload counts, CRLF, status count) | `test_pins_r1-output-r2.txt` |
| `e2_gate_teeth_check.py` (new, Finding-2 negative control) | **TEETH-OK** | `e2_gate_teeth_check-output.txt` |

## Grounded-resume instructions (round 2)

To resume after an interruption:
1. PRE pin must still be `c3c1be54ee170af1ac6170a4666a02143a440f48` (1335270 B); if it moved, the
   tree was integrated again — re-pin/re-anchor before any splice (integration guidance: review-r1).
2. `pstar_dtn.py` must be sha1 `f515f909e460b5d3199df8ab5dbf6c72619eace9` (the +E2-gate version);
   `pstar_dtn_r1-original.py` must be `21590f2cc78456372c92777c0185a8ebce8cf971`.
3. Re-run `pstar_dtn.py` (ALL PASS, with the two E2 D_OS*!=0 gate lines), `pstar_conditions.py`
   (ALL PASS), `test_pins_r1.py` (PINS220 PASS), `e2_gate_teeth_check.py` (TEETH-OK).
4. The round-2 deliverable is `proposal-r2.md`; the corrected open step is in `proposal-r1.md` and
   this file. The payload (`payload_src_r1.tex`, `appH-spliced-r1.tex`) is unchanged and ready for
   integration as-is per review-r1. Nothing outside this folder was modified.
