# Proposal 283-batch-corrections-post281, round 2

## Result

Round 2 of the batched correction package for integration ordinal 197. It is round 1 plus the findings of the
gatekeeper's literal five-pass full scan (`scratch/gk283/scan-attestation-{1..5}-of-5.md`). I read all five
attestations in full.

- **Size.** 52 in-line replacements in 10 files. Round 1 had 27 in 8 files.
- **No new mathematics.** Every item is one of the following:
  - a scoping clause;
  - a tier correction (an overstatement narrowed to what is established);
  - a wrong reason or wrong label replaced by the correct one;
  - a hard-coded number turned into a `\ref`;
  - typography;
  - process words removed;
  - a pointer sentence that names its object.
- **Labels.** No status, priority or completion label is added, removed or changed. A per-item guard with three
  positive controls proves this mechanically.
- **The three required fixes:**
  - C01 (ch06) uses the P5-F1 text, with one gloss altered (see Decisions D6).
  - H13 (appH) uses the P4-F1 text verbatim.
  - H12 (the G1 guard in appH) uses the P2-F1 text verbatim. It is scoped to a fixed region and a fixed algebra.
- **Recommended fixes.** All are included as given, with one alteration: in P5-F2 I declined the word
  "linearized". See D7.

## Target and status

The target, the sources and the status are as in round 1, plus the scan findings P1-F4, P1-F5, P2-F1–F3,
P3-F1–F4, P3-F6, P4-F1–F5 and P5-F1–F6 (the ch16 L268 part only).

Status heads, as recorded in the scan attestations and re-read by me where the package touches them:

| Problem | Ledger head | ch17 |
|---|---|---|
| A | appH L16-17: OPEN; CRITICAL PATH for the matrix-derived label; PROGRAMME CONDITIONAL | L388 |
| B | appH L2278-2279: OPEN; CRITICAL PATH; PROGRAMME CONDITIONAL | L123 |
| C | L5532 | L150 |
| D | L5768 | L340 |
| E | L6816 | L405 |
| F | L7069 | L414 |
| G | L8367: mechanism CLOSED CONDITIONALLY, derivation OPEN | L485 |
| N | L9015 | L508 |

The ch17 completion criterion is unchanged. It requires A, B, C, D1, E, F, G-derived and N. H, I and J are
optional. No item touches a status line. Items in status-adjacent passages:
- H24 (C ledger body);
- H28 and H29 (D ledger body).

Each of these three is a `\ref` or a tie change only, and none touches a label sentence.

Classification of the package: corrections and scoping only. It is not DERIVED and it adds no PROGRAMME-CONDITIONAL
result.

## Source reading

**Full scan: satisfied by the gatekeeper's literal 5-pass scan** of all 31 manifest files (rule 3(a), which also
covers 3(c) for C01 and W01). I did not re-scan.

On top of that scan, I made targeted reads of every new site in the live PRE:
- **appH:**
  - L1709-1728;
  - L2190-2211 (the Darboux-tuple definition);
  - L3764-3772;
  - L4415-4422;
  - L4500-4507;
  - L4682-4700;
  - L5620-5640, L5649-5652, L5679-5682 and L5772-5781;
  - L7846-7866 (four-coordinate and leaf-dimension statements);
  - L8359, L8396-8403, L8524, L9233 and L9236 (long lines read by phrase extraction);
  - the `\section` map (sec:status-F spans L7065-8362).
- **ch03:** L85-95 (`ass:aux-metric`).
- **ch06:** L28-56 (Claim 1, `sec:ch6-role`), L138-150 and L288-300.
- **ch09:** L139-146, L274-282 and L383-392.
- **ch12:** L380-402.
- **ch17:** L108-114 and the `\section` map (`sec:ch17-bearing` spans L111-381; the β formula is at L280-300); also
  L758-766.
- **ch02:** L450-459.
- **ch16:** L265-270.
- **appG:** L50-60.

**Manifest.** I re-hashed all 31 entries of `scratch/gk283/manifest-sha1.txt` (sha1 and bytes) before building:
31/31 match. I did not abort.

## Research and reasoning

There is no new derivation. Each new or changed item was checked as follows.

- **C01 / H13 (P5-F1 / P4-F1).**
  - The 282 paragraph (appH L2190-2263) constructs, to first order, a commuting dressing
    J'_μ = σ^μ(J^Y) of the Jordan operators and its joint projections. It does this for coordinate matrices
    whose commutators differ from iθ₀ by a Hilbert–Schmidt operator, through Darboux tuples Y with Y − X
    Hilbert–Schmidt, with h and S_h as inputs.
  - It does not construct the algebra: not the momenta, the state, the centre or gauge invariance (scope
    sentence L2263).
  - The J^X themselves do not commute on nonconstant backgrounds (L2255).
  - Both pointers now name exactly that object and that class, and say "not of the algebra".
  - "Not constructed" is kept verbatim at both sites.
- **H12 (P2-F1).**
  - The preceding live sentence says a mean shift at fixed covariance leaves S_D unchanged "for every region".
    That is a fixed-region statement.
  - Under Condition 4, an allowed δΦ moves the diamond, and the δS_D of the first law then includes the area term
    (appH L4745-4751).
  - The guard therefore now reads "S_D of a fixed region ... does not change" and "on a fixed algebra such families
    carry no stationarity information".
  - The remainder (no fixed-covariance clause in `def:allowed`; neighbouring-background vacua change the covariance;
    "not shown") is unchanged from round 1.
- **H08 / H09 (P2-F2 + P3-F1).**
  - "A source in the Euclidean preparation of the state" replaces "the preparing half of the replica geometry".
    The bra and ket are prepared by H₋ and H₊, and the n-sheeted cover has 2n halves.
  - "Not the dynamics" replaces "not the action". This removes the clash with "in the replica action" and with
    ch06 L356-357 (a source is "added to the action").
  - H08 now says "source or background deformation", matching L4803.
  - Both are requirements. Neither says such a source is available.
- **H19 (P3-F2).**
  - In the doubling-gluing paragraph the fermion monodromy is the premise of the fermion replica gluing paragraph
    (L4861 and L4921; L5501 records two gluings).
  - The only forcing statement is L5127, scoped to the replica built from the matrix algebra.
  - The paragraph title "fermion replica gluing" exists (L4860), and the phrase "paragraph on fermion replica
    gluing" is already used eight times in appH.
- **H20-H22 (P2-F3).** L4743 calls the pair sum "a numerically-resolved input". The three edits align L4685, L4687
  and L4698 with that tier.
- **H23 and H26-H27 (P3-F6).** `\ref` → `\eqref` at three Equation sites, matching manuscript usage.
- **H24, H25, H28 (P3-F3).**
  - "Chapter~3" → `\ref{ch:matrix-action}`.
  - "Chapter~10" → `\ref{ch:lorentz-locking}`.
  - "(Chapter~17)" → `(Section~\ref{sec:ch17-bearing})`. This is the more precise of the two options given. I
    verified that the "Scalar exchange in the pure-trace truncation" β formula is inside that section: the section
    runs L111-381 and the formula is at L280-300.
  - The printed numbers are unchanged for the chapter refs.
- **H29 (P3-F4).** The tie is joined to `\ref{prop:B-torsion-free}`. The words are unchanged.
- **H30-H33 (P4-F4 / P4-F5).** Process words removed: "retire", "now ... rather than", "previously", "shipped".
  Numbers and claims are unchanged.
- **H34 (P4-F3).** g⁽⁰⁾ = η is the scaffold of `ass:aux-metric` (ch03 L87-94). `ass:lorentzian` supplies only the
  signature, as L9236 itself states.
- **H35 (P4-F2).**
  - The cited reason was wrong. The conjugate-coordinate class (L7866) is where K ∝ η^{-1} can hold.
  - The non-proportionality for four coordinates comes from two statements, both inside `sec:status-F`:
    - the D = 4 case of the "Metric seen by the operators" argument (L7846: x = y, g = η, N² = −c impossible);
    - the "Matrices as base coordinates" case of the leaf-dimension paragraph (L7861-7864).
- **H16-H18 (P1-F4 / P1-F5).**
  - Upright `\mathrm n` → italic n, matching the exponent.
  - The crosswise pairing in the L1716 disclaimer is now pairwise, as in its siblings.
  - H18 carries the unique prefix "treat a regulated trace or symbols of higher degree," because its bare NEW
    occurs 15 times in PRE, in the sibling disclaimers. Without the prefix the NEW would not be unique in POST.
- **G03 (P5-F2).** Jacobson's theorem holds for conformal matter at first order and is a conjecture otherwise
  (ch06 L51-53, L290-299; `sec:ch6-role`). See D7 for the word declined.
- **W01 (P5-F3).** ch06 states δS_D = 0 as `ass:EE`; its derivation is Problem B (`sec:status-B`).
- **K01 (P5-F4).** The derivation in question is "the conditional infrared Einstein equation" (ch12 L380). ch17
  L762 denies completion.
- **T05 (P5-F5).**
  - The verbatim text is rewrapped only.
  - `ass:EFT-a2` (ch09 L141) and `ass:ECG` (ch09 L278) are the higher-curvature assumptions of that chapter.
- **F03 (P5-F6).** "Appendix~D" → `Appendix~\ref{app:empirical}`. appD is included in order, so the printed letter
  is unchanged.

Literature: none added or relied on.

## Claim classification

- Unchanged round-1 items: as classified in round 1.
- **C01, H13:** pointers to the accepted 282 result.
  - That result is **conditional**: first order, within the Hilbert–Schmidt class, with the selection as an
    **input**.
  - "Not constructed" (the algebra on nonconstant backgrounds) remains **unresolved**, and is stated so.
- **H12:**
  - "S_D of a fixed region is unchanged along fixed-covariance Gaussian families": **established** (preceding
    sentence).
  - "On a fixed algebra they carry no stationarity information": **established**.
  - Whether the neighbouring-background vacua are allowed: **unresolved**, and stated so.
- **H08, H09:** requirement statements. **Established** by reading Condition 4. No availability claim.
- **H19:** the monodromy is a **premise** (input) in that paragraph. Forcing is **established** only in the matrix
  replica (L5127).
- **H20-H22:** the pair-sum density statement is a **numerically resolved input**, not a proof.
- **H34, H35:** corrections of a label and of a cited reason. The non-proportionality is **established** in
  `sec:status-F` for the stated class.
- **G03, W01, K01, T05:** tier corrections toward **conditional** / **input** (`ass:EE`, `ass:EFT-a2`, `ass:ECG`;
  the Jacobson conjecture for non-conformal matter).
- **H16-H18, H23-H33, F03:** typography, references and wording. There is no claim content change.

## Proposed changes

**Authoritative OLD/NEW bytes:** `proposals/283-batch-corrections-post281/items_src_r2.tex`
(sha1 510620b7ed70f2d6381c02c1c12f423517a9316d, 14339 B, LF; the generator converts it to CRLF).
- Each OLD occurs exactly once in its PRE, and each NEW exactly once in POST (asserted).
- All text outside each OLD is kept.
- The 22 round-1 items not listed below are byte-identical to round 1 (`items_src_r1.tex`): H01-H07, H10, H11, H14,
  H15, C02, G01, G02, F01, F02, E01, E02 and T01-T04.

### PRE and POST per file

| File | Items | PRE sha1 / bytes | POST sha1 / bytes |
|---|---|---|---|
| chapters/appH-microscopic-proofs.tex | 35 | 3597d10035291fa224c7d302a8c02e3ead17b95a / 1587347 | a0582cdedd39f6b711b0d49c2ca081174da79a78 / 1589278 |
| chapters/ch06-entanglement-equilibrium.tex | 2 | 57ec752020f5bde1850c6d49cc81eeec11dd7458 / 25292 | 36b2a4de6f2d7bc564d6a0f235b614c683673906 / 25740 |
| chapters/appG-sector-entropy.tex | 3 | 07a9bae1eb30d1f83eb8db3922d1c7d090e55d6c / 3353 | 356470f268a381e42fee14cd20ac8d5b191c4bc8 / 3417 |
| chapters/ch16-falsifiers.tex | 3 | b33a575f0930ab471d011042f56c497c670e3d9a / 16834 | 782a93c845993b9be6d64120e2b8e4d86f482dce / 16880 |
| chapters/appE-rar-bridge.tex | 2 | ac5f76962a5ae3dd9f2743cc8d0c3afd92f1b8e5 / 14044 | 27fc388e6a124af2c46dcb9dff20585b19e73397 / 14068 |
| chapters/ch05-lorentz-decomposition.tex | 2 | eec2510729985aae7fc48614a434c466c6b485a9 / 16243 | fe6b354dd19eb270fe4b9bc2bb35c2b9fed3a9c9 / 16242 |
| chapters/ch01-geometrogenesis.tex | 1 | 63b868f62589f9e3aa18c438d51494df3dc0074c / 17296 | cc1093c3ea7ff48ce04c8192648f042d2d759d22 / 17268 |
| chapters/ch09-ultraviolet.tex | 2 | 52edd2741aa7deaf610976b215966197660c94c0 / 16556 | 8a7de91b75c789be23fa38c35dbb29185ccf6216 / 16637 |
| chapters/ch02-preliminaries.tex | 1 | 955f856bd76c6f7074f9864737bdaf482a02a7e3 / 23722 | 5656eaea0e323dbba378b1122c1d11d0772a66ad / 23781 |
| chapters/ch12-hbev.tex | 1 | bcca5fda01b6a0d505aaf92413422e2247b89119 / 16679 | 96572a2dcde0bdb5ffa70509feef5231c0c609b0 / 16688 |

Total: 52 items. appE, ch05 and ch01 have the same POST as round 1. `bib/` is unchanged.

### Changed round-1 items (round-2 NEW text)

(⏎ marks a CRLF line break.)

| ID | Site | NEW (verbatim) | Source |
|---|---|---|---|
| C01 | ch06 L145 | `constructed; constructing it is part of Problem~A.`⏎`Section~\ref{sec:status-A} records, under a selection taken as an`⏎`input and for coordinate matrices within Hilbert--Schmidt distance of`⏎`a Darboux tuple (a tuple with constant nondegenerate commutators in an`⏎`irreducible regular Weyl representation), a`⏎`first-order construction of a commuting dressing of the \(J_\mu\) and`⏎`of its joint spectral projections, not of the algebra. Identifying the` | P5-F1 (gloss altered, D6) |
| H13 | appH L8400-8401 | `without Assumption~\ref{ass:dictionary}; on nonconstant backgrounds it is not`⏎`constructed, and Section~\ref{sec:status-A} records, under a selection taken as`⏎`an input and for coordinate matrices within Hilbert--Schmidt distance of a`⏎`Darboux tuple, a first-order construction of a commuting dressing of the Jordan`⏎`operators and of its joint projections, not of the algebra), and`⏎`for quadratic fluctuations` | P4-F1 verbatim |
| H12 | appH L3771 | `changes; a balancing contribution requires a change of the covariance. At Gaussian order`⏎`\(S_D\) of a fixed region therefore does not change along any family of Gaussian states at`⏎`fixed covariance, so on a fixed algebra such families carry no stationarity information, and`⏎`Definition~\ref{def:allowed} does not exclude families that change the covariance and preserve`⏎`the local vacuum character of the state; the vacua of neighbouring backgrounds of the first`⏎`candidate change the covariance, and whether they are allowed is not shown here.` | P2-F1 verbatim |
| H08 | appH L4504 | `that non-conformal tensor-block variations require a specified source or background deformation`⏎`(a source in the Euclidean preparation of the state, or a deformation of the background), the map and` | P2-F2 + P3-F1 verbatim |
| H09 | appH L4803-4804 | `requires a specified source or background deformation representing that`⏎`block in the replica action (for an allowed variation in the sense of`⏎`Condition~4 of Definition~\ref{def:allowed}, a source in the Euclidean`⏎`preparation of the state, which changes the state and not the dynamics),`⏎`together with the map from the auxiliary` | P3-F1 verbatim |

The OLD of each item is unchanged from round 1.

### New items

| ID | Site (PRE line) | OLD → NEW (verbatim) | Source |
|---|---|---|---|
| H16 | appH L1710 | `\alpha\in\mathbb R,\quad \mathrm n\in\mathbb Z,` → `\alpha\in\mathbb R,\quad n\in\mathbb Z,` | P1-F4 |
| H17 | appH L1726 | `with \(\alpha\in\mathbb R\), \(\mathrm n\in\mathbb Z\).` → `with \(\alpha\in\mathbb R\), \(n\in\mathbb Z\).` | P1-F4 |
| H18 | appH L1716 | `treat a regulated trace or symbols of higher degree, identify \(-\mathrm iK_0\) with \(H_D\) of Definition~\ref{def:rhoD} or \(\mathrm d\Gamma_{\mathrm F}(k)\) with \(U_{\mathrm{ent}}\) of Definition~\ref{def:Uent}, derive` → `treat a regulated trace or symbols of higher degree, identify \(-\mathrm iK_0\) or \(\mathrm d\Gamma_{\mathrm F}(k)\) with \(H_D\) of Definition~\ref{def:rhoD} or with \(U_{\mathrm{ent}}\) of Definition~\ref{def:Uent}, derive` | P1-F5 (prefix added for uniqueness) |
| H19 | appH L4419 | `for the Dirac fields, the recorded monodromy \((-1)^{n+1}\), which the matrix algebra forces. The` → `for the Dirac fields, the recorded monodromy \((-1)^{n+1}\) of the paragraph on fermion replica`⏎`gluing, a premise here; it is forced only in the replica built from the matrix algebra. The` | P3-F2 |
| H20 | appH L4685 | `which the computation establishes and does not prove: the decay rate is what the` → `which the computation resolves numerically and does not prove: the decay rate is what the` | P2-F3 |
| H21 | appH L4687 | `correction is supplied here. What is established is the density statement itself, that a` → `correction is supplied here. What the numerics resolve is the density statement itself, that a` | P2-F3 |
| H22 | appH L4698 | `The term subtracted in \eqref{eq:per-ray-bessel-sum} is exactly \(n\), so the integrand is` → `The term subtracted in \eqref{eq:per-ray-bessel-sum} is exactly \(n\), so, given the numerically`⏎`resolved pair sum, the integrand is` | P2-F3 |
| H23 | appH L5622 | `(Equation~\ref{eq:Z-sigma}), conditional on the sign of` → `(Equation~\eqref{eq:Z-sigma}), conditional on the sign of` | P3-F6 |
| H24 | appH L5623 | `\eqref{eq:Smicro} as corrected in Chapter~3 and on the declared` → `\eqref{eq:Smicro} as corrected in Chapter~\ref{ch:matrix-action} and on the declared` | P3-F3 |
| H25 | appH L5637-5638 | `relative to the nominal Einstein-sector Newtonian potential`⏎`(Chapter~17); this is conditional` → `relative to the nominal Einstein-sector Newtonian potential`⏎`(Section~\ref{sec:ch17-bearing}); this is conditional` | P3-F3 |
| H26 | appH L5651 | `Equation~\ref{eq:einstein-op}. In these conventions, up to boundary` → `Equation~\eqref{eq:einstein-op}. In these conventions, up to boundary` | P3-F6 |
| H27 | appH L5681 | `\(S_{\mathrm{EH}}\); Equation~\ref{eq:EH-lin} states a structure and` → `\(S_{\mathrm{EH}}\); Equation~\eqref{eq:EH-lin} states a structure and` | P3-F6 |
| H28 | appH L5774 | `Chapter~10. The condensate term supplies a quadratic Higgs-type` → `Chapter~\ref{ch:lorentz-locking}. The condensate term supplies a quadratic Higgs-type` | P3-F3 |
| H29 | appH L5779-5780 | `Palatini--Holst hypotheses of Proposition~`⏎`\ref{prop:B-torsion-free}; NAMCG has not been shown to induce those` → `Palatini--Holst hypotheses of Proposition~\ref{prop:B-torsion-free};`⏎`NAMCG has not been shown to induce those` | P3-F4 |
| H30 | appH L8359 | `they retire the recorded item on the response of the fibre levels to \(\bar h\) only for this channel component,` → `they settle the recorded item ...` (rest identical) | P4-F5 |
| H31 | appH L8524 | `and this content is now established with explicit constants rather than verified numerically.` → `and this bound is established with explicit constants.` | P4-F4 |
| H32 | appH L8524 | `previously verified numerically on frames with N up to 3200,` → `verified numerically on frames with N up to 3200 in that paragraph,` | P4-F4 |
| H33 | appH L8524 | `confirms the inequality margin at the shipped scale` → `confirms the inequality margin at the largest computed size` | P4-F4 |
| H34 | appH L9233 | `fixed flat background \(g^{(0)}=\eta\) of Assumption~\ref{ass:lorentzian},` → `fixed flat background \(g^{(0)}=\eta\) of Assumption~\ref{ass:aux-metric}, with the signature of Assumption~\ref{ass:lorentzian},` | P4-F3 |
| H35 | appH L9236 | `and by the conjugate-coordinate theorems recorded above it is nowhere proportional to \(g^{(0)\mu\nu}\);` → `and by the four-coordinate and leaf-dimension statements of Section~\ref{sec:status-F} it is nowhere proportional to \(g^{(0)\mu\nu}\);` | P4-F2 |
| G03 | appG L56-58 | `        equilibrium condition are both assumed, the Einstein equation`⏎`        with a matrix source follows by the usual Jacobson argument;`⏎`        that assumption is not removed.` → `        equilibrium condition are both assumed, the Einstein equation`⏎`        with a matrix source follows by the usual Jacobson argument for`⏎`        conformal matter and rests on the conjecture of`⏎`        Section~\ref{sec:ch6-role} otherwise; these assumptions are not`⏎`        removed.` | P5-F2 ("linearized" declined, D7) |
| W01 | ch02 L455-457 | `axiom imported from thermodynamics of horizons. Chapter~6 derives`⏎`\(\delta S_D=0\) from the microscopic matrix theory, or states`⏎`clearly where an assumption remains. The definitions above are` → `axiom imported from thermodynamics of horizons. Chapter~6 states`⏎`\(\delta S_D=0\) as the named hypothesis Assumption~\ref{ass:EE}; its`⏎`derivation from the microscopic matrix theory is Problem~B`⏎`(Section~\ref{sec:status-B}). The definitions above are` | P5-F3 |
| K01 | ch12 L399-400 | `field limit---not as a substitute for the derivation just`⏎`completed.` → `field limit---not as a substitute for the conditional derivation just`⏎`stated.` (the file keeps no final newline, as before) | P5-F4 |
| T05 | ch09 L387-388 | `The infrared metric theory is Einstein gravity plus controlled`⏎`higher-curvature corrections and an untamed \(\rho_\Lambda\).` → `Under the assumptions above, the infrared metric theory is Einstein`⏎`gravity plus higher-curvature corrections treated under`⏎`Assumptions~\ref{ass:EFT-a2} and~\ref{ass:ECG}, and an untamed`⏎`\(\rho_\Lambda\).` | P5-F5 (rewrapped) |
| F03 | ch16 L268 | `Appendix~D says yes, at RAR accuracy.` → `Appendix~\ref{app:empirical} says yes, at RAR accuracy.` | P5-F6 (L268 only) |

### Labels and references

No new labels, citations or bib entries. Every `\ref`/`\eqref` target in the NEW text is defined exactly once
(guard output):

app:empirical, ass:ECG, ass:EE, ass:EFT-a2, ass:aux-metric, ass:dictionary, ass:lorentzian, ass:sqrt-mod,
ch:agenda, ch:hbev, ch:lorentz-locking, ch:matrix-action, def:Uent, def:allowed, def:rhoD, def:vierbein,
eq:EH-lin, eq:Smicro, eq:Z-sigma, eq:einstein-op, eq:per-ray-bessel-sum, prop:B-torsion-free, sec:ch17-bearing,
sec:ch6-role, sec:status-A, sec:status-B, sec:status-F, thm:Leff, thm:mT.

### Deferred (not in this round)

- **Status-closer consolidations: P3-F5 (L5325) and P4-F6 (L8355/8357/8359 and the F-chain).** These touch status
  passages and are deferred to the author. H30 edits L8359 but leaves its closing status sentence intact.
- **P1-F6 (Morinelli–Neeb–Ólafsson attribution, L1792-1793).** This needs a verified source through citecheck.
  There is no text fix without one.
- **Duplicates: P1-F7 (L498-507 / L572-587) and P3-F7 (L5304 / L5320-5321, and the L6718/6723 dashes and jargon).**
- **The bulk "Chapter~N" / "Appendix~X" sweep: P1-F3 and P5-F7, plus the rest of P5-F6** (ch01 L345, ch02 L336 and
  L512, ch17 L795-800). W01 keeps its pre-existing "Chapter~6" for that reason.
- **Author-only items:** m4 (naming the A sub-problems) and the R7 H and G qualifiers.
- **P2-F4** is superseded by P3-F2 (H19).
- **Informational items left alone:** P1-F8, P2-F5, P4-F7 and P3-F7's terse "Status." fragments.

## Verification scripts

Folder: `proposals/283-batch-corrections-post281/`

| File | sha1 | Role |
|---|---|---|
| `items_src_r2.tex` | 510620b7ed70f2d6381c02c1c12f423517a9316d | authoritative OLD/NEW, 52 items |
| `make_payload_r2.py` | 7d789150a78962355d5c26fc150680f13e88a8fb | generator |
| `post_check_r2.py` | ef05b9081cfea0054bfa9b176c3dab65cac6826b | independent post check |

**`make_payload_r2.py`:**
- pins the 10 PREs;
- asserts that each OLD occurs exactly once (count == 1) in PRE, then applies `pk.replace_once` in source order;
- runs `pk.check_payload` on the concatenated CRLF NEW text, with all 20 kit positive controls;
- runs backslash-survival, with its control;
- runs the strengthened status-vocabulary guard. For each item, every ledger label token (OPEN, CLOSED, CLOSED
  CONDITIONALLY, DERIVED, CRITICAL PATH, PROGRAMME CONDITIONAL, OPTIONAL, Status:, Priority:, Completion:) must occur
  equally often in OLD and NEW, and no lowercase closure word may be introduced. It has three controls: label added,
  label removed and closure word;
- checks that every ref is defined once, with its control;
- checks that no POST has a bare LF or a BOM;
- writes `*-spliced-r2.tex`.

**`post_check_r2.py`** checks, per file:
- each NEW occurs once in POST, and each OLD only inside its NEW;
- reversing all NEW→OLD on POST gives PRE byte for byte;
- the hunk count is at most the item count;
- the expected POST sha1 and bytes;
- there is no bare LF or BOM.

It has a positive control: one injected byte must break the reverse check. `--live` mode is for after integration.

### Reproduction pack

Run from the repo root. Each step takes well under 10 minutes.

**1. Generator**

```
python proposals/283-batch-corrections-post281/make_payload_r2.py
```

Expected:
- `items parsed: 52`;
- `payload guards: CLEAN`;
- 25 `CTRL-FIRED` lines in total: 20 from the kit, 1 backslash-survival, 3 status-vocabulary (label-added,
  label-removed, closure-word) and 1 ref-defined-once;
- `backslash-survival: CLEAN`, `status-vocabulary: CLEAN`, and `ref targets defined once: [...29 labels...] CLEAN`;
- the PRE/POST table above;
- `items per file: appH 35, ch06 2, appG 3, ch16 3, appE 2, ch05 2, ch01 1, ch09 2, ch02 1, ch12 1`.

The output is saved as `make_payload_r2.out`.

**2. Post check**

```
python proposals/283-batch-corrections-post281/post_check_r2.py
```

Expected: 10 lines ending `OK` (appH shows `hunks 32`, because adjacent items merge into one hunk), then
`CTRL-FIRED reverse-to-PRE` and `POST CHECK PASS`. The output is saved as `post_check_r2.out`.

**3. Compile certificate** (the scratch directory is outside the repo)

```
python scripts/payload_kit.py cert <scratch> chapters/<f>.tex=proposals/283-batch-corrections-post281/<f>-spliced-r2.tex
```

This is one argument for each of the 10 files, followed by:

```
--probe "of its joint spectral projections, not of the algebra"
--probe "commuting dressing of the Jordan operators and of its joint projections, not of the algebra"
--probe "of a fixed region therefore does not change along any family of Gaussian states"
--probe "a source in the Euclidean preparation of the state"
```

Result obtained (`cert-r2.log`):

```
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
bibtex Warning--: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
Output written: 647 pages, 4550403 bytes
probe 'of its joint spectral projections, not of the algebra': 1        (C01)
probe 'commuting dressing of the Jordan operators and of its joint projections, not of the algebra': 1   (H13)
probe 'of a fixed region therefore does not change along any family of Gaussian states': 1   (H12)
probe 'a source in the Euclidean preparation of the state': 2           (H08, H09)
throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines
control (trailing space injected): git diff --check rc=2 -> FIRED
scratch trees removed: True
CERT PASS
```

## Decisions Taken

- **D1-D5** are as in round 1. D1 (scope clauses without any sufficiency claim) is now reinforced by "a source in the
  Euclidean preparation of the state", which is likewise stated only as a requirement.
- **D6. C01 gloss altered.**
  - P5-F1 glosses a Darboux tuple as "(a tuple with constant nondegenerate commutators)". The definition at appH
    L2191 also requires that the Y^μ generate an irreducible regular representation of the Weyl relations.
  - The gloss as given would count reducible or non-regular tuples as Darboux tuples. That is a concrete
    misdescription of the class.
  - I appended "in an irreducible regular Weyl representation". Everything else in P5-F1 is verbatim (rewrapped
    only).
  - Rejected alternatives: dropping the gloss, which would leave the ch06 reader with an undefined term; and keeping
    it verbatim.
- **D7. P5-F2: "linearized" declined.**
  - P5-F2 changes "the Einstein equation" to "the linearized Einstein equation". ch06's own statement of the theorem
    it relies on (Claim 1, L34-39, `sec:ch6-role`) says that first-order stationarity in small balls "is equivalent
    to the semiclassical Einstein equation", i.e. \(G_{\mu\nu}\propto\langle T_{\mu\nu}\rangle\). "First order"
    there refers to the variation, not to linearizing the field equation.
  - Inserting "linearized" would contradict that passage.
  - The conformal / non-conformal scoping, which is the finding's substance, is adopted verbatim.
- **D8. P3-F3, L5638.** I chose `Section~\ref{sec:ch17-bearing}` over `Chapter~\ref{ch:agenda}`, after verifying
  that the β formula lies inside that section. The finding offers this as the more precise option.
- **D9. H18 anchor.** The OLD/NEW carries the unique prefix "treat a regulated trace or symbols of higher degree,".
  The bare corrected wording already occurs 15 times in appH, so a bare NEW would not be unique in POST, and the
  reverse check needs uniqueness. The text change itself is exactly P1-F5.

## Milestone assessment

Routine. None of M1-M5 applies. No definition, assumption or status changes. C01 and W01 edit context sentences, not
`def:rhoD` or `ass:EE` themselves.

## Status-label recommendation

None. The critical-path set (A, B, C, D1, E, F, G-derived and N) is unchanged; all are OPEN / PROGRAMME CONDITIONAL.
No label is affected.

## Author decision needed

None for this package. The deferred author-only items are listed above: P3-F5, P4-F6, m4 and the R7 H/G qualifiers.

## Remaining open step

No problem is closed by this package. The substantive open steps are as in round 1:
- **B:** δS_D along covariance-changing, vacuum-character-preserving families, now pointed at by the fixed-region
  H12 guard.
- **A:** derivation of the selection S_h and construction of the algebra (momenta, state, centre, gauge invariance)
  beyond the commuting dressing.

The mechanical leftovers are listed under Deferred.

## Special instructions for the gatekeeper

- **Verify against the findings.** C01, H13 and H12 should match P5-F1, P4-F1 and P2-F1, apart from the D6 gloss.
  None of them may read as a construction of the algebra, and "not constructed" must be kept.
- **Check D6.** Confirm the Darboux-tuple definition at appH L2191 (irreducible regular Weyl representation).
- **Check D7** against ch06 L34-39.
- **H35.** Confirm that the D = 4 case of L7846 and the base-coordinate case of L7864 together give the
  non-proportionality used at L9236, and that both lie in `sec:status-F` (L7065-8362).
- **H08 and H09.** Must state a requirement only. Nothing may claim that a state-preparing source is available.
- **Re-run the reproduction pack.** Off-default check: edit one byte of any `*-spliced-r2.tex` copy;
  `post_check_r2.py` must then FAIL.
- **Manifest.** The manifest was 31/31 OK at build time. Re-hash it before integration, since the integrator must
  splice against exactly these PREs.
