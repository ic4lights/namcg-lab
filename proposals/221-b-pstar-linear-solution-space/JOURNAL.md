# JOURNAL — 221-b-pstar-linear-solution-space, round 1

Operational log for grounded resume. Findings, derivation and claim classification are in
`proposal-r1.md`; this file records pins, commands run, and resume state only. Work date 2026-12-15,
branch `local/gpu` (no git write commands run; nothing committed; nothing outside this folder changed).

## State: COMPLETE — ready for gatekeeper review-r1

The package is finished: result derived, verification pack green, splice generated, compile certificate
passed, proposal written. Next stage is the independent gatekeeper (`review-r1.md`); no researcher action
remains unless the gatekeeper returns findings.

## Pins

| object | sha1 | size | note |
|--------|------|------|------|
| PRE `chapters/appH-microscopic-proofs.tex` | `3f7c099ffbae130675450651a73239d2b54e95ff` | 1337535 B | 6728 CRLF content lines, 0 bare LF, no BOM; anchor once at L2732; status sentence count 17 |
| `payload_src_r1.tex` (on disk, LF) | `217743e4366474e17628c1233453edebc670b556` | 2760 B | source of the payload |
| spliced INS (after `to_crlf_payload`) | `64159d9fb9c97544a2d176a67d969abbddb46cc7` | 2772 B | CRLF=10 |
| POST `appH-spliced-r1.tex` | `87f99f94a9e999e3207dff3d25b769873598bcf2` | 1340307 B | delta +2772; anchor POST L2742; payload POST L2732-2741; status count 18 |
| `pstar_nullspace.py` | `7cd39f2fcd7cb119...` | 21875 B | 36 checks |
| `metric_pde_tie.py` | `9de15be358dc7e9c...` | 5797 B | 3 checks |
| `splice221_r1.py` | `1f5896201a3da0aa...` | 5682 B | |
| `cert221_r1.py` | `b660f75c36ef6855...` | 2603 B | |

Pinned inputs reused, not edited: item-220 `pstar_conditions.py` (sha1 `cf243072...`, C4 = the 24-generator
P_*-set; `sys_diffs` is byte-identical in structure to this package's residual system), item-144
`sym_nonblock_r2.py` (`dd14b450...`), item-146 `dtn_r1.py` (`0dfd521d...`).

## Commands run (from repository root) and results

| command | result |
|---------|--------|
| `python proposals/221-b-pstar-linear-solution-space/pstar_nullspace.py` | 36 PASS / 0 FAIL / `ALL PASS` (exit 0) → `pstar_nullspace_output.txt` |
| `python proposals/221-b-pstar-linear-solution-space/metric_pde_tie.py` | TIE-1/2/3 PASS / `ALL PASS` (exit 0) → `metric_pde_tie_output.txt` |
| `python proposals/221-b-pstar-linear-solution-space/splice221_r1.py` | `SPLICE221 OK`; all CTRL-FIRED; status 17→18 → `appH-spliced-r1.tex`, `splice-r1.txt` |
| `python proposals/221-b-pstar-linear-solution-space/cert221_r1.py C:/Users/redgi/cert221-scratch` | `CERT221 PASS` (exit 0); rc=[0,0,0,0]; 0 undefined refs; **0 Overfull hbox**; 573 pages → `cert221_output.txt` |

## Key results (one line each; full derivation in proposal-r1.md)

- P_*-system null space (polynomial class) = span{constant relative rescaling} ⊕ {dϖ=0 closed-gauge
  modes}; nullity = 1 + gauge-dim (20=1+19, 35=1+34, 56=1+55 at d=2,3,4, θ=(1,3)).
- Every solution has dϖ constant and A constant → the P_*-uniqueness analogue of appH L2706 holds in this
  class (modulo closed-gauge modes).
- Ghost operators add no independent condition (ghost = −O_s, no block index, metric pairing-independent).
- The computed residual system is the target system (TIE-1/2/3).

## Resume pointers

- If resuming after an interruption: re-run the four commands above; each is deterministic (exact sympy /
  pdflatex). Expected outputs are listed in the proposal's reproduction pack.
- The only mutable input is `chapters/appH-microscopic-proofs.tex`; if its sha1 is no longer
  `3f7c099f...`, the PRE pin has moved (another chain integrated) — re-derive the anchor and the status
  count before re-splicing. The insert-before anchor is the unique Order-Λ²_UV paragraph (POST-220 L2732).
- No files outside `proposals/221-b-pstar-linear-solution-space/` were created or modified. The compile
  certificate built and removed its tree in `C:/Users/redgi/cert221-scratch` (outside the repository).
## Round 2 (2026-12-15): review-r1 revisions

- Step 1 grounding: PRE `chapters/appH-microscopic-proofs.tex` sha1 3f7c099f... 1337535 B OK.
- Step 2 payload verbatim: review-r1 Finding-1 snippet sentences 1-2 == payload L4/L5
  byte-for-byte (463 B / 476 B); unscopec phrasings gone; 133 backslashes; LF-only source.
- Step 7 pin suite (verify_r2.py, NEW file): 49/49 PASS - insert-only reproduces PRE
  byte-for-byte; INS 2939 B (=2927+12: 10 CR + 2-byte join); POST db1ba18b... 1340474 B;
  status 17->18; CRLF lines 6728+10=6738; 0 bare LF; no BOM.
- Step 3 Finding 2 (optional, done): vacuous `met_P == met_S` ghost-rider control replaced by a
  real TIE-3 comparison via byte surgery.  pstar_nullspace.py 7cd39f2f... 21875 B ->
  740ce986ccb123866c4113a06fc2f624b4dd1110 23696 B.  Re-run: 38 PASS / 0 FAIL / ALL PASS
  (r1 36 with the 1 vacuous check swapped for tie_chart + teeth_mixed + ctrl_false; all other
  35 lines byte-identical) -> pstar_nullspace_output_r2.txt (ce37e7b5..., 0 FAIL).
  metric_pde_tie.py re-run -> metric_pde_tie_output_r2.txt BYTE-IDENTICAL to r1
  (2c5a59ac2614cdd5, 653 B), TIE-1/2/3 PASS.
- Step 4 structural-chain licensing (licensing_r2.py, NEW; 10/10 PASS ->
  licensing_r2_output.txt): all four payload clauses LICENSED, none unlicensed.
  GAP FOUND AND CLOSED: clause (3) 'differentiating delta-rho=0 forces d_s^2(r^2 A)=0' was
  covered by NO r1 check (N2(a) checked only the substituted commutator, N2(b) only the
  product rule).  Now licensed by the exact identity
  d_S(drho) = 2 t1 d_S^2(r^2 A) + (t2/2)(d_3 Ccond4 - d_4 Ccond3) plus imposition on the
  C-condition solution set, with a teeth control (violating Ccond3 by 2 x4 leaves exactly
  -t2, so clause (3) genuinely depends on clause (1)).  A constant offset would NOT have
  worked (annihilated by d_3, d_4) - first control attempt was vacuous, replaced.
  theta_1 != 0 requirement licensed by invertibility of Theta-bar (appH L2691 omega = Theta^-1).
  appH L2706 records the same chain for P (separation-of-variables form), cross-checking the
  payload's P_* version.
- Step 5 claim-table rows (proposal-r1.md, byte surgery, LF preserved):
  2d09af425f63a3f0e0153f64fc2b58fb16611959 30934 B ->
  8ce8e4c8e91b3417140311a8771d1b1081898836 31409 B.  Row 3 and row 4 now carry the degree
  bound (d=2,3 at the five sampled theta pairs, d=4 at (1,3); row 4 points at row 8 for the
  all-degree / smooth extension).  Row 9 re-anchored from the vacuous 'control in script' to
  TIE-3 + the r2 tie_chart/teeth_mixed/ctrl_false controls.  Row 7 evidence extended to cite
  licensing_r2.py L3 for the delta-rho-differentiation step.  Review scoped the required change
  to payload sentences 4-5 + rows 3-4; the proposal Result section already carries its bound
  parenthetically and was left untouched.
- Step 7 splice re-run (splice221_r1.py): SPLICE221 OK, exit 0, all 22 CTRL-FIRED (0 CTRL-DEAD),
  payload guards CLEAN (the second 'payload guards:' line in the output is the
  deliberate bad-payload control, which raises and is caught).  PRE 3f7c099f... 1337535 B -> INS e3fa5bfd... 2939 B (CRLF=10) ->
  POST db1ba18b8031ce8622c251a033d3270af173cd8c 1340474 B; delta +2939; anchor PRE L2732 ->
  POST L2742; payload POST L2732-2741; status 17->18.  Byte-identical to the pre-rerun file
  (DETERMINISTIC).  verify_r2.py re-confirms 49/49 PASS (insert-only reproduces PRE
  byte-for-byte; 1337535+2939=1340474; CRLF lines 6728+10=6738; 0 bare LF; no BOM).
- Step 8 `python scripts/payload_kit.py selftest` -> SELFTEST PASS (23 positive controls fired;
  splice/replace/bib invariants hold), exit 0.
- Step 6 cert221_r2.py (NEW file; cert221_r1.py left byte-stable) on
  C:/Users/redgi/cert221r2-scratch -> CERT221R2 PASS, exit 0 -> cert221_r2-output.txt:
  rc=[0,0,0,0]; 0 undefined citations/references; 0 multiply defined; Overfull hbox total 0,
  >2.0pt 0, max 0.000pt; 573 pages; all 10 NEW probes present (mirror probe counts 2); both
  present-controls 1; all 4 absent-probes 0 INCLUDING the two r1 unscopec wordings; git diff
  --check rc=0 with the trailing-space control FIRED (rc=2); scratch trees removed.

## Round 2 summary - COMPLETE, ready for gatekeeper review-r2

- Findings addressed: Finding 1 (MAJOR, required) DONE - payload sentences 4-5 are the review's
  corrected snippet VERBATIM (byte-for-byte, 463 B / 476 B); claim-table rows 3-4 carry the degree
  bound.  Finding 2 (MINOR, optional) DONE - vacuous ghost-rider control replaced by tie_chart /
  teeth_mixed / ctrl_false (38 PASS / 0 FAIL); row 9 re-anchored to TIE-3.
- Licensing check (new): all four structural-chain clauses LICENSED, none unlicensed.  One coverage
  gap found and closed - clause (3), the delta-rho-differentiation step, had NO r1 check; now proved
  from an exact identity with a teeth control.  The review's snippet was NOT altered.
- Full re-verification green: verify_r2.py 49/49; licensing_r2.py 10/10; pstar_nullspace.py
  38 PASS / 0 FAIL; metric_pde_tie.py 3 PASS (byte-identical to r1); splice deterministic across
  three runs (POST db1ba18b... 1340474 B); payload_kit selftest PASS (23 controls);
  cert221_r2.py CERT221R2 PASS (rc=[0,0,0,0], 0 undefined refs, 0 overfull >2pt, 573 pp, all
  probes incl. the two r1 unscopec wordings ABSENT from the PDF).
- Pins: PRE 3f7c099f... 1337535 B UNCHANGED (chapters/ untouched); INS e3fa5bfd... 2939 B;
  POST db1ba18b8031ce8622c251a033d3270af173cd8c 1340474 B; pstar_nullspace.py 740ce986... 23696 B;
  proposal-r1.md 8ce8e4c8... 31409 B.  New: verify_r2.py, licensing_r2.py, cert221_r2.py and the
  four r2 outputs.  review-r1.md NOT modified.
- No status/priority/completion label changed.  No git write command run.  No file outside
  proposals/221-b-pstar-linear-solution-space/ created or modified.
- Correction recorded: two counts were first written wrong (licensing 9/9 -> 10/10; splice controls
  15 -> 22) after recounting the actual output; fixed in place above and in proposal-r2.md.
