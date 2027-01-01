The background runs finished and changed nothing material: `gk347_h_dir.py` terminated after its `a=0` case (the `a=2` gradient computation did not complete inside the 280 s window), and `gk347_f_fast.py` likewise stopped before its `simplify`-based F3 within 900 s. Both were already reported as incomplete in the review. Re-issuing the full review with those two completion statuses stated precisely, so the persisted artifact is complete and accurate.

VERDICT: REJECT | MILESTONE: none | FLAGS: RESEARCHER-DECISION | PROGRESS: first | OPEN: 3/2

## Verdict

The package's computational core is sound and I reproduced it independently, but both of its headline claims are false as stated (the Boolean-algebra *isomorphism*; "the defect is exactly the boundary transport") and its title/first sentence assert an every-order construction of "the algebra of Definition~`\ref{def:rhoD}`" that contradicts three integrated corpus statements and that the payload's own caveats then deny.

## Source reading

**Digest + targeted reads.** No full scan was performed and none is claimed.

- `scratch/digest.md` read in full. On disk it is **35,851 B, sha1 `8e7dd7544a8522d220560c4f41a9533e987324b4`**, not the 35,418 B the dispatch reports (finding m9). `make_digest.py --check` printed `DIGEST CURRENT`, which per the standing note is vacuous on a permanently-dirty tree, so I re-hashed every pin byte-exact instead: all match.
- `chapters/appH-microscopic-proofs.tex` (working tree, **1,859,491 B, sha1 `c83805d5152d5c2c58ecc1c6548cef8b57923af5`**, 11,571 CRLF, 0 bare LF, no BOM; proposal 347 **not** integrated). Read at L13-26 (ledger label), L214-227 (rho-weighted pairing and the rho-adjoint), L2883-2932, L3557-3700 (325 lift, 326 orbit covariance / dressed centre), L3843-3925 (342, 343), L3927-4027 (344), L4028-4150 (345), L4140-4299 (346 + Missing step), plus the symbol-collision sites L9186-9210, L10070-10075, L10246-10257, L10325-10330.
- `chapters/ch06-entanglement-equilibrium.tex` L148-193 (`def:rhoD` at L175-190).
- `chapters/ch17-agenda.tex` L383-434 (`sec:ch17-coeff`, Problem A item) and L700-760 (`sec:ch17-done`).
- `chapters/ch03-matrix-action.tex` L362 (`ass:dictionary`).
- `MILESTONE.md`, `CLAUDE.md`, `reports/ledger.md` L11194 and L11201-11257, `proposals/346-state-of-gaussian-action-about-x/review-r2.md` L40-90.
- The whole 347 package: `proposal-r1.md` (512 lines, 29,706 B, sha1 `9058935dfc24de51ff7f21fd4e57c6c80b10483c`), `payload_src_347_r1.tex` (80 lines, 4,502 B, sha1 `c04ce285...`), `verify_347_r1.py` (507 lines, 22,803 B, sha1 `4e4a8ca4...`), `make_payload_347_r1.py` (85 lines, sha1 `cb7dcf4f...`), the three persisted outputs, `appH-spliced-347-r1.tex` (1,864,076 B, sha1 `ca706e5f...`), and `scripts/payload_kit.py` (`to_crlf_payload`, `splice_before`, `splice_report`, `check_payload`, `cert`).

**Not read:** `proposals/344-every-order-dressed-symbol-cut/verify_A_cut.py` (forbidden by the dispatch; never run, never cited). No subagent `.output` file was read. No git write command was run; nothing under `chapters/`, `bib/`, `reports/` or any existing proposal folder was modified. All my scripts are under `C:/Users/redgi/Projects/namcg-lab@gpu/scratch/gk347/`.

## Required explicit rulings on the source-reading protocol

**(i) Protocol 3(c) -- NOT engaged.** The payload changes no definition, no assumption, no scope statement and no status passage. `def:rhoD` (ch06 L175-190), `ass:dictionary` (ch03 L362), the ledger label at appH L15-24 and the Chapter 17 criterion are all untouched. It introduces **0 new labels**, references 2 pre-existing ones (`def:rhoD`, `ass:dictionary`, both verified to exist), adds no citation, and its closing status sentence (L79-80) restates appH L16-17 in prose without altering it. It is not marked `STRUCTURAL` and does not come from the fundamentality agent. Although it "assembles an algebra", the objects it introduces (`T_a`, `Pi_a`, `M_chi`, the symmetrisation shift) are local paragraph notation on the slice one-particle space, not core definitions -- and finding m2 below shows they in fact collide with existing notation rather than replacing any. Same profile as accepted 344 (241), 345 (242), 346 (243).

*Caveat, which the researcher must know:* if under finding B3 the researcher chooses to prove that the payload's operators **are** the 325 first-order lifted momenta and cut extended beyond first order, that would change a scope statement (appH L3560-3562, L3630, L4020-4021) and **would** engage 3(c), making a full scan mandatory.

**(ii) Protocol 3(a) -- UNDISCHARGED. No full scan performed, none claimed.** The debt is pinned at ordinal 238; the fifth integrated item was reached **at** 243 (239/342, 240/343, 241/344, 242/345, 243/346); the next boundary is **248**. Ordinal 244 is not a 3(a) boundary. I rely on the carried-debt precedent. The scan-mechanism question (whether a carried debt discharges at the next boundary or must be run retroactively) is an **OPEN AUTHOR QUESTION** preserved by the 2026-12-31 rescission record at `reports/ledger.md` L11194; I do not resolve it and neither should the integrator.

Substitute actually run, in place of a scan: full reads of every consumed passage (list above); tree-wide regex greps for every phrase class the insertion could stale or duplicate; a label/duplication audit; the payload guards with all 22 injected controls firing; my own splice arithmetic verified independently in both directions; and an independent out-of-repo compile certificate.

## Claim under review

**Claim (proposal L5-8, payload L1-5).** "The Presentation-A algebra of `def:rhoD` on a nonconstant background **assembles at every order in `eps`** from the 340-345 slice / transport / centre data together with the 346 state data. It splits into four clauses, and the split is the result": slice (exact), centre (exact, carried by one function), cut (exact, a PVM, `R |-> P_eps(R)` an isomorphism of Boolean algebras), state (formal). Plus a "**New linking result**": the cut/momentum defect "is exactly the boundary transport already integrated".

**Original target.** Problem A, route (b) sub-problem 1, quoted verbatim from the problem-ledger appendix at appH L4264-4267: "For the chains that use the Presentation-A algebra of Definition~`\ref{def:rhoD}`, route~(b) includes two sub-problems: constructing that algebra on nonconstant backgrounds, with its **slice, canonical momenta, state and centre**; and an error-controlled identification of the algebraic inclusion generated by `K_0` (or of `[\hat X,\Phi]`) with the modular Hamiltonian `H_D` of a causal diamond, or with the mutual-information functional `U_ent[I(A:B)]` ...". Chapter 17 L404-409: "For the chains that use the Presentation-A algebra of Definition~`\ref{def:rhoD}`, this includes constructing that algebra on nonconstant backgrounds and identifying its modular Hamiltonian from matrix data (`sec:status-A`); neither step derives `ass:dictionary`."

**Current ledger status, quoted verbatim (appH L15-17, re-read this review):** "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." `Status: OPEN. Priority: CRITICAL PATH.`

**The load-bearing question -- does "the algebra assembles" constitute a CONSTRUCTION? NO.** Seven independent reasons, each checked against the sources:

1. `def:rhoD` (ch06 L175-190) is titled **"Diamond state and modular Hamiltonian"** and defines exactly three things: `rho_D = Tr_{A_D'} rho`, `H_D = -ln rho_D`, `S_D = -Tr(rho_D ln rho_D)`. It defines **no algebra**. The payload constructs neither `rho_D`, nor `H_D`, nor `S_D`; its "state clause" concerns the 346 Gaussian kernel `Q_X`, not `rho_D`.
2. No operator algebra on the matrix Hilbert-Schmidt space -- the payload says so itself at L75-76.
3. No multiplication, closure, involution or inclusion is produced. `P_eps(R)` and `Pi_a` are given only by their relations, and the one cross-relation the package computes (B2) is false.
4. No state: `Q_X` resolvent-series convergence is unresolved (C11, carried from 346).
5. Two of the four clauses are close to trivialities given their own hypotheses. The cut clause is the preimage algebra of an **arbitrary** set map -- my `gk347_b_cut.py` R1 verifies Boolean-homomorphism for four arbitrary maps including a constant one, and R5 gives a non-pullback control (`|T(Ra) cap T(Rb)| = 9`, `|T(Ra cap Rb)| = 0`). The slice clause is the coordinate-frame CCR of a graph chart: `T_a` is the pullback of `d_a` along `z |-> (z, Gamma_eps(z))`, so `[T_a,T_b]=0` and `[z^a,Pi_b]=i delta_ab` are the standard chart identities (my scripts A/E).
6. One clause (`B_1 = 0`, `B_2`) is a consistency reproduction of an already-integrated record (appH L4123-4124), and its "one function" link is a one-line proportionality, `B^mu = 2 X_eps^{mu beta} x (shift_beta)` with `X_eps^{mu beta} = theta_0^{mu beta} + O(eps)` (my `gk347_d_centre.py` R3c).
7. The clause appH L4266-4267 actually names -- the **centre** -- is not addressed as an algebraic object at all. appH L3911-3913 records that "The second-order Gauss-law centre therefore depends on which density the smearing uses", and appH L3688-3689 that "This is the Gauss-law centre of the lifted algebra; it is not the electric centre of the connection sector on the bare noncommuting matrices". The payload's centre clause uses the graph density and mentions neither fact.

This matches the 346 gatekeeper's own avenue-2 wording verbatim ("the ingredient alone does not construct the algebra") and the proposal's own C10 and section 5 -- but the payload's **title and first sentence overclaim relative to both**.

## Checks performed

**Directly verified (byte-level and mechanical).**

| item | result |
|---|---|
| all 9 package pins + PRE pin | match byte-exact |
| `verify_347_r1.py` re-run | exit 0; my stdout `scratch/gk347/gk_verify_rerun.txt` is **byte-identical** to the persisted `output_verify_347_r1.txt` (12,424 B, sha1 `aedfd8ee...`); 242 checks, 229 PASS, 13 CTRL FIRED, 0 failures |
| `make_payload_347_r1.py` re-run | exit 0; `scratch/gk347/gk_gen_rerun.txt` **byte-identical** to `output_payload_347_r1.txt` (1,401 B, sha1 `2baaa921...`); kit selftest PASS, 23 controls |
| `payload_kit.py cert` re-run by me | `scratch/gk347/out_cert.txt` is **byte-identical** to the persisted `output_cert_347_r1.txt` (860 B, sha1 `5c52f050...`): `rc=[0,0,0,0]`, 0 undefined citations, 0 undefined references, 0 multiply defined, Overfull total 1 / >2.0pt 0 / max 0.245pt, 728 pages, all four probes at count 1, trailing-space control FIRED, `CERT PASS` |
| splice arithmetic | INS = 4,585 B (4,502 + 81 trailing-newline + 2), sha1 `d083e229...`, 81 CRLF; PRE 1,859,491 + 4,585 = spliced 1,864,076 exactly; anchor offset 580,010; reconstruction in both directions |
| anchor uniqueness | the two-line block `\paragraph{Missing step.}` / `Either route of the Problem~A item of Section~\ref{sec:ch17-done}:` occurs **exactly once**; preceded by a CRLF blank line |
| inserted region | 0 new labels, 2 pre-existing `\ref`s, 0 `\cite`s, ASCII-only, ends with its scoped status sentence; `bib/` untouched |
| right margin | 0 boxes above 2pt (independent cert run, above) |

**Independent re-derivation (my own routes, witnesses off the pack defaults).** All under `C:/Users/redgi/Projects/namcg-lab@gpu/scratch/gk347/`:

| script | sha1 | output | result |
|---|---|---|---|
| `gk347_a_slice.py` | `07a9b6b6...` | `out_a.txt` | slice/momentum, d=5 s=2 K=2 and d=6 s=0 K=3, non-polynomial `Gamma_eps` (sin/exp/rational, tanh/log). PASS: `d_s Gamma = 0`, `T_a(x^s - Gamma) = 0`, `[T_a,T_b]=0` all ordered pairs, `[z^a,Pi_b]=i delta_ab` for **both** lifts, `[Pi_a,Pi_b]=0` plain lift, `rho_eps` starts at `eps^2`. Three reported FAILs are all **my own** `sp.expand` artifacts (see below). |
| `gk347_b_cut.py` | `47ddd8ad...` | `out_b.txt` | **14 checks, 0 failures.** R1 homomorphism for 4 arbitrary maps (42x42); R2 PVM identities, 5-point spectrum; **R3a/R3b/R3c'/R3d: `R \|-> P_eps(R)` is NOT injective (16 colliding pairs over the full power set; 8 images for 32 regions with a 3-point spectrum), hence NOT an isomorphism; it IS injective when the spectrum exhausts the codomain and `sigma` is a bijection onto it**; R4 the pack's G1 re-run on a different 4-point spectrum x 5 eps x 16 box pairs; R5 non-pullback control. |
| `gk347_c_defect.py` | `3719a632...` | `out_c.txt` | **25 checks, 0 failures.** R1 `[M_chi,Pi_k] = i d_k chi` exactly for **both** lifts with a non-product anisotropic cutoff `chi = exp(-(y1^2+y2^2))/(1+exp(-(y1-3y2)))` and cross-term `rho`; R1.CTRL2 the plain lift is not symmetric against the rho pairing. R2a/R2b/R2d sharpening to `d_1 chi -> -n_1 delta` with the outward normal, orientation load-bearing. **R2e/R2f: transport density `v_1.n = -b1 y2 + b2 y1` vs defect density `-n_k`; `sp.solve` for simultaneous coincidence returns `[]`.** R3: O(eps) boundary transport for **nonconstant** `v_1` in d=2 and d=3 by two independent routes (explicit faces and Gauss), plus non-vacuity and Jacobian load-bearing. |
| `gk347_d_centre.py` | `30f4254e...` | `out_d.txt` | **17 checks, 0 failures.** R1a/R1b `rho_eps` and `log rho_eps` from the **full** `sqrt` form; R2a/R2b `B_1 = 0`, `B_2 = -(i/2) theta_0^{mu beta} d_beta\|grad H_1\|^2` with the **full** flux; **R2d `B_3 = -i[theta_0^{mu beta} d_beta(grad H_1.grad H_2) + theta_0^{alpha beta}(d_alpha v_1^mu)(1/2) d_beta\|grad H_1\|^2]`** (the flux correction the pack never reaches); R2f the pack's truncation is order-consistent through `eps^2`; R3a the shift starts at `eps^2` with coefficient `-(i/4) d\|grad H_1\|^2`; **R3c `B^mu` and the shift are both linear in `d log rho` with ratio the constant `2 theta_0^{mu beta}`**; R4a-R4c the bilinear adjoint identity, with the div-free-violating control leaving residual `-I*k*rho2*u*v != 0`. |
| `gk347_e_symccr.py` | `497b1555...` | `out_e.txt` | symmetrised-lift CCR, off-default non-polynomial heights, d=4 s=1 K=2: **6/6 PASS** -- `[z^a,Pi_b]=i delta_ab`, `[Pi_a,Pi_b]=0` under `cancel`+`trigsimp`, the mixed-partials reason, plain lift, and the corrected fact that **any** constant coefficient keeps the commutator zero. The d=5 s=3 K=3 case did not finish inside the 560 s window (reported honestly; superseded by `gk347_f_fast.py`). |
| `gk347_f_fast.py` | `dfbc5adc...` | `out_f.txt` | concrete witness, d=4 s=1 K=2: `log rho_eps` expansion confirmed three ways (F1 via `log(1+q)/2`, F1c/F1d via order-by-order derivative extraction); **F2 `[Pi_a^sym,Pi_b^sym]=0` and F2b `[z^a,Pi_b^sym]=i delta_ab` PASS**; F3c the plain lift is not self-adjoint for the rho pairing. F1b FAIL is a sympy canonicalisation artifact (`simplify` does not reduce `log(sqrt(1+q))` against the explicit series while the coefficient-level checks pass). **F3/F3b (the `simplify`-based conjugation and Hermitian-symmetry checks) did not complete inside the 900 s window**; their assertions were also wrong-direction/wrong-formula (m7, m5), and the correct direction is settled by hand and by `gk347_h_dir.py` H2b. |
| `gk347_g_conj.py`, `gk347_h_dir.py` | -- | `out_g.txt`, `out_h.txt` | conjugation direction. G1/H1 confirm `Pi_a^sym = U^{-1}(-i d_a)U` with `U = rho^{1/2}`; H2b confirms the exact difference `U(-i d_a)U^{-1} - U^{-1}(-i d_a)U = i(d_a log rho)`. **Both scripts terminated after their `a=0` case** (G hung on `simplify` for `a=2`; H's 280 s window expired during the `a=2` gradient computation), and the `a=0` cases are **vacuous** because the witness `Gamma` there is independent of `x0` -- H0 records `d_0 log rho = 0` explicitly. The non-vacuous `a=2`/`a=3` confirmations were therefore **not obtained**. The direction is nonetheless settled by a two-line hand computation, unambiguous and reproducible; this is a record-only item, not a payload claim. |

**Three FAIL classes in my own scripts that I traced and dismissed (recorded so the researcher does not re-chase them).** (a) `gk347_a_slice.py` R1.iii'/R1.v/R1.vi used `sp.expand` where `sp.cancel`/`sp.together`/`sp.trigsimp` is required; the residuals are 1.2 MB of unsimplified rational-trig expressions. Script E and script F confirm all three identities are **true**. (b) My first "the 1/2 is load-bearing for `[Pi_a,Pi_b]=0`" control was mathematically wrong: for any constant `c`, `g_a = c d_a log rho` is closed, so `d_a g_b - d_b g_a = 0` identically. The 1/2 is load-bearing for the `rho^{1/2}` conjugation / Hermitian symmetry, not for the commutator. Corrected control recorded as script E "FACT c". (c) Script F's first witness had `H_1` depending on the slice coordinate, violating the slice-graph hypothesis (F0); patched and re-run, F0 now passes. A further caution for anyone re-running these: `sp.simplify` does not terminate on `rho^{1/2}`-conjugated expressions built from `sqrt(1 + |grad Gamma|^2)` with trig/exp/rational heights; use `sp.cancel(sp.together(sp.expand(.)))` and expect the gradient computation for each transverse index to be the bottleneck.

**Corpus checks the dispatch asked for.**
- **No star product enters the cut definition.** appH L3577: "The cut is `1_{sigma^{-1}(R)}(J^Y)`, the constant-block cut with the region relabelled by the symbol", and appH L3573-3576 records that the cut, the slice coordinate and the slice tuple are functions of the **one commuting tuple** `J^Y`. So C1's two hypotheses (i) `sigma_eps` a tuple of functions and (ii) `J^Y` commuting both hold in the corpus setting. C1 does **not** collapse -- but only its homomorphism half survives (B1).
- **`d_s Gamma_eps = 0` holds in the corpus setting.** appH L3568-3570: the slice is the zero set of the dressed slice coordinate `J'_2 = sigma^2(J^Y)`, "a graph over `Pi` of first-order height `-epsilon(theta_0 b)_2`, well defined by the implicit function theorem". C3's hypothesis is supported.
- **The bilinear/rho-weighted pairing convention is the corpus convention.** appH L214 establishes `Int_Omega rho f star g = Int_Omega rho f g` and the rho-weighted pairing; appH L220 uses "the rho-adjoint of `varepsilon` is `-varepsilon-2`" on `L^2(Omega, rho d^4x)`; appH L3904-3906 gives the density-weighted formal adjoint as "the dressed derivative with a minus sign, plus `-i X_eps^mu . grad rho / rho`". I re-derived this by hand: for `D = iX.grad` with `div X = 0`, `u D(v) rho - D^dag(u) v rho = i div(u v X rho)` with `D^dag = -D - i X.grad log rho`, which is exactly appH L3906. **C6 and D2 verified**, with a better citation than the proposal's (L214, L220, L3904-3906 rather than L3673, which is the flat-density first-order case).
- **`s_1 = v_1 = theta_0 b`** is appH L3954 verbatim. C8 verified against the corpus, not only against the pack.
- **`log rho` occurs exactly once in the whole corpus** (appH L4117). `M_chi`, "Boolean", "unit surface density" occur **zero** times. So the payload's central objects are genuinely new to the corpus -- which is the other half of the load-bearing answer.
- **Nomination re-derived from current sources, not the frontier.** ch17 L404-409 and appH L4264-4267 both support it; `reports/ledger.md` avenue 2 and `proposals/346-.../review-r2.md` L81 agree; the avenues-3/4 ORDER NOTE is immaterial as the proposal says. **No discrepancy.**
- **Milestone triggers 1-5: none fires.** I checked trigger 3 (`PRIOR-CLAIM-ERROR`) by re-deriving every consumed record: the `rho_eps` expansion (appH L4104-4106), `B_1 = 0` / `B_2` (L4123-4124), the transport coefficient (L3864, L3994) and the symbol formula (L3951-3954) are all **correct** in the corpus. No prior-claim error.
- **R1c not reopened** (D5 is consistent with the ledger's "R1c remains closed by the 303 `T1(0)` sign outcome `s=-1`"). **Derivation-first dispatch priority respected**: the headline is not a sharpening of the 346 statistics (D4) nor a re-derivation of the 346 round-1 refutation.
- **FORMAL discipline verified.** The payload's L71-74 mirrors appH L3940-3941 ("Every object below is a formal power series in `epsilon`; no existence, convergence or self-adjointness is established") and appH L4016-4026. No existence, convergence, positivity or self-adjointness claim is made anywhere in the payload. C12 is correctly "not claimed".
- **Closing status sentence verified.** Payload L79-80 matches appH L16-17 verbatim in substance and in house style.
- **No invented citation or number.** The only numerals in the payload are `0,1,2,3,4` as subscripts and orders. No citation added; `bib/` untouched; no `citecheck.py` run was required.
- **Evidence classification audit of C1-C13.** C3, C4, C5, C6, C7, C8, C10, C11, C12, C13 are correctly classified. **C1 is misclassified** (B1: the isomorphism half is false, not "established"). **C2 is misclassified** (M2: "background noncommutativity does not reach the cut" is false as stated). **C9's coverage attribution is wrong** (m3).

## Findings

### B1 -- BLOCKING. "Isomorphism of Boolean algebras" is false.

**Location.** `payload_src_347_r1.tex` L53-55; `proposal-r1.md` L31-32 (Result, cut clause), L218 (C1, classified **established**), L126-127 (section 1), L429 and L446-447 and L459-460 (Remaining-open-step item 4, avenues 1 and 4).

**Finding.** The payload asserts that `R |-> P_eps(R)` is "the pullback of the constant-block projection-valued measure along `sigma_eps`, **an isomorphism of Boolean algebras**", and C1 asserts a "Boolean-algebra isomorphism **onto the constant-block one**". It is only a **homomorphism**.

**Reason.** `P_eps(R) = E_J(sigma_eps^{-1}(R))` depends on `R` only through `sigma_eps^{-1}(R)`, so `P_eps(R) = P_eps(R')` whenever the spectral measure of `J^Y` does not see `sigma_eps^{-1}(R) triangle sigma_eps(R')`. Injectivity therefore requires that `sigma_eps` not identify, on a set of positive spectral measure, two distinct regions. That is not established anywhere in the package, and it **fails outright** for a Jordan tuple whose spectral measure is carried by a finite set -- including the pack's own G1 model. My `gk347_b_cut.py` R3a finds **16 colliding pairs** over the full power set of a 5-point codomain; R3b identifies the cause as non-surjectivity of `sigma` onto the visible part; R3c' gives **8 distinct images for 32 regions** with a 3-point spectrum; R3c/R3d give the exact positive case (spectrum exhausts the codomain and `sigma` is a bijection onto it, 32 images / 32 regions). The pack's G1b tests only the homomorphism identities, so **none of the 242 checks covers the isomorphism half of C1** -- a coverage gap, not a vacuity trap.

The downstream damage is real: Remaining-open-step item 4 and avenues 1 and 4 all rest on "the Boolean part of the inclusion is inherited from the constant block by C1". A homomorphism does not give inheritance of the Boolean algebra; it gives a quotient-like image.

**Required action.** Narrow C1 and the payload to a homomorphism, with the injectivity condition stated and marked as not established; restate avenues 1 and 4 accordingly. Corrected LaTeX in the snippet section.

### B2 -- BLOCKING. "The defect is exactly the boundary transport" is false.

**Location.** `payload_src_347_r1.tex` L57-58 and L64-69; `proposal-r1.md` L36-44 ("**New linking result**"), L177-194 (section 4), L358-361 (D3), L416-418 (Remaining-open-step item 1), L447 (avenue 1).

**Finding.** The payload asserts that the cut/momentum defect "is **exactly** the boundary transport", and that "Its first order in `epsilon` is the recorded boundary transport: ... the `epsilon`-coefficient of the pulled-back cut integral is `-Int_{dR} mu v_1 . n`".

**Reason -- three independent defects.**

1. **Type.** The defect density is `-n_k`: from `[M_chi,Pi_k] = i d_k chi` and `d_k chi -> -n_k delta_{dR}` it carries a **free index `k`** (a covector density on `dR`). The transport density `v_1 . n = theta_0^{alpha beta} b_alpha n_beta` is a **scalar**. Nothing in the payload contracts one into the other, and no metric or `theta_0` appears in the fourth paragraph at all.
2. **Value.** My `gk347_c_defect.py` R2e/R2f compute both on the unit circle: transport density `v_1 . n = -b_1 sin th + b_2 cos th`, defect density `-n_k = (-cos th, -sin th)`. `sp.solve` for simultaneous coincidence over both `k` returns `[]` -- **no real background profile makes them agree**.
3. **Order and object.** `[M_chi,Pi_k] = i d_k chi` carries **no `epsilon`**, so "Its first order in `epsilon`" is incoherent as written. And the object switches silently between paragraphs: the third paragraph's cut is the spectral projection `E_J(sigma_eps^{-1}(R))`, the fourth's is a **multiplication operator** `M_chi`, and the corpus's recorded transport (appH L3582-3586) is the `epsilon`-derivative of the cut **pairing** `d/depslangle phi, 1_{R_eps}psirangle|_0 = -Int_{dR}(theta_0 b . n) phibar psi dsigma`, with normal data `(theta_0 b . n)` and state bilinear `phibar psi`. Three different objects with three different data.

The claim is load-bearing: D3 turns it into a decision ("it is the mechanism by which the assembly closes onto 342/344"), Remaining-open-step item 1 uses it to demote the operator-algebra question to "a domain/core question rather than a new computation", and avenue 1 uses it ("C7 shows the only cross-relations are boundary").

**What IS true and I verified.** `d_k chi -> -n_k delta_{dR}` with the outward normal (my R2a/R2b/R2d; the pack's G3a'' with `step = (1+tanh(lam y_1))/2` and unit total flux for every `lam`); and the O(eps) pulled-back-cut-integral transport `-Int_{dR} mu v_1 . n` with `s_1 = v_1 = theta_0 b`, for **nonconstant** `v_1` in d=2 and d=3 by two independent routes (my R3; the pack's G3b/G3c/G3c'). These are two separate boundary-flux facts. They are not one fact.

**Required action.** Delete the identification. State the commutator identity and the transport as separate facts with their different normal data and different objects. Corrected LaTeX in the snippet section.

### B3 -- BLOCKING. The title and first sentence assert a construction the package does not perform and that contradicts three integrated statements.

**Location.** `payload_src_347_r1.tex` L1-5 (title and first sentence); `proposal-r1.md` L5-8 (Result), L200 ("This package **constructs** its generators and relations"), L263-268 ("Stale passages elsewhere: **none**").

**Finding.** "This paragraph assembles **the algebra of Definition~`\ref{def:rhoD}`** on a nonconstant background", under the title "The Presentation-A algebra on nonconstant backgrounds: assembly".

**Reason.**
1. `def:rhoD` (ch06 L175-190) is the **Diamond state and modular Hamiltonian**: `rho_D = Tr_{A_D'} rho`, `H_D = -ln rho_D`, `S_D`. It defines no algebra, and the payload constructs none of the three quantities. Its "state clause" is about `Q_X`, not `rho_D`.
2. The corpus already records the first-order construction **and its exact limits**: appH L3560-3562 "the Presentation-A algebra of Definition~`\ref{def:rhoD}` **is constructed** on nonconstant backgrounds **at first order** in the background gradient", with `h` and its selection "taken as inputs"; appH L3630 "They do not construct ... **orders beyond the first**"; appH L3697 the same; appH L4020-4021 "**The Presentation-A algebra of Definition~`\ref{def:rhoD}`, the momenta, the state and the centre are not extended beyond first order**". ch06 L162-164: "The slice, the momenta and the state on such backgrounds, and with them **the algebra, are not constructed**; constructing them is part of Problem~A."
3. The payload never cites L3560-3562, never says it is extending it, never inherits its stated inputs, and never proves that its `T_a`, `Pi_a`, `P_eps(R)`, `B^mu` **are** the 325 first-order lifted momenta and cut. appH L3591-3593 describes the lifted momenta as "the constant-block momenta pulled back to the graph with the explicit first-order tilt of the **normal-derivative data**"; the payload's `T_a` is the pullback of `d_a` along the graph embedding. That they coincide is plausible and I verified `T_a` is a coordinate frame, but the identification is **asserted, not shown**.
4. The payload's own L75-77 disclaims constructing "the algebra as an operator algebra on the matrix Hilbert-Schmidt space". The title therefore contradicts the paragraph's own caveats, and uses nearly the exact phrase that appH L4247 negates.

The proposal's "Stale passages elsewhere: none" is therefore wrong: the insertion creates a direct reading conflict with appH L3560-3562, L3630, L3697 and L4020-4021, and the proposal edits no existing sentence to reconcile it.

**Required action.** Either (a) prove the identification with the 325 objects and state explicitly that the paragraph extends appH L3560-3562 beyond first order -- which would require revising appH L4020-4021 and L3630, i.e. editing merged text, and would engage protocol 3(c); or (b) retitle and rewrite L3-5 to what the paragraph actually delivers. **(b) needs no new physics** and is the smallest correction; the snippet gives it. This is a research-direction choice, hence `RESEARCHER-DECISION`.

### M1 -- MAJOR. The centre clause is stated as "exact at every order" and omits the recorded density-sensitivity.

**Location.** `payload_src_347_r1.tex` L11-14, L31, L43-45; `proposal-r1.md` L18-25 (C5), L422-423 (Remaining-open-step item 3), L454-457 (avenue 3).

**Finding.** "The slice, **the centre** and the cut are exact at every order in `epsilon`" (L12-13) and "The centre clause is **exact**" (L31).

**Reason.** This is contradicted by the payload's own L77 ("they do not extend the electric centre beyond first order"), by the proposal's own Remaining-open-step item 3 ("Centre beyond first order. The `log rho_eps` mechanism (C5) is a lever but is **only carried to the computed order here**") and avenue 3, and by appH L4020-4021. Separately, the payload never says the bulk term is taken **against the graph density**, and never mentions the recorded alternative: appH L3904-3913 records that against the **cut Jacobian** density `J_eps = 1 - eps div v_1 + O(eps^2)` the bulk term is `i eps theta_0^{mu beta} partial_beta(div v_1) = (i eps/2) theta_0^{mu beta} partial_beta(theta_0 F)`, "which is generally nonzero", and concludes "The second-order Gauss-law centre therefore depends on which density the smearing uses". The payload also never uses the corpus's qualifier "Gauss-law" (appH L3688-3689: "This is the Gauss-law centre of the lifted algebra; it is not the electric centre of the connection sector on the bare noncommuting matrices"). Of all the findings this is the one most likely to be read by a later cycle as closing the centre.

The underlying computation is correct and I verified it: `B_1 = 0`, `B_2 = -(i/2) theta_0^{mu beta} d_beta|grad H_1|^2` against the graph density, with the **full** flux (my R2a/R2b), plus `B_3` (my R2d), which the pack never reaches because its G4 truncates `X_eps` to `theta_0` (m4).

**Required action.** Scope the clause to the bulk term against the graph density, add "Gauss-law", drop "exact at every order" for the centre, and carry the density-dependence sentence. Snippet in the corrected-snippet section.

### M2 -- MAJOR. "The background noncommutativity never reaches the cut" is false as written.

**Location.** `payload_src_347_r1.tex` L49-50; `proposal-r1.md` L28, L219 (C2, classified **established**), L127-130.

**Reason.** `sigma_eps` **is** the star-conjugated symbol: appH L3935 `sigma^mu = E^{-1} star X^mu star E` with `E = exp_star(i eps G)`, built by the star-conjugation series at appH L3943-3947, and appH L3956-3957 records that "on polynomial symbols each `s_n` is a finite polynomial that **retains all Moyal terms**". appH L4018: "They do not extend the cut of the bare noncommuting coordinates `X`". So the background noncommutativity reaches the cut through `sigma_eps` itself.

What the clause actually needs, and what is true: once `sigma_eps` is formed, the cut projections depend on it only through the set map `y |-> sigma_eps(y)`, so **no further star product enters the relations among them**. That is the exact content of appH L3573-3576.

**Required action.** One-clause rewrite (snippet below). C2's class stays "established" but its statement must change.

### m1 -- MINOR. The four-clause split mis-states the missing step's list.

Payload L11-12: "The clauses named in the missing step below separate into four statements." appH L4266-4267 names **slice, canonical momenta, state and centre**. The payload's four are slice, centre, **cut**, state. The named "canonical momenta" is folded into the slice clause without being named, and the cut is not among the named four. Proposal L78 ("`appH` L4264-4267 | names the four clauses: slice, canonical momenta, state, centre | supports") is correct, so the proposal knows the list and the payload does not reflect it. **Action:** state the correspondence explicitly.

### m2 -- MINOR. Notation list incomplete, and `T_a` / `Pi_a` collide with existing symbols in the same file.

Payload L5-11 ("Keep the notation of those paragraphs") lists `sigma_eps`, `Gamma_eps`, `rho_eps`, `X_eps`, `Q_X` but **not** `T_a`, `Pi_a`, `M_chi` or the symmetrisation shift, all introduced here. Tree-wide greps: `M_chi` 0 hits, "Boolean" 0 hits, "unit surface density" 0 hits in `chapters/`; but `T_a`/`T^a` are the `so(4,2)` generators at appH L9197, L10072 and L10327, and `Pi_a = omega_a - eps alpha_a zeta sin phi` (kernel momenta, Problem F) at appH L10253 -- **all in the same file** as the insertion. **Action:** rename (e.g. `\mathsf T_a`, `\mathsf Pi_a`) or add an explicit disambiguation clause, and add the four new symbols to the "keep the notation" list.

### m3 -- MINOR (proposal-internal). C9's coverage attribution is wrong.

Proposal L226 and L497-500 claim the O(eps) transport is "machine-checked ... for nonconstant `v_1` through the Gauss route (G3c')". Reading `verify_347_r1.py` L355-397: G3c and G3c' both use **constant** `p, q` (`Ginv1 = y_1 - eps*p`, `Ginv2 = y_2 - eps*q`); the nonconstant `v1nc = Matrix([p*y_1, q*y_2])` at L387-397 is used **only** for the "Jacobian is load-bearing" control, not for the transport identity. The claim itself is **true** -- my `gk347_c_defect.py` R3 supplies exactly it (nonconstant `v_1`, d=2 and d=3, explicit faces **and** Gauss) -- but the table must be corrected, since the standing point is that green checks are not coverage.

### m4 -- MINOR (record-only). The pack's G4 truncates the flux.

`verify_347_r1.py` L422-423 sets `Bx = -I*th0m*diff(lrho, tt)`, i.e. `X_eps -> theta_0`. So `B_3` and the flux correction are never reached. This is order-consistent for `B_1`/`B_2` (my R2f) and requires no action here, but any later package claiming `O(eps^3)` must not inherit this truncation. My R2d gives `B_3 = -i[theta_0^{mu beta} d_beta(grad H_1 . grad H_2) + theta_0^{alpha beta}(d_alpha v_1^mu)(1/2) d_beta|grad H_1|^2]`.

### m5 -- MINOR (record-only). The payload does not state the pairing for "symmetrisation".

Payload L35-36 calls `-(i/2) partial_beta log rho_eps` "the symmetrisation shift" without saying symmetrisation with respect to what. The corpus's convention is available and should be cited: appH L214 (`Int rho f star g = Int rho f g`), L220 (the rho-adjoint on `L^2(Omega, rho d^4x)`), L3904-3906 (the density-weighted formal adjoint). The proposal's section 3 (L163-165) carries an honest pairing disclaimer that the payload does not. **Action:** state the bilinear pairing `Int u v rho` in the payload, or rename the object to "`rho^{1/2}`-conjugation shift". For the record, the correct identity is `Pi_a^sym = rho^{-1/2}(-i d_a) rho^{1/2}` (hand-derived; the reverse direction differs by `i(d_a log rho)`, my H2b), and `Pi^sym` is Hermitian for the conjugated rho-weighted pairing -- but the payload makes **no** self-adjointness claim (L72-73), so there is no finding here beyond the missing statement of the pairing. My machine confirmations of the non-vacuous transverse directions were not obtained (see the script table); the hand derivation is the authority here.

### m6 -- MINOR (proposal-internal). "The caveat ... is a mis-description" is an unproven claim about existing text.

Proposal L147-153: "So the caveat is not a remainder to be bounded -- it is a **mis-description** of two objects that are each exact." The proposal edits no existing sentence (L234), so appH L3594-3595 stays as it is while the proposal declares it a mis-description. The payload's milder "is thereby accounted for" (L26-28) is fine. **Action:** drop the proposal-level "mis-description" or supply the identification proof it presupposes (see B3 item 3).

### m7 -- MINOR (proposal-internal, and a correction to my own first pass). "A new structural link, not a restatement" overstates.

Proposal L173-175. My R3c: `B^mu` and the shift are **both** linear in `d log rho_eps`, with ratio the constant `2 theta_0^{mu beta}` (since `X_eps^{mu beta} = theta_0^{mu beta} + O(eps)`). The link is a one-line proportionality between two objects both defined from `log rho_eps`. The payload's own phrasing ("carried by a single function", "governed by one computable function") is accurate; the proposal's "not a restatement" is not. **Action:** soften the proposal prose. Separately, my own first-pass assertion that `Pi_a^sym = U(-i d_a)U^{-1}` was **wrong**; the correct direction is `U^{-1}(-i d_a)U`, and `gk347_f_fast.py` F3 records the incorrect assertion. Recorded so the researcher does not inherit it.

### m8 -- MINOR (proposal-internal). The inclusion is mis-described in two places.

Payload L76 "the inclusion generated by the cut with the momenta" and proposal avenues 1/4 (L444-448, L458-460) mis-state the corpus's inclusion, which appH L4268-4270 generates from `K_0` (or `[Xhat,Phi]`) and identifies with `H_D` or `U_ent[I(A:B)]`. Proposal Remaining-open-step item 4 (L424-427) states it **correctly**. **Action:** align avenues 1 and 4 with item 4.

### m9 -- MINOR (record-only). Dispatch digest figure is stale.

`scratch/digest.md` is 35,851 B (sha1 `8e7dd754...`), not 35,418 B. `DIGEST CURRENT` and the digest's appH hash match the live bytes, so it is content-current; only the dispatch figure is off.

### m10 -- MINOR, PRE-EXISTING, NOT caused by 347. Tier drift between ch06 and appH on the first-order algebra.

Surfaced because the review protocol requires auditing tiers in existing prose inside the review scope. ch06 L162-164 asserts unconditionally "The slice, the momenta and the state on such backgrounds, and with them **the algebra, are not constructed**", and ch06 L165-170 describes the `sec:status-A` construction as "a different, selection-based first-order construction ... **not of the algebra**". appH L3560-3562 asserts the opposite for the same class: "the Presentation-A algebra of Definition~`\ref{def:rhoD}` **is constructed** on nonconstant backgrounds at first order in the background gradient". The accurate tier appears to be: constructed at first order, with `h` and its selection as inputs, and **not** beyond first order (appH L3630, L3697, L4020-4021). I have **not** resolved whether ch06's "such backgrounds" and appH L3558's class coincide exactly, so I flag this as a tier question for the author rather than a correction. It is directly relevant to B3: whichever way the researcher resolves B3, this ch06/appH pair should be re-anchored at the same time.

## Scope of what is established

**DERIVED and independently verified by me (safe to state, in the narrowed forms below).**

1. `T_a = d_a + (d_a Gamma_eps) d_s` annihilates `x^s - Gamma_eps`, commutes pairwise, and with `Pi_a = -iT_a` gives `[z^a,Pi_b] = i delta_ab` and `[Pi_a,Pi_b] = 0` at every order, for admissible slice-graph `Gamma_eps` (independent of `x^s`) -- plain lift and symmetrised lift, d=4 s=1 K=2, d=5 s=2 K=2, d=6 s=0 K=3, non-polynomial heights. **Conditional on the slice-graph hypothesis**, which appH L3568-3570 supports.
2. `[M_chi,Pi_k] = i d_k chi` exactly, for both lifts, with the density term cancelling because it is a multiplication; `d_k chi -> -n_k delta_{dR}` (unit surface density, outward normal), orientation load-bearing.
3. `s_1 = v_1 = theta_0 b` (matches appH L3954 verbatim).
4. The O(eps) boundary transport `-Int_{dR} mu v_1 . n` as the eps-coefficient of the pulled-back cut integral, for **nonconstant** `v_1`, in d=2 and d=3, by two independent routes; the induced Jacobian is load-bearing.
5. `log rho_eps = (eps^2/2)|grad H_1|^2 + eps^3 grad H_1 . grad H_2 + O(eps^4)` from the full `sqrt` form (matches appH L4104-4106).
6. `B_1 = 0` and `B_2 = -(i/2) theta_0^{mu beta} d_beta|grad H_1|^2` **against the graph density**, with the full flux (matches appH L4123-4124); the shift begins at `eps^2` with coefficient `-(i/4) d|grad H_1|^2`; `B_3` as above.
7. The bilinear formal-adjoint identity `u D(v) rho - D^dag(u) v rho = i div(u v X rho)` for div-free `X`, with `D^dag = -D - i X . grad log rho`; this is exactly appH L3904-3906, and the corpus convention is the rho-weighted one (appH L214, L220).
8. `R |-> P_eps(R)` is a **Boolean-algebra homomorphism** and a PVM, exactly at every order, for any tuple of functions `sigma_eps` and any commuting `J^Y` -- the hypotheses appH L3573-3577 and L3935 support.
9. `Pi_a^sym = rho^{-1/2}(-i d_a) rho^{1/2}` (hand-derived; the reverse direction differs by `i(d_a log rho)`).

**PROGRAMME-CONDITIONAL / still OPEN.**

10. **The Presentation-A algebra of `def:rhoD` is NOT constructed.** No operator algebra on the matrix Hilbert-Schmidt space, no multiplication/closure/involution/inclusion produced, no `rho_D`, no `H_D`, no `S_D`, no state with a converged kernel. Route-(b) sub-problem 1 remains **OPEN**. Problem A remains `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.` / `Completion: PROGRAMME CONDITIONAL.`
11. **Injectivity of `R |-> P_eps(R)` is not established** and fails for finite spectral support. Whether it holds for the corpus's `J^Y` and `sigma_eps` is open.
12. **The cut/momentum defect is NOT the boundary transport.** The relation between the two boundary fluxes is open; nothing in this package supplies it.
13. **The identification of `T_a`/`Pi_a`/`P_eps(R)` with the 325 first-order lifted momenta and cut is not established.**
14. **The centre beyond first order is open**, and the second-order Gauss-law centre remains density-dependent (appH L3911-3913).
15. **`Q_X` resolvent-series convergence is unresolved** (carried from 346).
16. **`ass:dictionary` is not derived**, and the identification sub-problem (appH L4268-4272) is not addressed.

**Class of the no-go / negative content.** The two negative results here (B1, B2) are **not** no-go theorems about a route class; they are corrections to two specific assertions. Their exact hypotheses: B1's non-injectivity holds for any `sigma_eps` and any `J^Y` whose spectral measure does not see `sigma_eps^{-1}(R) triangle sigma_eps(R')` for `R != R'` -- in particular for any Jordan tuple with finite spectral support. B2's non-coincidence of normal data holds for the unit-circle witness in d=2 and for general `b` by the index/scalar type mismatch; I did **not** prove it for all `d` and all `b`, only exhibited the type obstruction and solved it away in d=2.

**Relaxations that could still favour the infrared / full-GR derivation, ranked** (per the 2026-10-15 open-avenues directive; none of these is research I originate):

1. **Prove the identification of the payload's `T_a`, `Pi_a`, `P_eps(R)` with the 325 first-order lifted momenta and cut, and extend appH L3560-3562 to every order.** This is the single step that would convert the package from a consistency record into a derivation-grade advance on the named missing step, and it is gated on nothing unresolved. It would require revising appH L3630, L3697 and L4020-4021, and would engage protocol 3(c).
2. **Establish injectivity of `R |-> P_eps(R)` for the corpus's `J^Y` and `sigma_eps`**, or state the precise hypothesis under which it holds. This is what avenue 1 and item 4 need for the Boolean part of the inclusion, and it is a well-posed question with a clean answer in both directions.
3. **Supply the actual cut/momentum cross-relation.** The package shows the two algebras do not commute and identifies two boundary fluxes; what is missing is the operator identity relating them. This is the genuine content avenue 1 needs and it is currently unnamed.
4. **Resolve `Q_X` resolvent-series convergence** (independent of 1-3, can run in parallel; it is the only thing keeping the state clause formal).
5. **Centre beyond first order via the `log rho_eps` lever**, with the density-dependence of appH L3911-3913 settled rather than carried.
6. **The identification sub-problem** (appH L4268-4272), gated on 1.

Items 1-3 are the ones that could turn this line of work into a critical-path advance; 4-6 are the ones already on the ledger's list.

## Recommended disposition

**Do not integrate as submitted. Revise and resubmit as round 2 with B1, B2 and B3 closed.**

The mechanical package is excellent and I am not questioning it: every pin reproduces byte-exact, the verification pack re-runs to identical stdout, the generator's 22 guards and 13 controls fire, the splice arithmetic is right in both directions, and my independent out-of-repo compile certificate reproduces the persisted one byte-for-byte (`CERT PASS`, 0 overfull boxes above 2pt, all four probes present). The three vacuity traps the proposal reports are real and the paired non-vacuity assertions do fire; I found no fourth vacuous check among the 242, but I did find a **coverage gap** (B1: no check tests injectivity) and a **wrong coverage attribution** (m3: G3c' is constant-`v_1`).

The mathematics that survives is worth keeping. After the corrections the package is a genuine, if bounded, contribution: an every-order assembly of generators and relations on the slice one-particle space, with six identities I re-derived independently off the pack defaults, which narrows appH L4266-4267's sub-problem and reproduces three integrated records from first principles. That is a legitimate round-2 resubmission. What cannot be integrated is the framing: a title and first sentence claiming a construction that three integrated statements deny and the paragraph's own caveats disclaim, plus two "new" linking claims that are false.

`RESEARCHER-DECISION` is raised for B3 (route (a) prove-and-extend versus route (b) retitle), m2 (notation rename versus disambiguation), and whether any linking claim is retained after B2. No `LABEL-CHANGE-PROPOSED`: the proposal recommends no label change and I concur -- Problem A stays `OPEN` / `CRITICAL PATH for the matrix-derived label` / `PROGRAMME CONDITIONAL`, the critical-path list re-derived from ch17 `sec:ch17-done` is A, B, C, D1, E, F, G-derived, N with H, I, J optional, and no status, priority or completion classification is added, removed or changed. No `AUTHOR-DECISION` is required for the corrections themselves; if the researcher chooses B3 route (a), the resulting edit to appH L3630/L3697/L4020-4021 touches merged text and should be surfaced to the author at integration. Spacetime and the metric remain emergent throughout; nothing in this package makes them fundamental.

## Corrected snippet

All corrections below need **no new physics and no new assumptions**. Every extra hypothesis is marked explicitly. Line numbers refer to `payload_src_347_r1.tex`.

**B1 -- replace L53-55.**

```latex
exactly at every order, and the map \(R\mapsto P_\epsilon(R)\) is the pullback
of the constant-block projection-valued measure along \(\sigma_\epsilon\), hence
a homomorphism of Boolean algebras. It is injective, and therefore an
isomorphism onto its image, only if \(\sigma_\epsilon\) does not identify two
regions that differ on a set of positive spectral measure of \(J^Y\); that
condition is not established here, and it fails outright when the spectral
measure of \(J^Y\) is carried by a finite set.
```

**B2 -- replace L57-58 and L64-69.**

```latex
The cut and the momenta do not commute with each other, and the defect is a
boundary flux whose normal datum differs from that of the recorded transport.
For a cutoff \(\chi\) equal to one on the relabelled region,
```

and

```latex
boundary, with normal datum \(-n_k\) for \(n\) the outward normal. The recorded
first-order boundary transport is a different object with a different datum:
with \(s_1=v_1=\theta_0b\), the \(\epsilon\)-coefficient of the pulled-back cut
integral is \(-\int_{\partial R}\mu\,v_1\cdot n\), a scalar density, the
divergence-theorem form of the first-order boundary term, the induced Jacobian
being load-bearing as soon as \(v_1\) is nonconstant. The two normal data do not
coincide, so the defect is not the transport.
```

**B3 route (b) -- replace L1-5.**

```latex
\paragraph{Generators and relations of the Presentation-A slice algebra on
nonconstant backgrounds (formal continuation; bounded).}
This paragraph assembles generators and relations on the slice one-particle
space from the slice, transport and state data of the preceding paragraphs,
rather than supplying a further ingredient. It does not construct the
Presentation-A algebra of Definition~\ref{def:rhoD}: the operators below are new
objects on the slice one-particle space, and their identification with the
first-order lifted momenta and cut recorded above is not established here. Keep
the notation of those paragraphs:
```

and add to the L71-80 caveat list, after "nor the inclusion generated by the cut with the momenta;":

```latex
neither the reduced state nor the modular Hamiltonian of
Definition~\ref{def:rhoD};
```

**M1 -- replace L11-14 and L31, and insert after L43.**

```latex
The material the missing step below names -- slice, canonical momenta, state and
centre -- is presented in four statements, the slice and the momenta together
and the cut as an extra clause. The slice and the cut are exact at every order
in \(\epsilon\); the centre clause is an exact bulk-term identity against the
graph density but does not extend the centre beyond first order; the state
clause is the one that remains formal.
```

```latex
The centre clause is a bulk-term identity against the graph density and is
carried by a single function. Against the graph density \(\rho_\epsilon\) of the
slice one-particle space the bulk term of the density-weighted adjoint is
```

and after "and the momentum shift likewise begins at second order." (L43):

```latex
This is the Gauss-law side of the identification and it is density-sensitive:
against the cut Jacobian density the recorded bulk term is of order
\(\epsilon\) and generally nonzero, so the second-order Gauss-law centre depends
on which density the smearing uses.
```

**M2 -- replace L49-50.**

```latex
only through the set map \(y\mapsto\sigma_\epsilon(y)\), so that no further
star product enters the relations among the cut projections, the whole
noncommutativity being carried by \(\sigma_\epsilon\) itself. Hence
```

**m1** is folded into the M1 replacement of L11-14 above.

**m2 -- rename throughout**, `T_a` to `\mathsf{T}_a` and `\Pi_a` to `\mathsf{\Pi}_a` (the corpus already uses `T_a`/`T^a` for the `so(4,2)` generators at appH L9197, L10072, L10327 and `\Pi_a` for the kernel momenta at appH L10253), and add to the L5-11 list: "the slice tangent frame \(\mathsf{T}_a\), the lifted momenta \(\mathsf{\Pi}_a=-i\mathsf{T}_a\), the cutoff multiplier \(M_\chi\) and the symmetrisation shift \(-\tfrac{i}{2}\partial_\beta\log\rho_\epsilon\), which are new here".

**m5 -- replace L34-36** (states the pairing; no new physics, the convention is appH L214/L220/L3904-3906):

```latex
\(\mathrm{div}\,X_\epsilon^\mu=0\), and the momentum-side object controlled by
the same function is the symmetrisation shift
\(-\tfrac{i}{2}\partial_\beta\log\rho_\epsilon\), which is
\(\rho_\epsilon^{-1/2}(-i\partial_\beta)\rho_\epsilon^{1/2}\) and is symmetric
for the bilinear pairing \(\int u\,v\,\rho_\epsilon\) used above. Since
```

**Proposal-table corrections (no LaTeX).** C1: "a PVM and `R |-> P_eps(R)` a Boolean-algebra **homomorphism**; injective only under the stated spectral condition, which is not established" -- class **established (homomorphism) / open (injectivity)**. C2: "no **further star product** enters the relations among the cut projections; `sigma_eps` itself is the star-conjugated symbol" -- class **established**. C9: "established for constant `v_1` exactly (G3c) and for constant `v_1` through the Gauss route (G3c'); the nonconstant-`v_1` case is **not covered by the pack**" -- and note that the gatekeeper's `scratch/gk347/gk347_c_defect.py` R3 does cover it.
