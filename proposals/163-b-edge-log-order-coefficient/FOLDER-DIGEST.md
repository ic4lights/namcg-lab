# FOLDER-DIGEST — 163-b-edge-log-order-coefficient, round 1

Package state (all gates green at creation time):

- Math: `edge_log_r1.py` -> `EDGELOG1 PASS` (PASS=54 FAIL=0 FIRED=7 DEAD=0, `edge_log_r1.out`);
  `edge_log2_r1.py` -> `EDGELOG2 PASS` (PASS=21 FAIL=0 FIRED=4 DEAD=0, `edge_log2_r1.out`).
- Generator: `make_payload_r1.py` -> `GEN PASS` + `IDEMPOTENT PASS` (`gen_r1.out`); PRE pin
  `f41cc84b2bb41ebe5c2c2197f125f63cc0f31fb4` / 1,025,680 B; insert offset 266925 / line 1200;
  payload 3,226 B (`f2dcaa93d1383927d38e95aa40b9d4237135a835`); POST `610b8f2531e33742ccd661f98bb4c741e0fc44a5`
  / 1,028,906 B.
- Verify: `verify_163_r1.py` -> `VERIFY PASS` (PASS=36 FAIL=0 FIRED=10 DEAD=0, `verify_r1.out`).
- Cert: `cert_r1.out` -> `CERT PASS`, 489 pages, Overfull > 2 pt: 0 (max 0.000 pt), undefined refs/cites: 0,
  scratch tree removed.
- Pins: `pins163_r1.out` (live PRE pin line + 14 files).
- Payload source: `payload_src_r1.tex` (LF, ASCII, no BOM); artifacts `insert-r1.tex`,
  `appH-spliced-r1.tex` (CRLF). Proposal: `proposal-r1.md`. Target: `TARGET.md`. Helper: `probe_inline.py`.

Landing contract: INSERT before unique anchor `\paragraph{Nearest published statements` (offset 266925,
line 1200, count 1); byte-identical outside the insertion; expected POST as above; closer
`close nothing in Problem~B.` count 0 -> 1. Closes nothing; no status labels touched; zero new citations.

---

# Round-2 addendum (2026-12-03)

Gatekeeper verdict r1: ACCEPT WITH REQUIRED REVISIONS (payload math upheld; record corrections R1-R3 + advisory).
Payload FROZEN and re-verified byte-identical; no re-cert (gatekeeper disposition). r1 verdict line + all
r1 lines above remain the r1 record.

- r2 round file: `proposal-r2.md` (supersedes the r1 passages listed in its revision-diff table).
- r2 math: `edge_log2_r2.py` -> `EDGELOG2R2 PASS` (PASS=25 FAIL=0 FIRED=6 DEAD=0, `edge_log2_r2.out`);
  supersedes `edge_log2_r1.py` S5 (r1 file + .out on disk unmodified, pins in `pins163_r2.out`).
- r2 integrity: `pins163_r2.py` -> `PINS163R2 PASS` (4/4 frozen pins OK; anchor count 1 offset 266925
  line 1200; block `f242680642`/3,222; splice identity True), output `pins163_r2.out`.
- Landing contract and expected POST unchanged: `610b8f2531e33742ccd661f98bb4c741e0fc44a5` / 1,028,906 B.
