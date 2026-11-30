VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/0

## Verdict
All five in-line replacements and the five bib entries check out: the three-step HCIZ/Laplace argument and the two-degree-of-freedom Kuriki–Numata reading both re-derive independently, every pin and certificate reproduces, and no label, closer or scope sentence changes.

## Source reading
Digest + targeted reads. This is not a full scan.
- **Digest:** `make_digest.py --check` printed DIGEST CURRENT, `dirty-chapters: no`, and the tree is clean. Because the tree is clean, the vacuous-when-dirty caveat does not apply. I hashed the live files directly anyway:
  - appH: sha1 `90412cc2ab5863e3d59267b835f9e3d24930c237`, 922,920 B;
  - bib: sha1 `144d0d9b36aa1737a0dd84af5510c4c3ce602294`, 38,306 B.
  Both equal the proposal's PRE pins.
- **Read in full:**
  - appH L3362–3369 (Problem G ledger label);
  - appH L3520–3529 (slot and profile definitions, uniform minimiser, the Odd-sector paragraph containing s1);
  - appH L3565 (the D=3 paragraph containing s2–s5);
  - ch17-agenda.tex L722–732 (the G-derived item);
  - the tail of `reports/ledger.md` (ordinals 63–64);
  - the header of `reports/full-scan-2026-11-28.md`.
- **Why no full scan is needed:**
  - The last mandatory 3(a) scan was at ordinal 63 and the next is due at 68. This item is ordinal 65 or 66.
  - No definition, assumption, scope or status passage changes, so 3(c) does not apply.
  - The tree is clean, so 3(d) does not apply.
  - There is no milestone.

## Claim under review
Problem G is affected only as the host of the ledger text. The ledger reads, verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. Reduced-scope results: G-model and G-external support at most a scope-limited model; G remains OPEN and neither satisfies the matrix-derived criterion." The ch17 target is G-derived: "the infrared boundary entropy density and stationarity relation are derived from the matrix theory, and the \(\Lambda_{\mathrm{eff}}\) scaling or value follows from them." The two sources agree.

The package claims the following.
- **s1.** Adds the Kuriki–Numata citation, plus a clause saying each slot term is \((s^2g_i/2)\chi^2_2(2c_i)\).
- **s2.** Cites HCIZ (Harish-Chandra 1957; Itzykson–Zuber 1980).
- **s3.** Replaces "whose proof in the literature we have not independently verified" with an exact argument that has three steps:
  - each Weyl term has a Laplace transform on the cone \(t_1>t_2>0\);
  - the terms sum to \(\det(e^{t_i\lambda_j})/(Z\Delta(t))\);
  - uniqueness of the Laplace transform then gives the density formula, with \(Z=\tfrac12\Delta(\lambda)\) at every ordered spectrum.
  s3 also renames "Duistermaat–Heckman–Kostant" to "Duistermaat–Heckman" and cites DH 1982 and Heckman 1982.
- **s4/s5.** Set "D=3" as math.

None of this bears on G-derived missing steps (i)–(iv).

## Checks performed
**Reproduction pack** (all matched):
- `verify_140.py` exits 0 with 46 PASS lines and ALL CHECKS PASS. Its output is byte-identical to the recorded `verify_140.out`.
- `make_140_r1.py` prints ALL GENERATOR CHECKS PASS, with POST appH `357fa7bb…` / 923,565 B and BIB POST `582365b3…` / 39,936 B. The composed-with-139 hashes are `d9b11fc1…` and `8b4c1be1…`, both 40,285 B.
- All 21 folder files match the proposal's SHA-1 and byte table.

**Independent splice check.** I recomputed POST from live PRE with my own script:
- each OLD string occurs exactly once in PRE, and each NEW string occurs zero times;
- no OLD or NEW string contains a newline, and all bytes are at most 126 (ASCII);
- applying the five replacements reproduces POST exactly;
- PRE bib ends in `}\r\n`, and PRE + `\r\n` + insert gives `582365b3…`;
- the insert has 56 CRLF, 0 bare LF, maximum byte 125, and ends in `}\r\n`.

**Shared tooling:**
- `payload_kit.py selftest` gives SELFTEST PASS (19 positive controls).
- `payload_kit.py cert` on the spliced appH and bib, run in the session scratchpad, gives:
  - rc [0,0,0,0], 458 pages;
  - 0 undefined, 0 multiply defined, 0 bibtex warnings;
  - Overfull hbox total 0 (max 0.000pt);
  - both new-text probes found;
  - diff-check control FIRED;
  - CERT PASS.
- `cert_140.py` in the scratchpad also gives CERT PASS:
  - the PRE baseline 1.215pt box in this paragraph is gone in POST;
  - all NEW probes are POST 1 / PRE 0 and all OLD probes are POST 0 / PRE 1;
  - each of the five keys appears exactly once in the POST `.bbl`.
- `git status` was clean after every run.

**Re-derivation of s3 (independent):**
- *HCIZ input.* For \(U(N)\) the constant is \(\prod_{p=1}^{N-1}p!\), which is 2 at \(N=3\). With \(T=\mathrm{diag}(t_1,t_2,0)\), \(\mathrm{tr}(TU\Lambda U^\dagger)=t_1d_1+t_2d_2\). This matches the printed right-hand side.
- *w-term.* Put \(g=\lambda_w-d\), so \(e^{t\cdot d}=e^{t\cdot\lambda_w}e^{-t\cdot g}\) with unit Jacobian. Substituting \(a=g_1\), \(b=g_1+g_2\) gives \(t_1g_1+t_2g_2=(t_1-t_2)a+t_2b\). On \(a,b>0\), \(k=\min(a,b)\).
- *Min-kernel integral.* Writing \(\min(a,b)=\int_0^\infty 1_{x<a}1_{x<b}\,dx\) gives \(\int e^{-\alpha a-\beta b}\min(a,b)=1/(\alpha\beta(\alpha+\beta))\). Sympy confirms this (my own check). With \(\alpha=t_1-t_2\), \(\beta=t_2\), \(\alpha+\beta=t_1\), the denominator is \((t_1-t_2)t_1t_2=\Delta(t_1,t_2,0)\). The integral converges iff \(t_1>t_2>0\).
- *Sum.* \(\sum_w\varepsilon(w)e^{\sum_i t_i\lambda_{w(i)}}\) with \(t_3=0\) is the Leibniz expansion of \(\det(e^{t_i\lambda_j})\). The sign convention is consistent.
- *Normaliser.* Equality with \(2\det/(\Delta(t)\Delta(\lambda))\) holds iff \(Z=\Delta(\lambda)/2\). Check: \(\Delta(0.6,0.3,0.1)/2=0.015=3/200\) and \(\Delta(0.7,0.25,0.05)/2=0.02925=117/4000\), which matches the printed values.
- *Uniqueness.* Since \(k\ge0\), \(\int e^{t\cdot d}|\widehat\rho|<\infty\) on the open cone. Both transforms are therefore analytic on the tube over the cone and agree on a real open set. By the identity theorem they agree on the tube, and Fourier uniqueness then gives equality of the measures. Compact support of \(\widehat\rho\) follows. The proposal's sketch leaves the analytic-continuation step implicit; it is standard (see minor note below).
- *Off-default numeric check (my own).* At \(\lambda=(0.52,0.33,0.15)\) and \(t\in\{(0.9,-1.7),(3.0,1.1),(-0.6,-2.2)\}\), the mass is \(1+3\times10^{-9}\) and the transform matches HCIZ to about \(10^{-9}\), within crude-quadrature accuracy. Two of these points lie off the cone and one has mixed signs.

**Re-derivation of s1 (independent):**
- The slot factor \((1-\theta t)^{-1}e^{c\theta t/(1-\theta t)}\) equals the MGF of \((\theta/2)Y\) with \(Y\sim\chi^2_2(\delta)\), since \((1-2\cdot\theta t/2)^{-1}e^{\delta(\theta t/2)/(1-\theta t)}\). This forces \(\delta=2c\).
- Sympy cumulants for \(k\le6\) with symbolic \(\theta,c\) give exactly \((k-1)!\theta^k(1+kc)\), the printed \(\kappa_k\) at \(\theta=s^2g_i\).
- This is consistent with the context: unshifted "exponential slots" with \(\langle r^p\rangle=p!h_p s^{2p}\) are \((\theta/2)\chi^2_2\). The \(\chi^2_1\) misreading is correctly excluded.

**Literature:**
- `citecheck.py` reports VERIFIED for all five records: KurikiNumata2010 (DOI and arXiv), HarishChandra1957, ItzyksonZuber1980, DuistermaatHeckman1982 and Heckman1982 (DOI).
- I fetched the ar5iv text of arXiv:0912.0577. It confirms:
  - Theorem 1 is the real case with undirected graphs, \(\nu^{\mathrm{len}(G)}\sigma^E\delta^{\check E}\);
  - eq. (20) gives the noncentral \(\chi^2\) moment;
  - the MGF is \((1-2t)^{-\nu/2}e^{\delta t/(1-2t)}\), with \(\delta\) as the noncentrality, which is exactly the convention the "noncentrality \(2c_i\)" clause relies on;
  - Theorem 5 is the complex case with directed graphs.
- HC 1957 and IZ 1980 are the universal attributions of the HCIZ formula. DH 1982 (piecewise-polynomial push-forward of Liouville measure under a torus moment map) and Heckman 1982 (projections of coadjoint orbits) are the standard attributions for the diagonal-projection density. I did not read any of these four papers in full, so their content is **not independently verified**. The constant-2 formula is checked numerically (B4 Monte Carlo plus my quadrature), but a numerical check is not a proof.
- These four citations carry no new weight. HCIZ was already invoked in the integrated text and is a classical theorem. The DH/Heckman citation is now contextual: the density claim rests on the stated derivation from HCIZ.
- I chose not to flag SME-CONSULT. The open literature questions (equation numbers in IZ, theorem numbers in HC 1957) appear nowhere in the manuscript text, and none of them can change the verdict.

**Hygiene and language:**
- No process language in the NEW strings.
- No new numbers. The "2" and "two" are derived.
- No new labels or `\ref`s; the five `\cite` keys are all defined.
- The closer "close nothing in Problem~G" is byte-identical.

## Findings
- **Minor.** Location: proposal §"Stale passages elsewhere". The proposal places "Kirillov--Kostant--Souriau" at ch01 L144; it is actually at appH L144. It is unrelated either way. No action needed.
- **Minor (proposal prose only).** The uniqueness sketch ("restrict to a line \(t_0+\mathrm is\)") skips the analytic-continuation step from the real cone to the tube. The step is standard and the manuscript clause, "uniqueness of the Laplace transform", is accurate as written. No action needed.
- **Note for the integrator, not a finding.** If item 139 integrates first, both PRE pins go stale:
  - recount each OLD string (each must still occur exactly once);
  - append `\r\n` + `bib-insert-r1.bib` to the then-current bib;
  - the expected composed bib is `d9b11fc1…` / 40,285 B.

## Scope of what is established
- **Established derivation (DERIVED, elementary, given the cited HCIZ theorem):** for Haar \(U\in U(3)\) and strictly ordered \(\lambda\), the stated piecewise-linear \(\widehat\rho\) is exactly the conditional density of \((d_1,d_2)\), with \(Z=\tfrac12\Delta(\lambda)\) at every ordered spectrum. This upgrades two numerical instances to an identity.
- **Established identity:** under the paragraph's slot law, each slot term is \((s^2g_i/2)\chi^2_2(2c_i)\), and the printed cumulants and set-partition moments are KN's real presentation at \(\nu=2\).
- **Contextual, not independently verified from full text:** the DH/Heckman attribution.
- **Problem G:** both paragraphs remain fibre-side and state-class conditional, and they close nothing. Problem G stays Status: OPEN, Priority: CRITICAL PATH, Completion: PROGRAMME CONDITIONAL. G-derived steps (i)–(iv) are untouched and no label changes.
- **Not covered:** dollar-math and "i.e. normalized" (L3567) remain on the NIT register.

## Recommended disposition
Integrate as-is: the five appH replacements, and the bib append of `bib-insert-r1.bib` preceded by `\r\n`. Re-pin if item 139 lands first, then run `build_check.py`.

## Corrected snippet
None required.
