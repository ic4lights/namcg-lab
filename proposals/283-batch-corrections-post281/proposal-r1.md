# Proposal 283-batch-corrections-post281, round 1

## Result

This is a batched correction package with 27 in-line replacements in 8 files, intended as integration ordinal 197. It adds no new mathematics. Every item is one of the following:
- a scoping clause;
- a wording correction already recorded in an accepted review;
- a hard-coded number turned into a `\ref`;
- a typography fix;
- a pointer sentence.

The items come from the routed list of `proposals/281-fund-gating-assumptions/review-r4.md` and the Findings of `proposals/282-a-nonconstant-jordan-cut/review-r1.md`. I re-verified every item against the live files (PRE pinned below). Several sub-sites were dropped as no longer needing text; reasons are given below.

No status, priority or completion label changes. Problems A and B stay OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Target and status

- **Sources.** 281 review-r4 "Routed list" (R4-D2 drift F2, P2-F2, P3-F3, P2-F4/P3-F4; m5; P5-F9; P5-F10; P5-F11; G1; G2) and 282 review-r1 "Findings" (four minor items).
- **Problem A** (appH L15-17): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label." Completion: PROGRAMME CONDITIONAL. The ch17 entry agrees.
- **Problem B** (appH L2277-2279): "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL."
- The ch17 completion criterion at full-GR / matrix-derived scope still requires A, B, C, D1, E, F, G-derived and N. None of these is touched.
- Classification of the package: corrections and scoping only. It is not DERIVED and adds no PROGRAMME-CONDITIONAL result.
- **Excluded (author-only), per dispatch:**
  - m4 / pass-1 F4: naming the electric centre and the modular identification as A sub-problems.
  - The R7 H and G qualifiers.
  - P3-F5, the repeated closers at appH (old) L5164-5250, L8103-8169, L8207-8284, L8427-8493. Removing closers touches status passages, so this is **deferred to the author**.

## Source reading

Digest + targeted reads. `make_digest.py --check` printed DIGEST CURRENT (dirty-chapters: yes, from the accepted integrations 195-196). I re-hashed every PRE directly; the pins are in the table below.

I read in full:
- **appH**
  - the 282 paragraph L2190-2264;
  - Problem B's Missing step and the stationarity / criterion / counted-family paragraphs L2300-2445;
  - the normalisation paragraph and the displaced-tip paragraph L2447-2560;
  - L3745-3790 (G1 site);
  - L4498-4508;
  - L4775-4810;
  - L5067-5080;
  - L5199-5201;
  - L8370-8374;
  - L8395-8405;
  - L8690-8695;
  - L1330-1336 (ghost operator, for the Laplacian naming);
  - the B and A ledger heads.
- **ch06**
  - L68-84 (`ass:EE`);
  - L128-165 (`def:rhoD` context and definition);
  - L326-372 (`def:allowed` and its Condition-4 gloss with the E03 sentence);
  - L496-520 (exercises).
- **Other chapters**
  - appG L1-12 and L40-52;
  - ch16 L210-218 and L272-278;
  - appE L222-229 and L286-294;
  - ch05 L165-184;
  - ch01 L330-346;
  - ch09 L393-400.
- **Attestations:** `scratch/gk281/scan-attestation-{1,2,3,5}-of-5.md`, for the finding texts and candidate wordings.

`label_index.py` was run for thm:mT, thm:Leff, ass:sqrt-mod, ch:hbev, ch:agenda, sec:status-A, def:allowed and ass:EE. Each is defined once. The aux numbers are thm:mT 7.3, thm:Leff 12.4, ass:sqrt-mod E.1, ch:hbev 12 and ch:agenda 17, so the `\ref`s print the same numbers as before.

**I did not do a full scan.** C01 edits a sentence in the `def:rhoD` context passage (rule 3(c)), and this ordinal owes the rule 3(a) gatekeeper full scan. I ask the gatekeeper to let its 3(a) scan cover the 3(c) requirement too (see Special instructions). No file was unreadable.

Line numbers below are live PRE line numbers, after ordinals 195-196. The 282 insertion shifted appH after L2190 by +75 lines relative to the 281 attestations.

## Research and reasoning

There is no new derivation. Each item was checked as follows.

- **Scoping clauses (F2, P2-F2, P3-F3, P2-F4/P3-F4; H05-H11).**
  - After Condition 4 of `def:allowed` ("with the action unchanged along the family"), quantifiers over all kernel deformations B, over displacements of the background, or over action or background deformations are not quantifiers over allowed variations.
  - The added clauses use the E15 wording already integrated at appH L4842 ("not restricted by Condition~4 of Definition~\ref{def:allowed}").
  - None of them asserts sufficiency. That the all-B conditions are sufficient for stationarity on the allowed class would need the allowed variations to be representable as such B, which is not shown. The clauses therefore state only the quantifier scope, which is literally true.
  - H09 states what an allowed-variation reading of the replica identity requires: a Euclidean source on the preparing half, which changes the state, not the action. This is the attestation's P3-F4 candidate, phrased as a requirement and not as an availability claim.
- **m5 (H04).** "is a codimension-one subspace" becomes "lies in the codimension-one subspace". Under ass:EE the allowed class lies in the kernel of Tr(δρ H) but is not shown to equal it (attestation 1, F1).
- **G1 (H12).**
  - The preceding sentence of the live text says the entropy of a Gaussian state depends on its covariance alone. So δS_D = 0 holds identically along fixed-covariance Gaussian families. This is an immediate restatement, not new mathematics.
  - Condition 4 plus the E03 reading (ch06 L364-366) contains no fixed-covariance clause, so covariance-changing vacuum-character-preserving families are not excluded.
  - Whether the neighbouring-background vacua are allowed is stated as not shown.
  - I wrote "the local vacuum character of the state", not "of ρ", because in this appH paragraph ρ denotes the density (√G = ρ²).
- **282 findings (H01-H03).**
  - H01 adds "with this θ₀".
  - H02 renames the operator: the matrix Laplacian with weights h is h·ad·ad = −Δ_K. This is the sign of the ghost operator Σ w_l[X_l,[X_l,·]] at L1334 and of □ = Σ[x^a,[x^a,·]] at L5108.
  - H03 corrects the causal clause. J' commutes because it is a function of the commuting J^Y. The affine identity explains why J^X − J' annihilates the affine images.
- **Pointers (C01, H13).** "Not constructed" is kept verbatim. Each site gets one clause: Section `sec:status-A` records a first-order construction through a Darboux tuple, under a selection taken as an input. This is exactly the scope accepted for 282 (C6-C8: first order; selection S_h is an input). No new label is needed, because the ch06 context already refers to `sec:status-B` by Section and `sec:status-A` is defined once. `\paragraph` is unnumbered here, so a paragraph label would print the section number anyway.
- **P5-F9 (G01, G02).** The hypothesis of Chapters 6-7 is δS_D = 0 (ass:EE). The fixed-algebra first law δS_D = δ⟨H_D⟩ is recorded as established (appH L2309; ch17). appG called the first law "the equilibrium condition".
- **P5-F10 (F01, F02, E01, E02, H14, H15).** Hard-coded numbers become `\ref`. The printed numbers are unchanged (aux verified).
- **P5-F11 (T01-T04).**
  - The ch05 punctuation moves inside the equation; the stray "." after `\end{equation}` and the ",." are gone.
  - In ch01 the duplicated `\paragraph{What you need.}` heading is removed. The `\paragraph{Prerequisites.}` heading and the body are kept.
  - In ch09 the tie is joined to `\ref`.
- **G2 (C02).** A one-sentence hint ("use a mixture of ρ with a one-particle state") is added. A mixture changes the particle content and does not preserve the local vacuum character, so ass:EE (with E03) is silent about it. The coherent first-order superposition the review warned about is not suggested.

Literature: none added or relied on.

## Claim classification

- H01-H03, H14, H15, F01, F02, E01, E02, T01-T04: wording, reference or typography corrections. **Established** (no claim content changes).
- H04 (m5): a correction from an overstatement to the established inclusion. **Established**.
- H05-H11: quantifier-scope statements. **Established**, by reading Condition 4 against the quantified classes. No sufficiency or necessity claim is made.
- H12 (G1):
  - "δS_D = 0 identically along fixed-covariance Gaussian families" is **established**, from the immediately preceding sentence.
  - "Definition does not exclude covariance-changing vacuum-character-preserving families" is **established**, by reading `def:allowed`.
  - "whether [neighbouring-background vacua] are allowed" is **unresolved**, and is stated as such.
- C01, H13: pointers to the accepted 282 result. That result is **conditional**: first order, with the selection as an **input**. "Not constructed" stays.
- G01, G02: a tier correction. The hypothesis is ass:EE, an **input / assumption**.
- C02: an exercise hint. **Established**, by the E03 reading.

## Proposed changes

PRE and POST hashes for every file:

| File | Items | PRE sha1 / bytes | POST sha1 / bytes |
|---|---|---|---|
| chapters/appH-microscopic-proofs.tex | 15 | 3597d10035291fa224c7d302a8c02e3ead17b95a / 1587347 | a2ac7dc14c68957cb0796ae5279fb193104b0123 / 1588816 |
| chapters/ch06-entanglement-equilibrium.tex | 2 | 57ec752020f5bde1850c6d49cc81eeec11dd7458 / 25292 | 3d8395ff8af3aad341ba999898b3d1e17124d284 / 25487 |
| chapters/appG-sector-entropy.tex | 2 | 07a9bae1eb30d1f83eb8db3922d1c7d090e55d6c / 3353 | 3b694007204a905e2ad10122616efbb58227b5da / 3307 |
| chapters/ch16-falsifiers.tex | 2 | b33a575f0930ab471d011042f56c497c670e3d9a / 16834 | 3872c5a04c377efcecaf4827157c93d734dc55b2 / 16862 |
| chapters/appE-rar-bridge.tex | 2 | ac5f76962a5ae3dd9f2743cc8d0c3afd92f1b8e5 / 14044 | 27fc388e6a124af2c46dcb9dff20585b19e73397 / 14068 |
| chapters/ch05-lorentz-decomposition.tex | 2 | eec2510729985aae7fc48614a434c466c6b485a9 / 16243 | fe6b354dd19eb270fe4b9bc2bb35c2b9fed3a9c9 / 16242 |
| chapters/ch01-geometrogenesis.tex | 1 | 63b868f62589f9e3aa18c438d51494df3dc0074c / 17296 | cc1093c3ea7ff48ce04c8192648f042d2d759d22 / 17268 |
| chapters/ch09-ultraviolet.tex | 1 | 52edd2741aa7deaf610976b215966197660c94c0 / 16556 | 01187f157a6beb002ffd6e73dadd7c80d3ccbc2b / 16555 |

`bib/` is unchanged.

**Authoritative OLD/NEW bytes:** `proposals/283-batch-corrections-post281/items_src_r1.tex` (LF; the generator converts it to CRLF). Each OLD occurs exactly once in its PRE (asserted). All text outside the quoted OLD stays. The items are reproduced verbatim below. Line numbers are live PRE.

| ID | Site (PRE line) | OLD (verbatim) | NEW (verbatim) | Source finding | Rationale |
|---|---|---|---|---|---|
| H01 | appH L2210 | `and, on Darboux tuples \(Y\) with \(Y-X\) Hilbert--Schmidt, put` | `and, on Darboux tuples \(Y\) with this \(\theta_0\) and \(Y-X\) Hilbert--Schmidt, put` | 282 r1 minor "θ₀ left implicit" | makes θ₀ explicit |
| H02 | appH L2239 | `where \(\Delta_K=-h_{\mu\nu}\mathrm{ad}^x_\mu\mathrm{ad}^x_\nu\) is the matrix Laplacian of \(x\).` | `where \(-\Delta_K=h_{\mu\nu}\mathrm{ad}^x_\mu\mathrm{ad}^x_\nu\) is the matrix Laplacian of \(x\) with weights \(h\).` | 282 r1 minor "Laplacian sign" | the name now matches the sign of the L1334 ghost operator |
| H03 | appH L2250 | `Since \(\tfrac12(\sigma\star f+f\star\sigma)=\sigma f\) for affine \(f\), the operators \(J'_\mu=\sigma^\mu(J^Y)\) commute, \(J^X_\mu-J'_\mu\) annihilates the images of the affine functions, and for` | `The operators \(J'_\mu=\sigma^\mu(J^Y)\) commute, being functions of the commuting \(J^Y_\mu\); since \(\tfrac12(\sigma\star f+f\star\sigma)=\sigma f\) for affine \(f\), \(J^X_\mu-J'_\mu\) annihilates the images of the affine functions, and for` | 282 r1 minor "causal clause" | the reviewer's smallest fix, plus the stated reason |
| H04 | appH L2325 | `the allowed class is then a codimension-one subspace of dimension` | `the allowed class then lies in the codimension-one subspace of dimension` | 281 m5 / att.1 F1 | inclusion, not equality |
| H05 | appH L2346 | `the statement for all \(B\) is the scalar-ness of \(Y\).` | `the statement for all \(B\), which are not restricted by Condition~4 of`⏎`Definition~\ref{def:allowed}, is the scalar-ness of \(Y\).` | 281 F2 (R4-D2) | E15-style scope of the all-B criterion |
| H06 | appH L2351-2352 | `The deformation representing the block in the replica action is nonempty and`⏎`counted.` | `The deformation representing the block in the replica action is nonempty and`⏎`counted, as a deformation of the replica action not restricted by Condition~4`⏎`of Definition~\ref{def:allowed}.` | 281 F2 (R4-D2) | scope of the counted family |
| H07 | appH L2490 | `the response vanish on any of these deformation classes, and` | `the response vanish on any of these deformation classes, which Condition~4 of Definition~\ref{def:allowed} does not restrict, and` | 281 P2-F2 (R4-D2) | the attestation's suggested site and wording |
| H08 | appH L4504 | `that non-conformal tensor-block variations require a specified source deformation, the map and` | `that non-conformal tensor-block variations require a specified source deformation (a source`⏎`on the preparing half of the replica geometry, or a background deformation), the map and` | 281 P2-F4 | replica source on the preparing half |
| H09 | appH L4803-4804 | `requires a specified source or background deformation representing that`⏎`block in the replica action, together with the map from the auxiliary` | `requires a specified source or background deformation representing that`⏎`block in the replica action (for an allowed variation in the sense of`⏎`Condition~4 of Definition~\ref{def:allowed}, a source on the preparing half`⏎`of the replica geometry, which changes the state and not the action),`⏎`together with the map from the auxiliary` | 281 P3-F4 | states the requirement, not its availability |
| H10 | appH L5078 | `which is nonzero for a generic block deformation \(B\) and vanishes only` | `which is nonzero for a generic block deformation \(B\), a deformation of the action not restricted by Condition~4 of Definition~\ref{def:allowed}, and vanishes only` | 281 P3-F3 (old L4992-5016) | scope of the SD-paragraph B |
| H11 | appH L5200 | `so that \(\Theta\) is a Poisson bivector for every \(\varepsilon\), and take` | `so that \(\Theta\) is a Poisson bivector for every \(\varepsilon\) (a deformation of the background, not restricted by Condition~4 of Definition~\ref{def:allowed}, as are the background directions of the paragraphs below), and take` | 281 P3-F3 ("L5095 head") | one head sentence covering the Θ-background direction series |
| H12 | appH L3771 | `changes; a balancing contribution requires a change of the covariance.` | same, followed by:⏎`At Gaussian order`⏎`\(\delta S_D=0\) therefore holds identically along every family of Gaussian states at fixed`⏎`covariance, which carries no stationarity information, and Definition~\ref{def:allowed} does`⏎`not exclude families that change the covariance and preserve the local vacuum character of the`⏎`state; the vacua of neighbouring backgrounds of the first candidate change the covariance, and`⏎`whether they are allowed is not shown here.` | 281 G1 | guard sentence in Problem B's ledger |
| H13 | appH L8400-8401 | `without Assumption~\ref{ass:dictionary}; on nonconstant backgrounds it is not`⏎`constructed), and for quadratic fluctuations` | `without Assumption~\ref{ass:dictionary}; on nonconstant backgrounds it is not`⏎`constructed, and a first-order construction through a Darboux tuple, under a`⏎`selection taken as an input, is recorded in Section~\ref{sec:status-A}), and`⏎`for quadratic fluctuations` | 282 r1 follow-up | pointer; "not constructed" kept |
| H14 | appH L8372 | `The boundary functional of Chapter~12 regulates` | `The boundary functional of Chapter~\ref{ch:hbev} regulates` | 281 P5-F10 | `\ref` |
| H15 | appH L8693 | ``\(g_s=c_\star\kappa_{\mathrm{IR}}\) in Chapter~17 before claiming`` | ``\(g_s=c_\star\kappa_{\mathrm{IR}}\) in Chapter~\ref{ch:agenda} before claiming`` | 281 P5-F10 | `\ref` |
| C01 | ch06 L145 | `constructed; constructing it is part of Problem~A. Identifying the` | `constructed; constructing it is part of Problem~A, and`⏎`Section~\ref{sec:status-A} records a first-order construction through`⏎`a Darboux tuple under a selection taken as an input. Identifying the` | 282 r1 follow-up | pointer in the `def:rhoD` context (3(c)) |
| C02 | ch06 L518 | `    Assumption~\ref{ass:EE} is silent about it.` | `    Assumption~\ref{ass:EE} is silent about it. (Hint: use a mixture`⏎`    of \(\rho\) with a one-particle state.)` | 281 G2 | optional hint |
| G01 | appG L6 | `equilibrium condition \(\delta S_D=\delta\langle H_D\rangle\) and does` | `equilibrium condition \(\delta S_D=0\) and does` | 281 P5-F9 | tier: the hypothesis is ass:EE |
| G02 | appG L46-47 | `  \item The equilibrium condition`⏎`        \(\delta S_D=\delta\langle H_D\rangle\) under fixed volume.` | `  \item The equilibrium condition`⏎`        \(\delta S_D=0\) under fixed volume.` | 281 P5-F9 | same |
| F01 | ch16 L215 | `        Neither outcome touches Theorems~7.3--12.4.` | `        Neither outcome touches Theorems~\ref{thm:mT}--\ref{thm:Leff}.` | 281 P5-F10 | `\ref` (as at ch16 L190) |
| F02 | ch16 L276 | `Theorem~7.3, and the external field is not a substitute for the` | `Theorem~\ref{thm:mT}, and the external field is not a substitute for the` | 281 P5-F10 | `\ref` |
| E01 | appE L227 | `\(\nu_{\sqrt{}}(g_{\mathrm{gal}})\approx 1.35\), not Theorem~7.3.` | `\(\nu_{\sqrt{}}(g_{\mathrm{gal}})\approx 1.35\), not Theorem~\ref{thm:mT}.` | 281 P5-F10 | `\ref` |
| E02 | appE L292-293 | `Assumption~E.1.`⏎`Until the last is a lemma,` | `Assumption~\ref{ass:sqrt-mod}.`⏎`Until the last is a lemma,` | 281 P5-F10 | `\ref` |
| T01 | ch05 L173-174 | `  \{\gamma^\mu,\gamma^\nu\}=2\eta^{\mu\nu}`⏎`\end{equation}.` | `  \{\gamma^\mu,\gamma^\nu\}=2\eta^{\mu\nu}.`⏎`\end{equation}` | 281 P5-F11 | stray "." |
| T02 | ch05 L180-181 | `   +\omega_{\mu\nu},`⏎`\end{equation}.` | `   +\omega_{\mu\nu}.`⏎`\end{equation}` | 281 P5-F11 | stray ",." |
| T03 | ch01 L339-340 | `\paragraph{Prerequisites.}`⏎`\paragraph{What you need.}` | `\paragraph{Prerequisites.}` | 281 P5-F11 | duplicated heading |
| T04 | ch09 L397-398 | `diagonal connection's dynamics or torsion. Definition~`⏎`\ref{def:vierbein} is not used to construct it (Problem~C).` | `diagonal connection's dynamics or torsion. Definition~\ref{def:vierbein}`⏎`is not used to construct it (Problem~C).` | 281 P5-F11 | tie followed by a newline |

(⏎ marks a CRLF line break in the payload.)

**Item count per file:** appH 15; ch06 2; appG 2; ch16 2; appE 2; ch05 2; ch01 1; ch09 1. Total 27.

**No new labels, citations or bib entries.** `\ref` targets used in NEW text, each defined exactly once: ass:EE, ass:dictionary, ass:sqrt-mod, ch:agenda, ch:hbev, def:allowed, def:vierbein, sec:status-A, thm:Leff, thm:mT.

**Dropped or not-texted sub-sites (re-verified live):**
- **F2, L2311 paragraph title "an exact criterion".** Left as is. The criterion is exact for the stated all-B quantifier, and H05/H06 scope it. Editing the title would touch a heading carrying "(conditional; not closure)".
- **P2-F2, old L2397-2416 → live L2472-2491.** The "shape fork" in the "Three limits" paragraph (L2433-2445) does not resolve the fork and needs no text. The resolution sentence at L2488-2491 is covered by H07. The two sites are combined into one clause.
- **P2-F2, old L2442-2444 → live L2517-2519.** These are the "for every traceless symmetric B" conditions of the normalised class. They lie in the paragraph whose conclusion H07 scopes ("these deformation classes" refers back to them), so they are covered by H07.
- **P2-F2, old L2474 → live L2549.** Dropped. "It vanishes for every such u iff δX lies in the kernel of the Hessian" quantifies over tip displacements u at a fixed δX. The equivalence holds pointwise in δX, allowed or not, so no scope clause is needed. The Condition-4-like δJ = 0 shell is already treated separately at L2551-2553.
- **P3-F3, old L5012-5016 → live L5087-5091.** The change-of-variables decomposition in the Gaussian conical-contact class concerns the same block deformation B that H10 scopes. It refers back to "the formula of that paragraph", so no separate clause is needed.
- **P5-F10, appH L5638 "(Chapter~17)".** This is another hard-coded chapter number of the same kind. It is not in the routed list, so it was left alone. It can be swept later with the many other plain "Chapter~N" mentions, for example ch16 L38 and L124 and appE L32-33.

## Verification scripts

Folder: `proposals/283-batch-corrections-post281/`
- `items_src_r1.tex` (sha1 8fe814b7758e320549d3d0da54136c678dd4982b): the authoritative OLD/NEW, LF.
- `make_payload_r1.py` (sha1 1bece10fc8fa090f323ed017a595f2eb2514bca4). It does the following:
  - pins the 8 PREs and parses the 27 items;
  - asserts that each OLD occurs exactly once in PRE and applies `pk.replace_once`;
  - runs `pk.check_payload` on the concatenated CRLF NEW text, with every positive control;
  - runs backslash-survival with a control;
  - runs a status-vocabulary guard (no label word introduced) with a control;
  - runs a ref-defined-once guard with a control;
  - asserts no bare LF and no BOM in each POST;
  - writes `*-spliced-r1.tex` into this folder only.
  - Output: `make_payload_r1.out`.
- `post_check_r1.py` (sha1 a2a0b52d595e96b7d77b368de95adbf7871a65b4): an independent check. For each file it confirms:
  - each NEW occurs exactly once in POST, and each OLD occurs only inside its NEW;
  - reversing all NEW→OLD on POST gives the PRE byte for byte;
  - the difflib hunk count is at most the item count;
  - the expected POST sha1 and bytes;
  - there is no bare LF or BOM.

  A positive control (one byte injected outside every item) must fail the reverse check. `--live` mode is for the integrator after integration. Output: `post_check_r1.out`.
- `cert-r1.log`: the out-of-repo compile certificate.

**Reproduction pack** (run from the repo root; each run takes well under 10 min):

1. `python proposals/283-batch-corrections-post281/make_payload_r1.py`
   - Expected:
     - `items parsed: 27`;
     - `payload guards: CLEAN`;
     - 20 `CTRL-FIRED` kit lines (bom, bare-lf, bare-cr, control-byte, double-blank, trailing-ws, label:no-such-label-kit, display-balance, inline-balance, brace-balance, long-inline, non-ascii, closure-claim, process-language, cite:NoSuchKeyKit1999, new-label, escape-tail, inline-split, double-backslash-cmd, orphan-name);
     - `backslash-survival: CLEAN` and `CTRL-FIRED backslash-survival`;
     - `status-vocabulary: CLEAN` and `CTRL-FIRED status-vocabulary`;
     - `ref targets defined once: [...] CLEAN` and `CTRL-FIRED ref-defined-once`;
     - the PRE/POST lines of the table above.
   - The appH line reads `PRE 3597d100... 1587347  POST a2ac7dc14c68957cb0796ae5279fb193104b0123 1588816 (delta +1469)`.
2. `python proposals/283-batch-corrections-post281/post_check_r1.py`
   - Expected: 8 lines ending `OK`, then `CTRL-FIRED reverse-to-PRE` and `POST CHECK PASS`.
3. Compile certificate (scratch outside the repo):
   ```
   python scripts/payload_kit.py cert <scratch> chapters/appH-microscopic-proofs.tex=P/appH-microscopic-proofs-spliced-r1.tex chapters/ch06-entanglement-equilibrium.tex=P/ch06-entanglement-equilibrium-spliced-r1.tex chapters/appG-sector-entropy.tex=P/appG-sector-entropy-spliced-r1.tex chapters/ch16-falsifiers.tex=P/ch16-falsifiers-spliced-r1.tex chapters/appE-rar-bridge.tex=P/appE-rar-bridge-spliced-r1.tex chapters/ch05-lorentz-decomposition.tex=P/ch05-lorentz-decomposition-spliced-r1.tex chapters/ch01-geometrogenesis.tex=P/ch01-geometrogenesis-spliced-r1.tex chapters/ch09-ultraviolet.tex=P/ch09-ultraviolet-spliced-r1.tex --probe "matrix Laplacian of x with weights h" --probe "Hint: use a mixture"
   ```
   (P = proposals/283-batch-corrections-post281.) Result obtained:
   ```
   sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
   undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
   bibtex Warning--: 0
   Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
   Output written: 647 pages, 4547761 bytes
   probe 'matrix Laplacian of x with weights h': 1
   probe 'Hint: use a mixture': 1
   throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines
   control (trailing space injected): git diff --check rc=2 -> FIRED
   scratch trees removed: True
   CERT PASS
   ```

The pages stay at 647. Right margin: 0 Overfull boxes of any size. No inline formula is longer than the kit's 90-byte limit.

## Decisions Taken

- **D1. Scoping without a sufficiency claim.** The dispatch asked for E15-style "sufficient, not necessary" scoping. I used only the E15 quantifier wording ("not restricted by Condition~4 ..."). The reason: "sufficient" would assert that every allowed variation is represented by some B or δX, which is not shown. A scope clause is the smallest accurate text. Rejected alternative: "sufficient, not necessary" wording at each site, which would be an unshown claim.
- **D2. Fewer sites than listed.** One clause per paragraph-level conclusion (H05, H06, H07, H10, H11) instead of one per quantifier occurrence. Sub-sites that are pointwise statements or back-references were dropped, with reasons above. Rejected alternative: a global sentence next to the B ledger status block, which is a status-adjacent edit (281 R4-D2 reason).
- **D3. No new label for the 282 paragraph.** The pointers use `Section~\ref{sec:status-A}` plus a description. This is because `\paragraph` is unnumbered and a paragraph label would print the section number, and the ch06 passage already points to `sec:status-B` this way.
- **D4. ρ → "the state" in H12.** This avoids a clash with the density ρ of that appH paragraph.
- **D5. ch01 heading.** Kept `\paragraph{Prerequisites.}` and removed `\paragraph{What you need.}`. Either is accurate; this keeps the first heading.

## Milestone assessment

Routine. None of M1-M5 applies: no definition, assumption or status changes. C01 is a pointer clause in a definition-context passage and leaves `def:rhoD` itself unchanged.

## Status-label recommendation

None.
- The current critical-path set from ch17 and the ledger is A, B, C, D1, E, F, G-derived and N, all OPEN / PROGRAMME CONDITIONAL.
- H, I and J are optional.
- No label is affected.

## Author decision needed

None for this package. Deferred to the author, as dispatched:
- P3-F5 (repeated closers; a status-passage edit);
- m4 / pass-1 F4 (naming A sub-problems);
- the R7 H and G qualifiers.

## Remaining open step

There is nothing to close here. The substantive open steps are unchanged:
- **B:** δS_D along covariance-changing vacuum-character-preserving families. The H12 guard now points at it.
- **A:** derive the selection S_h, for example as the Faddeev-Popov background-gauge slice. This is the 282 gatekeeper's rank 1.

Mechanical leftovers:
- appH L5638 "(Chapter~17)" and the other plain "Chapter~N" mentions;
- P3-F5;
- the stale ordinal back-references at appH (old) L8439-8493, which the 281 review marked informational.

## Special instructions for the gatekeeper

- This ordinal owes the rule 3(a) full scan. C01 (`def:rhoD` context) also triggers 3(c). **I did not do a full scan**; my reading was digest + targeted reads. Please let the 3(a) scan cover both requirements.
- Check that no NEW text claims sufficiency of the all-B / all-δX / action-deformation criteria, or availability of a state-preparing source. These must stay scope statements only.
- Check that C01 and H13 keep "not constructed" verbatim and state only first order with the selection as an input. They must not say "constructed" without that qualifier.
- In H12, confirm that "identically" follows from the preceding sentence of the live text (Gaussian entropy depends on the covariance alone). Also confirm that "whether they are allowed is not shown here" is retained.
- H02: confirm the sign. On symbols ad^x_μ = iθ₀^{μα}∂_α, so h·ad·ad = −K^{αβ}∂_α∂_β = −Δ_K. This is consistent with the L1334 ghost operator.
- Re-run the three commands of the reproduction pack. Off-default: run `post_check_r1.py` after editing one byte of any spliced copy; it must FAIL.
