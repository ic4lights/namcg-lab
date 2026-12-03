# Proposal 163-b-edge-log-order-coefficient, round 2

Round-1 verdict (`review-r1.md`, verbatim): "VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none |
FLAGS: none | PROGRESS: first | OPEN: 0/1". The gatekeeper upheld all central mathematics, verified the
payload byte-exact, and issued three package-record corrections (R1 major, R2–R3 minor) plus one advisory.
**Round 2 changes the package record only: the payload is untouched, byte-identical to the accepted r1
artifacts, and no re-certification is required** (gatekeeper recommended disposition, `review-r1.md`
"Recommended disposition").

## Revision diff vs round 1

File level:

- **ADDED** `edge_log2_r2.py` (`c7faaa023ad556e324ed294b49a9ef1d25cfa1fe` / 7,128 B) +
  `edge_log2_r2.out` (`5e7a79a0d4fc69e03b2a2c8f425e36e5de3c8c8d` / 1,535 B): supersedes the S5 checks of
  `edge_log2_r1.py`. Per the pinned-file supersession rule `edge_log2_r1.py`
  (`31bad6680d74c94710141957248eb37f3b402a9f` / 6,479 B) and its `.out`
  (`2bd5355d25` / 1,094 B, as recorded in `pins163_r2.out`) stay on disk **unmodified** as the r1 record; both
  pins are recorded here and in `pins163_r2.out`.
- **ADDED** `pins163_r2.py` (`21cbc85c41af3d09e8f775447479026ad8aba370` / 2,608 B) + `pins163_r2.out`
  (`2f4ac76b69719ebb4791ef21b0ce4e7f7824773c` / 1,329 B): frozen-pin re-check, landing-contract and
  splice-identity verification, folder inventory. `pins163_r1.py`/`.out` untouched.
- **ADDED** `proposal-r2.md` (this file). `proposal-r1.md` stays as the r1 record; the r1 passages listed
  below are **superseded by this file, not edited in place** (proposal records are never rewritten).
- **UNCHANGED (frozen, re-verified equal by `pins163_r2.out`)**: `payload_src_r1.tex`, `insert-r1.tex`,
  `appH-spliced-r1.tex`, `make_payload_r1.py`, `verify_163_r1.py`, `edge_log_r1.py`/`.out`,
  `edge_log2_r1.py`/`.out`, `gen_r1.out`, `verify_r1.out`, `cert_r1.out`, `TARGET.md`, `probe_inline.py`.

Line level (r1 record passages this round replaces):

| r1 location | r1 text (abridged) | r2 disposition |
|---|---|---|
| L258–262 (Decisions Taken, bullet "The exact conjugation identity …") | conjugation "kept **out** of the payload: its derived \(\sigma\)-term signs **disagree** with the printed density of the 'Contacts.' paragraph … until that printed line's operator/convention is clarified" | **replaced**: the disagreement was a mispairing; the printed density is verified correct for all \(w\); payload silence retained but re-motivated (see Decisions Taken) |
| L266 (Decisions Taken, fresh-closer bullet) | "the 148 paragraph's variant `close nothing for Problem~B.` stays untouched" | **corrected**: that string does not occur live (count 0); the live 148-paragraph closer is `Problem~B remains open and PROGRAMME CONDITIONAL.` |
| L316–325 (Special instructions, "FLAG for your judgment") incl. L321 "the two differ by twice the \(\sigma\) part under either Laplacian-sign convention, and agree (both \(-R/24\pi\)) only at \(w=1\)" | escalated sign flag | **withdrawn in full**; the "either convention … only at w=1" sentence is **deleted as false** under the manuscript's own convention and is not restated as live in this record (it appears here only as a quoted string); the corrected conclusion is the gatekeeper snippet in R1 below |
| L95 (Result/Research, entropy form) | \(S=c_0-1-\varepsilon^2Q/4\) | **aligned** to the general \(c_0-m/2-\varepsilon^2Q/4\), \(m=2\) being the scripted case (advisory) |
| L88–89/L243–244 (spread-deformation coefficient \(-(n^2-n)\operatorname{tr}(K^{-1}K_1)/2\)) | coefficient stated without its normalization | **stated with normalization**: the spread rule \(K(n)=K/n+\varepsilon nK_1\) (advisory; payload states no spread coefficient and is unchanged) |
| L208 (repro pack, `EDGELOG2 PASS` line) | r1 S5 output line | superseded by the `EDGELOG2R2 PASS` line in Verification scripts; r1 line remains valid history of the frozen script |

R1–R3 + advisory — what each required and what was done:

- **R1 (major):** withdraw the "Contacts." (L858) sign flag, resolved **in favour of the live text**. Done;
  the gatekeeper's corrected snippet (`review-r1.md`, "Corrected snippet"), verbatim, replaces the flag's
  conclusion (kept on one line so it is byte-findable):

```
under the manuscript's convention (operator −∇²+E, a₁=tr(R/6−E), eq:O-eta/eq:a0a1) the conjugation's zeroth-order term is E=+½Δσ+¼|∇σ|², so the printed density is correct for all w; the earlier disagreement arose from pairing E=−V with R/6−E. Flag resolved: no correction package.
```

The
  Decision-section bullet (was L258–260) is rewritten in Decisions Taken below; the false
  "either convention … only at \(w=1\)" sentence is deleted.
- **R2:** new file `edge_log2_r2.py` (r1 file untouched on disk, both pins recorded): S5 checks relabelled
  as comparisons of the **mispaired** density (\(E=-V\) into the \(R/6-E\) slot); positive checks
  printed \(=\) derived with \(E=+V\) (gatekeeper `mine_conj.py` C4 form) and printed \(\to-R/24\pi\) at
  constant \(w\) (C6 form) **added as true equality checks**, each new check accompanied by a mutated
  positive control that must fire. Re-run saved to `edge_log2_r2.out`
  (`S5r2..S6 done: PASS=25 FAIL=0 FIRED=6 DEAD=0`, `EDGELOG2R2 PASS`). Done.
- **R3:** the sentence claiming the live 148-paragraph contains `close nothing for Problem~B.` is
  corrected: live count is 0 (re-verified this round against `chapters/**/*.tex`, count 0); the actual
  live closer `Problem~B remains open and PROGRAMME CONDITIONAL.` (untouched by the splice; live count 9)
  is the closer of that paragraph. The package closer mechanics are unaffected: the payload closer
  `close nothing in Problem~B.` (live count 0 \(\to\) 1 after splice) is checked against the real string.
- **Advisory:** prose aligned as in the line table (general-\(m\) entropy form; spread-rule normalization
  stated). Payload stays as written (it is correct and states neither coefficient).

## Result

The r1 result stands **unchanged and fully upheld**: in the item-148 Gaussian edge model (Poisson limit,
one loop, fixed-state replica) the package derived (1) the free edge exponent
\(Z_{\mathrm{edge}}(n)/Z_{\mathrm{edge}}(1)=n^{N_\Sigma/2}\) under the charge-spread-over-\(2\pi n\) rule
and the entropy \(\ln Z_{\mathrm{edge}}(1)-N_\Sigma/2\); (2) first-order rigidity of
\(\ln Z(n)-n\ln Z(1)\) under \(K(n)=K/n+\varepsilon K_1\), \(O(\varepsilon^2)\) coefficient
\(\varepsilon^2(n^2-n)Q/4\), \(Q=\operatorname{tr}((K^{-1}K_1)^2)\), entropy shift \(-\varepsilon^2Q/4\),
rescaling shift \(-(N_\Sigma/2)t\); (3) the contact \(-\operatorname{tr}E\,A_G/24\pi\) as the \(a=0\) case
of \(C(n,a)=B_2(a)/(2n)-n/12\); and (4) the bounded non-existence: no \(\Sigma\)-supported term of the
stated Laplace-type family carries an index weight (\(2\kappa_X\in\{2,1,0\}\) at \(n_D=0,1,2\);
\(\alpha+2\beta=\kappa_X/3\) overdetermined), so the \(\kappa_X\)-weighted supply belongs to the recorded
completion selection — the named missing datum. The gatekeeper re-derived all of this independently
(`scratch/gk163-verdict/mine_rederive.py`, 23 checks).

What round 2 adds is **record correction plus one strengthened verification**: the sole escalated dispute —
the "Contacts." (L858) weighted-operator density sign — is resolved **for the live text**, and r2 re-derives
the resolution independently: the conjugation \(e^{\sigma/2}D_we^{-\sigma/2}=-\nabla^2+V\),
\(V=\tfrac12\Delta\sigma+\tfrac14|\nabla\sigma|^2\) (r1 and gatekeeper C1/C2 both), and under the
manuscript's own convention (operator \(-\nabla^2+E\), \(a_1=\operatorname{tr}(R/6-E)\); live L2838/L2841,
`eq:O-eta`/`eq:a0a1`) the endomorphism is \(E=+V\), so **the printed density is correct for all \(w\)** and
reduces to \(-R_\Sigma/24\pi\) at constant \(w\). The r1 flag arose from pairing \(E=-V\) with the
\(R/6-E\) slot (double-counted sign); `edge_log2_r2.py` proves the mispair as such (difference \(V/2\pi\))
and asserts the corrected equality positively. No manuscript text changes in r2; the frozen payload records
none of this (its silence on the conjugation was correct); **Problem B stays OPEN / CRITICAL PATH /
PROGRAMME CONDITIONAL** and nothing here closes it.

## Target and status

- Problem B (problem-ledger appendix, `app:status`; re-read via `review-r1.md` verbatim quote of ledger
  L650–653): `Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.` / ch17 L123
  `\emph{CRITICAL PATH; OPEN.}`. Original target: the full logarithmic-order comparison (edge + bulk +
  completion) matrix-derived at the stated full-GR scope; Chapter 17 keeps B in the required set
  {A, B, C, D1, E, F, G-derived, N}.
- Dispatched edge: the log-order coefficient of the edge/connection sector as a computation (r1 target,
  unchanged).
- Classification: **PROGRAMME-CONDITIONAL contribution** — in-model derivations plus a named obstruction.
  DERIVED applies only to the stated Gaussian-sector statements, never to Problem B. r2 changes no
  classification: it corrects the record and verifies an existing manuscript line.
- Dependencies: the completion selection (content-dependence paragraph) remains the recorded input
  upstream of the full coefficient; nothing here makes a critical-path dependency optional.

## Source reading

digest + targeted reads (the gatekeeper's ordinal-88 pass-A full scan, `SCAN MANIFEST 30/30`, is on record
in `scratch/gk163-scan/scan-A.md`; r2 touches no manuscript byte, so a fresh full scan is not triggered).
Read in full this round: `review-r1.md`; `scratch/gk163-verdict/journal.md`;
`scratch/gk163-verdict/mine_conj.py`; `proposal-r1.md` (all passages quoted above); `FOLDER-DIGEST.md`;
live `chapters/appH-microscopic-proofs.tex` re-hashed `f41cc84b2b…`/1,025,680 = TARGET pin (asserted by
`pins163_r2.py`, run this round), with targeted greps of the L858 density, the convention sites
L2838/L2841 (`−∇²+E`, `a₁=tr(R/6−E)`, `eq:O-eta`/`eq:a0a1`) and the closer strings. No unreadable files.
Digest status: not relied on for pins (memory `make-digest-check-vacuous`); all pins re-hashed from disk.

## Research and reasoning

**The conjugation (established identity, verified twice independently).** For \(D_w=-w^{-1}\operatorname{div}(w\nabla)\),
\(w=e^\sigma\), on the conformal surface \(g=e^{2\phi}(dx^2+dy^2)\) (so \(\sqrt{|g|}g^{ij}=\delta^{ij}\),
\(\Delta f=e^{-2\phi}(f_{xx}+f_{yy})\)):
\(e^{\sigma/2}D_we^{-\sigma/2}=-\Delta+V\) with \(V=\tfrac12\Delta\sigma+\tfrac14|\nabla\sigma|^2\)
(\(V\) sign rigid: flipping \(\Delta\sigma\) breaks the identity; the opposite conjugation direction
fails). This was right in r1; the error was downstream.

**The pairing (the corrected step).** The heat-kernel rule used by the manuscript is: for an operator
written \(-\nabla^2+E\), the second coefficient is \(a_1=\operatorname{tr}(R/6-E)\) (live L2838/L2841,
`eq:O-eta`/`eq:a0a1`; state classification: established convention, read verbatim from the live source).
Applying it to the conjugate operator, \(E=+V\), so the edge density is
\(-(4\pi)^{-1}(R_\Sigma/6-\tfrac12\Delta\ln w-\tfrac14|\nabla\ln w|^2)\) — byte-for-byte the printed
L858 line — and at constant \(w\) both reduce to \(-R_\Sigma/24\pi\). The r1 script set \(E=-V\) and
inserted it into the \(R/6-E\) slot, computing the **mispaired** density
\(-(4\pi)^{-1}(R_\Sigma/6+V)\), which differs from the printed line by \(V/2\pi\); its flag checks passed
as algebra against the wrong physics (gatekeeper note: "passed only as algebra, not physics"). The r1
claim that the two conventions could both stand and agree only at \(w=1\) is false under the
manuscript's stated convention; it is withdrawn without replacement. The gatekeeper's non-unitary-similarity
point (`mine_conj.py` comment at C3) is that \(a_1\) is read off the zeroth-order term of the conjugated
operator in the standard way (cross-checked against the mass insertion \(E=m^2\), \(a_1=R/6-m^2\)); this
package adopts that reading as consistent with the live convention statements and adds no new assumption.

**`edge_log2_r2.py` (S5r2).** Keeps the valid r1 S5 content (conjugation identity, operator is
\(-\nabla^2+V\) not \(-\nabla^2-V\), non-symmetry, \(V\)-sign rigidity, free density at \(w=1\)); relabels
the two former flag checks as mispair comparisons
(`S5r2.mispair-E=-V-not-equal-printed (r1 flag was a mispair)`,
`S5r2.mispair-minus-printed-is-minusV-over-2pi (r1 flag identity, relabelled)`); adds the C5 mirror
(`S5r2.derived-minus-mispair-is-plusV-over-2pi`), and the two **true equality** checks the review required:
`S5r2.printed-equals-derived-with-E=+V (C4 mirror, TRUE equality)` and
`S5r2.printed-reduces-at-constant-w (C6 mirror, TRUE equality)`. Three new controls (pairing non-vacuity:
substituting \(E=-V\) breaks equality; difference-coefficient doubling detected; non-constant \(w\) shifts
the density off \(-R/24\pi\)) all FIRED, together with the three carried r1 controls: FIRED = 6, DEAD = 0.
Per the generator-control rule: no new payload-hygiene assertion was introduced this round (payload
frozen), so no new generator control was needed; every new **mathematical** assert above has an injected
wrong-claim control that fires.

**Advisory alignment.** The entropy form is stated generally as \(c_0-m/2-\varepsilon^2Q/4\)
(the \(\varepsilon^2\)-shift part derived in-model for the \(m\times m\) kernel by the same determinant
argument; \(m=2\) is the scripted S2 case, \(m=1,2,3\) checked for the free formula in S1). The spread
coefficient \(-(n^2-n)\operatorname{tr}(K^{-1}K_1)/2\) is stated with its normalization: it is the
\(O(\varepsilon)\) term when the deformation is itself spread with the sheet angle, i.e. for the kernel
\(K(n)=K/n+\varepsilon nK_1\) (\(K_1\) otherwise as in the rigidity statement); with \(K_1\) not spread the
rigidity of item 2 holds. The payload states neither coefficient, so nothing in the manuscript changes.

**Literature.** Unchanged from r1: `DonnellyWall2016` verified by the gatekeeper (PRD 94 (2016) 104053,
arXiv:1506.05792) and matching its attributed use; no new or changed BibTeX entries this round, so
`citecheck` is not required; the payload carries zero citations. Nothing else imported from literature.

## Claim classification

- Conjugation identity \(e^{\sigma/2}D_we^{-\sigma/2}=-\nabla^2+\tfrac12\Delta\sigma+\tfrac14|\nabla\sigma|^2\):
  **established identity** (symbolically verified twice, r1 S5 and gatekeeper C1/C2; r2 S5r2 re-runs).
- Convention mapping \(E=+V\) and "printed L858 density correct for all \(w\), \(-R/24\pi\) at constant
  \(w\)": **established under the manuscript's stated convention** (L2838/L2841, `eq:O-eta`/`eq:a0a1`);
  this supersedes the r1 flag. The r1 sentence "either Laplacian-sign convention … only at \(w=1\)":
  **false, withdrawn**.
- \(V/2\pi\) mispair difference and the relabelled flag identity: **established identity** (r2 script).
- Items 1–4 of the Result: classifications **as in r1, unchanged** (established derivations within the
  stated Gaussian edge model at the stated orders; item 4 a bounded non-existence within
  \(\Sigma\)-supported Laplace-type insertions about constant \(\bar\Theta\) at one loop; the completion
  selection remains the recorded missing input — **unresolved**).
- General-\(m\) entropy form \(c_0-m/2-\varepsilon^2Q/4\): **conditional result** (in-model; \(\varepsilon^2\)
  shift structural for general \(m\), scripted at \(m=2\); free formula checked \(m=1,2,3\)).
- Spread coefficient \(-(n^2-n)\operatorname{tr}(K^{-1}K_1)/2\) under \(K(n)=K/n+\varepsilon nK_1\):
  **established derivation** within the same model (S2 tooth).
- S6 twist/Bernoulli/cone-constant identities: **established identities**.
- Problem B itself: **unresolved** (PROGRAMME CONDITIONAL; closes nothing).

## Proposed changes

- `chapters/appH-microscopic-proofs.tex`: **no new r2 edit.** The r1 payload is unchanged and remains the
  sole manuscript change of this package: block `f2426806423fd78ebe5d752bc5746d8ed02dc61b` / 3,222 B
  (inserted bytes block+CRLFCRLF = `f2dcaa93d1383927d38e95aa40b9d4237135a835` / 3,226 B), spliced before the
  unique anchor `\paragraph{Nearest published statements` (live count 1, offset 266,925, line 1200,
  CRLFCRLF-preceded), POST `610b8f2531e33742ccd661f98bb4c741e0fc44a5` / 1,028,906 B, closer
  `close nothing in Problem~B.` count 0 → 1. Landing contract **re-confirmed this round against the current
  tree** by `pins163_r2.py` (anchor count 1, offset 266925, line 1200; splice identity
  live+block+CRLFCRLF == `appH-spliced-r1.tex`: True; four frozen pins OK).
- **Integration note (frozen payload):** per the gatekeeper's recommended disposition, "the payload block
  `f242680642`/3,222 B, splice `610b8f2531`/1,028,906 B and the passing certificate remain valid unchanged —
  no re-cert needed if payload bytes are untouched". `pins163_r2.out` shows the bytes untouched
  (4/4 OK + splice identity True), so the r1 certificate (`cert_r1.out`: CERT PASS, 489 pp, Overfull
  > 2 pt: 0, undefined 0) applies and **no re-certification is needed**. The integrator should still splice
  from the pinned artifacts as in r1 and re-run the anchor check against the then-current tree.
- Stale passages elsewhere: none introduced. The superseded r1 record passages (revision-diff table) are
  superseded by this file; `proposal-r1.md` is not edited. `edge_log2_r1.py` keeps its (historically
  superseded) S5 comments on disk as the pinned r1 record — `edge_log2_r2.py` is the authoritative S5
  record; both pins are recorded here.
- `bib/namcg.bib`: no additions or changes.

Pins (r2, re-hashed from disk this round; full sha1s in `pins163_r2.out`):

| artifact | sha1 (10) | bytes |
|---|---|---|
| live appH (PRE) | f41cc84b2b | 1,025,680 |
| payload block (insert[13:-2]) | f242680642 | 3,222 |
| inserted bytes (block+CRLFCRLF) | f2dcaa93d1 | 3,226 |
| `payload_src_r1.tex` | 8feaf38800 | 3,228 |
| `insert-r1.tex` | 83240a9464 | 3,237 |
| `appH-spliced-r1.tex` (POST) | 610b8f2531 | 1,028,906 |
| `edge_log_r1.py` / `.out` | 8bf778956d / b5c616f7ff | 10,069 / 2,240 |
| `edge_log2_r1.py` / `.out` (superseded S5 record) | 31bad6680d / 2bd5355d25 | 6,479 / 1,094 |
| `edge_log2_r2.py` / `.out` (**new**) | c7faaa023a / 5e7a79a0d4 | 7,128 / 1,535 |
| `verify_163_r1.py` / `verify_r1.out` | dc6f868b52 / a30fbd2329 | 5,959 / 1,666 |
| `make_payload_r1.py` / `gen_r1.out` | d93b9a2fcd / 2479cea0cd | 6,253 / 1,157 |
| `cert_r1.out` | 9b863235ec | 654 |
| `pins163_r2.py` / `.out` (**new**) | 21cbc85c41 / 2f4ac76b69 | 2,608 / 1,329 |

## Verification scripts

Reproduction pack (run from the repository root; interpreter `python -I`):

1. `python -I proposals/163-b-edge-log-order-coefficient/edge_log2_r2.py` →
   expect `S5r2..S6 done: PASS=25 FAIL=0 FIRED=6 DEAD=0` then `EDGELOG2R2 PASS`, exit 0; FIRED names:
   `S5r2.C.pairing-is-not-vacuous-E=-V-fails`, `S5r2.C.diff-coefficient-doubling-detected`,
   `S5r2.C.nonconstant-w-shifts-density`, `S5r2.C-Dw-reduces-to-laplacian-only-at-constant-w`,
   `S6.C-twist-formula-mutated`, `S6.C-B2-at-half`. Central invariants:
   `S5r2.printed-equals-derived-with-E=+V (C4 mirror, TRUE equality)` and
   `S5r2.printed-reduces-at-constant-w (C6 mirror, TRUE equality)` (exact symbolic equalities),
   `S5r2.mispair-minus-printed-is-minusV-over-2pi (r1 flag identity, relabelled)` and
   `S5r2.derived-minus-mispair-is-plusV-over-2pi (C5 mirror)` (coefficient \(1/2\pi\)).
   Saved output: `edge_log2_r2.out`.
2. `python -I proposals/163-b-edge-log-order-coefficient/pins163_r2.py` → expect four `OK` pin lines,
   `anchor count 1 offset 266925 line 1200`, `block f242680642 3222`,
   `splice identity (live+block+CRLFCRLF==spliced): True`, `PINS163R2 PASS`. Saved: `pins163_r2.out`.
3. Frozen r1 (re-run unchanged this round, outputs reproduce byte-identically per r1 determinism):
   `edge_log_r1.py` → `EDGELOG1 PASS`, `S0..S4 done: PASS=54 FAIL=0 FIRED=7 DEAD=0`;
   `edge_log2_r1.py` → `EDGELOG2 PASS`, `S5..S6 done: PASS=21 FAIL=0 FIRED=4 DEAD=0` (historical; S5 flag
   checks superseded by r2); `verify_163_r1.py` → `VERIFY PASS`, `PASS=36 FAIL=0 FIRED=10 DEAD=0`;
   `make_payload_r1.py` → `GEN PASS` + `IDEMPOTENT PASS` (kit CLEAN, MCTRL 4, JCTRL 1, ECTRL 2, KCTRL 1,
   BCTRL 1).
4. Gatekeeper-owned (outside the package, cited not shipped): `scratch/gk163-verdict/mine_conj.py`
   (C1–C6), `mine_rederive.py` (23 checks), own CERT PASS.

Right-margin: no `.tex` text was authored this round (payload frozen); no build_check impact beyond r1's
certified zero Overfull > 2 pt. Symbolic output is a check, not a proof.

## Decisions Taken

- **R1 (routine choice, mine):** adopt the manuscript's own convention and withdraw the flag; the payload
  stays silent on the conjugation — now because the printed line is verified **correct** (all \(w\)), not
  because of ambiguity. Rejected: keeping a hedged flag (false under the source's stated convention; rule
  6 forbids retaining it); re-opening L858 with a query package (the gatekeeper ruled: no
  PRIOR-CLAIM-ERROR, no separate correction package — I concur, my independent check agrees).
- **R2 (supersession mechanics):** new file + both pins, `edge_log2_r1.py` untouched on disk (memory
  `pinned-file-supersession-bytes`). Rejected: editing r1 in place (destroys the auditable version).
- **R3:** record the true live closer `Problem~B remains open and PROGRAMME CONDITIONAL.` (count 9 live)
  and the true count 0 of `close nothing for Problem~B.` (verified across `chapters/**/*.tex` this round).
- **Advisory:** state the general \(c_0-m/2-\varepsilon^2Q/4\) and the spread rule
  \(K(n)=K/n+\varepsilon nK_1\) in prose; keep the payload as written.
- All other r1 decisions stand as recorded in `proposal-r1.md` and upheld by `review-r1.md`.

## Milestone assessment

Routine. r1 verdict: `MILESTONE: none`; r2 adds no manuscript content — record correction and one
verification strengthening. No MILESTONE.md trigger.

## Status-label recommendation

Current critical-path set re-derived from ch17 (full-GR criterion) and the problem-ledger appendix: A, B,
C, D1, E, F, G-derived, N — all as recorded, OPEN. This package bears on Problem B's evidence record only.
**No label changes** (status, priority, completion classification: unchanged; Problem B stays OPEN /
CRITICAL PATH / PROGRAMME CONDITIONAL).

## Author decision needed

None.

## Remaining open step

Unchanged from r1, with the gatekeeper's ranking: the named missing datum is the **completion selection**
supplying the \(\kappa_X\)-weighted \(\Sigma\) data (content-dependence paragraph) — closing Problem B's
edge/log coefficient requires deriving that supply from the matrix programme, not choosing it. Open
avenues that could still favour the derivation (`review-r1.md`, "Scope of what is established"), ranked as
given, with a derivation-first note on the top three (each aims at positive supply data for the named step,
not at a further no-go): (i) non-constant \(\bar\Theta\) backgrounds beyond the stated expansion;
(ii) non-uniform/state-dependent \(\Omega_\delta\) completions; (iii) \(\Sigma\)-supported non-Laplace-type
insertions (first-order/Pauli-type); (iv) axion/Wess–Zumino-type completion content; (v) alternative gluing
of the fixed-state replica. The L858 line is now verified consistent and is not on this list.

## Special instructions for the gatekeeper

- **Payload frozen — verify mechanically, do not re-derive the payload.** `pins163_r2.py` must print four
  `OK`, `anchor count 1 offset 266925 line 1200`, `splice identity … True`, `PINS163R2 PASS`. If and only
  if these hold, the r1 certificate applies (gatekeeper disposition, `review-r1.md`): no re-cert needed.
- Re-derive the two new **true equality** checks in `edge_log2_r2.py` (C4/C6 mirrors) independently, and
  confirm the mispair labelling: \(E=-V\) into \(R/6-E\) differs from the printed density by \(V/2\pi\),
  and \(E=+V\) reproduces it (the manuscript convention L2838/L2841, `eq:O-eta`/`eq:a0a1`). Confirm all
  six controls FIRED and `DEAD=0`.
- Confirm the record corrections: the withdrawn r1 sentence appears in r2 only as a quoted string; the R3
  strings have the stated live counts (0 and 9); the r2 prose uses \(c_0-m/2-\varepsilon^2Q/4\) with \(m=2\)
  scripted; the spread coefficient is stated with the rule \(K(n)=K/n+\varepsilon nK_1\).
- Must not be asserted from this package: closure of any problem; any change to L858 (verified correct,
  edit count zero); that the \(\varepsilon K_1\) device varies a Problem-B state (it is an edge-kernel
  device; no `ass:EE` bearing — r1 adjudication unchanged); any \(\kappa_X\)-weighted supply from the
  Gaussian edge integral.
- Out of scope for this package (do not adjudicate): ch13:51 `eq:G-sss` sign item (pass-A, routed
  elsewhere); orchestrator "invariants 12/11/11/59" bookkeeping note (matches nothing in the package, r1
  finding 3).
