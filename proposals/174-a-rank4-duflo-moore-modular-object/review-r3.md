VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
The one-line revision exactly matches the r2 corrected snippet (first option). I reproduced the splice and both POST files byte for byte, and the out-of-repo certificate passes with 0 undefined references and 0 overfull boxes above 2pt. Nothing else in the payload changed, so the r2 mathematical verification still applies.

## Source reading
Digest + targeted reads. I read `review-r2.md`, `proposal-r3.md` (the reproduction-pack and status lines), `payload_src_r2.tex` against `payload_src_r3.tex`, `make174_r3.py` (anchor and splice), and the r3 outputs. Review r2 records a full scan, sliced in `scratch/gk174/scan-S1..S5.md`. This edit changes only payload line 50. It changes no definition, assumption, scope or status passage. It is not a 5th-item or milestone trigger. Protocol 3(c) and 3(d) therefore require no new scan. I did not do one and do not claim one.

The working tree is dirty (`chapters/appH-microscopic-proofs.tex` is modified), as expected. I reviewed against the working-tree file, which hashes to the pinned PRE. No files were unreadable.

## Claim under review
- **Claim:** the same claim as r2. It is a conditional, one-particle statement about a Duflo–Moore / Plancherel modular object and a half-sided standard pair built from the rank-4 matrix data.
- **Only change in r3:** line 50 now names the Plancherel modular Hamiltonian explicitly as \(-\ln h_{\mathrm P}\).
- **Target:** Problem A. Its status is quoted verbatim in proposal r3 and verified in r2: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." The payload closes with "it closes nothing in Problem~A".

## Checks performed
All checks below were verified directly.

1. **Diff r2 to r3:** `diff` shows exactly one changed line, `50c50`. The new line is byte-identical to my r2 snippet:
   `One has \([X_0,\ln h_{\mathrm P}]=2\mathrm i\ell\), so the dilation \(X_0\) is canonically conjugate to the Plancherel modular Hamiltonian \(-\ln h_{\mathrm P}\).`
   - The backslash count is 695 + 4 = 699 in both the source and INS.
   - The mathematics is unchanged from r2. \([X_0,-\ln h_{\mathrm P}]=-2\mathrm i\ell\), so the pair is canonically conjugate up to the normalisation \(2\ell\) and a sign. This is consistent with \(\sigma^{\mathrm P}_t=\mathrm{Ad}\,h_{\mathrm P}^{\mathrm it}\) and the modular Hamiltonian convention \(-\ln\Delta\).
2. **PRE hashes:**
   - appH: `c5f79e808752add37ca0835057272d95c3ca357d`, 1,080,031 B.
   - bib: `b46df27cd4d8eaa5da7b9d6d3f5f969746e58571`, 40,942 B.
   - Both match the pins.
3. **Independent splice** (my own scratchpad script, not the generator):
   - **Hashes:** INS is `634d42dc…`, 9,330 B, 76 CRLF, 0 bare LF, all ASCII, 0 control bytes. POST is `5ad72b56…`, 1,089,361 B. Source with CRLF normalised ⊂ INS.
   - **Anchor:** the two-line anchor `\paragraph{Missing step.}` + CRLF + `An error-controlled identification of the algebraic inclusion generated` occurs exactly once in PRE. The single-line form occurs 8 times, so the two-line anchor is required.
   - **Splice and join:** `pre.replace(anchor, INS+anchor, 1) == POST` is True, and delta = INS. The join is clean: the item-173 closer ("…and it closes nothing in Problem~A.") is followed by a blank line, then the payload, then the anchor.
   - **Citations:** `Aniello2003`, `DufloMoore1976` and `Aniello2003` all resolve against the bib POST.
   - **Bib:** POST = PRE + CRLF + `bib174_r2.bib`. This gives sha1 `1acf6e41562218d5eaf3053f09689bea3a2ccc37`, 41,590 B, matching the reused file.
   - **Labels and status:** INS contains no `\label` and no status tokens.
4. **Kit and certificate** (my re-runs):
   - `payload_kit.py selftest`: SELFTEST PASS (23 controls).
   - Out-of-repo cert on appH POST + bib POST: rc=[0,0,0,0]; 0 undefined citations, 0 undefined references, 0 multiply defined; Overfull total 0, max 0.000pt; 507 pages. The probe 'Plancherel modular Hamiltonian' appears once and 'Duflo' 3 times. Scratch trees were removed, and the repo status is unchanged.
   - Result: **CERT PASS**, matching `cert174-r3.out`.
5. **Wording:** there is no process language (I grepped for researcher, proposal, gatekeeper, reviewer and "as proposed"). There is no label or status change. The generator has a stale-L50 guard with positive controls, and it fires.

## Findings
None. Finding 1 from r2 (payload L50) is closed. These outside-proposal items carry forward from review r2 by reference:
- the merged ch13 sign error (the PRIOR-CLAIM-ERROR raised in r2), now handled as item 175;
- the other r2 notes, unchanged.

## Scope of what is established
Scope is unchanged from review r2, which already covers the conditional scope, the "closes nothing in Problem~A" status and the ranked open avenues; it is not repeated here. The result is a one-particle, conditional modular / half-sided structure from the matrix data. It is not a second-quantised half-sided modular inclusion, and it does not identify the object with \(H_D\), \(U_{\mathrm{ent}}\) or the emergent geometry. It gives no error control and no continuum limit. Problem A remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. This is not a breakthrough, and no label change is proposed.

## Recommended disposition
Integrate as-is, at ordinal 98. Before splicing, re-verify the PRE pins against the live tree.

| File | PRE (sha1, bytes) | INS (sha1, bytes) | POST (sha1, bytes) |
|---|---|---|---|
| appH-microscopic-proofs.tex | `c5f79e808752add37ca0835057272d95c3ca357d`, 1,080,031 B | `634d42dc19b51a7b4ce5b0900f46a44635ab0b36`, 9,330 B, 76 CRLF (`payload-r3.bin`) | `5ad72b56adba3b04662ad1bac6bd46b6280db95f`, 1,089,361 B (`appH-spliced-r3.tex`) |
| bib/namcg.bib | `b46df27cd4d8eaa5da7b9d6d3f5f969746e58571`, 40,942 B | `bib174_r2.bib`, appended after a CRLF | `1acf6e41562218d5eaf3053f09689bea3a2ccc37`, 41,590 B (`bib-spliced-r2.bib`) |

The appH splice is `replace(anchor, INS+anchor, 1)` with the two-line anchor. Artifacts are in `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\174-a-rank4-duflo-moore-modular-object\`.

## Corrected snippet
None required.
