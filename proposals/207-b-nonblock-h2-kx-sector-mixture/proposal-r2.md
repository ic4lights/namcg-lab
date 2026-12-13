# Proposal 207-b-nonblock-h2-kx-sector-mixture, round 2

## Result

Round 2 is a wording revision of round 1. The mathematics is unchanged, and review-r1 re-derived it independently. Snippets (a)-(e) of the review are adopted verbatim.

All statements hold on the item-165 class: Poisson limit, Gaussian order, one loop, alpha = 1, block class, first order in t on Sigma along f_t = F(1+tQ), b_t = b(1-tQ). Write D[E] = d/dt[sqrt(G_Sigma) E] at t = 0 and delta a = -2Q(0)b^2.

**What is recorded structure, not new (review M1).** The weighted two-channel split is already in the manuscript. The content-dependence paragraph (appH L2153) defines N_tot = N_s + 2 - 4n_D and kappa_X = 1 - n_D/2, and writes abar_1 = sum_i w_i tr(R/6 - E_i) = N_tot(R/6 - e) + kappa_X X'. Every sector has E = e I + X + bb, with X' = -tr(bb) (L2136). Round 2 therefore uses N_tot, cites that paragraph, and drops the round-1 symbol N_w.

**What is new in the payload.**
1. **The Dirac identity for every bivector.** tr(beta_s beta^s) = (1/2) tr(B_s B^s), together with tr E_v = 4E_s + tr BB and tr E_f = 4E_s + tr(beta beta). The second identity is recorded at L2041. The first had been recorded only as the -X/2 versus -X values at Poisson bivectors (L2085).
2. **First-order data.**
   - D[E_s] = -4F'(0)F(0)^-3 delta a and D[tr BB] = D[X] = 0.
   - The data depend on Q only through Q(0), so they coincide with those of the Poisson constant-Q path.
   - The recorded -16 versus -4 coefficients differ by exactly the fibre trace 4.
3. **Mixture theorem.**
   - D[a tr E_v + c E_s] = -4(4a+c)F'(0)F(0)^-3 delta a.
   - When F'(0) != 0, a mixture cancels if and only if c = -4a, so kappa_X enters the first-order datum of no mixture.
   - The replica-weighted datum is -4N_tot F'(0)F(0)^-3 delta a. It is nonzero for every content with n_D = 0.
   - N_tot = 0 requires N_s + 2 = 4n_D (review m1).
   - The recorded Susskind-Uglum equality holds sector by sector at order Lambda^2 and does not depend on E. Because it is linear in the weights, it selects no combination (review m3).
4. **Curvature reading.**
   - D[R_G] = 8b^2(F(0)Q'(0) + 4F'(0)Q(0))F(0)^-3.
   - On the constant-Q path, D[E_s] = (1/4) D[R_G]. This follows from the Weitzenboeck identity together with torsion silence (review m2).
   - The Weitzenboeck residue is -2b^2Q'(0)F(0)^-2.

**Not established:**
- stationarity of S_D;
- the other log-order Sigma terms;
- the log-order treatment of the conical delta of R_G;
- Dirac replica weights;
- mixed-component directions;
- the emergent metric.

Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Response to review-r1

| Finding | Action in r2 | Where |
|---|---|---|
| M1 (major): N_w duplicates the recorded N_tot; the split is recorded at L2153/L2136 | Snippet (a) adopted verbatim: displays `sum_i w_i tr E_i = N_tot E_s + kappa_X tr(BB)`, cites "the paragraph on content dependence of the logarithmic comparison, where this split is recorded as abar_1 = N_tot(R/6 - e) + kappa_X X'". Snippet (b): every remaining N_w -> N_{\mathrm{tot}} (3 generic + 1 in the n_D = 0 sentence, now "N_tot = N_s + 2 >= 2"). Zero N_w remain (asserted in make, cert source probe, test_pins). The proposal text (Result, Claim classification C2) now labels the split as recorded structure. | payload "Two channels" and "Mixtures" blocks; make207_r2 SURGERY (a), (b) |
| m1 (minor): N_tot = 0 on the whole line N_s + 2 = 4n_D | Snippet (c) verbatim: "The value N_tot = 0 requires N_s + 2 = 4n_D, for example (N_s, n_D) = (6, 2), where also kappa_X = 0." verify207_r2 adds a line check: N_tot = 0 and weighted datum 0 for k = 1..8 on (4k-2, k); kappa_X = 0 only at k = 2; firing control off the line. | Mixtures block; verify207_r2 V2 |
| m2 (minor): D[E_s] = D[R_G]/4 is a consequence, not the identity | Snippet (d) verbatim: "This follows from the Weitzenb\"ock identity quoted in". | Curvature-reading block |
| m3 (minor): say why SU selects nothing | Snippet (e) verbatim: the equality holds sector by sector at order \LUV^2, with vanishing contacts and no dependence on the endomorphisms, so it is linear in the weights and selects no combination. | last sentence of Mixtures block |

No finding was disputed. The snippet uses only existing notation: `\LUV`, N_{\mathrm{tot}}, \bar a_1, e and X'. All of these occur in the cited paragraph (L2153), so no new symbol is introduced.

## Target and status

Same as r1 (re-checked against the PRE file, sha1 4ece0071, 1,232,462 B).
- **Problem B,** replica Ward identity (`sec:status-B`, appH L1938). Verbatim (L1941-1943): "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **Chapter 17** (L664-665): "derive the fixed-volume tensor-block stationarity from the microscopic action, not only for conformal variations". The full-GR critical-path set is A, B, C, D1, E, F, G-derived and N (ch17 L660-668). The ledger and Chapter 17 agree.
- **Edge.** Frontier `B.nonblock-h2-kx-sector-mixture` (rank 10).
- **Dependencies.** ass:dictionary and ass:emergent-op, through the Poisson chart. Problem A is upstream for content, gluing and weights.
- **Classification.** PROGRAMME-CONDITIONAL. Nothing is DERIVED for B.

## Source reading

Digest + targeted reads, not a full scan. The package is insert-only and changes no definition, assumption, scope or status passage. The digest dirty flag comes from accepted uncommitted integrations, so the working-tree files were read directly.

New reads in r2:
- review-r1.md in full;
- appH L2153-2156, the content-dependence paragraph, which defines N_tot, kappa_X and abar_1 = N_tot(R/6 - e) + kappa_X X';
- PRE greps for `\LUV` (macro in use, e.g. L2051, L2074) and for every negative and new probe phrase (all 0 in PRE).

The r1 reads (L1938-1974, L2039-2058, L2085-2089, L2479-2508, L4650-4672, ch17 L121-136 / L660-668 / L705-710) are unchanged and still current, since PRE is unchanged. No unreadable files.

## Research and reasoning

No new mathematics. The full derivations are in proposal-r1.md, "Research and reasoning", items (i)-(v). The gatekeeper re-derived them in review-r1, checks (1)-(5), including the Dirac gamma trace, D[E_s] by hand, Q(0)-only dependence, the mixture solve, D[R_G] and the residue.

The r2 changes are wording and attribution only.
- **Attribution (M1).** The identity sum_i w_i tr E_i = N_tot E_s + kappa_X tr(BB) is the trace of the recorded statement that every sector has E = e I + X + bb (L2136). It uses tr I = 1 for scalars and ghosts, 4 for the connection sector and 4 for Dirac fields, with weights 1, 1, -2 and -1. It is the same split as abar_1 = N_tot(R/6 - e) + kappa_X X' (L2153). The payload now cites it as recorded.
  - What the payload adds is the bivector-general Dirac identity tr(beta beta) = (1/2) tr(BB). The source of this factor 1/2 is the gamma trace tr(gamma^{mn} gamma^{ab}) = -4(delta delta - delta delta), and the payload displays it.
- **The line N_tot = 0 (m1).** N_s + 2 - 4n_D = 0 holds for (N_s, n_D) = (4k-2, k), k >= 1. kappa_X = 1 - k/2 vanishes only at k = 2. verify207_r2 checks k = 1..8.
- **Consequence, not identity (m2).** On the constant-Q path, D[E_s] = D[R_G]/4 follows from three facts:
  - the identity E_s = R/4 + TT/16 + TT'/8 on Sigma at t = 0 (recorded at L2055);
  - the vanishing first-order data of the two torsion terms;
  - the fact that sqrt(G_Sigma) multiplies both sides.
- **Why SU selects nothing (m3).** The equality at L2041-2053 compares the Lambda^2 coefficients of each sector separately, with Q_s = 0 contacts. The endomorphisms do not enter at that order. Any weighted combination of sector-wise equalities is again an equality, so the equality carries no information that could fix a mixture.

Literature: unchanged from r1. No `\cite` is added, and the not-verified SME items stay unused.

## Claim classification

| # | Claim | Class |
|---|---|---|
| C1 | tr E_v = 4E_s + tr BB (recorded L2041); tr E_f = 4E_s + tr(beta beta); tr(beta beta) = tr BB / 2 for every bivector (new) | established identity, given the recorded operator forms |
| C2 | sum_i w_i tr E_i = N_tot E_s + kappa_X tr BB | **recorded structure** (L2136, L2153); restated with citation, not claimed as new |
| C3 | D[E_s] = -4F'F^-3 delta a; D[tr BB] = D[X] = D[TT] = D[TT'] = 0; dependence on Q only through Q(0) | established (exact jets + finite differences), conditional on the item-165 class |
| C4 | D[a tr E_v + c E_s] = -4(4a+c)F'F^-3 delta a; cancels iff c = -4a; kappa_X drops out | established, conditional on the class |
| C5 | replica-weighted datum -4N_tot F'F^-3 delta a, nonzero for every content with n_D = 0; N_tot = 0 exactly on N_s + 2 = 4n_D | conditional (one loop, the recorded E-coefficient, n_D = 0 for the weight statement) |
| C6 | the SU sector-by-sector Lambda^2 equality is E-independent and linear in the weights, so it selects no combination | established from the recorded L2041-2053 |
| C7 | D[R_G] formula; D[E_s] = D[R_G]/4 on the constant-Q path (a consequence of the Weitzenboeck identity and torsion silence); residue -2b^2Q'(0)/F0^2 | established, conditional on the class |
| C8 | torsion presentation: the datum sits in the R_G contact term | conditional reading; its log-order treatment is unresolved |
| C9 | relevance to stationarity of S_D | unresolved (not claimed) |

## Proposed changes

**File: `chapters/appH-microscopic-proofs.tex`. Insert only; nothing is replaced or removed.** Location and anchor are unchanged from r1.
- *Location.* Inside `\section{Problem B: replica Ward identity}`, immediately after the item-165 paragraph (PRE L2500-2505).
- *Two-line anchor,* unique in PRE (1x at L2507; the heading alone also 1x): `\paragraph{Nearest published statements and the reduced-action charge mechanism (conditional; not closure).}` + CRLF + `The nearest published analogues compute entanglement of matrix degrees of freedom`.
- *Preceding boundary kept,* verified byte-exact: "... and the insertion datum says nothing about stationarity of \(S_D\). Problem~B remains open and PROGRAMME CONDITIONAL." + CRLF CRLF.
- *Blank-line join.* The payload ends in CRLF CRLF.
- *Kept text.* All existing text stays.
- *Cross-references.* All are textual, to paragraphs that each exist once:
  - "replica cone coefficient", L2039;
  - "fermionic content", L2085;
  - "fermion replica gluing", L2090;
  - "content dependence of the logarithmic comparison", L2153;
  - "the preceding paragraph", the item-165 paragraph.
- *Labels.* No `\ref`, `\label` or `\cite` is added.
- *Status sentence.* One closing status sentence, in the established B form. The B closer count goes from 10 to 11.
- *Stale passages elsewhere.* None. The item-165 paragraph is not amended (r1 D5).

The LaTeX block below is byte-identical to `payload_src_r2.tex` (6,469 B, LF only, sha1 150b853b407addcb5e396b9748547be64eac7138). The integrator inserts INS, which is this source with LF converted to CRLF plus one CRLF for the blank-line join.

Diff against r1, by byte surgery in make207_r2.py. Each replacement is asserted exactly once:
- (a) -504 B / +667 B;
- (b) -57 B / +53 B;
- (c) -77 B / +117 B;
- (d) -44 B / +54 B;
- (e) -208 B / +261 B;
- 3 generic N_w -> N_{\mathrm{tot}} replacements.

Net change: +301 B, one line fewer (the old two-line display is now one line).

```latex
\paragraph{Sector mixtures of the first-order \(\Sigma\)-data and the weight \(\kappa_X\) (conditional; not closure).}
Keep the setting, the block class and the path \(f_t=F(1+tQ)\), \(b_t=b(1-tQ)\) of the preceding paragraph, write \(\delta a=\partial_t\sqrt{G_\Sigma}|_{t=0}=-2Qb^2\), and for a density \(\mathcal E\) on \(\Sigma\) write \(\mathsf D[\mathcal E]=\partial_t[\sqrt{G_\Sigma}\,\mathcal E]|_{t=0}\).

\emph{Two channels.} For every bivector, \(\operatorname{tr}\mathcal B_\sigma=0\) and \(E=\nabla_\sigma\omega^\sigma+\omega_\sigma\omega^\sigma\) give
\[
  \operatorname{tr}E_v=4E_s+\operatorname{tr}(B_\sigma B^\sigma),\qquad
  \operatorname{tr}E_f=4E_s+\operatorname{tr}(\beta_\sigma\beta^\sigma),\qquad
  \operatorname{tr}(\beta_\sigma\beta^\sigma)=\tfrac12\operatorname{tr}(B_\sigma B^\sigma),
\]
with \(\beta_\sigma\) the spinor lift of the paragraph on fermionic content; the last identity follows from
\[
  \operatorname{tr}(\gamma^{\mu\nu}\gamma^{\alpha\beta})=-4\bigl(\delta^{\mu\alpha}\delta^{\nu\beta}-\delta^{\mu\beta}\delta^{\nu\alpha}\bigr).
\]
The three identities also hold where the path is not Poisson. With the weights of the paragraph on the replica cone coefficient and of the paragraph on fermionic content (scalars \(1\), connection sector \(1\), ghosts \(-2\) with the endomorphism \(E_s\), Dirac fields \(-1\)),
\[
  \sum_iw_i\operatorname{tr}E_i=N_{\mathrm{tot}}E_s+\kappa_X\operatorname{tr}(B_\sigma B^\sigma),
\]
with \(N_{\mathrm{tot}}=N_s+2-4n_D\) and \(\kappa_X=1-\tfrac12n_D\) as in the paragraph on content dependence of the logarithmic comparison, where this split is recorded as \(\bar a_1=N_{\mathrm{tot}}(\tfrac R6-e)+\kappa_XX'\); \(\kappa_X\) is the coefficient of \(\rho^2X\), since \(\operatorname{tr}(B_\sigma B^\sigma)=-X\) at Poisson bivectors.

\emph{First-order data.} Exact arithmetic over general two-jets of \(F\), \(Q\) and \(b\), with an independent finite-difference check on non-polynomial profiles, gives on \(\Sigma\)
\[
  \mathsf D[E_s]=-4F'(0)F(0)^{-3}\,\delta a,\qquad
  \mathsf D[\operatorname{tr}(B_\sigma B^\sigma)]=\mathsf D[X]=0 ,
\]
so that \(\mathsf D[\operatorname{tr}E_v]\) and \(\mathsf D[\operatorname{tr}E_f]\) both equal \(4\,\mathsf D[E_s]\). The coefficients \(-16F'(0)F(0)^{-3}\) and \(-4F'(0)F(0)^{-3}\) of the preceding paragraph therefore differ by the fibre trace \(4\): per fibre component the scalar, connection, ghost and Dirac sectors carry the same datum. The reason is a scaling. On \(\Sigma\) the path rescales \(b\) by the constant \(1-tQ(0)\), under which \(\sqrt{G_\Sigma}\,X\) is invariant, while the \((1,2)\)-derivatives of \(\Theta\) vanish at the centre of the radial profile; the datum comes from the factor \(f_t^{-2}\) of the \((1,2)\)-block of \(G^{-1}\) in \(\Box_G\ln\rho\). These data depend on \(Q\) only through \(Q(0)\). They therefore coincide with those of the path with constant \(Q\), along which \(f_t\) and \(b_t\) keep their separate variables and the bivector is Poisson for all \(t\).

\emph{Mixtures.} For real \(a\) and \(c\),
\[
  \mathsf D[a\operatorname{tr}E_v+cE_s]=-4(4a+c)F'(0)F(0)^{-3}\,\delta a ,
\]
so for \(F'(0)\neq0\) a combination cancels the first-order datum if and only if \(c=-4a\), that is, if and only if it is a multiple of \(\operatorname{tr}(B_\sigma B^\sigma)\), the channel weighted by \(\kappa_X\). The weight \(\kappa_X\) therefore enters the first-order datum of no combination, and for any combination the datum is fixed by its coefficient of \(E_s\). For the weighted sum above
\[
  \mathsf D\Bigl[\sum_iw_i\operatorname{tr}E_i\Bigr]=-4N_{\mathrm{tot}}F'(0)F(0)^{-3}\,\delta a .
\]
For \(n_D=0\) one has \(N_{\mathrm{tot}}=N_s+2\geq2\), and the weighted datum vanishes for no content. A combination with the weights of the replica functional cancels it only if \(N_{\mathrm{tot}}=0\); with a common proper-time limit this also removes the area term of the paragraph on the replica cone coefficient, which is proportional to \(\sum_iw_i\operatorname{tr}\mathbb I_i\). The value \(N_{\mathrm{tot}}=0\) requires \(N_s+2=4n_D\), for example \((N_s,n_D)=(6,2)\), where also \(\kappa_X=0\). The equality of the entropy and induced coefficients recorded in that paragraph holds for each sector separately at order \(\LUV^2\), with vanishing contact terms and no dependence on the endomorphisms, so it is linear in the weights and selects no combination.

\emph{Curvature reading.} The same arithmetic gives
\[
  \mathsf D[R_G]=8b^2\bigl(F(0)Q'(0)+4F'(0)Q(0)\bigr)F(0)^{-3},
\]
so on the path with constant \(Q\) one has \(\mathsf D[E_s]=\tfrac14\mathsf D[R_G]\), and the first-order datum of the weighted sum is \(\tfrac14N_{\mathrm{tot}}\mathsf D[R_G]\), a quantity of the metric \(G\) alone. This follows from the Weitzenb\"ock identity quoted in the paragraph on the replica cone coefficient,
\[
  E_s=\tfrac14R_G+\tfrac1{16}T_{\lambda\mu\nu}T^{\lambda\mu\nu}+\tfrac18T_{\lambda\mu\nu}T^{\mu\lambda\nu},
\]
which holds on \(\Sigma\) at \(t=0\) and whose two torsion terms have vanishing first-order data, as \(X\) does. For \(Q'(0)\neq0\) the first-order datum of the difference of its two sides is \(-2b^2Q'(0)F(0)^{-2}\), the contribution of the direction that is not Poisson. With the coframe torsion as independent variable, where the scalar operator has \(Q_s=\tfrac14\), the smooth endomorphism \(E_s-\tfrac14R_G\) therefore has vanishing first-order datum on the path with constant \(Q\), and the datum sits in the curvature term that carries the contact term.

These statements are for the Poisson limit, the Gaussian order, one loop, \(\alpha=1\), the block class, first order in \(t\) on \(\Sigma\) along the path of the preceding paragraph, and the endomorphism part of the \(\Sigma\)-data; the statements about the replica weights are for \(n_D=0\), because for Dirac fields the coefficient with which \(\operatorname{tr}E_f\) enters depends on the gluing of the paragraph on fermion replica gluing. They do not treat the other terms of the logarithmic coefficient (curvature of \(\Sigma\), bundle curvature, edge and holonomy terms), the treatment of the conical delta of \(R_G\) at the logarithmic order, mixed-component directions, second order in \(t\), the Lorentzian section or the emergent metric; they do not decide which combinations other than those of the replica functional are admissible, and they say nothing about stationarity of \(S_D\). Problem~B remains open and PROGRAMME CONDITIONAL.
```

## Verification scripts

All scripts are in `proposals/207-b-nonblock-h2-kx-sector-mixture/`. The r1 files are untouched, and the new r2 files have new names.
- **`jet207.py` (cbf3213a), `geom207.py` (7055357), `ext207.py` (a1c0b4fb).** Unchanged from r1: exact jet modules.
- **`verify207_r2.py` (70591c57): PASS=32, 16 controls fired, 0 dead.**
  - Derived from verify207_r1.py by byte surgery: N_w is renamed N_tot in 5 label strings, and the docstring is updated.
  - New in r2 (review m1): N_tot = 0 and weighted datum 0 on the line (N_s, n_D) = (4k-2, k), k = 1..8. kappa_X = 0 on that line only at k = 2. A control fires off the line, at (6,1) and (3,1).
  - The mathematics of r1 is otherwise unchanged (r1 was PASS=30 with 15 controls).
- **`fd207_r1.py` (817943d7): FD207 PASS, worst 4.04e-28, re-run in r2.** It depends on no payload text or symbol, so there is no r2 copy.
- **`make207_r2.py` (a12d1be8): MAKE207 r2 PASS.**
  - Step 0, surgery: pins the r1 source (52ecff19, 6,168 B) and applies (a)-(e). Each old and new text is asserted exactly once; then exactly 3 remaining N_w are replaced. It writes `payload_src_r2.tex`.
  - Negative guards, absent in the r2 source, INS and POST, each with an injection control that fires: `N_w`, `The value \(N_w=0\) occurs at`, `This is the Weitzenb`, the old Mixtures last sentence, `selects no other combination`, `N_w=N_{`.
  - Count guards: N_{\mathrm{tot}} occurs 8 times, and the source is printable ASCII plus LF (control fires on an injected BEL).
  - Steps 1-: as r1. Kit selftest (23 controls); PRE pin; anchor unique, adjacent to the item-165 closer and inside sec:status-B; PRE contains none of the negative or new phrases.
  - CRLF re-derivation; escape survival with a control; backslash counts for mathrm, LUV, bar, tfrac, kappa, rho and beta.
  - Kit guards CLEAN with 22 CTRL-FIRED. 22 content pins, each with a removal control; overclaim and label guards with controls; one status sentence; canonical splice.
- **`cert207_r2.py` (2b82b705).** Out-of-repo compile; page counts are pinned (pre 543, post 545).
  - `post`: PASS. 545 pages; Overfull hbox total 0 (none above 2pt, max 0.000pt); 0 undefined or multiply defined; git diff --check clean, with a control that fires.
  - 12 positive probes present, including 'where this split is recorded as', 'no dependence on the endomorphisms', 'selects no combination' and 'This follows from the Weitzen'.
  - PDF negatives are 0 with controls: 'This is the Weitzen', 'selects no other combination', 'The value Nw' and three overclaim phrases.
  - Source negatives are 0 with controls: `N_w`, `\(N_w=0\) occurs at`, `The value \(N_w=0`, `This is the Weitzenb`, `selects no other combination`, and the old sentence.
  - The rendered m1 line reads "requires Ns + 2 = 4nD, for example (Ns, nD) = (6, 2), where also kappaX = 0." The closer count is 11 in both the PDF text and the source.
  - `pre`: PASS, 543 pages, 0 overfull.
- **`test_pins_r2.py` (2db5d5d8): TESTPINS207 PASS.**
  - Recomputes the splice by slicing, independently of the kit, and checks every pin: PRE, the r2 source, INS (48 CRLF), POST and the spliced file.
  - Checks zero N_w with an injection control, and the closer count 10 -> 11.
  - Lists the hash of every artifact.

### Reproduction pack (run from the repository root)

```
python -B proposals/207-b-nonblock-h2-kx-sector-mixture/make207_r2.py        # -> SURGERY (a)-(e) exactly once; N_w left: 0; payload guards: CLEAN; MAKE207 r2 PASS
python -B proposals/207-b-nonblock-h2-kx-sector-mixture/verify207_r2.py      # -> CONTROLS fired=16 dead=0 ; VERIFY207 PASS (PASS=32 FAIL=0)
python -B proposals/207-b-nonblock-h2-kx-sector-mixture/fd207_r1.py          # -> FD207 PASS worst 4.04e-28
python -B proposals/207-b-nonblock-h2-kx-sector-mixture/cert207_r2.py post   # -> 545 pages (pinned), Overfull >2pt 0, CERT207 post PASS (<=10 min)
python -B proposals/207-b-nonblock-h2-kx-sector-mixture/cert207_r2.py pre    # -> 543 pages (pinned), CERT207 pre PASS
python -B proposals/207-b-nonblock-h2-kx-sector-mixture/test_pins_r2.py      # -> TESTPINS207 PASS (fails=0)
```

Kit and pin lines (from make207_r2-output.txt and splice-r2.txt):
- `SELFTEST PASS (23 positive controls fired; ...)`; `payload guards: CLEAN`.
- `PRE   sha1 4ece007146c23cf94897b305ad01dff865b43d6b  1232462 B` (CRLF 6268, bare LF 0).
- `PAYLOAD source 6469 B sha1 150b853b407addcb5e396b9748547be64eac7138 -> INS 6518 B sha1 597cb94fc62b5ab7a49dba1975627c74095c1a3c CRLF=48`.
- `POST  sha1 123cd0ceb5acdb54196e6827c73e818386d58520  1238980 B`. The anchor is at PRE line 2507 and POST line 2555; the payload occupies POST lines 2507-2554. B closer 10 -> 11; POST CRLF 6316, bare LF 0.
- `CERT PASS` (post): `Output written: 545 pages`; `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`.

The verify207 SUMMARY invariants are unchanged:
- D[E_s] = 8 F1 b0^2 q0/F0^3;
- D[trE_v] = 32 F1 b0^2 q0/F0^3;
- D[trBB] = D[X] = 0;
- D[R_G] = 8 b0^2 (F0 q1 + 4 F1 q0)/F0^3;
- residue = -2 b0^2 q1/F0^2;
- weighted = 8 F1 b0^2 q0 (N_s - 4n_D + 2)/F0^3.

## Decisions Taken

- **D1-D6 of r1 stand,** with the notation decision replaced by R1 below.
  - D1: the route uses recorded weights, and SU is not imported.
  - D2: the anchor is next to the item-165 paragraph.
  - D3: Dirac weight statements are restricted to n_D = 0.
  - D4: the curvature reading is bundled.
  - D5: the item-165 text is not amended.
  - D6: Q(0)-only dependence instead of restricting to Q' = 0.
- **R1. Notation: adopt the recorded N_{\mathrm{tot}} and cite its paragraph (M1).** The review's snippet (a) is adopted verbatim.
  - I checked that every symbol it uses is defined in the cited paragraph (L2153): N_tot, kappa_X, \bar a_1, e and X'. I also checked that `\LUV` is in use in appH.
  - *Rejected:* keeping N_w with a remark "N_w = N_tot". That would still add a third symbol for one quantity.
  - *Rejected:* rewriting the split as a new lemma. It is recorded structure.
- **R2. Snippets (b)-(e) adopted verbatim.** No concrete error was found.
  - The phrase "proportional to \(\sum_iw_i\operatorname{tr}\mathbb I_i\)" in the Mixtures block is kept unchanged. It equals N_tot by the cited definition, so it needs no new symbol, and the review did not ask for a change there.
- **R3. Verification follows the revision.** verify207 gains the m1 line check (k = 1..8). fd207 is not copied, since it has no text or symbol dependency; the r1 copy was re-run. The cert now pins page counts (543 / 545) and carries source-level negative probes, because PDF rendering of a subscript is not a reliable negative probe.

## Milestone assessment

Routine. No critical-path step is derived. The package adds a bivector-general Dirac trace identity, a reduction lemma (kappa_X drops out of every first-order mixture datum in this class) and a conditional curvature reading. It closes nothing and changes no label.

## Status-label recommendation

- The critical-path set (ch17 L660-668; ledger) is A, B, C, D1, E, F, G-derived and N.
- Affected label: B, which stays unchanged (OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL).

## Author decision needed

None.

## Remaining open step

Unchanged from r1. The gatekeeper's ranking in review-r1 agrees with it.
- To close B the following are still needed:
  - delta S_D = 0 for fixed-volume tensor-block variations, from the matrix action;
  - the full Sigma-local entropy functional;
  - the delta<H> side of the first law;
  - the map from G to the emergent metric, without ass:dictionary.
- Ranked open avenues:
  1. `B.nonblock-h2-mixed-firstvar`: mixed-component, non-radial or x3-dependent directions, where D[X] != 0 (V5 teeth). This is the only in-reach place for a kappa_X-weighted Sigma datum.
  2. The complete log-order Sigma functional along the constant-Q path, including the conical delta of R_G in the torsion variables. The aim is an N_tot-weighted functional of G alone.
  3. Dirac log-order weights for each recorded gluing. The choice of gluing is gated upstream on Problem A / ass:EE.
  4. Second order in t.
  - Bottom of the list, not to be dispatched: further mixture or content scans within this class, which C4 and C5 settle.

## Special instructions for the gatekeeper

- **Do not assert:**
  - any stationarity of S_D;
  - that the datum is the complete Sigma-local response;
  - that G is the emergent metric;
  - any Dirac replica-weight statement;
  - that the two-channel split is new (it is recorded at L2136 and L2153).
- **Re-check:**
  - the five replacements against snippets (a)-(e), byte for byte (make207_r2 prints the -/+ byte counts);
  - zero N_w;
  - that "the paragraph on content dependence of the logarithmic comparison" identifies L2153 uniquely;
  - the INS / POST pins and the 545-page cert.
