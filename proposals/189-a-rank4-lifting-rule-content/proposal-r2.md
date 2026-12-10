# Proposal 189-a-rank4-lifting-rule-content, round 2 (minimal F1 correction)

## Scope of this round

This is a **minimal correction round**, not a new result. It applies exactly one
gatekeeper-required textual fix (finding **F1** of `review-r1.md`, ACCEPT WITH
REQUIRED REVISIONS) to the round-1 payload, regenerates all pinned artifacts under
**new supersession filenames**, re-verifies and re-certifies. **No new physics, no
new assumptions, no other change anywhere.** The mathematics of round 1 is unchanged
(both verification scripts re-run byte-identically, below). The r1 files are
byte-untouched (hashes before and after, below).

## The exact diff applied (gatekeeper F1, verbatim)

File: `payload_src_r2.tex`, line 2 (the keep-list sentence). The r1 source
(`payload_src_r1.tex`, pin `2f640af3c130c065775a4cc53da782f0c7c49b4a`, 4,460 B) was
read; the single fragment below was replaced; every other byte is unchanged (line 1
and lines 3–22 verified byte-identical to r1).

**Old fragment (r1, line 2):**

> the charge \(K_0\) of the paragraph on the charge \(K_0\) at the operator bivector
> of the rank-\(4\) point, the prescription of the paragraph on quadratic
> fluctuations, the transfer identity of that paragraph, and the lifting rule and
> the surviving datum of the paragraph on the modular comparison.

**New fragment (r2, line 2):**

> the charge \(K_0\) of the paragraph on the charge \(K_0\) at the operator bivector
> of the rank-\(4\) point, its prescription and its transfer identity, and the
> lifting rule and the surviving datum of the paragraph on the modular comparison.

This is the **Corrected snippet** of `review-r1.md` applied verbatim (the possessive
"its prescription and its transfer identity" is the form the gatekeeper preferred for
minimality). The corrected fragment is **shorter** than the original (the payload is
58 B shorter; the line count is unchanged), so it cannot add right-margin risk.

**F1 rationale (gatekeeper, verbatim intent).** appH L1551 ("by the prescription of
the paragraph on the charge \(K_0\)") and L1538 ("The transfer identity of the charge
paragraph") both attribute the prescription (appH L1434) and the transfer identity
(L1437) to the paragraph on the charge \(K_0\) (heading L1396); the paragraph on
quadratic fluctuations (heading L1323) supplies the isometry and fluctuation space,
which the keep-list already names directly ("the unitary \(\mathcal Y\), ... the
one-particle space \(\mathfrak h_{\mathrm{fl}}=\mathcal Y(\mathcal H\otimes\mathfrak
K_>)\)"). Both attribution lines were re-read in the live tree this session and match
the review's quotation. The r1 keep-list sentence misattributed both objects to the
paragraph on quadratic fluctuations; the correction restores the manuscript's own
paragraph-attribution convention.

## Application of F1 (mechanical, auditable)

`apply_f1_r2.py` reads `payload_src_r1.tex`, asserts the r1 pin, asserts the old
fragment occurs **exactly once**, replaces it, asserts the byte accounting and the
LF/no-trailing-newline form, and writes `payload_src_r2.tex`. It does not write the
r1 file. The replacement is a single `str.replace(old, new, 1)` guarded by the
occurrence-count and byte-accounting assertions.

## New pins (r2)

| Object | Form | sha1 | Bytes | Lines / CRLF |
|--------|------|------|-------|--------------|
| `payload_src_r2.tex` | LF source on disk | `a0d4f9f180fb511be14d76ad06e31483f09c97d5` | 4,402 B | 22 lines, CRLF 0, no trailing newline |
| INS (CRLF-normalised) | spliced insertion block | `7e371d198f3a5801f795c91e0dc2db15f8f389a2` | 4,427 B | CRLF 23 |
| `appH-spliced-r2.tex` | POST (spliced manuscript) | `dedfafa15431f8f63c9b01912d898e59d8a4a84a` | 1,158,993 B | 5,933 lines |
| PRE `chapters/appH-microscopic-proofs.tex` | live (unchanged) | `67f191573f057d2c1afaaee581f2d1b93070e0b6` | 1,154,566 B | 5,910 lines |

- **Byte chain:** POST = PRE + len(INS) exactly (1,154,566 + 4,427 = 1,158,993);
  canonical `replace(anchor, payload+anchor)` accounting; the payload ends CRLF CRLF
  and the anchor blank line is consumed. Independently reconstructed by slicing
  (`verify_chain_r2.py`): POST = PRE[:anchor] + INS + PRE[anchor:], head (PRE
  L1–1570) and tail (PRE L1571–end) byte-identical between PRE and POST.
- **Anchor:** the unique two-line form `\paragraph{Missing step.}` + "An
  error-controlled identification of the algebraic inclusion generated". The heading
  alone occurs 9 times and was **not** used. Anchor PRE line 1571 → POST line 1594;
  payload occupies POST lines 1571–1593.
- **Line count unchanged from r1** (5,933 POST lines; the fix is within one line);
  **byte count shorter than r1** (POST 1,158,993 B vs r1 1,159,051 B; INS 4,427 B vs
  r1 4,485 B).
- **CRLF discipline:** the spliced file is CRLF-only (0 bare LF, 0 bare CR), UTF-8
  without BOM.

## Supersession table (old r1 pins vs new r2 pins)

Per the pinned-file supersession convention, the r1 pins are recorded alongside the
r2 pins (also recorded in `splice-r2.txt`):

| Object | r1 pin | r2 pin | delta |
|--------|--------|--------|-------|
| LF source | `payload_src_r1.tex` `2f640af3c130c065775a4cc53da782f0c7c49b4a`, 4,460 B, 22 lines | `payload_src_r2.tex` `a0d4f9f180fb511be14d76ad06e31483f09c97d5`, 4,402 B, 22 lines | −58 B |
| CRLF INS | `ffa03c7171c320230139ddfba58f0396731906fe`, 4,485 B, CRLF 23 | `7e371d198f3a5801f795c91e0dc2db15f8f389a2`, 4,427 B, CRLF 23 | −58 B |
| POST | `appH-spliced-r1.tex` `9834d0036634b6693e366047b16d2364fa102d08`, 1,159,051 B | `appH-spliced-r2.tex` `dedfafa15431f8f63c9b01912d898e59d8a4a84a`, 1,158,993 B | −58 B |
| PRE | `67f191573f057d2c1afaaee581f2d1b93070e0b6`, 1,154,566 B | (unchanged) | 0 |

The r1 files (`payload_src_r1.tex`, `make189_r1.py`, `appH-spliced-r1.tex`,
`splice-r1.txt`, `proposal-r1.md`, `review-r1.md`, `s189_core.py`, `s189_transfer.py`,
`probe_notation.py`, `patch_verbose.py`, `cert189_r1-out.txt`,
`cert189_r1-pre-out.txt`, `s189_core-out.txt`, `s189_transfer-out.txt`) remain
**byte-untouched**; `snap189_r2.py` recorded their sha1 + byte counts before and
after this round and they are identical (see "r1 files byte-untouched" below).

## Generator guard results (`make189_r2.py`)

`scripts/payload_kit.py selftest` was run first and **PASS**ed (23 positive controls
fired). The generator then reported:

- **PRE pin asserted:** `67f191573f057d2c1afaaee581f2d1b93070e0b6`, 1,154,566 B —
  matches the live `chapters/appH-microscopic-proofs.tex` (no integration since item
  188, as required; had it not matched the generator would have stopped).
- **Escape-survival backslash-multiset guard:** identical command multiset; injected
  control (a removed backslash) **FIRED**.
- **F1 content pins:** the corrected sentence is present **exactly once** and the old
  misattributing fragment ("the prescription of the paragraph on quadratic
  fluctuations, the transfer identity of that paragraph") is **absent**. Injected
  positive controls: removing the corrected sentence makes the presence guard **FIRED**;
  injecting the old fragment makes the absence guard **FIRED**. Never DEAD.
- **Kit payload guards:** `CLEAN`; all **22 kit CTRL-\* FIRED**, 0 DEAD.
- **Content pins:** headline, determined content, off-form bound, structural and
  selection sentences and closer present exactly once; **negative pins:** no closure
  language, no minted macro (no `\mathrm{End}`), no `\label`, no `\cite`.
- **Anchor-uniqueness control** (duplicated anchor): **FIRED**.
- **Blank-line-join control** (anchor loses its preceding blank line): **FIRED**.
- **Idempotence:** the payload is not already present in PRE, and a second splice of
  the same payload into the result fails the already-present assertion — control
  **FIRED**.
- **Output content pin:** the written `appH-spliced-r2.tex` byte-matches the computed
  POST and contains payload + anchor exactly once.

**CTRL FIRED count: 28** (22 kit controls + escape-survival + F1 presence + F1
absence + anchor-uniqueness + blank-line-join + idempotence). **DEAD count: 0.**

## Verification-script re-runs (unchanged scripts)

The mathematics did not change, so `s189_core.py` and `s189_transfer.py` were re-run
**unchanged** (their sha1 pins are unchanged: `831895a5…` and `308b1499…`). Fresh
outputs saved to `verify189_r2-core.txt` and `verify189_r2-transfer.txt`; both are
**byte-identical** to the r1 saved outputs (`s189_core-out.txt`,
`s189_transfer-out.txt`):

- `s189_core.py` → `ALL CHECKS PASS  CONTROLS FIRED 14  DEAD 0` (T1–T7 and their teeth).
- `s189_transfer.py` → `ALL CHECKS PASS  CONTROLS FIRED 10  DEAD 0` (U1–U5 and their teeth).

## Fresh compile certificate (r2 payload, out-of-repo)

`python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/189-a-rank4-lifting-rule-content/appH-spliced-r2.tex --probe "The content of the lifting rule on the transfer form" --probe "close nothing in Problem"`
→ log tail saved to `cert189_r2-out.txt`:

- spliced file sha1 `dedfafa15431f8f63c9b01912d898e59d8a4a84a` (1,158,993 B) — matches the generator POST pin;
- `rc=[0, 0, 0, 0]` (pdflatex; bibtex; pdflatex; pdflatex);
- undefined citations **0**, undefined references **0**, multiply defined **0**, bibtex Warning-- **0**;
- Overfull \hbox: total **0**, >2pt **0**, max 0.000pt;
- **525 pages**, 3,795,600 bytes;
- probe "The content of the lifting rule on the transfer form": **1**; probe "close nothing in Problem": **42**;
- throwaway-repo `git diff --check` rc=0, 0 lines; injected trailing-space control **FIRED**;
- **CERT PASS**.

The PRE calibration is unchanged (**523 pages**; `cert189_r1-pre-out.txt`); it was not
re-run. The PRE pin hash was re-confirmed this session:
`67f191573f057d2c1afaaee581f2d1b93070e0b6`, 1,154,566 B. The +2-page delta against the
523-page PRE calibration is the same review-188-r1 m3 pagination artifact at the same
insertion point; the build is clean.

## Explicit statements

- **No other change.** Only the line-2 fragment above was altered; line 1 and lines
  3–22 of the payload are byte-identical to r1, and no manuscript line was edited.
- **No new physics.** The determination, the bound and every claim are exactly those
  of round 1 (`proposal-r1.md`).
- **No new assumptions.** The transfer identity and the transport relation remain
  inputs (appH L1449/L1497/L1543); nothing was added or removed from the input list.
- **No status/priority/completion label touched.** Problem A stays
  `OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL`
  (problem-ledger appendix, appH L15–20). No label was added, removed or changed.
- **Missing step untouched.** The payload is spliced before the Missing-step anchor
  (appH L1571–1578); that paragraph is not edited, and appH L1566/L1569 (the item-188
  scoped sentences) are not edited.
- **No citation added.** The payload carries no `\cite`; `bib/namcg.bib` is untouched
  (pin `998b517f4569af2a6923c067ed5ec48f603ab4f3`, 42,597 B, re-verified); `citecheck`
  not applicable.

## r1 files byte-untouched (before/after hashes)

`snap189_r2.py` wrote `snap189_r2-before.txt` before any work and
`snap189_r2-after.txt` after; the two are identical. The r1 pins (unchanged):

```
payload_src_r1.tex 2f640af3c130c065775a4cc53da782f0c7c49b4a 4460
make189_r1.py      cedf484094b84aac4794b31b2ff924911fcd04ce 6767
appH-spliced-r1.tex 9834d0036634b6693e366047b16d2364fa102d08 1159051
splice-r1.txt      65f13641875ba46289b1addfb8c9090fbf152cce 598
proposal-r1.md     b87dc7f80e074be265523687dfd40e31cc195ee0 28789
review-r1.md       d2b9642e3ba76a218722ccfc21695fc5849456af 17985
s189_core.py       831895a59937bb1aba0f6f8a85332457e57e268a 14541
s189_transfer.py   308b149903b0423c9440b5d0865e56991a45233a 11347
probe_notation.py  e9f60aa1679b8565c35e87313ee63d5ba3a329a8 1541
patch_verbose.py   bfa507c8f9bd9238d6d3aea39d8080cd0be1d318 4067
cert189_r1-out.txt a9f083380c6c93c88a41e54ec168ecb880138d97 757
cert189_r1-pre-out.txt 477efa1e1277d91ad3562437f410f11b3aaed2fb 654
s189_core-out.txt  980920e113c9dba2b1627714743555b2e87b478c 831
s189_transfer-out.txt a8f687ed33edd26a145c5b6a50309c749061f8be 529
chapters/appH-microscopic-proofs.tex 67f191573f057d2c1afaaee581f2d1b93070e0b6 1154566
bib/namcg.bib      998b517f4569af2a6923c067ed5ec48f603ab4f3 42597
```

## Files created this round

- `payload_src_r2.tex` — the r2 payload source (only the line-2 fragment replaced).
- `make189_r2.py` — the r2 generator (reads `payload_src_r2.tex`, writes
  `appH-spliced-r2.tex` and `splice-r2.txt`, re-pins, F1 content guards + controls).
- `appH-spliced-r2.tex` — the spliced manuscript result (byte-matches the POST pin).
- `splice-r2.txt` — the splice report (both payload forms + old/new supersession pins).
- `proposal-r2.md` — this change record.
- `verify189_r2-core.txt`, `verify189_r2-transfer.txt` — fresh verification outputs.
- `cert189_r2-out.txt` — the fresh out-of-repo compile-certificate log tail.
- `apply_f1_r2.py` — the mechanical F1 application script (auditable).
- `verify_chain_r2.py` — independent byte-chain re-check (verification only).
- `snap189_r2.py`, `snap189_r2-before.txt`, `snap189_r2-after.txt` — the
  byte-untouched proof for the r1 files and live pins.

## Reproduction pack (exact re-run commands)

Run from the repository root.

1. `python scripts/payload_kit.py selftest` → `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`.
2. `python proposals/189-a-rank4-lifting-rule-content/apply_f1_r2.py` → writes `payload_src_r2.tex` (`a0d4f9f1…`, 4,402 B).
3. `python proposals/189-a-rank4-lifting-rule-content/make189_r2.py` → `SELFTEST PASS`; `PRE sha1 67f19157… 1154566 B`; `payload guards: CLEAN`; all `CTRL-* FIRED` (22 kit + escape-survival + F1 presence + F1 absence + anchor-uniqueness + blank-line-join + idempotence), `0 DEAD`; `POST sha1 dedfafa1… 1158993 B (PRE + 4427 B)`; writes `appH-spliced-r2.tex` and `splice-r2.txt`.
4. `python proposals/189-a-rank4-lifting-rule-content/verify_chain_r2.py` → `CHAIN OK` (independent slice reconstruction; head/tail identical; CRLF-only; corrected sentence once; old fragment absent).
5. `python proposals/189-a-rank4-lifting-rule-content/s189_core.py` → `ALL CHECKS PASS  CONTROLS FIRED 14  DEAD 0`.
6. `python proposals/189-a-rank4-lifting-rule-content/s189_transfer.py` → `ALL CHECKS PASS  CONTROLS FIRED 10  DEAD 0`.
7. Compile certificate (out-of-repo; `<scratch>` outside the repository):
   `python scripts/payload_kit.py cert <scratch> chapters/appH-microscopic-proofs.tex=proposals/189-a-rank4-lifting-rule-content/appH-spliced-r2.tex --probe "The content of the lifting rule on the transfer form" --probe "close nothing in Problem"` → `CERT PASS`, 525 pages, 0 overfull >2pt, 0 undefined, both probes found.

## Disposition

**Corrected per F1; ready for re-review.** The single required textual correction is
applied, all pins are regenerated under new supersession filenames, the byte chain is
exact, the verification scripts re-run byte-identically, and the compile certificate
passes. No label, no Missing-step edit, no new physics, no new assumption. The
integrator, if integration proceeds, must re-anchor against the live tree and must not
edit appH L1566/L1569.