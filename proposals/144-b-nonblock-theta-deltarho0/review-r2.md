VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
All six round-1 findings are fixed in `insert-r2.tex`, and the diff from r1 touches only those findings. The scripts, the generator and an out-of-repo certificate all reproduce the pinned hashes on the live appH. The central mathematics was verified in round 1 and is unchanged.

## Source reading
Digest + targeted reads; no full scan is required at ordinal 70 and none is claimed. I re-hashed the live appH: `3322fef563f10700472eb1b744383a8a743b02b5`, 946040 B. That matches PRE, so chain 143 has not integrated yet. I read `proposal-r2.md`, `payload_src_r2.tex`, `insert-r2.tex`, the spliced block, `make_payload_r2.py` and `sym_nonblock_r2.py`. sec:status-B (appH L174-666) was searched for `\varpi`. The round-1 source reads still hold, because appH is unchanged.

## Claim under review
The claim is unchanged from round 1, except that P is now explicitly the sufficient criterion used. Problem B ledger, verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived." ch17: "CRITICAL PATH; OPEN."

## Checks performed

**Diff against r1.** I compared `payload_src_r1` and `payload_src_r2` after stripping CR. There are six hunks, and each maps to a finding:
- the rename α to `\varpi` in four places (F3);
- the ¶2 first sentence (F2);
- the Weyl parenthetical (F4);
- the ¶3 rewrite: the "that satisfy the two conditions above" qualifier (F5), the connection-sector sentence (F2), and `\delta\rho` restored (F1);
- the scope paragraph `\varpi` (F3).

Nothing else changed. The changes in `sym_nonblock_r2.py` are limited to the docstring and to running V4 at two parameter pairs (F4).

**Finding 1, `\rho` integrity.** I checked byte counts with a script file, because shell quoting eats the backslash; my own inline check also hit this, which supports the researcher's heredoc diagnosis.
- `\rho`: 12 in the r2 source, the r2 insert and the spliced block, against 11 in r1.
- `\delta\rho`: 9 in r2, against 8 in r1.
- No line in the block starts with a command tail.
- No bare CR, bare LF or non-ASCII byte.

Guard results:
- ESC-TOKENS, ESC-INLINE and ESC-TAIL each fire on the injected eaten-`\r` control.
- The real r1 insert is flagged by ESC-INLINE and ESC-TAIL.
- Limitation, not blocking: ESC-TOKENS compares the payload against its own source, so it cannot catch corruption that is already in the source, which is exactly the r1 case. The generator honestly asserts only the INLINE and TAIL guards on the r1 insert. Kit-level adoption is for the orchestrator to decide.

**Finding 2.** The ¶2 and ¶3 replacement sentences match the round-1 corrected snippet verbatim. (h4), Results 2 and 3, the reasoning at L91-94 and the must-not-assert list ("that no density matrix exists for the connection sector") all agree with them. One minor reading point: after the new sentence, "this holds for f even…" refers to invariance under P. That is the intended antecedent and acceptable.

**Finding 3.** `\varpi` occurs 0 times in sec:status-B. Its only other uses are appH L3341 and L3353, a different quantity in a distant section, with no local collision. I did not re-verify the researcher's reason for rejecting `\lambda`; the choice is acceptable either way.

**Findings 4-6.**
- F4: the Weyl parenthetical now says "degree three, two pairs", and V4 runs at (1,3) and (5/2,1/7).
- F5: the scalar-direction qualifier is present.
- F6: the fork list is corrected, and the ranked avenues are carried over with (h4) first.

**Scripts.**
- `sym_nonblock_r2.py 3` reproduces `sym_nonblock_r2.out` (ALL PASS).
- An off-default copy at (3,-7/5), (-1,-2), (7,1/2) and (5/2,1/7) also gives ALL PASS, with V4 passing at (5/2,1/7).
- `payload_kit selftest`: PASS.

**Generator.**
- PRE: `3322fef5…`, 946040 B.
- Kit guards: CLEAN, with all positive controls and the hard-number control firing.
- INS: `30cfe04d5853e547215c7e94c404fde5027fffa7`, 5818 B.
- POST: `c10ee6c9eb215d7dd9fd3e9e93fe880ba9351375`, 951858 B (PRE + INS = 951858).
- The anchor moves from PRE L664 to POST L686. SLICE-CHECK OK.

**Certificate (out of repo, in my scratchpad).**
- rc = [0,0,0,0]; 0 undefined or multiply-defined references.
- Overfull hbox 0, max 0.000pt.
- Probes "Rotation-covariant directions" and "doubled by" each found once.
- The diff-check control fired. CERT PASS.

**Also checked.** One closer, no new labels or citations, `ass:EE` resolves, no process language, no label change.

## Findings
None open. Round-1 Findings 1-6 are all closed as described above. A tooling note for the orchestrator, not a defect of this proposal: ESC-TOKENS cannot detect corruption that is already in the payload source.

## Scope of what is established
The scope is as recorded in round 1, with P now the sufficient criterion used.

- **Established at first order about a constant Theta-bar:**
  - the class identities and A_G = ∫(Theta^34)^-2;
  - the two metric P-conditions and the coupling P-conditions;
  - the lemma that d varpi must be constant.
- **Exact computations at degree 3 or higher:** directions that satisfy only the scalar (metric) conditions have a nonconstant area density and a nonzero linearised Weyl tensor.
- **Conditional (PROGRAMME CONDITIONAL):** the scalar-sector response N_s Lambda^2 delta A_G/48pi.
- **Bounded obstruction, within (h1)-(h7) with P as the sufficient criterion:** in this class the 141 argument does not give the connection sector's modular flow or area response. The coincidence with the sector that carries c_A - c_T = 4 is recorded, not explained.
- **Not established:** stationarity, ass:EE, G_T = G_A, the map g^(0) -> g, and closure before A.
- **Status:** Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change.
- **Open avenues, ranked:**
  1. Relax (h4): test whether Psi_+ = Psi_- for the connection sector up to a transformation that fixes the slice pointwise, or compare the Dirichlet-to-Neumann data of the two half-spaces.
  2. Relax (h5): redefine a^mu by a local rotation S(x) of the matrix index; this is adjacent to Problem D.
  3. Relax (h2): a nonconstant rotation-invariant background.
  4. Relax (h1): second order, or exact Pf-preserving profiles.
  5. Dirac fields and Moyal order.
  6. Last: the P-doubled density matrix read directly through its non-geometric modular flow.

## Recommended disposition
Integrate as-is at ordinal 70 (69 if chain 143 does not land first).
- **Payload:** `proposals/144-b-nonblock-theta-deltarho0/insert-r2.tex`, sha1 `30cfe04d5853e547215c7e94c404fde5027fffa7`, 5818 B.
- **Placement:** immediately before the unique line beginning `\paragraph{Nearest published statements and the reduced-action charge mechanism`.
- **Expected POST on the current PRE** (`3322fef563f10700472eb1b744383a8a743b02b5` / 946040 B): `appH-spliced-r2.tex`, sha1 `c10ee6c9eb215d7dd9fd3e9e93fe880ba9351375`, 951858 B.

**If chain 143 integrates first:**
1. Re-hash the live appH to get NEWPRE.
2. Confirm the anchor still occurs exactly once and is still preceded by the 141 closer and a blank line. Chain 143's edits are in sec:status-A, so this should hold.
3. Run `python proposals/144-b-nonblock-theta-deltarho0/make_payload_r2.py <NEWPRE>`.
4. Require all of the following:
   - INS sha1 is still `30cfe04d…` / 5818 B (the payload must not change);
   - POST bytes = NEWPRE bytes + 5818;
   - SLICE-CHECK OK, and all guards and controls fire;
   - CERT PASS from a fresh out-of-repo `payload_kit cert`.
5. Record the new POST sha1.
6. Run `scripts/build_check.py` alone afterwards.

Any change to the INS bytes means the text has changed, and it must come back for review.

## Corrected snippet
None needed.

Relevant files:
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\144-b-nonblock-theta-deltarho0\insert-r2.tex
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\144-b-nonblock-theta-deltarho0\appH-spliced-r2.tex
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\144-b-nonblock-theta-deltarho0\make_payload_r2.py
