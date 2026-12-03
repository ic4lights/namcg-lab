# Item 158 — proposal r2 (revision round for gatekeeper verdict ACCEPT WITH REQUIRED REVISIONS)

Executes `review-r1.md` (sha1 `76fcd9901b907f9ab19432debdbd706500700789`, 19,853 B),
recommended disposition R1+R2. Researcher pass, 2026-12-02. No manuscript, `reports/`
or `bib/` file was touched; no status, priority or completion label was added, removed
or changed (rule 2). All writes are inside `proposals/158-a-defect-components-matrix-natural-state/`
plus the git-ignored `scratch/` demo folder (created and removed).

## Part R1 — record fix (proposal-r1.md edited in place)

Supersession bytes preserved first (item-118 convention): the pre-fix record was copied
byte-identically to `proposal-r1-submitted.md` BEFORE any edit, then the four
gatekeeper-authorized replacements from `review-r1.md` "## Corrected snippet" were applied
by `fix_record_r2.py` (one-shot; refuses unless the live target equals the pre-pin AND the
live `chapters/appH-microscopic-proofs.tex` equals its pin; refuses if the submitted copy
already exists):

- (a) scope-note paragraph -> corrected fenced block 1 (M1: the `t -> -inf` half holds on
  ALL of `Dom(S*)`, a.e. label; the r1 log example is not `L2`);
- (b) tier row `| Dom(S*) tails can fail C(−∞) … | established counterexample |` ->
  corrected inline row (finding 2);
- (c) "Decisions taken" first bullet -> corrected fenced block 2;
- (d) tier-row parenthetical `(numeric check on full grid)` -> corrected inline
  parenthetical (finding 3, M2 sourcing).

Replacement strings were EXTRACTED from `review-r1.md` at runtime (byte-identity by
construction) with identity asserts on every block, as item 157 did. The byte delta is
exactly four `difflib` replace blocks (guard P4). Record EOL: the pinned pre-bytes are
LF-only (210/210 bare LF; `review-r1.md` likewise) and the corrected record is written
LF-only; every CR, including a whole-file CRLF conversion, is rejected as corruption
(guards G2/P3) — CLAUDE.md's CRLF rule governs `.tex` sources, and converting the record
would be a non-minimal rewrite of gatekeeper-read text.

- `fix_record_r2.py --selftest`: **FIRED=18/18, CONTROLS ALL OK** (controls C1-C17 include
  wrong-pre-pin, CR injection, BOM, wrong appH pin, old-string duplication,
  already-fixed refusal, new-string-pre-fix, withdrawn-form-in-authorized-block,
  join-space loss, post-write P1-P6 incl. backslash-survival, one-shot refusal; C18
  clean pass proves the real bytes reproduce byte-exactly). The G5 `old-a`/`old-c` count
  branches are documented as subsumed by the anchor-uniqueness check (no control claimed).
- Record hashes: OLD `97a6e5b28bd17d88121ea3a83636683cd8a8d10d` / 13,547 B (preserved
  unchanged in `proposal-r1-submitted.md`); NEW `824dd3cd162302859af11744f403063d7f8d9280`
  / 14,129 B (net +582 B, 4 replace blocks).

## Part R2 — payload fix (one word)

`Chart-regular states` -> `Chart-Schwartz states` (review finding 4 / snippet (e)),
applied in `make_payload_r2.py` to the pinned r1 source
(`payload_src_r1.tex` = `210b170dc9e85ecc3610cb20e7c4ea2e4df146c8` / 1,967 B, read-only).
OLD count 1 -> NEW count 1 in the source text, OLD count 0 / NEW count 1 in the payload;
payload delta +1 B, exactly one `difflib` replace block (one word). Backslash-survival
(item-144): total backslash 101, `\psi` 7, `\mathrm` 5 in src AND insert; `payload_kit`
`escape_survival` clean. The r2 generator verifies the PRE pin BEFORE its first write, so
a wrong-pin abort is write-free: `demo_wrongpin_r2.py` mutates one hex digit of `PRE_SHA`
in a scratch copy, gets `rc=1` / `ABORT: wrong-pre-pin`, plants a detector control, and
confirms zero artifact writes (DEMO-WRONGPIN-R2 OK).

- `make_payload_r2.py`: `VERIFY-158-R2 ALL OK`; own injected controls 14/14 (withdrawn
  forms 6, status words, r2 word/backslash guards 7) on top of the `payload_kit` built-in
  controls; withdrawn forms 0, no `\cite`/`\ref`/`\eqref`/`\label`, no status/priority/
  completion wording, no process language, ASCII-only, no BOM, 24 CRLF / 0 bare LF.
- `token_count_r1.py payload_src_r2.tex` -> `token_count_r2.out`: 28 inline bodies,
  **max inline 42 B** (limit 53, r1 value unchanged), one closer, balance and forbidden
  scans clean.
- `verify_158_r2.py` (r1 suite, r2 artifact pins; M1/M2 evidence re-runs are record-scope
  and not part of it) -> **FIRED=40/40, VERIFY-158-R2 ALL OK** (`verify_158_r2.out`).
- `fibre_158.py` is payload-independent (mathematics only) and was NOT re-run; its r1
  output `fibre_158.out` stands (`d17fbbce5596d1aa60d9de05e2bc0d85a7b285cd` script,
  `6ec19b5eec03703484ae5e04599260bcbcc2fba0` output).
- Fresh OUT-OF-REPO certificate (`/tmp/cert158r2`), `cert_r2.out`: splices
  `appH-spliced-r2.tex` (sha1 in the table below) over `chapters/appH-microscopic-proofs.tex`:
  `rc=[0, 0, 0, 0]`, undefined citations 0, undefined references 0, multiply defined 0,
  Overfull hbox total 0 / > 2.0pt 0 / max 0.000pt, **485 pages** 3,519,312 B,
  `git diff --check rc=0` with FIRED control, **CERT PASS**.

## NEW pin table (r2, integrator-facing)

| artifact | sha1 | bytes |
|---|---|---|
| `payload_src_r2.tex` (LF src) | `2960724de74981c0c6bc1c24bc82d17e64836f6e` | 1,968 |
| `insert-r2.tex` (CRLF, = `to_crlf_payload`) | `a774ebda03ce000b1ebb6eddab995fb1126c4241` | 1,993 |
| `appH-spliced-r2.tex` (= `pre[:66016]+ins+pre[66016:]`) | `825d838a19ac7c6379bf7686568174e2679ea7fc` | 1,010,337 |
| live `chapters/appH-microscopic-proofs.tex` (PRE, UNCHANGED) | `b0758af7d08b0fcbb16a76c39fcfa8729378a971` | 1,008,344 |

Supporting scripts/outputs: `fix_record_r2.py` `ced90712b8b8883a261fb49b2f7546b404602523`;
`make_payload_r2.py` `86e0e940c07d6447b69097fbeafda310043b209f`; `demo_wrongpin_r2.py`
`4815a53572389fd089e16272b005da3dc278670f`; `verify_158_r2.py` `3ec0458cfc52d32a92c4b4cf57363f04d7b60967`;
`verify_158_r2.out` `708a19dd0c097d2617c680e50707a4b383a78a96`; `token_count_r2.out`
`ca4cd6fc177950a4413bdf4e61d080d0ee1f509d`; `cert_r2.out` `29795b200c59ca475218706d863c2ec7d2e9ac09`;
`proposal-r1-submitted.md` `97a6e5b28bd17d88121ea3a83636683cd8a8d10d` (13,547);
`proposal-r1.md` (corrected) `824dd3cd162302859af11744f403063d7f8d9280` (14,129).
All r1 artifacts are unchanged (`review-r1.md`, `payload_src_r1.tex`, `insert-r1.tex`,
`appH-spliced-r1.tex`, `make_payload_r1.py`, `verify_158_r1.py/.out`, `token_count_r1.py`,
`cert_r1.out`, `fibre_158.*`, pass files) — re-hashed at the end of the round; only
`proposal-r1.md` changed, by the authorized record fix.

## Post-slice expectations for the integrator

Integrate the r2 payload, not r1: splice `insert-r2.tex` before the UNIQUE two-line anchor
`\paragraph{Missing step.}` CRLF + `An error-controlled identification` at PRE byte
66,016 (PRE line 443) — never the bare heading (9 occurrences). POST must equal
`appH-spliced-r2.tex` = `825d838a…` / 1,010,337 B; closer `do not close Problem~A.` 9 ->
10; payload occupies POST lines 443-466 and the anchor moves 443 -> 467. After a
`make_payload_r2.py`-style check against the live tree, expect `build_check.py`: 485
pages, 0 undefined / 0 multiply-defined references, 0 Overfull \hbox > 2pt (cert above).

## Claim classification (rule 6), tier table AS CORRECTED at r2

The theorem and patch in rows 2 and 5 are the gatekeeper math pass
`scratch/gk158-math/gk158_math_a.py` (T2 + teeth for the `C(−∞)=0` theorem and the
full-grid surjectivity patch); the shipped researcher pack
(`verify_158_r1.py` A3) remains a display-only one-point check for surjectivity and a
full-range check for the rest.

| claim | tier |
|---|---|
| B_ψ exists on extension domains; C(−∞)=0 there; B=0 iff Dom(S̄); components = B|C± | established derivation |
| surjectivity with weight 1/|ν| | established derivation (full-grid patch by gatekeeper math pass gk158_math_a; shipped verify covers one point — see review finding 3) |
| Σ ⊆ C₋ for every state; coset ceiling; residual subgroup | established derivation |
| J-symmetric ratio: \|ratio\|=1, k-parity automatic; real ⇒ ±1 | established derivation (dichotomy guess withdrawn) |
| C(−∞)=0 on all of Dom(S*) (a.e. label); log example not L2 | established derivation (gatekeeper math pass gk158_math_a T2 + teeth; shipped pack display-only — see review finding 2) |
| Gaussians chart-Schwartz ⇒ B = 0 | conditional on chart/fibre dictionary reading |
| matrix integral supplies no state | record reading (not a theorem) |
| no matrix-side datum localises y | bounded negative over the recorded data; open beyond it |

## Scope and status statement

The statement of the payload is unchanged in substance: one exact fibre-side paragraph of
defect-component structure for the symmetric odd member's fibre reduction, with the single
authorized word fix ("Chart-Schwartz"), the same scoped closer ("do not close Problem~A."),
no status wording, and no κ mention (κ-blindness preserved). Spacetime remains emergent:
nothing here postulates a background spacetime — the fibre/label data are matrix-side
inputs and the geometric reading stays on the chart/fibre-dictionary side, as recorded.
No problem-ledger problem's status, priority or completion classification is asserted or
altered by this round; Problem A stays open with the closer's scope unchanged.
