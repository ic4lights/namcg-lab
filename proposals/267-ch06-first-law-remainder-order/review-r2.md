VERDICT: ACCEPT | MILESTONE: M3 | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
Round 2 applies the three round-1 corrected snippets (E4/F2, E4/F1 and E10/F1) word for word and changes nothing else. Finding F1 and finding F2 are resolved, every reproduction and certificate step matches the pack, and I recomputed all three POST files independently with matching hashes and sizes.

## Source reading
- **Full scan.** The literal full scan for ordinal 182 was done in five passes (`scratch/gk267/scan-attestation-{1..5}-of-5.md`).
- **Manifest still holds.** I re-hashed against `scratch/gk267/manifest-sha1.txt`:
  - 31 of 31 SHA-1 entries match (the 30 `chapters/*.tex` files plus `bib/namcg.bib`), with 0 mismatches.
  - All 30 byte counts match.
  - `find chapters -name '*.tex'` lists 30 files, so there are no new files.
  - appH is still 85ed18dc… / 1,524,996 B, which is item 266, accepted and uncommitted. That is expected under the 2026-10-15 directive.
  - The full scan therefore still covers this round.
- **Targeted reads this round.**
  - POST ch06, lines 225–296 and 440–452.
  - POST ch07, lines 255–290.
  - The ass:EE region, ch06 lines 60–90, diffed PRE against POST: identical.
  - appH lines 2203–2205.
- **Unreadable files.** None.

## Claim under review
- **Claim.** This is the round-1 M3 correction of merged text. The additive O(ℓ³) remainders in ch06 eq:HD-boost, eq:first-law and eq:first-law-zero, the prop:ward wording, ch07 eq:deltaA-G and eq:mass-identity, and appB line 142 become O(ℓ⁶). The package adds eq:ball-moment and repairs the proof of lem:point. Round 2 adds two things:
  - F1: a statement that for the non-conformal tensor block the O(ℓ⁶) remainder is posited by ass:EE in the form of prop:ward, not derived, together with the explicit O(ℓ⁶) condition in the ch07 sentence about an axis-independent term;
  - F2: "the first variation of eq:HD-boost".
- **Target.** M3 correction; this is not a ledger problem.
- **Problem B status.** Problem B is affected only through context. appH lines 2203–2205, verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived." This is unchanged.

## Checks performed
**Snippets and diff (protocol 5)**
- `diff edits_r1.txt edits_r2.txt` shows exactly three hunks: lines 34–35 (F2), line 73 (F1 for E4) and lines 141–142 (F1 for E10).
- Each hunk matches the review-r1 snippet byte for byte.
- Diffing the r1 and r2 spliced files (CR stripped) shows only the same three regions.
- The diff of PRE against POST for ch06 touches only lines 161, 173, 228, 235a, 246 and 399. The ass:EE statement is untouched.

**`make_payload_r2.py`**
- rc 0, and its output is byte-identical to `make_payload_r2.out`.
- "snippet applied" ×3; "3/3 review snippets found exactly once"; "edits changed r1->r2: [4, 10]", with FILE and OLD unchanged.
- 244 CTRL-FIRED and 0 CTRL-DEAD. These include the html-entity control and the backslash-survival control (escape-survival ×11), plus 3 r1-wording-teeth.
- "payload guards: CLEAN" ×11 and "escape-survival: OK" ×11.
- Each r1-only wording occurs once in the r1 POST and 0 times in the r2 POST. All 3 snippets occur once in the r2 POST, and the appB r2 POST equals the r1 POST.
- The spliced-r2 files it rewrote are byte-identical to the pinned copies (`sha1sum -c` OK).

**Other reproduction scripts**
- `orders_check.py`: rc 0, output byte-identical to `orders_check.out` (22 PASS lines and ALL PASS).
- `payload_kit.py selftest`: SELFTEST PASS, 23 controls fired.

**Independent POST recomputation**
My own `@@@` parser (scratchpad `post_r2.py`) converts LF to CRLF, requires each OLD to occur exactly once in both PRE and the running text, and applies the edits by byte `find`:

| File | PRE | POST | Per-edit deltas |
|---|---|---|---|
| ch06 | b16db838… / 20384 | **54ae3e868f0e306d37d03c777919cbb486857435 / 22842 B** | +0, +38, +0, +2386, +0, +34 |
| ch07 | 70e4b582… / 20136 | **95524cc09f1e3ccd825f20e5e24a48c77030f3f2 / 20739 B** | +0, +19, +0, +584 |
| appB | fcf75e5a… / 8789 | **0ad481d1d81b5f1c42b09a370c33728f50986423 / 8887 B** | +98 |

- Each POST equals its `*-spliced-r2.tex` file.
- No bare LF, no bare CR, no BOM, and no O(\ell^3) remains.
- eq:ball-moment is defined exactly once.
- The live chapter files still carry the PRE hashes.

**Certificate**
- I ran it out of repo in `…\scratchpad\cert267r2b` with all three spliced files.
- Results: rc [0,0,0,0]; undefined citations, undefined references and multiply defined labels all 0; Overfull hbox total 0, none above 2 pt.
- 625 pages and 4,404,648 B, identical to `cert_r2.out`.
- The researcher's four probes each return 1. My two extra probes are present.
- The diff --check control FIRED; CERT PASS.
- **Probe change.** The first run's probe contained TeX source (`Proposition~\ref{prop:ward}, posits`), which cannot match the PDF text. Replacing it with plain phrases from the PDF ("remainder is therefore not derived", "the other terms keep an") is legitimate:
  - both phrases come from the new F1 text;
  - each matches exactly once;
  - the compile lines are unchanged;
  - no check was weakened.

**Mathematics**
- All edits other than the three snippets are byte-identical to r1, so my r1 re-derivation (ball moment, δA|_V, G⁽¹⁾₀₀ = R⁽¹⁾_Σ/2, lem:point) still applies.
- My re-run of `gk_check.py` hit the 300 s execution cap and printed nothing. I rely on its recorded r1 results; `orders_check.py` reproduced.
- I checked the new E10 clause by hand. The axis-independent term s plus −(4πκ/15)ℓ⁴m²T(u,u) + O(ℓ⁶) for each axis gives, as the difference between axes u and v, −(4πκ/15)ℓ⁴m²[T(u,u) − T(v,v)] + O(ℓ⁶) = 0. Dividing by ℓ⁴ and letting ℓ → 0 gives axis independence. The clause states exactly the hypothesis this step needs.

**Labels and status**
- No status, priority or completion label is changed, and ass:EE is untouched.
- The new references (ass:EE, prop:ward) resolve, and the build reports 0 undefined references.

## Findings
- **F1 (major, round 1): resolved.** The E4 sentence now records that for the tensor block the O(ℓ⁶) remainder is posited by ass:EE in the form of prop:ward, not derived. E10 states the O(ℓ⁶) condition. Both are verbatim.
- **F2 (minor, round 1): resolved.** The text now reads "the first variation of~\eqref{eq:HD-boost}".
- **F3 (major, pre-existing PRIOR-CLAIM-ERROR, ch07 eq:deltaA-G sign and normalisation).** This concerns merged text outside this package's edits. E7 only changes the remainder order, so no flag attaches to this package's text. It stays a routed outside item (R1) and is not fixed here.
- **F4, F5 and F6 (minor, pre-existing)** and **follow-ups R1–R8** stay routed outside items, exactly as listed in review-r1.md.
- **New findings:** none. The E10 source now has a line of about 110 characters. TeX ignores source line length, and the certificate shows no overfull box, so this is not a finding.

## Scope of what is established
The scope is unchanged from round 1:
- **Derived.** For first-order smooth variations about Minkowski spacetime:
  - both leading terms are O(ℓ⁴);
  - eq:ball-moment holds with an O(ℓ⁶) remainder;
  - δA|_V = −(4π/15)ℓ⁴δG_uu + O(ℓ⁶);
  - the remainder is O(ℓ⁶) for matter of conformal form.
- **Now explicit.** For the tensor block, the O(ℓ⁶) remainder is an input posited by ass:EE and prop:ward. It is not derived.
- **Repaired lem:point proof.** It is valid given eq:mass-identity with an O(ℓ⁶) remainder. Its robustness to an axis-independent term is conditional and correctly scoped.
- **Still conditional.** thm:mT remains a conditional compatibility statement.
- **Still open.** The remainder about a curved background, the non-conformal first law, and Problem B's stationarity step. Problem B remains OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL.
- **Ranked avenues** (unchanged from round 1):
  1. F3 normalisation repair.
  2. Body-verified operator content of the tensor block (Casini–Galante–Myers, Speranza).
  3. Parity of the approximate-CKV corrections about a curved background.

## Recommended disposition
Integrate as-is. Integrator instructions (run alone, then `python scripts/build_check.py`, then refresh the digest):

- **Source folder.** `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\267-ch06-first-law-remainder-order\`
- **Edits file.** `edits_r2.txt`: 11 replace-once edits, LF in the file, applied as CRLF.
- **Check each target first.** Re-hash each target before replacing it and abort on any mismatch. Then either:
  - replace the target with its spliced file, or
  - apply `edits_r2.txt` with an assertion that each OLD occurs exactly once.

  Both routes must give the POST hash and size below.

| File | Edits (each OLD count == 1) | PRE sha1 / size | Spliced file | POST sha1 / size |
|---|---|---|---|---|
| `chapters/ch06-entanglement-equilibrium.tex` | 6 (E1–E6) | b16db838b69c2a9f1a163b7308db940ad5c42a3d / 20384 B | `ch06-entanglement-equilibrium-spliced-r2.tex` | 54ae3e868f0e306d37d03c777919cbb486857435 / 22842 B |
| `chapters/ch07-massless-tensor.tex` | 4 (E7–E10) | 70e4b582fa14882cfe4321b7791684ac94a2b48d / 20136 B | `ch07-massless-tensor-spliced-r2.tex` | 95524cc09f1e3ccd825f20e5e24a48c77030f3f2 / 20739 B |
| `chapters/appB-modular.tex` | 1 (E11) | fcf75e5aa65e7f9661f4ab9b480fd8485a2eaf57 / 8789 B | `appB-modular-spliced-r2.tex` | 0ad481d1d81b5f1c42b09a370c33728f50986423 / 8887 B |

- **Do not touch.** appH (85ed18dc…), `bib/`, status lines, and ass:EE.
- **After integration:**
  - keep CRLF and no BOM;
  - the build must show 0 undefined or multiply defined references and no Overfull \hbox above 2 pt.
- **Ledger entry.** Record ordinal 182 as an M3 correction.
- **Routed outside items.** List F3 (R1, PRIOR-CLAIM-ERROR in ch07 eq:deltaA-G), F4–F6 and R2–R8 as open routed items, not resolved by this integration.

## Corrected snippet
None needed.
