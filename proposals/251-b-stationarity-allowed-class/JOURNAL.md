# JOURNAL - item 251, Problem B: stationarity allowed-class codimension

Round 1. Date 2026-12-21. Agent: NAMCG-Lab researcher (originator).
Target chosen this round from current sources (step (a) of the dispatch),
not handed over: chain-3 head `B.missing-step-tensor-block-stationarity`.

## Target selection (step (a))

Chosen target: the chain-3 head edge `B.missing-step-tensor-block-stationarity`
(Problem B, replica Ward identity), attacking the NAMED missing step "derive the
fixed-volume tensor-block stationarity from the microscopic action" (ch17
L664-665; B Missing-step paragraph appH L2225-2234).

Routes rejected, checked against live sources this session:

- Ledger `## 250` lead (1) - evaluate the weighted sector trace `N_0` from the
  D1-specified operators: confirmed **blocked**. It needs the D1-specified
  operators (author-parked, chain 7), the gauge-fixed K/A_mu operators, ghost
  weights and per-sector limits. A "`N_0` is blocked" headline is a no-data
  statistic on an upstream-parked object; the derivation-first directive
  (2026-11-20) deprioritizes exactly this.
- Both queued scan corrections (`pending_corrections_post249`): item-1
  (product-rule identity, MAJOR) is AUTHOR-DECISION ONLY with an unadjudicated
  source conflict and "must NOT be bundled"; item-2 (forward-reference wording,
  MINOR) is wording only, touches two chains (D = chain 7, F = chain 5), and was
  never minted as an attack edge.
- Chain 3 (Problem B) is the only dispatchable positive-aimed chain, and
  `recommended_next_target_post249` (sha1 `581e8e47adc5f73ad8d2a8917260a87e39ac0fde`,
  4,125,434 B, kept byte-intact by post250) names its head as the single serial
  dispatch.

Upstream gate: Problem A (`ass:dictionary`) gates Problem B's **DERIVED**
classification and is author-parked (chain 4). That is a classification gate,
not a computation gate, so the package stays **PROGRAMME CONDITIONAL**.

## Round 1 work log

### 1. Verification script - done, green

`verify_251.py` (7684 B) - two independent parts, deterministic seeds, off-default
coverage (`N = 2, 3, 4, 5, 7`), positive controls, internal 280 s cap.

- Part 1 (P-family, supporting): forward - `P = (1/2) A_1 (I + lambda A_1)` for four
  `lambda` values gives `Y := 2 G_1 P G_1 - G_1 = lambda I`; converse - solving
  `Y = mu I` gives `P_conv = (1/2) A_1 (mu I + G_1) A_1` equal to the family member
  `P_fam = (1/2) A_1 (I + mu A_1)` (parameter `lambda = mu`, not `mu - 1`); the
  traceless-sector condition count `N(N+1)/2 - 1`; CTRL - a perturbed `P`
  (family member + `0.37 D`) must give a non-scalar `Y`.
- Part 2 (allowed-class dimension, headline): kernel dimension via functional rank
  and via an explicit SVD null-space kernel basis, expect `N(N+1)/2 - 2`; CTRL - a
  scalar `H_s = 2.5 I` gives the full sector `N(N+1)/2 - 1`.

Re-run `python -I proposals/251-b-stationarity-allowed-class/verify_251.py`:
EXIT=0, `TOTAL: 60 checks, 0 failures`, `ALL CHECKS PASS`. Kernel dims for
`N = 2,3,4,5,7` are `1, 4, 8, 13, 26`; scalar controls give the full sector
`3, 5, 9, 14, 27`. Stdout saved to `verify_251_output.txt` (4791 B).

Bugs fixed during the round (recorded because they are the class of error the
item-117 lesson targets):

- converse used `lam_conv = mu - 1.0`; the correct relation is `lambda = mu`
  (derivation: `Y = mu I => P = (1/2) A_1 (mu I + G_1) A_1 = (1/2) A_1 (I + mu A_1)`).
- Part 2(b) first used Gram-Schmidt, which selects only basis vectors already
  exactly orthogonal to the constraint and does NOT span the kernel; replaced by an
  SVD null-space `vt[1:]`.

### 2. Payload pipeline - done, GEN OK

No new paragraph is proposed; the change is one minimal inline refinement via
`payload_kit.replace_once`. `gen_payload_251.py` (3074 B) pins PRE
`ed05c448cbe81952e2105e6a27f358747f6a4420` / 1,403,707 B (re-verified live against
`chapters/appH-microscopic-proofs.tex` before splicing), asserts the anchor occurs
exactly once, carries a backslash-survival guard with an injected positive control,
runs `replace_once`, and recomputes POST independently by slicing.

- OLD (74 B): `the allowed class is then a proper subspace on which the linear functional`
- NEW (111 B): `the allowed class is then a codimension-one subspace of dimension \(N(N+1)/2-2\) on which the linear functional`

Re-run output: PRE pinned; `CTRL backslash-survival FIRED (delimiter-stripped copy
flagged); clean NEW has 1 \( and 1 \)`; `INS old 74 B -> new 111 B (delta +37 B)`;
`POST sha1 fc20cb3a9474460171788328fc63ee75102df0d5 1403744 B`;
`POST recomputed by slicing: MATCH`; `GEN OK`. Spliced file `appH-spliced.tex`
(1,403,744 B, sha1 `fc20cb3a9474460171788328fc63ee75102df0d5`, 7,357 CRLF,
0 bare-LF; new phrase count 1, old phrase count 0).

Note on the escape guard: `payload_kit.escape_survival` tracks only `\\[A-Za-z]+`
patterns, NOT the `(`/`\)` inline-math delimiters, so a direct delimiter count
(`NEW.count(b'\\(') == 1 and NEW.count(b'\\)') == 1`) plus a fired corrupt-copy
control is used instead of the kit helper for this payload.

### 3. Compile certificate - done, PASS

`python scripts/payload_kit.py cert "C:/Users/redgi/namcg-cert-251"
chapters/appH-microscopic-proofs.tex=proposals/251-b-stationarity-allowed-class/appH-spliced.tex
--probe "codimension-one"` (scratch dir outside the repo, removed by the kit).

Result (saved to `cert_251_output.txt`, 1127 B): `rc=[0, 0, 0, 0]`; undefined
citations 0, undefined references 0, multiply defined 0, bibtex warnings 0;
**Overfull hbox total 0, > 2.0pt 0, max 0.000pt**; 591 pages; probe
`codimension-one` found 1; throwaway-repo `git diff --check rc=0` with the
injected-trailing-space control FIRED; scratch trees removed; `CERT PASS`, exit 0.
Right-margin discipline satisfied (no Overfull box at all, let alone above 2pt).

### 4. Proposal - done

`proposal-r1.md` (18129 B, sha1 `5e12e6425a1a048a`, LF, 306 lines) written to the
required section order with the target choice and rationale at the top, per the
dispatch. Markdown LF, UTF-8, no BOM.

## Content of the result (for the next reader)

Established: for a **non-scalar** modular Hamiltonian `H_D^(0)`, the stationarity
allowed class `A = { delta rho : traceless symmetric, Tr(delta rho H_D^(0)) = 0 }`
is a **codimension-one** subspace of the traceless real-symmetric sector, so
`dim A = N(N+1)/2 - 2`; for a scalar `H_D^(0)` it is the full sector
`N(N+1)/2 - 1`. Derivation: on traceless `delta rho`,
`Tr(delta rho H_D^(0)) = Tr(delta rho H_tr)` with `H_tr` the traceless part (the
identity term drops because `Tr delta rho = 0`); the trace pairing is
non-degenerate, so the functional is identically zero iff `H_tr = 0`; a nonzero
linear functional has codimension-1 kernel.

Supporting re-verifications (no new manuscript content): the Gaussian conical-contact
solution set `P = (1/2) A_1 (I + lambda A_1)` for `Y = lambda I`, forward and
converse, and the traceless-sector condition count `N(N+1)/2 - 1`.

Bounded / not claimed: this does NOT derive `delta S_D = 0` from microscopic
dynamics, does NOT discharge `ass:EE`, does NOT supply the branch-locus `P` or the
matrix-to-chart map, and does NOT establish that `H_D^(0)` is non-scalar on the
locked vacuum. It does NOT advance any clause of the Problem-B completion criterion
(ch17 L707-710). Problem B remains **OPEN** / **CRITICAL PATH** / **PROGRAMME
CONDITIONAL**. No status, priority or completion label was changed.

Classification: the sub-lemma and the re-verifications are **established**;
`delta S_D = 0` from dynamics is **unresolved**; `ass:EE` is an **input**;
non-scalar-ness of `H_D^(0)` is **unresolved**. Milestone assessment: **routine** -
no trigger fires (bounded structural sub-lemma, no derived critical-path step, no
label change).

## File inventory at end of round 1

| file | bytes | sha1 (first 16) | note |
|------|-------|-----------------|------|
| `proposal-r1.md` | 18129 | `5e12e6425a1a048a` | the proposal, LF |
| `JOURNAL.md` | this file | - | LF |
| `verify_251.py` | 7684 | `1837c3de62d9ac96` | 60 checks + controls, exit 0 |
| `verify_251_output.txt` | 4791 | `992c0a6701e94d53` | saved green-run stdout |
| `gen_payload_251.py` | 3074 | `3d2c8ea4ae226979` | pin, guards, splice, POST by slicing |
| `appH-spliced.tex` | 1403744 | `fc20cb3a94744601` | spliced file for the certificate |
| `cert_251_output.txt` | 1127 | `6c7dcf87b8236df0` | CERT PASS |

## Re-run commands

```
python -I proposals/251-b-stationarity-allowed-class/verify_251.py
python -I proposals/251-b-stationarity-allowed-class/gen_payload_251.py
python scripts/payload_kit.py cert <SCRATCH-OUTSIDE-REPO> chapters/appH-microscopic-proofs.tex=proposals/251-b-stationarity-allowed-class/appH-spliced.tex --probe "codimension-one"
```

Expected invariants are listed in the proposal's reproduction pack and in
`cert_251_output.txt`.

## Note on the captured outputs

`verify_251_output.txt` is a console capture and carries CRLF; `cert_251_output.txt`
is LF. Both are artifacts, not markdown. Compare them line by line, not byte for byte, against a fresh re-run.

No file outside this folder was written. `chapters/`, `bib/`, `scripts/` and
`reports/` untouched; no status, priority or completion label changed; no git
write command run.