VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
All round-1 findings (M1, M2, m1-m3, N1-N4) are fixed, and the changes are confined to those findings. I re-derived every changed claim and it holds. The default run reproduces the recorded output byte for byte, a new off-default run gives 0 failures, and the kit certificate passes. The paragraph is a correctly scoped conditional result plus bounded negatives, and no status label is touched.

## Source reading
- **Method:** digest plus targeted reads. No full scan was needed: the proposed ordinal is 65, the next mandatory scan is at 68, and the package changes no definition, assumption, scope or status passage.
- **Digest:** `make_digest.py --check` printed `DIGEST CURRENT`, and the tree was clean. Since that check is weak on this tree, I re-hashed the pins live:
  - appH PRE `90412cc2…`, 922920 B;
  - bib PRE `144d0d9b…`, 38306 B.
- **Read in full:**
  - Problem B ledger entry (appH L156-190);
  - ch17 Problem B passage (L121-137);
  - appH L307-318 (fermion replica gluing, spin term, outcome for n_D=2);
  - appH L546-590 (end of the preceding paragraph, the 136 and 137 paragraphs, and the anchor).
- No file was unreadable.

## Claim under review
- **Claim:** at constant Θ, Gaussian order and with the wedge defined through the Weyl symbol, Tr ρ_D^n is the fixed-state replica (via Bisognano-Wichmann and Casini-Huerta). A rotation-covariant `w` carries one copy of that twisted spectrum per column if and only if `w w† = 2θ(J+c)`. Such a `w` realises `(Tr ρ_D^n)^n`, which has the same entropy.
- **Consequences:** c_A = N_tot/6 and c_A − c_T = 4 − n_D. The −N_tot/12 value of the replica built from the matrix algebra, and the condition N_s + 4n_D = 14, do not belong to Tr ρ_D^n of this state.
- **Bounded negatives:** the connection doublet has a bound state in `w`, and no twisted replica is on shell for the classical sourceless equation.
- **Original target:** Problem B, quoted verbatim from appH L159-161: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived." ch17 L123 reads "CRITICAL PATH; OPEN." No label change is proposed.

## Checks performed
- **Diff scope.**
  - Sentence-level difflib of `insert-r1.tex` against `insert-r2.tex` gives 7 replace hunks and no inserts or deletes.
  - Each hunk is exactly one of M1 (×2), M2, m1 (×2), m2, m3 (×2), N1, N3 and N4. Displays, citations and the closer are unchanged.
- **M1.**
  - The new L4 sentence attributes multiplicity n to the n² blocks of `w`, not to Tr ρ_D^n. L14 now states that `w` realises `(Tr ρ_D^n)^n` "for these components".
  - Entropy re-derived: (1−n∂_n)(nW_n) − (1−n∂_n)W_n at n=1 equals −W_1, which is 0 (my sympy check).
  - Coset lemma re-checked by brute force for n=2,3,4 on a grid of step 1/(2n): "each column carries every twist k/n once" holds exactly when the offsets are a coset of (1/n)Z mod 1.
- **M2.**
  - Arithmetic: (n−1)/(4n) at n=1/N is (1−N)/4. This tip term is the closed form −μ/2 of appH L557.
  - No live text evaluates the truncated R(n) at 1/N; B10 is relabelled accordingly.
  - Orbifold sum (1/N)Σ 1/(4 sin²(πk/N)) = (N²−1)/(12N), checked numerically for N=2..8.
- **m1, m2, N1, N4.** The wording is now hedged and scoped as required. "exactly for c_r=1 and ℓ=0" is backed by the analytic Laguerre m-function and Krein argument accepted in r1 (no bound state, since 1 − ½ > 0).
- **m3 and N3.**
  - The hypothesis class now comes before the equivalence.
  - With μ²_{np+r} = (p+1)μ_r² and far-field slope 2θ in every class, μ_r² = 2θ and c_r = 1 for all r, so the offsets are equal.
  - "At most on the first n states" is correct. My example (n=3, c=0.4) has δ_m ≠ 2θ for all m < n, with δ_m = 2θ beyond.
- **Default run.** `verify_139_r2.py` gives `SUMMARY: 0 failure(s)`, and its output is byte-identical to the recorded `verify_139_r2.out` (sha1 `5f9f5021…`). Invariants:
  - B4 is `(1-n**2)/(12*n)`;
  - B14 [1/2, 0, −1/2] passes;
  - C3 at a=1/2 gives `[0.10724 0.04727 0.01572]`, chain equal to Krein;
  - T3 gives −0.0587.
- **Off-default run (my values).** `--alist 0.3,0.45,0.7 --tipc 0.35,1.6,2.2 --times 400,1200,4000 --seed 3` gives 0 failures.
  - C3 chain and Krein agree for every a.
  - The C4 differences decrease monotonically at rates consistent with t^{-a} and t^{-(1-a)}. For example, at a=0.7, c_r=2.2, ℓ=−1 the ratio is 0.69 per threefold step in t, against 0.72 expected.
  - C6 differences are below 1e-4.
  - T2 and T3 find bound states at every a.
- **Generator.** Re-running `make_139_r2.py` gives output identical to `make_139_r2.out`. Guards are CLEAN, all 18 payload and 6 bib positive controls FIRED, and the pins are unchanged.
- **POST, recomputed independently.**
  - Canonical splice: sha1 `9b974031…`, 931603 B, identical to `appH-spliced-139-r2.tex`.
  - The anchor occurs exactly once (PRE L590).
  - Join: closer, CRLF CRLF, then the anchor.
  - Bib POST `f2d38e2a…` = PRE + CRLF + entry, and PRE ends `}\r\n`.
- **Hygiene.** The payload is ASCII with no BOM, 27 CRLF, 0 bare LF and no trailing whitespace, and it ends CRLF CRLF.
- **Certificates.**
  - `payload_kit.py selftest` gives SELFTEST PASS (19 controls).
  - My first `payload_kit.py cert` run gave CERT FAIL only because I added a negative probe and the kit's probes must be present. I discarded it.
  - The re-run with positive probes gives CERT PASS: rc [0,0,0,0], 462 pages, 0 undefined or multiply defined, 0 bibtex warnings, one Overfull box of 1.215pt (the baseline), none above 2pt.
  - In the throwaway repo, `git diff --check` is clean and the injected trailing-whitespace control fires.
- **Citations.** `citecheck.py` reports GomisMehen2000 as VERIFIED (doi ok, arxiv ok). In r1 I read the abstract, which supports "no perturbatively unitary S-matrix". BisognanoWichmann1976, CasiniHuerta2009 and LewkowyczMaldacena2013 resolve in the compile; they are existing entries, and their attribution was checked in r1.
- **Not re-verified this round:** the r1 core chain (Weyl map, BW/OS step, Krein tail), beyond the reruns above. It was re-derived in r1 and is unchanged.

## Findings
- **N5 (nit, proposal only; no action needed for integration).**
  - **Location:** proposal-r2.md, reproduction pack item 2.
  - **Finding:** the suggested off-default command passes `--alist 0.2,0.6`, a two-entry list. C6 indexes `ALIST[2]`, so the command crashes with an IndexError. My first off-default run hit this.
  - **Reason:** this is a defect in the reproduction pack. It does not affect the evidence: the recorded r1 off-default run used three values, and my three-value run passes.
  - **Required action:** none for this item. Future packs should list at least three values, or the script should guard the list length.
- All earlier findings (M1, M2, m1, m2, m3, N1, N2, N3, N4) are resolved.

## Scope of what is established
- **Conditional (PROGRAMME-CONDITIONAL):**
  - Tr ρ_D^n equals the fixed-state replica. This holds for the constant-Θ member of the block class, at Gaussian order, for the wedge algebra defined through the Weyl symbol, integer n with the commutative-cone continuation, the L_UV² term, and componentwise gauge-sector modular flow.
  - Selection of `w` (coset lemma, `w w† = 2θ(J+c)`): it realises `(Tr ρ_D^n)^n`, with the same entropy, for the scalar, ghost, a³ and a⁴ components.
  - c_A = N_tot/6 and c_A − c_T = 4 − n_D. The Dirac part also needs the conditions of the fermion-replica-gluing paragraph.
  - The constants of the twisted sectors other than c_r=1, ℓ=0 rest on numerical evidence only.
- **Bounded negatives, within their exact class:**
  - The doublet a¹ ± i a² has a bound state in `w`.
  - The second negative holds for one complex coordinate, a single rotation generator, N = ∞ weighted shifts, the classical sourceless equation [w,[w,w†]] = 0, and far field θ in every class. Under those hypotheses no twisted replica is on shell, so the Lewkowycz-Maldacena step is unavailable.
- **Consistency datum:** the orbifold value equals the flat-cone value at n = 1/N.
- **Status:** Problem B is still OPEN. Nothing derives δS_D = 0, Assumption~\ref{ass:EE}, or the map g⁽⁰⁾ → g. This is not a breakthrough: the result is a consequential redirect. Within this class, −4κ_X has to be found against the fixed-state gap 4 − n_D, not against the 14-condition of the replica built from the matrix algebra.
- **Open avenues, ranked:**
  1. Non-constant f at n=1 (a perturbative modular Hamiltonian, or Hislop-Longo). This relaxes the constant-Θ hypothesis behind the BW step.
  2. A relational or spectral-projector wedge, which removes the choice of the Weyl-symbol subsystem.
  3. A doublet gauge function that removes the a¹ ± i a² bound state.
  4. A tip source, or a transverse coupling, for the dynamical replica. This relaxes "sourceless" and "one complex coordinate".
  5. The fermion realisation in `w`, and the interacting or space-time-noncommutative BW obstruction.

## Recommended disposition
Integrate as is:
- `insert-r2.tex` (ce97c803…, 8683 B), placed immediately before the unique `\paragraph{Nearest published statements and the reduced-action charge mechanism` line (PRE L590), giving POST 9b974031….
- `bib-insert-r2.bib` (c846bfb5…), appended as `old + CRLF + new`, giving POST f2d38e2a….

The integrator must re-pin PRE if item 140, or anything else, lands first.

## Corrected snippet
None required.

**Paths:**
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\139-b-trrho-replica\proposal-r2.md
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\139-b-trrho-replica\insert-r2.tex
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\139-b-trrho-replica\appH-spliced-139-r2.tex
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\139-b-trrho-replica\namcg-spliced-139-r2.bib
- My off-default output: C:\Users\redgi\AppData\Local\Temp\claude\e183f96696156b12\85305feb-23dc-4881-b6d7-983e17b6e62d\scratchpad\off2.out
- My check script: C:\Users\redgi\AppData\Local\Temp\claude\e183f96696156b12\85305feb-23dc-4881-b6d7-983e17b6e62d\scratchpad\gk139r2.py
