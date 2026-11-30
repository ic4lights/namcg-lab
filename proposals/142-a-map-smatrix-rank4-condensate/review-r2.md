VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
All seven r1 findings are fixed, the mechanics reproduce exactly, and the r1 mathematics is unchanged. One phrase in the new finding-7 clause still needs a fix. As written it applies a statement that `sec:status-B` limits to "beyond the Gaussian order" to all orders, which conflicts with the Gaussian-order modular-flow results in that same section, including the 141 paragraph integrated at ordinal 67. The required fix is one phrase; the other two clauses can stay unchanged.

## Source reading
- **Mode:** digest + targeted reads. The full scan for ordinal 68 is in review-r1; the addendum below covers 141's hunk.
- **Live pins, re-hashed at start and end, no drift:**
  - appH `1347f17952b6606d387c38a0a94a903e03775eba`, 939,360 B;
  - bib `b46df27cd4d8…`.
- **Read in full:** live appH L615 (the 139 closer carrying GomisMehen2000) and L617-645 (the 141 paragraph).
- **Located:** `sec:status-B` (L156), `sec:status-F` (L2182), `sec:status-G` (L3419). The cubic-term fuzzy-sphere passage is still inside `sec:status-F`, before L3419.

## Checks performed
- **Payload diff r1 → r2** (sentence-level). Exactly eight changes, each tied to a finding:
  - F4: essential self-adjointness clause;
  - F2: "requires the totally antisymmetric part … to vanish";
  - F1 and F6b: the leaf-coordinate parenthesis plus "constructed from the matrices; … is unique is not shown";
  - F5: "real for all Hermitian matrices if and only if";
  - F6a: "as on the flux directions in Section~\ref{sec:status-F}";
  - F3: "the totally antisymmetric part … to vanish and, for the Lorentzian contraction …, the time index on \(E_2\) or \(E_3\)";
  - F7: the time–space clause.
  
  Nothing else changed. The kept opening "Take … with \(C_{\mu\nu\lambda}=0\)" names the branch taken and is correct. The citation caveat has been removed from the proposal; it was never in the payload.
- **Mechanics.**
  - The generator r2 differs from r1 only in its pins and filenames.
  - I re-ran the splice in memory, without writing: guards CLEAN, all 19 kit controls fired, anchor count 1.
  - INS `5a26e4d1ad87768f1f8b3ec1a1ee8ffb3102cb6e`, 6,653 B, 18 CRLF, 0 bare LF, 0 non-ASCII. It equals `payload-r2.tex`.
  - POST `cbd806b610e8ed4b585cbdb577982c6ba1c8670c`, 946,013 B. It equals `appH-spliced-r2.tex`.
  - No Status, Priority or Completion tokens.
- **My own out-of-repo cert:** rc [0,0,0,0]; 0 undefined citations or references; Overfull 0 (max 0.000pt); 467 pages; both probes found once; diff-check control FIRED; CERT PASS.
- **Verification script:** unchanged (`908cb88b51e2b673`); its r2 output is identical to r1 (`172834c3c7c682bb`).

## Findings (r1 re-verification)
1. **F1 (major): CLOSED.** The review wording is used verbatim. The proposal now records chart uniqueness as unresolved and makes it ranked avenue 2.
2. **F2: CLOSED.**
3. **F3: CLOSED.** It is now consistent with appH L1790(iv), which records the Euclidean solution.
4. **F4: CLOSED and correct.** Each \(\mathrm iE_k\) is Hermitian on Schwartz space and generates a strongly continuous one-parameter unitary group:
   - dilation \(\psi\mapsto e^{t}\psi(e^{t}\zeta)\);
   - rotation;
   - multiplication by \(e^{\mathrm it\zeta_j}\).
   
   Each group maps Schwartz space to itself, and Schwartz space is dense and inside the generator's domain. By Nelson's core theorem (Reed–Simon VIII.11) it is a core, so each \(\mathrm iE_k\) is essentially self-adjoint there. This also meets the self-adjointness hypothesis of the 108 paragraph.
5. **F5: CLOSED.**
6. **F6: CLOSED.** The `sec:status-F` reference resolves and matches the cubic-term fuzzy-sphere passage there (\(\kappa=c_3/g^2\), \(\alpha=c_3/2\)).
7. **F7: the noncommutativity statement is correct; the Bisognano–Wichmann wording needs a qualifier.**
   - **Correct part.** With time on \(E_2\), \([E_2,E_0]=-E_2\) and \([E_2,E_1]=-E_3\) are both nonzero, so the time coordinate does not commute with the spatial coordinates on \(E_0\) and \(E_1\). The same holds for \(E_3\).
   - **New finding (minor, required).**
     - *Location:* payload, final added sentence, "…the Bisognano--Wichmann step is not available by the argument of Section~\ref{sec:status-B}~\cite{GomisMehen2000}."
     - *Reason:* the `sec:status-B` argument (L615) is limited to higher orders: "Beyond the Gaussian order the star product enters … so the Bisognano--Wichmann step is not available there by the same argument." At the Gaussian order, `sec:status-B` itself uses BW for constant Θ (L591). The 141 paragraph (L617-645) uses the Killing-horizon modular flow for a block whose transverse plane contains Euclidean time, with \(\Theta^{12}\neq0\). Stated without the qualifier, the 142 clause contradicts both.
     - *Required action:* insert "beyond the Gaussian order":
       ```
       and for noncommutativity between time and space the Bisognano--Wichmann step is not available beyond the Gaussian order, by the argument of Section~\ref{sec:status-B}~\cite{GomisMehen2000}.
       ```
     - *Assumptions and re-runs:* this adds no new assumption. Re-run the generator and cert, then re-pin INS and POST.

## Full-scan addendum (ordinal 68, item 141 hunk)
- **What was read.** I diffed `appH-spliced-r1.tex` against the live appH. Apart from 142's own payload, the only hunk is the inserted L617-645, "Modular flow of the block class with nonconstant \(\Theta^{12}\) at \(n=1\)", which I read in full.
- **Status discipline.** It closes with "Problem~B remains open and PROGRAMME CONDITIONAL." It changes no label and makes no claim of closure.
- **Collisions with 142.**
  - The only interaction is the one in finding 7: 141 uses a Killing or modular flow at the Gaussian order, in the Poisson-limit chart under `ass:dictionary` and `ass:lorentzian`. The fix above resolves this.
  - No other collision: 141 touches neither `sec:status-A` nor `eq:dictionary`/`ass:dictionary`.

## Scope of what is established
The scope is unchanged from r1, with the chart claim narrowed to existence: a chart constructed from the matrices, uniqueness not shown.

Problem A, verbatim from the ledger: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." It stays PROGRAMME-CONDITIONAL; no label change.

## Recommended disposition
Revise the one phrase from finding 7, regenerate, and re-certify, so that the payload ships as `payload-r3.tex` with a new POST. If the author or orchestrator applies exactly that insertion with no other change, the rest of the payload text is accepted.

The current `proposals/142-a-map-smatrix-rank4-condensate/payload-r2.tex` (INS `5a26e4d1…`, POST `cbd806b610e8ed4b585cbdb577982c6ba1c8670c`, 946,013 B) is **not** approved for integration as-is.
