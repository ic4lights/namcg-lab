# JOURNAL — 247-b-stationarity-first-number

Round 1. Researcher (opus). Dispatched on edge `B.missing-step-tensor-block-stationarity`
(chain-3 head, rank 10), the tensor-block stationarity condition `delta S_D = 0` itself, left OPEN
by item 246.

## Pins (re-measured live this round, before any derivation)

| file | sha1 | bytes | lines |
|---|---|---|---|
| `chapters/appH-microscopic-proofs.tex` | `df10164ac15ceef5e7312fb83f1a888a0dc78a45` | 1,396,124 | 7,239 (CRLF-split) |
| `chapters/ch17-agenda.tex` | `76e2d8bfbb938631eae3295fa3caef30097e6e34` | — | 793 |
| `chapters/ch03-matrix-action.tex` | `97f4fd9c3ea626606767870ccb8d7a672147d0ac` | — | — |

The appH pin matches the pin recorded in `reports/graph/frontier.yaml` (POST-246 pass).
PLAN-HAZARD 2 honoured: no frontier line number is relied on; every quoted line was read from live
bytes.

## Round 1 chronology

1. **PLAN-HAZARD 1 settled first**, from live bytes, before any derivation. ch17 L671-676 gates
   the *DERIVED classification* of a derivation of B that invokes `ass:dictionary`; appH L3148 and
   L3183 place the chart and the emergent-metric identification under `ass:dictionary` /
   `ass:emergent-op`. Item 246's review-r1 L68 ("gated on nothing in Problems A or F for the
   stationarity half") is true of the *computation*. Adjudication: compute and record now; the
   classification gate stays intact; the payload carries `Problem~B remains open and PROGRAMME
   CONDITIONAL.`

2. **Primary route attempted, then found unattainable.** The dispatch asked for the
   `epsilon`-response of `S_D` on the corrected family. Building it requires `A_n, B, P, G_n`,
   which live on the matrix/fluctuation space, while the counted family is a 4x4 chart deformation.
   `gapscan247.py` was written to test whether any map exists in the manuscript: 0 lines carry both
   an object-1 and an object-2 string; exactly 3 bridge lines (appH L3053, L3097, L3424), all
   specializations, none introducing `B` or `P`. Decision: do **not** assume a dictionary to force
   a number. That would be "an assumed target inserted into a calculation".

3. **Headline redirected to the constraint correction.** While checking the fixed-volume functional
   against the counted ansatz, appH L2281's `c = -a - (t/2) b` turned out to be the *ordinary*
   coordinate-trace condition, not the fixed-`G`-volume-density condition that the surrounding
   sentence asserts it to be. The fixed-volume condition on the same ansatz is
   `theta_1^2 (2a + t b) + 2 theta_2^2 c = 0`. Independent corroboration came from appH L3381,
   whose `delta G = 2 phi (G_perp - G_par)` is `G`-traceless with ordinary trace
   `4 phi (F^2 - b^2)`. The constant mode is therefore `(C, 0, -(theta_1^2/theta_2^2) C)`, not
   `(C, 0, -C)`.

4. **Verification hardening.** `verify247.py` was rewritten three times; `verify247b.py` written;
   `gapscan247.py` written and patched twice. Final state: 34 + 17 checks, 14 + 5 positive
   controls, 0 failures, all three scripts exit 0.

5. **Payload.** `payload_r1.tex` (3,779 B, 57 CRLF) plus two exactly-once in-line corrections.
   21 kit guards + 21 positive controls fired; 9 own controls fired; out-of-repo compile
   certificate PASS with 0 Overfull hbox above 2 pt and 0 undefined references.

## Defects found and fixed (recorded so the gatekeeper does not re-find them)

| where | defect | fix |
|---|---|---|
| `verify247.py` C2 | spurious minus in `dK` for antisymmetric `delta Theta` | `dK = -(dT.T*eta*T + T.T*eta*dT)` corrected |
| `verify247.py` C3 | exact Pfaffian difference compared to a first-order expression | bookkeeping `eps` on the profiles; control that the second-order term does NOT vanish |
| `verify247.py` C5 | ansatz built in `x1,x2` while the constraint used the symbol `t` | build in `p,q` and substitute `p -> t - q` |
| `verify247.py` C6b | `Cc` declared `cls=sp.Function`, broke `+` with `Zero` | plain symbol `C0` |
| `verify247.py` C7b | vector mixed the symbol `C` with the unit direction | `v_count = [1, Cmode.subs(Cst,1)]`; cross = 0 |
| `verify247.py` C8c | a random trial landed on the slice, weakening the off-slice probe | assert only when `Tr(A_1 delta G) != 0`; add deterministic probe `delta G = A_1` |
| `verify247.py` C8 | a substitution could not match inside a larger trace | explicit on-slice/off-slice comparison in exact rationals + symbolic block-diagonal case |
| `verify247b.py` C10 | expected ordinary trace `8 phi (F^2-b^2)` | `Tr(G_perp - G_par) = 2(F^2-b^2)`, times `2 phi` gives `4`; corrected to 4 |
| `verify247b.py` C11c | compared the two constraints as raw functionals | impose `c = -a - t b/2` first, then compare to `(theta_1^2 - theta_2^2)(2a + t b)` |
| `gapscan247.py` | bad regex escape `\\T`; pattern `Tr\(G_1BG_1P\)` found 0 | simplified patterns; `G_1BG_1P` finds 3 (L2256, L3027, L3029) |
| `gapscan247.py` | `EXPECT` contained an OBJ2 key, `KeyError` | removed `'delta G'` from the OBJ1 expectation dict |
| `make_payload247r1.py` | tail assertion wrong: `to_crlf_payload` already appends the blank line | removed the manual tail handling |
| `make_payload247r1.py` | escape control used `replace(..., 1)` on a token occurring several times, so the control was DEAD | replace all occurrences; control now FIRES |
| `make_payload247r1.py` | backslash control mutated `post[:-1]`, which removes `\n`, not a backslash, so the control was DEAD | mutate by removing one `\theta_1^2` backslash; control now FIRES |

Two of these were *dead positive controls*, caught only because `ctrl()` aborts on a dead control.
That is the vacuous-guard lesson (item 117) doing its job.

## Decisions taken (full reasoning in `proposal-r1.md`, "Decisions Taken")

1. Compute and record now; keep the ch17 DERIVED gate intact.
2. Headline = the constraint correction, not an `epsilon`-response number.
3. Bundle two in-line corrections with the insertion (otherwise the manuscript keeps asserting the
   conflation this package refutes).
4. No third edit at appH L3159 (correct under the `G`-trace reading its own clause justifies).
5. The object-level gap is a bounded obstruction with a stated hypothesis class, never impossibility.
6. Mixed-component extension ranked last and not proposed (same no-go in a further class).
7. `beta` for the radial background scale, to avoid collision with the profile `b(t)`.
8. No `RESEARCHER-DECISION` items were outstanding at round 1.

## Remaining work for a later package

- Avenue 1 (positive-aimed): the explicit branch-locus `P` in the Gaussian conical-contact class,
  and hence the shape fork. This is the datum the no-go itself names at appH L2308.
- Avenue 2 (author decision, not proposed): a map from the counted chart deformation to the
  matrix-space operator `B`. Would be a core change.
- Avenue 3 (bottom of the ranking, not proposed): mixed-component extension of the counted family.
- Not attempted: deriving non-scalar-ness of `H_D^(0)`; relaxing any hypothesis of the bounded
  no-go.

## Files in this folder at the end of round 1

`proposal-r1.md`, `payload_r1.tex`, `make_payload247r1.py`, `guard-run-r1.txt`,
`splice-report-r1.txt`, `appH-spliced-r1.tex`, `verify247.py`, `verify247-output.txt`,
`verify247b.py`, `verify247b-output.txt`, `gapscan247.py`, `gapscan247-output.txt`, `JOURNAL.md`.

Nothing outside `proposals/247-b-stationarity-first-number/` was written, and no git write command
was run.

---

# Round 2 - revision round, addressing `review-r1.md`

Gatekeeper verdict on round 1: `ACCEPT WITH REQUIRED REVISIONS | MILESTONE: M3 | FLAGS:
PRIOR-CLAIM-ERROR, RESEARCHER-DECISION | PROGRESS: first | OPEN: 1/1`. Disposition: "Revise, then
integrate. Do not integrate as-is." The central correction is settled and was NOT re-litigated.
Round 2 applies F1-F3, fixes the pack records F4-F7, takes the optional F8, and regenerates the whole
reproduction pack plus the out-of-repo compile certificate. **No new mathematics; no equation
changed; nothing closed.**

## Byte chain: old POST superseded, new POST live

| stage | sha1 | bytes |
|---|---|---|
| PRE (live appH, pin UNCHANGED) | `df10164ac15ceef5e7312fb83f1a888a0dc78a45` | 1,396,124 |
| after R1 (+20 B) | `5c5b0b7c072f6bbd2d1bd7feae6907dc01e059e1` | 1,396,144 |
| after R2 (+102 B) | `c42957d832a5a65fbd61beee0e5d498085207950` | 1,396,246 |
| after R3 (+65 B) | `915403a1ff9fc37450b4766f37ccb579b567d492` | 1,396,311 (7,240 CRLF) |
| INS `payload_r2.tex` | `3b4af502707a36fcc4cc0279f020670e6034d108` | 3,748 (56 CRLF) |
| **NEW POST** `appH-spliced-r2.tex` | **`0658413f502579940f39d536d4abae9e960cf059`** | **1,400,059 (7,296 CRLF)** |
| **OLD POST, SUPERSEDED** (round 1) | `b3da3240d50fd40fc838d7b28456ec4c7b500d70` | 1,400,025 |

Accounting: 1,396,124 + 187 + 3,748 = 1,400,059 (187 = 20 + 102 + 65). Backslashes 75,536 = 75,384
+ 152. The round-1 POST pin and its intermediate hashes are dead; `splice-report-r2.txt` prints the
supersession explicitly so the old pin cannot be picked up by accident.

POST recomputed twice by implementations sharing no code: `make_payload247r2.py` (uses
`payload_kit`) and `verify_splice247r2.py` (does NOT import `payload_kit`; own `own_to_crlf()` and
`build()`). Both give `0658413f...` / 1,400,059 B. Generator deterministic: re-run + `cmp` reports
the output file identical.

**Line-coordinate note (bit me, recorded so it is not re-found).** The insertion anchor is at **live
PRE L2312**, offset 339253. `splice-report-r2.txt` prints "anchor PRE line 2314" in *corrected*-PRE
coordinates. The 2-line difference comes entirely from R2, the only edit that changes the line count
(R1 CRLF 2->2, R2 CRLF 0->2, R3 CRLF 1->1; total +187 B, +2 CRLF). Anchor: live PRE L2312 ->
corrected PRE L2314 -> POST L2370; payload occupies POST lines 2314-2369 (round 1 said 2314-2370,
one line longer, because the round-2 payload lost one CRLF in the F2/F3 rewording).

## Findings, one line each

| finding | disposition |
|---|---|
| F1 MAJOR, residual juxtaposition | ADDRESSED. Fourth exactly-once in-line edit **R3**, review's text verbatim, at live PRE L2291-2292 (offset 337821, 121 B, +65 B). The review's stated range "L2290-2291" is off by one against live bytes; the TEXT is exact and occurs once. Options (b) and (c) rejected with reasons. |
| F2 MAJOR, payload reopens an established result and asserts the fork | ADDRESSED verbatim. `payload_r2.tex` L44-48 names the shape fork as recorded OPEN, scopes "the solution set" to the all-B criterion, asserts no equivalence. Cert probe -> 1. |
| F3 MINOR, notation collision `g_1,g_2` | ADDRESSED. Explicit diagonal at L6-7; `F^2`, `\beta^2` in the corroboration sentence. `g_1` and `g_2` both occur 0 times in `payload_r2.tex`. Collision independently verified: appH L6221 defines `g_2` and warns "(in the next display \(g^2\) is its square, not the coupling)". |
| F4 MINOR, pack count wrong | ADDRESSED, diagnosis sharpened. The round-1 RUN was already correct at 22 kit controls (`guard-run-r1.txt` lines 3-24); the error was the round-1 PROPOSAL TEXT (L502, "21 controls"). Round 2 prints an explicit `KIT-CONTROLS 22, DEAD 0` line so the count cannot drift from the run again. Own controls 11 -> 16 (R3 adds 4, disjointness adds 1); total 38 CTRL lines, 0 dead. |
| F5 MINOR, citation range loose | ADDRESSED. Tightened to appH **L2753-2758** everywhere in `proposal-r2.md`; verified live that L2753-2758 is the sentence recording the three inputs as not supplied, and L2745-2752 is the preceding identity plus the replica-formula caveat. No manuscript impact: the payload cites no line numbers. |
| F6 MINOR, "exactly 3 bridge lines" overstates | ADDRESSED. Broadened scan reproduced: 7 lines with `c_n` in OBJ1_BROAD, **exactly the review's 6** without it (asserted `review set == (broad minus c_n): True`). All 7 classified per line; **3 are pure name collisions** (`\mathbb Z_n` the cyclic group; `A_1` gauge one-form components at L3469; `A_1` fuzzy-sphere coordinates at L6388), and the `P` at L3177/L3424 is the chart reflection, not the conical operator. Round 1's narrow 3 is reproduced, not retracted; the two lists are NOT nested (intersection {L3097, L3424}). Hypothesis class printed verbatim. |
| F7 MINOR, line total inflated | ADDRESSED with a narrowing. Reported figure **17,062** adopted. Four quantities printed with definitions and identities asserted: CRLF terminators 17,062; round-1 split() total 17,092 (= +30); text lines 17,091 (= +29); files ending in CRLF **1**. The review's mechanism ("a trailing empty element per file") is literally true for only that 1 file; the other 29 have NO final terminator, so their extra split element is a real unterminated line. Arithmetic and required figure adopted unchanged; only the mechanism narrowed, and recorded rather than silently adopted. |
| F8 MINOR (optional), unconditional phrasing | TAKEN. `payload_r2.tex` L51-52 "no map between the two is recorded in this appendix". Cert probe -> 1. |

## F6 external-record check (the review's required action, not triggered)

Counted occurrences in both external records: "bridge line" 0, "17,092" 0, "17092" 0, "17062" 0,
"17,062" 0, "gapscan" 0 - in `reports/ledger.md` (1,247,431 chars, sha1
`c7e412cdd9098d98f42d06fe1bd7555e515c86a4`, 8,699 LF lines, 0 CRLF) and in
`reports/graph/frontier.yaml` (4,042,008 chars). The bare "exactly 3" figure never reached either
file, so no external record needs correcting and I wrote to neither.

## Verification, all re-run on the round-2 bytes under hard wall-clock caps

- `make_payload247r2.py`: `payload guards: CLEAN`; `KIT-CONTROLS 22, DEAD 0`; 16 own controls all
  FIRED; status block present exactly once in PRE and byte-intact in POST. -> `guard-run-r2.txt`
- `verify_splice247r2.py`: S1-S10 and negative controls N1-N3 all PASS. -> `splice-verify-r2.txt`
- `gapscan247r2.py`: F7 identities `YES`; `review set == (broad minus c_n): True`; sharper `P_ID`
  invariant (no broad line carries a conical-operator identifier) holds. -> `gapscan-r2.txt`
- `verify247.py` 34 checks / 14 controls / 0 failures; `verify247b.py` 17 checks / 5 controls /
  0 failures. -> `verify247-output-r2.txt`, `verify247b-output-r2.txt`
- `payload_kit.py selftest`: `SELFTEST PASS (23 positive controls fired)`.
- **CERT PASS**, out-of-repo scratch `C:/Users/redgi/AppData/Local/Temp/namcg247cert-r2`:
  rc=[0,0,0,0]; undefined citations 0, undefined references 0, multiply defined 0; bibtex Warning--
  0; **Overfull hbox total 0, >2.0pt 0, max 0.000pt**; **589 pages**, 4,179,670 bytes; 5 probes all
  found (1, 3, 1, 1, 38); `git diff --check` rc=0; trailing-space control FIRED; scratch trees
  removed. -> `cert-r2.txt`
- `scripts/build_check.py` NOT run (it restores the tracked PDF and writes into the repo); the
  integrator owns that step.

Round-1 scripts `verify247.py`, `verify247b.py`, `gapscan247.py`, `make_payload247r1.py` left
BYTE-INTACT as the audit trail; every round-2 script is a new file (pinned-file supersession rule).

## Hygiene actions

- **`splice-report-r1.txt` DELETED**, not regenerated (the review said "regenerate or delete").
  Regenerating would print a round-2 POST under a round-1 filename and misrepresent the audit trail.
  Deletion verified lossless first: 18 lines / 17 non-blank, and **0** of those non-blank lines are
  missing from `guard-run-r1.txt`. The superseded pin it carried is dead anyway.
- `payload_r2.tex` and `appH-spliced-r2.tex`: CRLF, UTF-8, no BOM, 0 bare LF, 0 bare CR.
- Status passage appH L2202-2205 byte-intact: PRE lines 1-2282 identical to POST lines 1-2282 by
  byte comparison (S8), `STATUS_BLOCK` exactly once in each, closer line kept verbatim.
- Shape fork travels intact: the payload names it as recorded OPEN and asserts no equivalence (F2).
- Right-margin discipline: cert reports 0 Overfull hbox above 2 pt over 589 pages.

## Defects found and fixed during round 2 (recorded so they are not re-found)

| where | defect | fix |
|---|---|---|
| inline `python -c` probes | shell quoting mangled backslash literals; one probe reported R1_OLD count 0 | re-ran the same literals via a bash heredoc (`python -I - <<'PYEOF'`); all three anchors count 1. **Use heredocs or script files, never inline `-c` with backslashes.** |
| `verify_splice247r2.py` | Write tool produced an LF file (189 bare LF, 0 CRLF) while my surgery asserted on `\r\n` | retried the surgery on `\n`; succeeded |
| `verify_splice247r2.py` | dead placeholder lines left in (`ov = ... if False else None`, `check('N4', True)`) | removed by byte surgery |
| `verify_splice247r2.py` S7 | EOL-hygiene arithmetic wrong: compared against `crlf(PRE) + crlf(payload)` = 7238 + 56 = 7294 | the true value is 7296 because R2 adds 2 CRLFs; corrected to `crlf(corrected PRE) + crlf(payload)` = 7240 + 56 = 7296 |
| `proposal-r2.md` (this round) | wrote "anchor at PRE L2314" where live PRE says L2312 | corrected in three places and a line-coordinate note added to section (a); the splice report's 2314 is corrected-PRE coordinates |

The S7 defect is the one that matters: it was a *wrong expected value in a check*, caught only
because the check was written to compare against a derived quantity rather than to echo the input.

## Follow-up leads - recorded, NOT fixed (scope discipline)

1. **`reports/ledger.md` L8577-8578** (`## 246` block) still records "PLUS a one-parameter constant
   mode (a,b,c) = (C,0,-C), the 'constant relative rescaling of the two blocks' of appH L3090" - the
   superseded value, corrected at appH L2293 by R2. The review asks for an erratum line APPENDED to
   the `## 246` block (not a rewrite). Orchestrator/integrator bookkeeping; I wrote to
   `reports/ledger.md` not at all.
2. **The same ledger line's "appH L3090" reference is stale.** In live bytes appH L3090 is the
   central-charge tip computation, not the counted family, which is at appH L2274-2293 with the
   constant mode at L2291-2293. Any erratum should carry the live reference.
3. **appH L3159** ("Since sqrt(G) = rho^2, these are the variations at fixed G-volume density, and
   delta G is traceless") keeps the ordinary-vs-G trace ambiguity. Not edited: it is locally
   justified by its own preceding clause and appH L3381 exhibits a G-traceless,
   non-ordinarily-traceless delta-rho = 0 direction. Round-1 Decision 4 stands; the review's "Not
   findings" agrees while noting L3159 "stays ambiguous". If a future package disambiguates it, that
   is a separate edit with its own anchor.
4. **appH L2299-2301** (the bounded no-go) says the only delta-rho = 0, P-invariant direction is
   "the constant relative rescaling of the two blocks". That is a delta-rho = 0 statement naming a
   direction, and the corrected mode IS that direction, so no edit is needed. Recorded because F1 is
   about exactly this kind of juxtaposition and a future reader should not "fix" it.
5. **Avenue ranking unchanged** (the gatekeeper ranks, it does not originate): (1) the explicit
   branch-locus P in the Gaussian conical-contact class and the shape fork; (2) the scaffold
   g^(0)-to-emergent-metric map plus area variation, the upstream gating step; (3) a
   chart-to-matrix realization (author-level core change, not proposed); (4) relaxing
   rotation-invariance; (5) relaxing the fixed-volume functional. Round 2 neither re-ranks nor
   explores any of them.

## Files in this folder at the end of round 2

Round 1 (preserved): `proposal-r1.md`, `payload_r1.tex`, `make_payload247r1.py`, `guard-run-r1.txt`,
`appH-spliced-r1.tex`, `verify247.py`, `verify247-output.txt`, `verify247b.py`,
`verify247b-output.txt`, `gapscan247.py`, `gapscan247-output.txt`.
Round 1 removed: `splice-report-r1.txt` (deleted, see Hygiene).
Review: `review-r1.md`.
Round 2 (new): `proposal-r2.md`, `payload_r2.tex`, `appH-spliced-r2.tex`, `make_payload247r2.py`,
`verify_splice247r2.py`, `gapscan247r2.py`, `guard-run-r2.txt`, `splice-report-r2.txt`,
`splice-verify-r2.txt`, `gapscan-r2.txt`, `verify247-output-r2.txt`, `verify247b-output-r2.txt`,
`cert-r2.txt`, and this `JOURNAL.md` round-2 entry.

Nothing outside `proposals/247-b-stationarity-first-number/` was written, and no git write command
was run.
