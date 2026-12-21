# JOURNAL - item 250, Problem F: conformal continuation of the G_eff sign

Round 1. Date 2026-12-21. Agent: NAMCG-Lab researcher. Target settled by the
orchestrator (do not re-choose): scout route R10 / field fact N6,
`reports/sme-scout-20261221-1140.md`; item 249 follow-up lead (4) and
hypothesis H7; `chapters/ch17-agenda.tex` L723-725 ("`G_eff` is not an input").

## Takeover

The item was started by a predecessor that died mid-work twice (tool-echo
failure). Grounded state at takeover: the folder contained **only**
`verify_250.py` (17033 B, sha1 not recorded by the predecessor) and no
`proposal-r1.md`. The predecessor's intended additions were parked in
`scratch/state-250-intended-edits.py` (a K2 curvature-term sign-correspondence
block forcing `C_R^L == -C_R^E` with a flipped-correspondence control; an
S4-ctrl for `N_0<0`; an S5-ctrl for the no-flip rule; a docstring control
list). Insertion points were not recorded, so `verify_250.py` was read in full
and the additions were integrated against its existing variables, `check()`
and `control()` helpers rather than pasted in.

No target, scope or label was re-chosen. Nothing outside this folder and
`scratch/` was written; no `chapters/` file was edited; no status, priority or
completion label was touched; no git write command was run.

## Round 1 work log

### 1. Verification script (Task 1) - done, green

`patch_verify_250.py` (6652 B) applies five byte-exact anchored edits to the
predecessor's file; every anchor is asserted to occur exactly once, else
`PATCH ABORT` exit 2, with an injected positive control proving the abort path
is reachable. Edits:

- E1/E2: docstring control list `L4-ctrl` -> `L5-ctrl`; S5-ctrl line reworded
  to state that the no-flip rule gives `G_eff < 0`.
- E3: **K2-ctrl repaired.** The predecessor's version built
  `slr_flip = CR_L*c6v2*EL_cont*(+sp.I)` and solved against
  `-sp.I*CR_E*c6v2*dE2`. Since `EL_cont == dE2`, that system is
  `C_R^L = -C_R^E`, i.e. identical to the pinned rule, so the control
  condition `sol2 != [-CR_E]` was False and the script would have exited 1.
  The variant is not a genuine counterexample: the `+i` measure factor and the
  `(partial_L sigma)^2 -> -(partial_E sigma)^2` cancellation go together. The
  control now flips the *rule* (`S_L|_cont = -i S_E`) with the standard
  substitution and must return `C_R^L = +C_R^E`.
- E4: **S4b sign bug fixed.** `Geff.subs(N0, -N0n)` with `N0n` declared
  negative evaluates to a positive `G_eff`, so `Geffn.is_negative is True`
  could never pass. Corrected to `Geff.subs(N0, N0n)`, matching addition B of
  the state file.
- E5: the predecessor's `ctrlS4` block was vacuous (it re-tested a
  cancellation S5 already reproduces and could not distinguish a wrong rule);
  replaced by `mu`, `delta` (both positive), `CRE_full`, `Geff_full`, check
  S3b (`G_eff = 12 pi/(N_0 delta) > 0` with mu retained), `Gnoflip`, check S5a,
  control S4-ctrl, control S5-ctrl, check S5b (the appH L5509 identification)
  and check S9 (the two displayed conventions are the forced pair).

Result: `verify_250.py` 18853 B, sha1 `af559421532eae2c`.
`python -I verify_250.py` under a 300 s cap: **exit 0**,
`SUMMARY: 32 checks, 32 PASS, 0 FAIL`, `CONTROLS: 9 fired, 0 NOT-FIRED`,
`ALL CHECKS PASS; ALL CONTROLS FIRE`. Stdout saved to
`verify_250_output.txt` (4857 B). Controls: A1, E2, L1, L1b, L5, K1, K2, S4,
S5.

Defect found on the first run: `UnicodeEncodeError` on U+03A9 at line 208.
`python -I` implies `-E`, so `PYTHONIOENCODING` is ignored and the console is
cp1252. `patch_verify_250_ascii.py` (1403 B) rewrote the `L3` check name in
pure ASCII and asserted no non-ASCII remains anywhere. Mathematics unchanged.
Final sha1 `af559421532eae2c`, 18853 B.

### 2. Payload pipeline (Task 2 support) - done

`payload_src_r1.tex` (2728 B LF, sha1 `13b61f4d5ca3de2c`) is the new
conditional paragraph. `gen_payload_250.py` (3243 B) pins
PRE sha1 `13063fed2770c2fb4d1c0144194d463a05bfb258` / 1400946 B, the anchor
`\paragraph{Conditional gauge-fixed Hermitian block in the compact` (PRE line
5329, count 1, preceded by a CRLF blank) and the closer, adds a
backslash-survival guard with an injected positive control, then runs
`payload_kit.check_payload`, `splice_before`, `splice_report` and an
independent POST recomputation by slicing.

Run output: PRE pinned; `GUARD backslash-survival: CLEAN`;
`CTRL-backslash-survival FIRED`; `payload guards: CLEAN`; 21 `CTRL-FIRED`
lines, no DEAD; `INS sha1 f9a95de88184dd622bcda9b9e1ad6f94f67226fc 2777 B
CRLF=47`; `POST sha1 0bf49ad74c527e9a8bd79f1fd5061828cc1721a3 1403723 B`;
`anchor PRE line 5329, POST line 5376`; `POST recomputed by slicing:
1403723 B = 1400946 B + 2777 B`; `PAYLOAD OK`. Spliced file
`appH-spliced.tex` (1403723 B).

The PRE pin was re-verified against `chapters/appH-microscopic-proofs.tex`
after the certificate run: still `13063fed...`, 1400946 B.

### 3. Compile certificate - done, PASS

`python -I scripts/payload_kit.py cert C:/Users/redgi/AppData/Local/Temp/namcg-cert-250
chapters/appH-microscopic-proofs.tex=proposals/250-f-conformal-continuation-gsign/appH-spliced.tex
--probe "Continuation sign rule for the induced curvature coefficient"`

Result (saved to `cert_250_output.txt`, 727 B): pdflatex/bibtex/pdflatex/
pdflatex `rc=[0,0,0,0]`; undefined citations 0, undefined references 0,
multiply defined 0, bibtex warnings 0; **Overfull hbox total 0, >2.0pt 0,
max 0.000pt**; 591 pages; probe found 1; throwaway-repo `git diff --check`
rc=0 with its injected trailing-space control FIRED; scratch trees removed;
`CERT PASS`, exit 0. Right-margin discipline satisfied (no Overfull box at
all, let alone above 2pt).

### 4. Proposal - done, under the cap

`proposal-r1.md` was written to the required section order and then trimmed
four times with anchored, self-guarded scripts: `trim_proposal_250.py`
(prose, -410 B), `trim_proposal_250_b.py` (replaced the verbatim payload
block with a marked excerpt plus a pointer to the authority file and its
sha1, -1271 B), `trim_proposal_250_c.py` (recorded the actual certificate
result and the trim helpers, +360 B), `trim_proposal_250_d.py` and two
inline fixes (-120 B). Final 25571 B = 24.97 KB, sha1
`c780126cdd3e82b4eaa5ef14aa6eb7bcc8238a88`, LF, no CR.

The trim scripts change no mathematics and no payload text; they are kept in
the folder so the gatekeeper can see exactly what was compressed. The full
payload text remains authoritative in `payload_src_r1.tex` and is reproduced
byte-exactly by `gen_payload_250.py`.

Two guard bugs were found in the trim scripts themselves and fixed before use:
a span assertion that required the load-bearing relation exactly once when it
occurs twice, and a `%`-format literal in which the TeX comment line
`% EXCERPT` was parsed as the conversion `% E`. Both are recorded here because
they are the same class of error as the item 117 vacuous-guard lesson.

## Content of the result (for the next reader)

Derived, not assumed: the manuscript's continuation convention
(`app:seeley-dewitt`, `S_E = -i S_L`) applied term by term forces
`C_R^L = -C_R^E`. The rule is pinned, not chosen: on the microscopic kinetic
term `-N (partial_L sigma)^2` of `lem:msigma` it returns the
positive-definite Euclidean term `+i N int (partial_E sigma)^2`; the opposite
rule returns its negative (control K1-ctrl). With the universal `a_1` piece
`C_R^E = -N_0 (LUV^2 - mu^2)/(192 pi^2)` and the Lorentzian matching
`eq:W-EH`, this gives `1/(16 pi G_eff) = N_0 (LUV^2 - mu^2)/(192 pi^2)`,
`G_eff = 12 pi/(N_0 (LUV^2 - mu^2))` and `sign G_eff = sign N_0`, replacing
item 249's declared `G_eff > 0` (H7) by a conditional derivation.
`Z_ind = -3/(4 pi G_eff v^2)` is signature-independent, so the
conformal-factor (ghost) sign belongs to the induced term and is not a Wick
artefact.

Bounded: one clause of Problem F's missing-step list (appH L5322-5327, "the
continuation convention"), and the check the manuscript explicitly requests at
appH L5292-5293. Not derived: any value of `G_eff`; the weighted sector sum or
`N_0`; the finite-counterterm scheme; `ass:emergent-op`; `ass:dictionary`;
`ass:lorentzian`; the contour/stability question behind the scout's five
prescriptions (none of which is adopted, verified or needed here - they were
not independently verified).

Classification: **PROGRAMME CONDITIONAL**. Problems F and B remain OPEN.
Milestone assessment: candidate trigger 1 in a bounded form; trigger 3 does
not apply (no merged claim is wrong - the manuscript's two displayed
conventions were already mutually consistent).

## File inventory at end of round 1

| file | bytes | note |
|------|-------|------|
| `proposal-r1.md` | 25571 | the proposal, LF |
| `JOURNAL.md` | this file | LF |
| `verify_250.py` | 18853 | 32 checks + 9 controls, exit 0 |
| `verify_250_output.txt` | 4857 | saved green-run stdout |
| `patch_verify_250.py` | 6652 | 5 anchored edits to the predecessor's file |
| `patch_verify_250_ascii.py` | 1403 | pure-ASCII repair |
| `gen_payload_250.py` | 3243 | pin, guards, splice, POST by slicing |
| `payload_src_r1.tex` | 2728 | payload source, LF |
| `appH-spliced.tex` | 1403723 | spliced file for the certificate |
| `cert_250_output.txt` | 727 | CERT PASS |
| `trim_proposal_250.py` | 10004 | size trim A |
| `trim_proposal_250_b.py` | 4412 | size trim B (payload excerpt) |
| `trim_proposal_250_c.py` | - | size trim C (cert result) |
| `trim_proposal_250_d.py` | - | size trim D (final) |

## Re-run commands

```
python -I proposals/250-f-conformal-continuation-gsign/verify_250.py
python -I proposals/250-f-conformal-continuation-gsign/gen_payload_250.py
python -I scripts/payload_kit.py cert <SCRATCH-OUTSIDE-REPO> chapters/appH-microscopic-proofs.tex=proposals/250-f-conformal-continuation-gsign/appH-spliced.tex --probe "Continuation sign rule for the induced curvature coefficient"
```

Expected invariants are listed in the proposal's reproduction pack.
## Note on the captured outputs

'verify_250_output.txt' (62 CR) and 'cert_250_output.txt' (12 CR) are
byte-faithful captures of tool stdout on this Windows console, so they
carry CRLF. They are artifacts, not markdown. Compare them line by line,
not byte for byte, against a fresh re-run.

## Round 2 - 2026-12-21, response to review-r1.md

Dispatch: resume item 250 as originator of round 2. Verdict on r1: ACCEPT WITH
REQUIRED REVISIONS, MILESTONE none, FLAGS none. `review-r1.md` (14949 B, sha1
`2416eec85b49d4a6`) read in full before any edit.

### Finding dispositions

- **F2 (extra `/v^2`, REQUIRED) - applied.** Independently re-derived before
  accepting: `\sqrt{-g}\,R_L = -6\Omega\Box_L\Omega = 6(\partial_L\Omega)^2
  - 3\Box_L(\Omega^2)`, and `(\partial\Omega)^2=(\partial\sigma)^2/v^2`
  supplies the `v^2` once, in the sigma-form at payload L17. The r1 payload
  wrote `6(\partial_L\Omega)^2/v^2`, double-counting it. Confirmed that the
  error was confined to the payload display: `verify_250.py` check `L5`
  asserts the Omega-form with no `/v^2`, the r1 proposal's Steps 1 and 3 were
  already correct, and the sign rule is normalization-independent because the
  `6/v^2` cancels in the continuation ratio.
- **F1 (boundary condition mislocated, REQUIRED) - applied.** The
  proper-time window `eq:s-limits` (ch08 L83-86: `s_min=\LUV^{-2}`,
  `s_max=\mu^{-2}`) is an `s`-interval and cannot remove a *spacetime* total
  divergence. Replaced by compact support in the spacetime integration
  region; hypothesis H9 re-worded to match.
- **F3 (labels list, optional) - applied.** Re-censused the payload: it
  references exactly **7** distinct labels - `app:seeley-dewitt`,
  `lem:msigma` (x2), `eq:universal-R`, `eq:W-EH`, `eq:Z-sigma`,
  `ass:emergent-op`, `ass:lorentzian`. `thm:Geff` was never referenced;
  `eq:s-limits` was referenced only by the clause F1 deletes. All 7 (plus the
  two removed) are defined exactly once across `chapters/`, re-counted this
  round rather than taken from the review.
- **F4 (21 vs 22 CTRL-FIRED, optional) - applied.** Re-counted from the
  current generator run: **22** lines, no DEAD. The r1 figure of 21 was wrong;
  the reproduction pack now states 22.

### RESEARCHER-DECISION D10 (F1 option)

The reviewer offered two legal options: drop the `\eqref{eq:s-limits}` from
the boundary clause, or re-anchor it at the limit-pair sentence. **Chosen:
drop it.** Reasons: (i) strictly minimal, and it adopts the gatekeeper's own
verified snippet verbatim, minimising r2 re-verification; (ii) re-anchoring
would attach an `s`-interval label to a `(\LUV,\mu)` pair, a milder instance
of the same geographic mislocation F1 objects to, and the payload's formula
already displays `(\LUV^2-\mu^2)` explicitly so nothing is lost; (iii) the
label stays defined once, so no undefined-reference risk - the certificate
confirms 0 undefined references. Rejected: re-anchoring at the limit-pair
sentence. Recorded in proposal-r2.md as D10.

### Pinned-file supersession

`payload_src_r1.tex` was copied byte-for-byte to
`payload_src_r1_pre_f1f2.tex` **before** any edit, and the copy was asserted
byte-identical to the source:

- pre-edit / superseded copy: sha1 `13b61f4d5ca3de2c9a3c69fa77be3453752dbff6`,
  2728 B (both files).
- post-edit `payload_src_r1.tex`: sha1
  `21fd9fa454f5c76a229f249ee7ede7473f5cabd7`, 2712 B (-16 B).

`patch_payload_250_r2.py` (4797 B) makes the copy, refuses to run if the
target already exists (exit 4), asserts the F1+F2 anchor occurs exactly once
(exit 2 otherwise), carries an injected positive control proving the abort path
is reachable, and asserts post-conditions: no CR, no `(\partial_L\Omega)^2/v^2`,
no `eq:s-limits`, no `proper-time`, the two replacement fragments present, and
four untouched fragments (the `6/v^2` sigma-form, the sign rule, the `G_eff`
display, the closer) intact. Run: EXIT=0, `PAYLOAD PATCH OK`.

### Re-runs (all under a 300 s cap, all green)

- `verify_250.py` (byte-unchanged, sha1
  `af559421532eae2cf207e3cca8ee7f43817b3000`): EXIT=0, `SUMMARY: 32 checks,
  32 PASS, 0 FAIL`, `CONTROLS: 9 fired, 0 NOT-FIRED`, `ALL CHECKS PASS; ALL
  CONTROLS FIRE`. Saved `verify_250_r2_output.txt` (4857 B), **byte-identical
  to r1's** - which is the evidence that the corrections are payload-only and
  that the script never encoded the F2 error.
- `gen_payload_250.py` (unchanged; it loads the payload from file and embeds
  no payload text, so no generator edit was needed): EXIT=0. PRE pin re-verified
  `13063fed2770c2fb4d1c0144194d463a05bfb258` / 1400946 B; anchor unique at PRE
  line 5329; `GUARD backslash-survival: CLEAN` with its control FIRED;
  `payload guards: CLEAN`; 22 CTRL-FIRED, no DEAD; `INS sha1
  7527059210efb5f5af738a30efd5d090a80dbfd9` 2761 B CRLF=47; `POST sha1
  ed05c448cbe81952e2105e6a27f358747f6a4420` 1403707 B; `anchor PRE line 5329,
  POST line 5376`; POST recomputed independently by slicing,
  `1403707 B = 1400946 B + 2761 B`; `PAYLOAD OK`. Saved
  `gen_payload_250_r2_output.txt` (1182 B).
- Fresh out-of-repo compile certificate (scratch
  `C:/Users/redgi/AppData/Local/Temp/namcg-cert-250-r2`, removed by the kit):
  `rc=[0,0,0,0]`, undefined citations 0, undefined references 0, multiply
  defined 0, bibtex warnings 0, **Overfull hbox total 0 / >2.0pt 0 / max
  0.000pt**, 591 pages, both probes found (the paragraph title and the new F1
  phrase "have compact support in the spacetime integration region", which
  proves the correction reaches the PDF), throwaway `git diff --check` rc=0
  with its injected control FIRED, `CERT PASS`, exit 0. Saved
  `cert_250_r2_output.txt` (796 B).
- PRE pin re-verified against the working tree after the certificate run:
  still `13063fed…` / 1400946 B.

### Proposal

`proposal-r2.md` written as a **full, self-contained package** (never a diff),
with a revision-note section listing every change from r1 and the disposition
of F1-F4. `proposal-r1.md` was not edited (still 25571 B, sha1
`c780126cdd3e82b4eaa5ef14aa6eb7bcc8238a88`).

**Size decision (D11).** r1 was trimmed to the orchestrator's 25 KB cap by
removing a payload duplicated in full. r2 must additionally carry the required
revision-note section and be self-contained; `proposal-r2.md` is 33486 B
(32.70 KB, LF, sha1 `7fb9d86069ac2ac5e1954f4d9a06b13a89a16eb5`). I kept the
cap as a target for the unchanged material and accepted the revision note and
the re-stated derivation on top, rather than dropping the hypothesis class,
the claim table or the reproduction-pack expected outputs to hit the number -
per CLAUDE.md, "package size never substitutes for mathematical significance
or rigor". If the orchestrator requires r2 under 25 KB, the trimmable material
is the restated unchanged Steps 0-1/2/5, the Decisions D1-D9 (already recorded
in r1 and here), and the file table; say so and it will be done in one pass.

### Round 2 file inventory

| file | bytes | sha1 (first 16) |
|------|-------|-----------------|
| `proposal-r2.md` | 33486 | `7fb9d86069ac2ac5` |
| `proposal-r1.md` | 25571 | `c780126cdd3e82b4` (unedited) |
| `review-r1.md` | 14949 | `2416eec85b49d4a6` (gatekeeper's) |
| `JOURNAL.md` | this file | - |
| `payload_src_r1.tex` | 2712 | `21fd9fa454f5c76a` |
| `payload_src_r1_pre_f1f2.tex` | 2728 | `13b61f4d5ca3de2c` |
| `patch_payload_250_r2.py` | 4797 | `4c383520b767538d` |
| `appH-spliced.tex` | 1403707 | `ed05c448cbe81952` |
| `verify_250.py` | 18853 | `af559421532eae2c` |
| `verify_250_r2_output.txt` | 4857 | `3427a4a95a48b413` |
| `gen_payload_250_r2_output.txt` | 1182 | `92779386cf73fb41` |
| `cert_250_r2_output.txt` | 796 | `9cbad2c110988b39` |

No file outside this folder was written. No status, priority or completion
label was changed. `chapters/`, `bib/`, `scripts/` and `reports/` untouched.
