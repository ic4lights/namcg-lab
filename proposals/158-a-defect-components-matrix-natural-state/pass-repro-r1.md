# Gatekeeper REPRO + CERT PASS — verbatim report, item 158 r1 (2026-12-02)

Orchestrator note: transcribed verbatim from the gatekeeper reproduction+certificate pass reply. All writes confined to `scratch/gk158-repro/`.

---

REPRO + CERT PASS complete. No verdict issued (composite pass owns it). All my writes confined to `scratch/gk158-repro/`; nothing else touched.

## STEP table

| Step | Item | Result |
|---|---|---|
| 1 | Independent hash table (14 pins + extras) | **PASS** — ALL MATCH, zero drift |
| 2 | Splice identity (own scan, no regex on anchor) | **PASS** |
| 3a | verify_158_r1.py | **PASS** rc=0, `FIRED=40/40`, `VERIFY-158 ALL OK`, 71 CTRL-FIRED, 0 CTRL-DEAD, 0 FAIL lines; my stdout byte-identical (EOL-normalized) to pinned `verify_158_r1.out` |
| 3b | fibre_158.py | **PASS** `FIBRE-158 ALL OK`; stdout identical to pinned `fibre_158.out` |
| 3c | token_count_r1.py + own remeasure | **PASS** — longest inline body **42 B** (script AND my independent byte-walker: 28 opens/28 closes, no unclosed, longest `e^{(\lambda-\mathrm i\sigma)t}\widehat\psi`); forbidden []; needs explicit payload path (A2) |
| 3d | make_payload_r1.py idempotence | **PASS** rc=0 `DONE`; whole folder (incl `__pycache__`) byte-unchanged before/after |
| 3e | Mutant: verify w/ wrong PRE pin | **PASS** aborts rc=1 `GuardFail: wrong-pre-pin` (needed verbatim copies of insert/spliced/payload_src as inputs, then reached check_pre); originals unchanged |
| 3f | Mutant: generator w/ wrong PRE pin | **PASS** clean `ABORT: wrong-pre-pin` rc=1, **no writes**; proposal folder re-hashed unchanged |
| 4 | gk158_math_a.py / gk158_text.py (unmodified) | **PASS** rc=0 both; `GK158-MATH-A ALL OK`, 0 FAIL — but 24 OK check lines, not 25 (A3); text rc=0 re-confirms pre/post pins |
| 5 | M1/M2 line-level facts | **PASS** (confirmed below) |
| 6 | Fresh cert + selftest | **PASS** — `CERT PASS`, rc=[0,0,0,0], **485 pages**; dispatch's literal cert command is invalid (A1), used out-of-repo `/tmp/gk158-cert`; my cert output byte-identical to pinned `cert_r1.out`; selftest PASS 23 controls |
| 7 | git + final integrity | **PASS** — `git status --porcelain`: only ` M reports/graph/frontier.yaml` + `?? proposals/158-.../` (matches start snapshot; chapters/bib clean); `git diff --check` rc=0; final re-hashes == STEP 1 values; folder third-hash unchanged |

## Full sha1 table (computed twice — STEP 1 and STEP 7; identical)

```
live appH            b0758af7d08b0fcbb16a76c39fcfa8729378a971  1008344  crlf=4697 bareLF=0
proposal-r1.md       97a6e5b28bd17d88121ea3a83636683cd8a8d10d    13547
payload_src_r1.tex   210b170dc9e85ecc3610cb20e7c4ea2e4df146c8     1967  crlf=0 (pure LF) OK
insert-r1.tex        1662b1990fd02037abcd730e08ec17d7aa4baca0     1992  crlf=24 bareLF=0 OK
appH-spliced-r1.tex  74b6f1a39a00bed41be0c4fd58ce0895d2e4dd86  1010336  closer=10 OK
make_payload_r1.py   9fa47a0db349cd9e29a3e1a36a1cb92f1aaf5148     6380
verify_158_r1.py     e83bdadb286f127a51a7cd5324083b8daf9e6fa0    11360
fibre_158.py         d17fbbce5596d1aa60d9de05e2bc0d85a7b285cd    11878
token_count_r1.py    7a78be480394eb6f0310a9374a76f0e590f79b37     2853
verify_158_r1.out    4a66044b4cf4d478514e74f29ae1da7498ab1383     4315
fibre_158.out        6ec19b5eec03703484ae5e04599260bcbcc2fba0     2063
cert_r1.out          a3df16cf6babe235fc36a37b3ced1b699022adac      654
gk158_math_a.py      8f9d2c7859e24afb89616b7f7ad569da5511cfe6    18622  (recorded; re-ran RO)
gk158_text.py        3bb8e1fc5e1ab2c60acfd5b12fcd118e8d10c2f9     3221  (recorded; re-ran RO)
__pycache__/make_payload_r1.cpython-311.pyc  768d85cf1783fc62a52eb0122ac9a190a0580b37  12451 (untouched, harmless)
```

Splice re-derivation (STEP 2, all exact): bare `\paragraph{Missing step.}` x9; two-line anchor **unique, 1x, byte 66016, PRE line 443**, blank-line-before OK; `live[:66016]+insert+live[66016:]` == on-disk spliced (recon sha1 == 74b6f1a3... == disk); POST anchor byte **68008**, line **467**; closer 9->10 (insert contributes exactly 1); `insert-r1.tex == payload_kit.to_crlf_payload(payload_src)` True (both 1662b199...).

M1/M2 line-level confirmations (STEP 5, facts only — adjudication for verdict pass):
- verify L130-131: assertion is exactly `max(worst[:2]) == 0.0`; `worst[2]` (max|C(-inf)|) appears ONLY in the detail string — confirmed printed-not-asserted; my run prints `c(-inf) 0.0e+00` (left-endpoint underflow).
- verify L132-140: surjectivity is one config (n=1,j=0,s=1,sigma=1.0), single endpoint `(G*ph)[-1]/ph[-1]` vs G — single-point confirmed.
- fibre L118: weighted term `resid/|B|*e^{(n+1)15}` is multiplied by `*0` (dropped). L98: source h = Gaussian at t=2 -> numerically 0 (underflow, effectively compact support) at t=-25; L122 "C(-inf)=0 forced" tests the truncated cumsum's first point where the integrand is numerically zero -> vacuity confirmed. (Fibre L146-151 also: `psi=G*ph; Brec=psi[-1]/ph[-1]` equals G by construction at every point.)

Cert tail (verbatim, `scratch/gk158-repro/cert_gatekeeper_r1.out`):
```
undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
bibtex Warning--: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
Output written: 485 pages, 3519314 bytes
throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines
control (trailing space injected): git diff --check rc=2 -> FIRED
CERT PASS
```

## Anomalies (for composite verdict)

- **A1 (process, not integrity):** the dispatch's literal cert command `cert scratch/gk158-repro/certwork ...` is rejected by payload_kit's own guard (`scratch dir must be outside the repository` AssertionError — verified). Real cert run used `%TEMP%\gk158-cert`; output byte-identical to researcher's cert_r1.out, so the researcher also compiled out-of-repo.
- **A2 (process):** `token_count_r1.py` default payload path is cwd-relative; the literal from-repo-root invocation dies with `FileNotFoundError` (rc=1, confirmed). Run with explicit path argument; content expectations (42 B, []) met.
- **A3 (count drift):** dispatch says math_a has "25 checks"; the script emits **24** OK check lines (24 `chk(` call sites; the 25th grep hit is `def chk(`). All 24 OK, marker present, rc=0 — green either way; flagging the 25-vs-24 count for the verdict pass.
- **A4 (fact):** verify's asserted range does bound the tooth teeth (worst[:2]) but the c(-inf) column is display-only and is 0.0e+00 by underflow — relevant to M1 adjudication.
- **A5:** pre-existing `__pycache__/` in the proposal folder (hash unchanged across all runs; not deleted, per instruction).
- **A6:** RuntimeWarning overflow lines in math_a/fibre stdout come from the intentional divergence teeth (`grow inf`) — benign, present in researcher `.out` too (outputs identical).
- No drift anywhere: live appH, proposal-r1.md, all four artifacts, all scripts and .out files equal STEP 1 values after everything (STEP 7 re-hash), and the proposal folder never changed on disk through generator run + mutant tests.
