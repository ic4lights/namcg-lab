# Gatekeeper REPRO+CERT PASS — verbatim report, item 159 r1 (2026-12-02)

Orchestrator note: transcribed verbatim from the gatekeeper reproduction+certificate pass (agent a72ff04b07f086e87). Journal: `scratch/gk159-repro/` (journal.md, step*.out, step8_cert_mine.out). Transport `&gt;`/`&lt;` escapes un-escaped on save. No composite verdict issued by this pass.

---

REPRO+CERT PASS — proposal 159 r1 — no composite verdict issued

## STEP table

| # | Task | Result | Evidence (one line) |
|---|------|--------|---------------------|
| 1 | Independent hash table | **PASS** | All 11 tabulated artifacts + live appH match the orchestrator table and the proposal's full 40-hex pin table exactly; one extra folder file `pass-math-r1.md` (see INFORMATIONAL-2) |
| 2 | Splice identity re-derivation | **PASS** | Anchor unique at byte 68009 (line 467), bare heading 9×; `pre[:68009]+insert+pre[68009:]` == `appH-spliced-r1.tex` byte-for-byte (`e87a4ea2…`/1,014,500); insert == LF→CRLF(payload) + one CRLF exactly (73 B = 71 expansions + 2 blank-line; CRLF=72, bare LF/CR = 0); closer 10→11, exactly 1 in payload; anchor POST line 539, payload POST lines 467–538 |
| 3 | verify_159_r1.py re-run | **PASS** | rc=0, empty stderr; regenerated stdout == `verify_159_r1.out` == `rerun_r1.out` byte-for-byte (`5d975b4e…`/59: `checks passed: 150/150` / `FIRED=15/15` / `VERIFY-159-R1 ALL OK`, CRLF) |
| 4 | make_payload_r1.py idempotence | **PASS** | Runs with no arguments; rc=0; folder hashes byte-identical before/after; all printed invariants exact (PRE line, `payload guards: CLEAN`, 24 kit CTRL-FIRED + `own injected controls FIRED=13/13`, SRC/INS/POST pins, `VERIFY-159-R1-PAYLOAD ALL OK`) |
| 5 | patch_pins_r1.py | **PASS (not run, pins cross-checked)** | Static proof it cannot be byte-idempotent: its `index("SRC_SHA = '0'\n")` / `index('TOKEN_PINS = {}\n')` lookups are unsatisfiable in the filled generator and raise ValueError before its only write (line 46). Instead: all 10 pin-table rows (sha1+size) independently parsed from `proposal-r1.md` and matched to disk |
| 6 | demo_wrongpin_r1.py | **PASS** | Internal mutated generator aborted rc=1 with `ABORT: wrong-pre-pin`, zero artifact writes; demo rc=0; folder digest `dacf20ae…` unchanged before/after; temp mutant deleted, no residue |
| 7 | payload_kit selftest | **PASS** | `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)` |
| 8 | Out-of-repo certificate | **PASS** | Fresh `%TEMP%\gk159-cert.nVZZC3`; rc=[0,0,0,0]; undefined citations/references/multiply-defined 0; Overfull total 0, >2pt 0, max 0.000pt; 485 pages, 3,527,662 B; trailing-space control FIRED; **CERT PASS** — line-for-line identical to `cert_r1.out` (`f3f0ed68…`/654) |
| 9 | Token/right-margin recount | **PASS** | Kit guards CLEAN on insert at max_inline=53 with all 16 token pins (11/6/19/8/8/4/2/1/4/3/9/5/2/10/1/6) matching on both LF src and CRLF insert; 73 inline bodies; max body exactly 48 B (`-\mathrm i\sigma\mapsto\tfrac c2-\mathrm i\sigma`) ≤ 53; displays 6/6; backslash total 291; per-line inline balance OK |
| 10 | Integrity close | **PASS** | `git status --porcelain` shows exactly the 6 pre-existing entries, nothing else, no `.claude/state` changes; full re-hash identical to step 1 (my pass wrote nothing into the proposal folder or live appH) |

## Final hash table (verified this pass; unchanged through the whole run)

| artifact | sha1 | B |
|---|---|---|
| payload_src_r1.tex | `560b0f6fb54e9a747261b490699356616ef40ee3` | 4,090 |
| insert-r1.tex | `d2b954191371fea83779f89c688eaa5b1748353a` | 4,163 |
| appH-spliced-r1.tex | `e87a4ea2ce6bd9ef73ea8584b54c94afa5001187` | 1,014,500 |
| live chapters/appH-microscopic-proofs.tex | `825d838a19ac7c6379bf7686568174e2679ea7fc` | 1,010,337 |
| verify_159_r1.py | `5cfbe74a5c8940cc740055ecfaf3c35ccae97d04` | 26,211 |
| verify_159_r1.out = rerun_r1.out = my regenerated stdout | `5d975b4e6f4668f542da64b88e47b8bcd60fb84d` | 59 |
| make_payload_r1.py | `f7d8e6ba972ad8da633ad43ac7fb1ca26ade6a58` | 15,161 |
| demo_wrongpin_r1.py | `78a6228ca4fda310c6bbb66aa8344634d4a17d84` | 2,915 |
| patch_pins_r1.py | `3e68b8b263eb0edfa8ff203b80fc4b6ebc6a8279` | 2,183 |
| cert_r1.out | `f3f0ed68cb5bf14d34372529df661d37f6faf388` | 654 |
| proposal-r1.md | `16503f906269bab7e77848ff87c8a0f0d4f55771` | 33,000 |
| pass-math-r1.md (math-pass artifact, not in orchestrator table) | `d899a171dae734583f91127ed3bf0e7d27debbd2` | 12,855 |

Folder digest (demo form): `dacf20ae9af9837e011784efb6c10eca45f9cb02` — stable across steps 1, 4, 6, 10. Journal + all step outputs: `C:/Users/redgi/Projects/namcg-lab@gpu/scratch/gk159-repro/` (`journal.md`, `step*.out`, `step8_cert_mine.out`).

## Findings

- **INFORMATIONAL-1 (environment):** this tool layer's command transport halves consecutive-backslash runs in heredocs (`\\`→`\`, `\\\\`→`\\`; lone backslashes survive) — canary-verified (`canary2_check.py`). All my scripts were therefore written backslash-free via `chr(92)`/`bytes([92])` and their patterns cross-checked by printed counts. This corroborates the proposal's own "Mechanical" disclosure that the researcher abandoned heredocs for backslash-bearing content; the shipped pack is unaffected.
- **INFORMATIONAL-2 (orchestrator table gap, expected):** the folder contains `pass-math-r1.md` (`d899a171…`/12,855), not in the round-1 hash table — the math-pass artifact added after the table was taken. Not a discrepancy in the proposal's own pins.
- **INFORMATIONAL-3 (docstring bug, math-pass Finding 3 confirmed on disk):** `verify_159_r1.py` line 5 `(rho_c = l^-2 r^{-2-c}; …)` is inside the module docstring (lines 2–42), a single occurrence, never executed, and no executed code contains the rho_c formula; no check outcome depends on it. Should be corrected (to `r^{-2+c}`) alongside the Finding 1–2 text fixes.
- **INFORMATIONAL-4 (task-brief wording):** the brief says verify_159_r1.py "writes/overwrites verify_159_r1.out" — the script only prints (its source has no file writes); the `.out` files are redirect captures. I captured to my scratch, so the proposal folder was never touched; regenerated bytes match anyway.
- **INFORMATIONAL-5 (cosmetic):** make_payload_r1.py prints the five `splice_report` lines twice (raw and `SPL `-prefixed). Harmless; no pin depends on it.
- **BLOCKING / MAJOR / MINOR: none in the reproduction mechanics.** Everything checked reproduces exactly as shipped for the r1 bytes.

## Claims I did NOT verify

- The mathematics itself (adjoint/rigidity/fibre/threshold derivations, and the m=0 and generic-reality findings) — owned by the completed math pass; I re-ran but did not re-derive the 150 checks.
- Manuscript-text claims (record support, tier audit, Problem A status wording, scope/emergence prose) — math pass scope.
- PDF *content*: my certificate compiled the spliced bytes with 0 errors/0 overfull but used no `--probe` (neither did the researcher's), so payload-text presence in the 485-page PDF is not independently probed (it follows from the byte-exact splice of the compiled file).
- `scripts/build_check.py` not run (the out-of-repo cert already certifies the manuscript-side compile; build_check additionally restores the tracked PDF, which a read-only pass should not touch).
- The r2 bytes after the Finding 1–2 scope fixes — necessarily unverified; all byte/token/cert pins above (incl. token counts, `\lambda`/`\nu` counts, backslash total, 73/48 inline stats, POST sha, cert) will shift when the payload text changes and must be regenerated then.

## Disposition (for the verdict pass)

Reproduction pack reproduces as shipped; certificate current and independently reproduced for the **r1 bytes** (CERT PASS, 485 pp, 0 Overfull >2pt, 0 undefined), but the certificate and all payload-dependent pins are expected to be superseded after the Finding 1–2 text fixes; the wrong-pin guard, positive controls, idempotence and pin tables are all live-verified green on disk.
