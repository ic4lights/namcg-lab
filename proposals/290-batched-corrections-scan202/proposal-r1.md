# Proposal 290-batched-corrections-scan202, round 1

Proposed ordinal 204. Frontier edge: `CORR.288-r1.pre-existing-batched-corrections`. Package type: batched corrections, following the author feedback of 2026-12-24 to batch corrections. No new mathematics, no status label change, nothing is closed.

## Result

There are 14 in-line corrections in 6 chapter files, plus 2 new BibTeX entries. They cover the review-288-r1 list "Pre-existing, for the author / batched corrections", which restates the gk288 five-pass scan.

- **The Major item (K01).** Theorem `thm:Leff` in ch12 stated without qualification that `Λ_eff` does not scale as `\LUV^2`. The theorem's own following remark makes this conditional on a boundary-to-bulk conversion of mass dimension one. The theorem sentence now carries that condition, with the smallest change.
- **The 13 minor items**, by kind:
  - a generator-convention error in ch02 (the equations fix the convention as Hermitian);
  - a wrong count and a stale pointer in ch09;
  - an undefined symbol (`K_D` → `H_D`) in appE;
  - an undefined `L_IR` in appJ and in appH Problem G;
  - two citation gaps in appH (Kontsevich formality; Morinelli–Neeb–Ólafsson), each with a record checked by `citecheck`;
  - index placement in two appH ad-operator formulas;
  - a missing lead-in that names the data and `n=1` of an appH display;
  - two process or closure-flavoured words in appH Problem D openers.

Every other item on the source list is either routed to the author (status wording and labels, closers, the appI unidentifiable study), routed to the existing chapter-number sweep, or declined with a mathematical reason (see "Items not included").

Out-of-repo certificate of the full book: **CERT PASS**, with 0 undefined citations or references, 0 multiply-defined labels, 0 Overfull boxes (max 0.000pt), 660 pages, and 4 probes that each hit.

## Target and status

This is a correction package. It targets no single problem.

- **Major item.** It sits in ch12, the Problem G chapter.
  - ch17 L484: "Problem G: infrared boundary entropy".
  - appH `sec:status-G` L8729: "Status: OPEN. Priority: CRITICAL PATH. Completion: …" (unchanged).
  - The ch12 remark at L263-264 ends "the boundary mechanism remains conditional; Problem~G remains OPEN."
- **Other touched passages.** Each is inside or next to the problem it concerns. No status line, priority, completion classification or ch17 sentence is touched:
  - appH Problem A item-196/198 paragraphs (L2239, L2295);
  - appH Problem A Lie-theoretic paragraph (L1793);
  - appH Problem A order-2 paragraph (L138);
  - appH Problem B per-ray paragraph (L4831);
  - appH Problem D paragraph openers (L7080, L7082);
  - appH Problem G (L8736);
  - ch02, ch09, appE, appJ.
- **Critical-path set at the full-GR / matrix-derived scope.** I re-read the ch17 criterion (`sec:ch17-done`, L704ff) and the problem-ledger appendix headers. The set is A, B, C, D1, E, F, G-derived and N; there is no discrepancy with CLAUDE.md. All stay OPEN.
- **Classification of the package.** DERIVED in the sense that each correction follows from equations already in the manuscript. No item is PROGRAMME-CONDITIONAL mathematics.

## Source reading

**Digest + targeted reads.** This is not a full scan.

- **Read in full:**
  - review-288-r1 section "Pre-existing…";
  - all five gk288 scan attestations;
  - proposals/283 `make_payload_r2.py` and the items table of `proposal-r2.md` (format, and the H02 precedent at the same appH L2239 line);
  - frontier.yaml CORR edges: `CORR.283-deferred.*`, `CORR.288-r1.*`, `CORR.hardcoded-chapter-numbers`, `CORR.appI-uncited-studies`, `CORR.appH-problemG-paragraph-refs`, and the ch02/ch17 CORR edges.
- **Live passages read:**
  - ch12 L180-276 (assumption, theorem, proof, both remarks);
  - ch02 L225-300;
  - ch10 L59-70 (`eq:D-both`) and L120-175;
  - ch09 L150-285;
  - ch18 L30-65;
  - ch17 L380-415;
  - appE L140-150, L195-250;
  - appJ L48-60;
  - ch16 L20-45;
  - ch03 L265-271 and L346-354;
  - appH:
    - L12-22 and L2470-2477 (Problem A header and Missing step);
    - L138, L1786-1800, L2239, L2295, L2398-2401;
    - L4758-4876 (the per-ray block);
    - L5618-5632;
    - L7070, L7080, L7082, L7289;
    - L8725-8740;
  - bib entries near `MorinelliNeeb2023Euler`.
- **Pins.** Live appH was re-hashed at the start and at the end: `d3ac8458dd9bfa8831491e608778c5d07e89b030` / 1631873, as required. Every other touched file was pinned fresh (see the table). All `.tex` files are CRLF; I checked all 30 by byte count.
- **Rule 3(c).** This package changes one theorem statement (K01), so the gatekeeper owes a full scan under rule 3(c). See the gatekeeper section for the option to split.

## Research and reasoning (per item)

### Items table

The pins are recomputed by `make_payload_r1.py`. "PRE line" is the live line.

| File | Items | PRE sha1 / bytes | POST sha1 / bytes |
|---|---|---|---|
| chapters/appH-microscopic-proofs.tex | 8 (H01-H08) | d3ac8458dd9bfa8831491e608778c5d07e89b030 / 1631873 | ca1016ac063f1b40ce40388da0994a298bd7ff68 / 1632132 |
| chapters/ch12-hbev.tex | 1 (K01) | 96572a2dcde0bdb5ffa70509feef5231c0c609b0 / 16688 | 584f76e90ce57e6a514460d003d7ca33e0983dd3 / 16830 |
| chapters/ch02-preliminaries.tex | 1 (W01) | 5656eaea0e323dbba378b1122c1d11d0772a66ad / 23781 | 57a64d7e105cf50ea91aa762fb194bd0847c0b22 / 23776 |
| chapters/ch09-ultraviolet.tex | 2 (T01, T02) | 8a7de91b75c789be23fa38c35dbb29185ccf6216 / 16637 | f0cfc2f145399c4f3875a4d8f5a0e4469c66816e / 16609 |
| chapters/appE-rar-bridge.tex | 1 (E01) | 27fc388e6a124af2c46dcb9dff20585b19e73397 / 14068 | ceee49ea54a5cc038d3536a2a2865b48d99062c3 / 14068 |
| chapters/appJ-summary.tex | 1 (J01) | 505a34f09c658e52121a2ec4636f471db4cef34f / 5814 | 74def78588c4baad91ddedc71c5566553299c576 / 5885 |
| bib/namcg.bib | 2 entries appended | 9990907df1522911e2f183348a5952bd762ed188 / 45613 | 44e884dbf55a1a2322a301abf0f654522bcb2c05 / 46313 |

The authoritative OLD/NEW bytes are in `items_src_r1.tex` (LF; the generator converts to CRLF). They are reproduced verbatim below. `⏎` marks a source line break.

| ID | File, PRE line | OLD → NEW (verbatim) | Source finding | 3(c)? |
|---|---|---|---|---|
| K01 | ch12 L223-224 | `  density after the \(\LUV^3\) subtraction. In particular`⏎`  \(\Lambda_{\mathrm{eff}}\) does not scale as \(\LUV^2\).` → `  density after the \(\LUV^3\) subtraction. In particular, conditional`⏎`  on the boundary-to-bulk conversion of mass dimension one that the`⏎`  remark following the proof requires for~\eqref{eq:Leff},`⏎`  \(\Lambda_{\mathrm{eff}}\) does not scale as \(\LUV^2\).` | P5 item 10 (Major) | **YES**: theorem statement |
| W01 | ch02 L247 | `compact gauge group, generators \(T^a\) anti-Hermitian in the` → `compact gauge group, generators \(T^a\) Hermitian in the` | P5-1 | borderline (see below) |
| T01 | ch09 L197 | `not solved here. It is recorded in Chapter~17.` → `not solved here.` | P5-3 | no |
| T02 | ch09 L231 | `Two distinct properties matter.` → `Three distinct properties matter.` | P5-2 | no |
| E01 | appE L239 | `An interpolator requires the modular spectrum of \(K_D\) for a` → `An interpolator requires the modular spectrum of \(H_D\) for a` | P5-6 | no |
| J01 | appJ L55 | `        \(\Lambda_{\mathrm{eff}}=3/L_{\mathrm{IR}}^2\) is a choice` → `        \(\Lambda_{\mathrm{eff}}=3/L_{\mathrm{IR}}^2\), with \(L_{\mathrm{IR}}\) the`⏎`        corresponding de~Sitter radius, is a choice` | P5-8 (L_IR half) | no |
| H01 | appH L138 | `Kontsevich's formality theorem supplies` → `Kontsevich's formality theorem~\cite{Kontsevich2003formality} supplies` | P1-P7 | no |
| H02 | appH L1793 | `orthogonal-Euler-pair classification therefore does not apply to it.` → `orthogonal-Euler-pair classification~\cite{MorinelliNeebOlafsson2025Orthogonal}`⏎`therefore does not apply to it.` | P1-P5 (cite half) | no |
| H03 | appH L2239 | `where \(-\Delta_K=h_{\mu\nu}\mathrm{ad}^x_\mu\mathrm{ad}^x_\nu\)` → `where \(-\Delta_K=h_{\mu\nu}\mathrm{ad}_{x^\mu}\mathrm{ad}_{x^\nu}\)` | P1-P6 | no |
| H04 | appH L2295 | `minus the ghost operator \(h_{\mu\nu}\mathrm{ad}^x_\mu\mathrm{ad}^x_\nu\)` → `minus the ghost operator \(h_{\mu\nu}\mathrm{ad}_{x^\mu}\mathrm{ad}_{x^\nu}\)` | P1-P6 | no |
| H05 | appH L4831-4833 | `so the representation already uses the selected branch.`⏎`\begin{equation}`⏎`  \operatorname{tr}M(\mu)=\cos^2` → `so the representation already uses the selected branch.`⏎`At \(n=1\), on the sub-family \(\sigma=0\), \(\tau=1\pm d\) of the paragraph on the per-ray heat-trace constant, the monodromy trace is`⏎`\begin{equation}`⏎`  \operatorname{tr}M(\mu)=\cos^2` | P2-P3 | no |
| H06 | appH L7080 | `supplying the single consumable estimate left open` → `supplying the single estimate left open` | P3-F9 (L6955) | no |
| H07 | appH L7082 | `This paragraph records derivations that discharge the two-point-kernel non-degeneracy step` → `This paragraph records derivations of the two-point-kernel non-degeneracy step` | P3-F9 (L6957) | no |
| H08 | appH L8736-8737 | `\(\Lambda_{\mathrm{eff}}=3/L_{\mathrm{IR}}^2\) is a choice consistent with`⏎`that functional` → `\(\Lambda_{\mathrm{eff}}=3/L_{\mathrm{IR}}^2\), with \(L_{\mathrm{IR}}\) the corresponding`⏎`de~Sitter radius, is a choice consistent with that functional` | P5-8 (L_IR half) | no |

New BibTeX entries, from `bib-insert-r1.bib`, appended by the kit `append_bib`:

```bibtex
@article{Kontsevich2003formality,
  author  = {Kontsevich, Maxim},
  title   = {Deformation quantization of {Poisson} manifolds},
  journal = {Letters in Mathematical Physics},
  volume  = {66},
  number  = {3},
  pages   = {157--216},
  year    = {2003},
  doi     = {10.1023/B:MATH.0000027508.00421.bf},
  eprint  = {q-alg/9709040},
  archivePrefix = {arXiv}
}

@misc{MorinelliNeebOlafsson2025Orthogonal,
  author  = {Morinelli, Vincenzo and Neeb, Karl-Hermann and {\'O}lafsson, Gestur},
  title   = {Orthogonal pairs of {Euler} elements {I}. {Classification}, fundamental groups and twisted duality},
  year    = {2025},
  eprint  = {2508.10960},
  archivePrefix = {arXiv}
}
```

`python scripts/citecheck.py proposals/290-batched-corrections-scan202/bib-insert-r1.bib` gave:
```
Kontsevich2003formality      VERIFIED       doi ok; arxiv ok
MorinelliNeebOlafsson2025Orthogonal VERIFIED       arxiv ok
```

### Reasons, item by item

- **K01 (Major).** The remark at ch12 L243-264 says:
  - the right side of `eq:Leff` has mass dimension three against four on the left;
  - "A boundary-to-bulk conversion of mass dimension one … is needed for that step. No such conversion is supplied here";
  - "the conclusion of Theorem~\ref{thm:Leff} on the scaling of \(\Lambda_{\mathrm{eff}}\), including its independence of \(\LUV^2\), is conditional on that conversion."

  The theorem sentence "In particular \(\Lambda_{\mathrm{eff}}\) does not scale as \(\LUV^2\)" was unconditional, so a reader of the theorem alone gets a stronger claim than the book supports.

  The NEW text adds exactly the remark's condition, and no other change. The theorem keeps its two existing hypotheses (`ass:Sent-density`, `ass:bdy-EE`) and its displays. No label is added: the remark is unlabelled, and "the remark following the proof" is unique, since the next environment after the proof is that remark (ch12 L243).

  A grep of "scale as" / "not scale" over `chapters/*.tex` finds only this site (ch12:224), so no other passage repeats the unconditional claim. I did not condition the displayed equality `eq:Leff` itself in the theorem. The remark already says it "is schematic pending this input", and the gatekeeper finding names only the scaling sentence. Conditioning the display as well would be a larger rewrite of the theorem; it is listed under "Remaining open step" for the author.
- **W01.** ch02 `eq:covdev` is `D_\mu\Phi=\partial_\mu\Phi-iA_\mu\Phi` and `eq:fieldstrength` is `F=\partial A-\partial A-i[A,A]`. With `A_\mu=A_\mu^aT^a` and real components, `D` is covariant under unitary transformations exactly when `-iA_\mu` is anti-Hermitian, that is, when `A_\mu`, and hence `T^a`, is Hermitian. The `-i[A,A]` term in `F` is the Hermitian-generator form.

  ch10 L154 ("The factor \(i\) follows the Hermitian-generator convention in \eqref{eq:D-both}") matches the equations, and so does ch10 `eq:D-both` (L62-66, `-i(A_\mu)^I{}_J`). So the ch02 word "anti-Hermitian" is the wrong sentence. ch10 is unchanged.

  Check: `verify_290_r1.py` (W01 lines), with an anti-Hermitian tooth.
- **T01.** ch09 L194-197 say the Lorentzian boundedness of `eq:Smatrix` "is recorded in Chapter~17". I grepped ch17 for "bounded below / boundedness" and read Problem E at L404-409, which concerns signature only. ch17 has no such record, so the pointer is stale.

  The smallest true text deletes the pointer sentence and keeps "not solved here". I did not repoint it to `sec:status-E`: I could not verify that any appH passage records the boundedness statement as such.
- **T02.** The enumerate after ch09 L231 has three `\item`s (L234, L258, L267), and all three are properties of the ECG action. "Two" → "Three".
- **E01.** `K_D` appears nowhere else in `chapters/` (grep). In the same appendix the modular Hamiltonian of a diamond is `H_D` (appE L146, L199: "the spectrum of \(H_D\) on a diamond"). In ch06 and appB it is also `H_D` (`def:rhoD`, `H_D=-\ln\rho_D`). The sentence asks for "the modular spectrum of …" a weak-field diamond, which is `H_D`.
- **J01 / H08.** `L_{\mathrm{IR}}` occurs only at appJ:55 and appH:8736 (grep over `chapters/`) and is defined at neither. `\Lambda_{\mathrm{eff}}=3/L^2` is the de Sitter relation, `H^2=\Lambda/3` with radius `L=1/H`, so the corresponding de Sitter radius is the reading that the formula itself fixes. The NEW text defines the symbol and adds no claim; "is a choice … not a derived necessity" is kept.
- **H01.** The appH L138 sentence attributes to "Kontsevich's formality theorem" a natural jet-dependent correction for every smooth Poisson bivector. Kontsevich, Lett. Math. Phys. 66 (2003) 157 (q-alg/9709040), constructs a star product on `R^d` for every Poisson bivector. Its bidifferential operators have coefficients that are universal polynomials in the derivatives of the bivector, which is the jet-dependent natural correction the sentence uses. The record is VERIFIED by citecheck. The support for the claim is from my knowledge of the paper's main theorem; the gatekeeper should confirm it against the abstract.
- **H02.** The sentence says the "simple-Lie-algebra hypothesis of the Morinelli--Neeb--Ólafsson orthogonal-Euler-pair classification" does not apply to the non-simple algebra `\mathcal A_{4,12}`. The arXiv abstract of 2508.10960 (Morinelli, Neeb, Ólafsson, "Orthogonal pairs of Euler elements I. Classification, fundamental groups and twisted duality", submitted 14 Aug 2025) states: "We also classify orthogonal Euler pairs in simple Lie algebras." I fetched the arXiv record. This supports the attribution of a classification in simple Lie algebras.

  The existing key `MorinelliNeeb2023Euler` (arXiv 2312.12182, two authors) is a different paper, so it was not reused. A search snippet gives a Forum Math. DOI (10.1515/forum-2025-0365), but I did not verify it, so it is not in the entry.
- **H03/H04.** `x^\mu` are the Darboux coordinate matrices (upper index), with `[x^\mu,x^\nu]=\mathrm i\theta_0^{\mu\nu}`, and `K=\theta_0^{\mathrm T}h\theta_0` (appH L2229). Then `h_{\mu\nu}\mathrm{ad}_{x^\mu}\mathrm{ad}_{x^\nu}` has the symbol `k\cdot Kk`, which is `-\Delta_K`. The verify script checks this with symbolic θ₀ and h.

  The lower-index notation `\mathrm{ad}^x_\mu` contracted with `h_{\mu\nu}` is an index-placement error. Read literally as `ad` of the lowered `x_\mu`, it gives `\theta^{\mathrm T}h^3\theta`; the verify script checks this as a tooth. The NEW notation `\mathrm{ad}_{x^\mu}` is the one already used by the integrated item-288 paragraph (appH L2398-2401: `h_{\mu\nu}\mathrm{ad}_{x^\mu}\mathrm{ad}_{f^\nu}`), so Problem A now uses one notation. `\mathrm{ad}^x` occurs at exactly these four positions in appH (python search), so no other site is left behind. Item 283's H02 changed the same L2239 line but kept `\mathrm{ad}^x_\mu`, so this does not redo 283.
- **H05.** The display at L4833, `\operatorname{tr}M(\mu)=\cos^2(\pi\mu)(T+1/T)-\tfrac{2(1+d^2)}{T}\sin^2(\pi\mu)` with `T=1-d^2`, follows the extension-selection argument with no lead-in. It is the recorded `n=1` vanishing-jump trace (appH L4852) at `\tau_0=1+d`, `\tau_1=1-d`, since `\tau_0/\tau_1+\tau_1/\tau_0=2(1+d^2)/T`. That sub-family, "\(\sigma=0\), \(\tau=(1\pm d)\)", is introduced in the per-ray heat-trace paragraph (L4827), which this paragraph cites in its first sentence ("Keep the setting of the paragraph on the per-ray heat-trace constant").

  The trace-2 root `\sin^2(\pi\delta)=d^4/(4+d^4)` agrees with the text's `\sin(\pi\delta)=d^2/\sqrt{4+d^4}`. The verify script checks both. As a tooth it checks that at `n=2` the 4-ray product gives `T=(1-d^2)^2\ne1-d^2`, so the display is specifically `n=1`. The lead-in names `n=1` and the data and adds no claim.
- **H06.** "consumable" is process language, against CLAUDE.md. Deleting it leaves "the single estimate left open by the paragraph above", with the same meaning.
- **H07.** "records derivations that discharge the two-point-kernel non-degeneracy step under explicit hypotheses" uses a closure verb in the opener of a Problem D paragraph that ends "Assumptions … remain assumed … Problem~D remains OPEN". The NEW text, "records derivations of the … step under explicit hypotheses", states the same content without the closure verb. It weakens nothing that the paragraph establishes.

### Items not included

**Author-only** (CLAUDE rule 2, and the orchestrator's exclusion list). None is edited.

1. G "CLOSED CONDITIONALLY" phrasing (appH `sec:status-G`, live L8740-8745; scan P4-B1).
2. Closer consolidation, the stale self-closers. These are scan P1-P3 (closer of the paragraph that is followed by its own rigidity proof, live near L1716) and P1-P4 (the "resolve the reading of a background fixed when the flow shifts \(X_0\)" closers at about L1656-1817, live L1786 among them). They are of the same class as P3-F5/P4-F6. Each closer is scoped to its own paragraph and is not false.
3. Adding PROGRAMME CONDITIONAL or "for the matrix-derived label" to existing status sentences, and other status-wording drift:
   - P1-P2 (L893, "Problem~A remains OPEN, CRITICAL PATH and PROGRAMME CONDITIONAL", which drops "for the matrix-derived label");
   - P2-P2 (the five B closers);
   - P3-F9 L5044 ("remain open");
   - P3-F9 meta status sentences: L5687 "change no status label, and close nothing in Problem~B", L7070 "Against the criterion of Chapter~\ref{ch:agenda} … the status recorded for Problem~D above is unchanged", L7289 "Problem~E keeps its ledger label", and L7199→live E paragraph without a Problem-E status sentence;
   - the missing "(conditional; not closure)" title tags at P3-F9 (L6945/L6947 scan numbers).
4. appI L46-48 citation gap. "Banik et al. 2024", "Pittordis, Sutherland & Shepherd 2025" and "quality-framework study 2026" are plain text, with no record in `bib/namcg.bib`. The frontier edge `CORR.appI-uncited-studies` is `blocked-by:author-decision-appI-uncited-studies`. I did not add BibTeX for the first two, because that edge is author-blocked. The third is unidentifiable and must not be cited (rule 7).
5. Ledger file: the header "## 209" sits before "## 200" in `reports/ledger.md`. This is for the ledger's single writer; I cannot edit `reports/`.
6. The ch17/appH Problem A title difference. ch17 has "the infrared dictionary"; appH `sec:status-A` has "matrix-to-modular map". ch18:46-47 ("the dictionary map into the modular Hamiltonian (Problem~A)") follows the appH title and the appH Missing step (L2470-2476, identification with `H_D`). So P5-4 is not a ch18 error. Any harmonisation is a scope wording in the control documents, for the author.

**Routed to the chapter-number sweep** (`CORR.283-deferred.chapter-N-sweep` / `CORR.hardcoded-chapter-numbers`, which cover hard-coded Chapter and Appendix references generically):
- appH L2476 "Chapter~8 … Chapter~3" (P1-P1). This also sits in the Problem A Missing-step paragraph, a status passage.
- appH L2583 "the Chapter~5 split" (P2-P1). This is the same site as the post278 note on that edge.
- ch17 L795-800 hard-coded appendix letters (P5-5). These are in the control document and need the author to confirm that no status text is involved.

T01 removes one "Chapter~17" literal, but only because the pointer was false, not as part of the sweep.

**Declined, with reason:**
- **Ghost-sign split (P2-D4).** L2985 "The ghost operator is \(-\mathcal O_s\)" and L4573 "up to sign" sit against L1334 `\sum w[X,[X,\cdot]]` (positive). The overall sign of a Faddeev–Popov operator enters neither `|\det|` nor its weight. L4573 already says "up to sign", and each passage defines its operator explicitly. No statement is false.
- **L4602→live L4727 (P2-D5).** "the identification of \(H_D\) with the matrix algebra is the missing step of Problem~A" names the `H_D` alternative of the recorded Missing step (L2470-2473). That is the alternative this B paragraph uses (`\operatorname{Tr}(\delta\rho_DH_D^{(0)})=0`), so it is not materially misleading.
- **Notation reuse (P2-P4 `B(t)`, `C_{\mathrm{ray}}(X)`; P4-B3 `A`).** Each symbol is defined locally where it is used, and renaming would touch many lines for no change in meaning.
- **`$…$` vs `\(…\)` (P1-P5, typographic half), `\Lambda_{\mathrm{UV}}` vs `\LUV` (P5-8, first half), and blank lines before `\paragraph` (P4-B2).** All render identically (`\LUV` is `\newcommand{\LUV}{\Lambda_{\mathrm{UV}}}`, namcg-book7.tex:55), so there is no output effect.
- **Steinhaus–Weil (P1-P7, second half).** I could not verify a primary source that states the exact formulation used (Haar-measurable homomorphism from a locally compact Polish group into a Polish group). Candidates are Weil 1940 (a book, no DOI), Kleppner, and the Rosendal survey (BSL 15 (2009)), but none of them was read for this statement. No citation is invented (rule 7). This needs an SME consult.
- **L5618 "This closes the coupling step" (P3-F9).** This is an internal step of a structural chain inside a scoped paragraph that ends "Problem~B remains open and PROGRAMME CONDITIONAL". The following paragraph extends it explicitly. It is not a problem-closure claim.
- **ch16:30-32 `ass:dictionary` (P5-9).** Chain item 1 speaks of "a matrix order parameter \(\Phi^I{}_A\)" as a field. In Presentation A, the existence of that slowly varying field is the content of `ass:dictionary` (ch03 L347-350: "there exists a slowly varying field \(\Phi^I{}_A(x)\)"). So the citation is a premise of the item's subject, not a mis-cite. Removing it would also change a chain (scope) statement.

## Claim classification

- **Established derivations or identities:**
  - W01: the generator convention follows from `eq:covdev` and `eq:fieldstrength`;
  - T02: the count;
  - E01: the symbol, from the same appendix;
  - H03/H04: the symbol identity, checked symbolically;
  - H05: the trace identity, its root, and that it is the `n=1` case;
  - J01/H08: the de Sitter relation.
- **Established textual fact:**
  - K01: the theorem now matches the remark's stated condition; the condition itself remains an open input;
  - T01: ch17 has no record.
- **Literature (record verified; support read from the abstract):** H02.
- **Literature (record verified; support from the main theorem, not re-read here):** H01. Marked for the gatekeeper.
- **Unresolved, unchanged:** the boundary-to-bulk conversion for `eq:Leff`; Problem G stays OPEN.

## Proposed changes

All changes are the in-line replacements of the items table, applied by `make_payload_r1.py` with `pk.replace_once` (exactly-once OLD in PRE and in the running buffer), plus `append_bib` for the two entries. Each item replaces only its OLD bytes, and every surrounding sentence is kept.

- No new `\label`.
- One new `\eqref{eq:Leff}`, defined once at ch12:215; the generator checks that it is defined exactly once.
- Two new `\cite` keys, both in the spliced bib.

The spliced files in this folder are the integrator's targets:
- `appH-microscopic-proofs-spliced-r1.tex`;
- `ch12-hbev-spliced-r1.tex`;
- `ch02-preliminaries-spliced-r1.tex`;
- `ch09-ultraviolet-spliced-r1.tex`;
- `appE-rar-bridge-spliced-r1.tex`;
- `appJ-summary-spliced-r1.tex`;
- `namcg-spliced-r1.bib`.

Stale passages elsewhere:
- No other site repeats the unconditional scaling (grep "scale as" / "not scale").
- `L_{\mathrm{IR}}` has no other site.
- `K_D` has no other site.
- `\mathrm{ad}^x` has no other site.

## Verification scripts

- `items_src_r1.tex`: the authoritative OLD/NEW, 14 items.
- `bib-insert-r1.bib`: the two entries.
- `make_payload_r1.py` → `make_payload_r1.out`. It runs:
  - the PRE pins;
  - exactly-once checks;
  - the kit `check_payload` with all 20 positive controls FIRED;
  - the kit bib guards with 6 BCTRL FIRED per entry;
  - backslash survival, with its control FIRED;
  - per-file `\command` accounting;
  - a status-vocabulary guard, with 3 controls FIRED;
  - a ref-defined-once check, with its control FIRED;
  - POST hashes.
- `verify_290_r1.py` → `verify_290_r1.out`: the H05, H03/H04 and W01 mathematics, each with a tooth that fires.
- `cert-r1.log`: the out-of-repo compile certificate.

### Reproduction pack

Run from the repository root.

```
python proposals/290-batched-corrections-scan202/make_payload_r1.py
```
Expected invariant lines:
```
items parsed: 14
payload guards: CLEAN            (then 20 x CTRL-FIRED, 0 DEAD)
backslash-survival: CLEAN / CTRL-FIRED backslash-survival
per-file command accounting: CLEAN
status-vocabulary: CLEAN         (3 x CTRL-FIRED)
ref targets defined once: ['eq:Leff'] CLEAN / CTRL-FIRED ref-defined-once
new bib keys: ['Kontsevich2003formality', 'MorinelliNeebOlafsson2025Orthogonal']
chapters/appH-microscopic-proofs.tex PRE d3ac8458dd9bfa8831491e608778c5d07e89b030 1631873  POST ca1016ac063f1b40ce40388da0994a298bd7ff68 1632132  (delta +259)
chapters/ch12-hbev.tex PRE 96572a2d... 16688  POST 584f76e90ce57e6a514460d003d7ca33e0983dd3 16830  (delta +142)
chapters/ch02-preliminaries.tex PRE 5656eaea... 23781  POST 57a64d7e105cf50ea91aa762fb194bd0847c0b22 23776  (delta -5)
chapters/ch09-ultraviolet.tex PRE 8a7de91b... 16637  POST f0cfc2f145399c4f3875a4d8f5a0e4469c66816e 16609  (delta -28)
chapters/appE-rar-bridge.tex PRE 27fc388e... 14068  POST ceee49ea54a5cc038d3536a2a2865b48d99062c3 14068  (delta +0)
chapters/appJ-summary.tex PRE 505a34f0... 5814  POST 74def78588c4baad91ddedc71c5566553299c576 5885  (delta +71)
bib/namcg.bib PRE 9990907df1522911e2f183348a5952bd762ed188 45613  POST 44e884dbf55a1a2322a301abf0f654522bcb2c05 46313  (delta +700)
```

The appH delta is the sum of the item deltas: +31, +44, +4, +4, +137, −11, −12, +62 = +259 ✓.

```
python proposals/290-batched-corrections-scan202/verify_290_r1.py
```
Expected:
- H05: display − recorded n=1 trace = 0; root `d**4/(d**4 + 4)`; n=2 tooth True.
- H03/H04: difference 0; lowered-index tooth True.
- W01: Hermitian True; anti-Hermitian tooth False.
- `ALL CHECKS PASS`.

```
python scripts/citecheck.py proposals/290-batched-corrections-scan202/bib-insert-r1.bib
```
Expected: both keys VERIFIED.

Compile certificate (scratch outside the repository; `P=proposals/290-batched-corrections-scan202`):
```
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=$P/appH-microscopic-proofs-spliced-r1.tex chapters/ch12-hbev.tex=$P/ch12-hbev-spliced-r1.tex chapters/ch02-preliminaries.tex=$P/ch02-preliminaries-spliced-r1.tex chapters/ch09-ultraviolet.tex=$P/ch09-ultraviolet-spliced-r1.tex chapters/appE-rar-bridge.tex=$P/appE-rar-bridge-spliced-r1.tex chapters/appJ-summary.tex=$P/appJ-summary-spliced-r1.tex bib/namcg.bib=$P/namcg-spliced-r1.bib --probe "remark following the proof requires" --probe "Three distinct properties matter" --probe "corresponding de" --probe "the monodromy trace is"
```
Recorded output (`cert-r1.log`):
```
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
bibtex Warning--: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
Output written: 660 pages, 4626199 bytes
probe 'remark following the proof requires': 1
probe 'Three distinct properties matter': 1
probe 'corresponding de': 3
probe 'the monodromy trace is': 1
control (trailing space injected): git diff --check rc=2 -> FIRED
CERT PASS
```
The probe "corresponding de" hits 3 times: once each for J01 and H08, plus the pre-existing ch03:605 "corresponding deformation-quantization".

I did not run `scripts/label_index.py`, because it writes into `scratch/`, outside this folder. The generator checks the one new `\eqref` target, and I read the target `eq:Leff` (ch12:215) in full together with its theorem and remark.

## Decisions Taken

- **Generator convention.** Hermitian is correct, and ch02 is the wrong sentence. The reasons are `eq:covdev`, `eq:fieldstrength` and ch10 `eq:D-both`. Rejected alternatives: changing ch10 to anti-Hermitian, which would contradict the factor `i` in three equations; or rewriting `eq:covdev` to `\partial+A`, which changes an equation.
- **appE `K_D`.** The intended object is `H_D`, the diamond modular Hamiltonian (same appendix, L146 and L199). Rejected: defining a new `K_D`, which would introduce an object used nowhere else.
- **K01 wording.** Condition the scaling sentence only, and refer to "the remark following the proof" rather than adding a label. Rejected alternatives:
  - adding `\label` to the remark: a new label, more text, and no gain;
  - also conditioning the `eq:Leff` display: a larger theorem rewrite, beyond the finding;
  - moving the sentence out of the theorem: a restructuring.
- **ch09 stale pointer.** Delete it, rather than repoint it to `sec:status-E`, because no verified passage records the statement.
- **Chapter-number items.** These are routed to the existing sweep edges, per the orchestrator's rule, because those edges cover them generically.
- **appI.** Not edited, because the edge is author-blocked. The unidentifiable study is not reworded either, because the whole citation question on that edge is reserved for the author's decision.
- **MNO key.** A new key, because the existing `MorinelliNeeb2023Euler` is a different, two-author paper. The unverified journal DOI is omitted.

## Milestone assessment

Routine. This is a correction batch. K01 corrects a statement made unconditionally that its own remark makes conditional, an M3-type correction of an integrated claim. No critical-path step is derived.

## Status-label recommendation

From ch17 `sec:ch17-done` and the problem-ledger appendix, the critical-path set at the full-GR / matrix-derived scope is A, B, C, D1, E, F, G-derived and N. No label is affected, and none is recommended to change.

## Author decision needed

The author-only items 1-6 under "Items not included" are listed for the author. None is a decision on this package's text. This package itself needs no author decision.

## Remaining open step

- The boundary-to-bulk conversion of mass dimension one for `eq:Leff` (ch12 remark), part of Problem G. Optionally, conditioning the `eq:Leff` display inside the theorem; that is a larger theorem edit and an author or gatekeeper call.
- Citations still missing:
  - Steinhaus–Weil (SME consult);
  - appI (author-blocked).
- The hard-coded Chapter and Appendix sweep sites listed above.
- The author-only status-wording items.

## Special instructions for the gatekeeper

- **Rule 3(c).** K01 changes a theorem statement, so the full scan is triggered by K01 alone. W01 changes a book-wide convention sentence; I judge it a correction of a convention statement to match the equations, not a definition or assumption of a NAMCG object, but you decide. If you want to avoid a full scan on the minor items, split the package: K01 (+ W01) as 290a, and the remaining 12 items + bib as 290b. The generator handles a split by deleting `@@@` blocks and changing `N_ITEMS`.
- **K01.** Confirm that the condition added equals the remark's condition ("conditional on that conversion") and asserts nothing more. The theorem must not be read as supplying the conversion.
- **H01.** Confirm the Kontsevich support (a universal formula in the jets of the bivector) against the paper's abstract or main theorem.
- **H02.** Confirm the abstract sentence "We also classify orthogonal Euler pairs in simple Lie algebras".
- **H05.** Re-check that the display is the `n=1` case with `\tau_0=1+d`, `\tau_1=1-d` (L4852), and that nothing later in the paragraph silently uses general `n` with `T=1-d^2`.
- **H07.** Confirm that removing "discharge" does not under-state a result the paragraph establishes. The paragraph's own closer keeps the assumptions assumed.
- **Do not assert:** that the boundary mechanism of Problem G is derived; that any problem advanced; or any label change.

## Sources

- [arXiv:2508.10960, Morinelli–Neeb–Ólafsson, Orthogonal pairs of Euler elements I](https://arxiv.org/abs/2508.10960)
- [Kontsevich, Deformation quantization of Poisson manifolds, doi:10.1023/B:MATH.0000027508.00421.bf (q-alg/9709040)](https://arxiv.org/abs/q-alg/9709040) (record checked by citecheck)
