# Proposal 138-appH-scan-corrections, round 1

## Result

This package makes no new physics. It corrects five defects in integrated text of `chapters/appH-microscopic-proofs.tex` that the mandatory full scan of 2026-11-28 found (`reports/full-scan-2026-11-28.md`; `proposals/137-b-ncone-dirac/review-r1.md`, "Full-scan findings on integrated text"; journals `out-gk137-scan-S1/S2/S3.txt`). All nine edits are in-line replacements on six lines. No line is added or removed, no status, priority or completion label changes, and no closer is touched.

1. **MAJOR#5, Problem F.** "for SU(4), SO(4), U(1) it is 4, 10, 15" is false. The count \(16-\dim G_{\mathrm{int}}\) gives 1, 10, 15. No downstream sentence uses the 4. (s1)
2. **FLAG, sec:status-F.** "the curvature-squared coefficients of the vector ghost ... are not evaluated" has been false since item 133. That item's table records them as \((-11,86,40)\) for \(M\) on vectors. The fix is "are not used here (they are recorded ...)". The consequence clause stays true. (s2)
3. **MINOR, item 134.** "full holonomy" is replaced by "infinitesimal holonomy algebra \(\mathfrak{so}(3,1)\) at every point", in both sentences. I could not verify the "for example, real-analytic ..." clause from a primary source, so per the dispatch rule it is dropped and only the qualifier is kept. (s3, s4)
4. **MINOR, item 136.** "\(\nu_++\nu_-\) has no term of first order in \(n-1\)" is literally false: the first-order term is \(-2\ell\). The corrected statement, "differs from \(2\nu_\ell\) only at second order", holds for every coupling scale, with leading difference \(-g^2(n-1)^2/\ell\). The L563 conclusion still follows. (s5)
5. **MINOR, sec:status-G, D≥2 paragraph.** This item is wider than the scan said. With \(d_i=G_{ii}/\tau\), four expressions in the paragraph are written in unnormalised \(G\): the trace hyperplane, \(P_2\), the Jacobian, and the linear form for \(G_{11}/\tau\). The scan found the first two; I found the Jacobian and the linear form. All four are corrected to the normalised convention that the paragraph's own definitions and the preceding \(D=2\) paragraph (values \(5/8\), \(1/2\)) use. A dummy-index clash in \(P_2\) is also fixed. (s6–s9)

## Target and status

The package corrects text in four problem sections. Ledger lines, re-read live:
- Problem B, L159: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL." (item 4)
- Problem D, L832: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL." (item 3)
- Problem F, L2129: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL." (items 1 and 2)
- Problem G, L3366: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL." (item 5)

The full wording matches the scan's verbatim record after the +23 shift from item 137. The Chapter 17 criterion (sec:ch17-done: A, B, C, D1, E, F, G-derived, N) is unaffected. The package classification is a correction of materially false or overstated claims. It is DERIVED in the narrow sense that each correction is an identity re-derived here. It adds nothing to any target.

## Source reading

Digest + targeted reads. The scan report and the three scan journals were read in full. The following appH passages were read in full around each target:
- L548–566, item 136;
- L1845–1870, item 134 paragraph and its scope closer;
- L1826–1842, item 133 table;
- L2174–2215 and L2310–2335, the gauge-group dependence paragraph and the following \(G_{\mathrm{int}}\supseteq\mathrm{SO}(3,1)\) paragraph;
- L3360, the full Alternate-scope paragraph in sec:status-F;
- L3553–3557, the \(D=2\), \(D\ge2\) and heterogeneous-variance paragraphs.

Labels `sec:status-D` (L829), `sec:status-F` (L2126) and `eq:appA-a2` (appA L77) were verified. Live appH PRE was hashed before generation and again after all work: sha1 2fcc0e50d4847178702b05d6a21c4bfc21089a9b, 922,635 B, both times. This is not a full scan. The proposal changes no definition, assumption, scope statement or status passage, so protocol 3(c) does not apply.

## Research and reasoning

### Item 1 (s1), appH L2197–2200, "Gauge-group dependence of the scalar block"

**Original.** "Then the number of anti-Hermitian directions not tangent to the orbit, which have no quadratic potential, is \(16-\dim G_{\mathrm{int}}\); for \(\mathrm{U}(4)\) this is zero and for \(\mathrm{SU}(4)\), \(\mathrm{SO}(4)\), \(\mathrm{U}(1)\) it is \(4\), \(10\), \(15\) respectively."

**Defect.**
- \(K\) is the anti-Hermitian part of a complex \(4\times4\) fluctuation, which has 16 real directions.
- By assumption (ii), \(G_{\mathrm{int}}\subseteq\mathrm U(4)\) acts by \(\delta K=\alpha v\). Here \(\alpha\) ranges over its Lie algebra, which consists of anti-Hermitian matrices, and \(v\neq0\). The orbit map is therefore injective with real rank \(\dim G_{\mathrm{int}}\).
- The dimensions are \(\dim\mathrm{SU}(4)=15\), \(\dim\mathrm{SO}(4)=6\) (real antisymmetric, hence anti-Hermitian) and \(\dim\mathrm U(1)=1\) (\(\mathrm i\mathbb I\)).
- The counts are therefore \(1,10,15\). The printed "4" for SU(4) is wrong. The 10 and 15 are right.

**Correction.** "\(4\)" becomes "\(1\)".

**Downstream.**
- No other file mentions SU(4).
- The next paragraph (L2312–2335) uses only the formula \(16-\dim G_{\mathrm{int}}\), and states that it does not apply to \(\mathrm{SO}(3,1)\). It does not use the SU(4) value.
- The \(\mathrm U(4)\) continuation (L2200–2210) concerns \(\mathrm U(4)\) only.

**Verification.** `verify_138.py` builds the generator bases and computes the real rank of \(\alpha\mapsto\alpha v\). It returns U(4), SU(4), SO(4), U(1) → 0, 1, 10, 15. Teeth: the old value 4 is rejected, and so is adding the trace generator to SU(4).

### Item 2 (s2), appH L3360, sec:status-F Alternate-scope weighted-sector paragraph

**Original.** "...the curvature-squared coefficients of the vector ghost (the connection-curvature terms of Equation~\eqref{eq:appA-a2} on the tangent bundle) are not evaluated, so \(\mathcal W_C\) and \(\delta_W\) are not fixed for the truncation, ..."

**Defect.** Item 133 (appH L1834–1838) now evaluates exactly these coefficients. Its table row reads "\(M\) on vectors \(4\), \(\tfrac53R\), \((-11,86,40)\)". It introduces the table with "the coefficients \eqref{eq:appA-a0}--\eqref{eq:appA-a2}, with total derivatives dropped and the contractions taken with \(\eta\), the continuation not being fixed". After the table it says "as pointwise algebraic identities; the \(a_2\) entries are not used in the sector data of Section~\ref{sec:status-F}". Its operator is "the ghost operator \(M\) specified in Section~\ref{sec:status-F}". So "not evaluated" is false book-wide.

**Re-derivation of the table entry.**
- Write \(-M=-(\nabla^2+E)\) with \(E=\mathrm{Ric}\).
- The traces are \(\mathrm{tr}1=4\), \(\mathrm{tr}E=R\), \(\mathrm{tr}E^2=\mathrm{Ric}^2\) and \(\mathrm{tr}\,\Omega^2=-\mathrm{Riem}^2\).
- Then \(180a_2=\mathrm{tr}[\mathrm{Riem}^2-\mathrm{Ric}^2+\tfrac52R^2+30RE+90E^2+15\Omega^2]\).
- This gives \(\mathrm{Riem}^2: 4-15=-11\), \(\mathrm{Ric}^2: -4+90=86\) and \(R^2: 10+30=40\).

**Correction.** "are not evaluated, so" becomes "are not used here (they are recorded as pointwise identities, with the continuation not fixed, in Section~\ref{sec:status-D}), so". The table lies in sec:status-D (label at L829; table at L1834, before `\section{Problem E: signature}` at L1872).

**Consequence clause.** "so \(\mathcal W_C\) and \(\delta_W\) are not fixed for the truncation" still holds. The paragraph does not use the \(a_2\) entries, and those entries carry no continuation. The remaining list in the paragraph (\(\mathcal A_2\) not evaluated beyond block data, continuation and Lorentzian sign not fixed, no \(G_{\mathrm{eff}}\)) is untouched. The parenthetical "(the connection-curvature terms ...)" is kept, and the closer is unchanged.

**Verification.** `verify_138.py` item 2 recomputes \((-11,86,40)\). Teeth: the endomorphism-sign mutant \(E=-\mathrm{Ric}\) is rejected.

### Item 3 (s3, s4), appH L1866 and L1868, item 134 holonomy paragraph

**Original (s3, last sentence of (iv)).** "On backgrounds of full holonomy the six \(\mathcal S_{cd}\) are generated by the matrices over \(\mathcal A\)."

**Original (s4, "Bearing on Presentation B" paragraph).** "On a supplied background of full holonomy the configuration is irreducible in the sense of~(i), its commutant in \(\mathcal A\) being the constants, so statements (i)--(v) of the preceding paragraph hold there with no fibre generators supplied beyond \(\mathcal A\)."

**Defect.** Statement (ii) of the same paragraph proves something narrower. The generated local Lorentz generators "contain the infinitesimal holonomy algebra and lie in \(\mathfrak{hol}\)", and the six \(\mathcal S_{cd}\) are generated "wherever the dimension is six". That dimension is a pointwise quantity built from curvature and its covariant derivatives. Full holonomy \(\mathrm{Hol}=\mathrm{SO}^+(3,1)\) is a global condition and does not imply it pointwise.

The scan's counterexample shows the gap. Take a smooth background with full holonomy that is flat on an open set \(U\). Ambrose–Singer collects curvature along horizontal curves leaving \(U\), so the holonomy can be full. On \(U\), however, the curvature and all its derivatives vanish. Every iterated commutator of the \(\mathbb D_a\) then has zero vertical part there, so its \(\mathcal A\)-span has no \(\mathcal S\)-component on \(U\).

**Correction.** Replace "of full holonomy" by "whose infinitesimal holonomy algebra is \(\mathfrak{so}(3,1)\) at every point" in both sentences. "Infinitesimal holonomy algebra" is the term (ii) already uses.

The qualifier also keeps the s4 sentence internally consistent. The infinitesimal holonomy algebra at \(z\) lies in \(\mathfrak{hol}(z)\), so the qualifier forces \(\mathfrak{hol}=\mathfrak{so}(3,1)\). The base is simply connected, so \(\mathrm{Hol}\) is connected, hence \(\mathrm{Hol}=\mathrm{SO}^+(3,1)\) and \(P(z)=Z\). By (i) the commutant is then the constants, so "irreducible in the sense of (i)" still follows. The generation of the six \(\mathcal S_{cd}\) at every point, which the "no fibre generators supplied beyond \(\mathcal A\)" clause needs, follows from (ii). The sampled backgrounds of (ii) (Schwarzschild, Kasner, de Sitter, two FRW) give dimension six only on an open set containing the sampled points. Neither sentence claims more than the qualifier gives.

**Citation clause dropped.** The scan proposed adding "for example real-analytic backgrounds of full holonomy~\cite{KobayashiNomizu1963}". The statement relied on is that, for an analytic connection on a connected base, the infinitesimal holonomy algebra at every point equals the (restricted) holonomy algebra (Kobayashi–Nomizu Vol. I, Ch. II §10, Thm 10.8).
- I could not fetch the primary text.
- A secondary source states it with exactly that attribution: P. Pálfia, arXiv:1208.5603, Sec. 13. Fetched and text-extracted here, it reads (pdftotext extraction, glyphs partly lost): "Now suppose that the connection [nabla] is real analytic. Then by Theorem 10.8 of Chapter II and Theorem 9.2 of Chapter III in [25], h^p() is generated by the successive covariant differentials rR, r = 0, 1, 2, . . . at the [point]", with [25] being Kobayashi–Nomizu Vol. 1.
- This is consistent with the standard result but is not a primary verification.
- The bib entry `KobayashiNomizu1963` is already marked as having contents not independently verified.

Following the dispatch rule (prefer the qualifier-only form if verification fails), the example clause is not proposed. It can be added later through an SME-CONSULT citation package (see Remaining open step).

**Verification.** This is a wording correction, so there is no script. The PDF probes confirm both new phrases appear once and both old phrases appear zero times.

### Item 4 (s5), appH L561, item 136 "Branch selected by the trace"

**Original.** "The doublet sectors follow the Poisson-limit indices \(\nu_\pm\) with \(n^2\nu_\pm^2=\ell^2\pm2\ell(n-1)+((n-1)/2)^2\); the sum \(\nu_++\nu_-\) has no term of first order in \(n-1\) for any scale of the coupling, and the chains confirm this for the scales tested."

**Re-derivation.**
- Scale the coupling by \(g\) and put \(\varepsilon=n-1\). Then \(n\nu_\pm=\sqrt{\ell^2\pm2g\ell\varepsilon+\varepsilon^2/4}=\ell\pm g\varepsilon+\varepsilon^2(1/4-g^2)/(2\ell)+O(\varepsilon^3)\), with \(\ell>0\).
- Hence \(n(\nu_++\nu_-)=2\ell+\varepsilon^2(1/4-g^2)/\ell+O(\varepsilon^4)\). Dividing by \(n=1+\varepsilon\) gives \(\nu_++\nu_-=2\ell-2\ell\varepsilon+O(\varepsilon^2)\), so the sum does have a first-order term, \(-2\ell\). This term comes from \(1/n\) and is independent of \(g\).
- With \(\nu_\ell=\sqrt{\ell^2+\varepsilon^2/4}/n\), one gets \(\nu_++\nu_--2\nu_\ell=-g^2\varepsilon^2/\ell+O(\varepsilon^3)\). This vanishes at first order for every \(g\) and is nonzero at second order for \(g\neq0\).

**Correction.** "has no term of first order in \(n-1\)" becomes "differs from \(2\nu_\ell\) only at second order in \(n-1\)".

**"The chains confirm this."** Item 136 r1 (`proposals/136-b-ncone-replica/proposal-r1.md` L139) records that the symmetric quotient of the excess \(b_++b_--2b_s\) scales as \(h^2\), with ratios 4.13 and 4.01. That is exactly the corrected statement, so the clause now refers correctly.

**L563.** "the coupling that carries \(\rho^2X\) enters \(c_n\) only at order \((n-1)^2\)" follows from the corrected statement. The \(\ell\neq0\) doublet constants are \(-\nu_\pm/2\), and their \(g\)-dependence sits entirely in \(\nu_++\nu_--2\nu_\ell=O(\varepsilon^2)\). The script checks that \(\partial_n[-(\nu_++\nu_-)/2]_{n=1}=\ell\) is independent of \(g\). The area coefficient \(-N_{\mathrm{tot}}/12\), the shift \(-(N_s+2)/4\) and \(N_s=14\) are untouched.

**Verification.** `verify_138.py` item 4 gives a symbolic series with first-order coefficient \(-2l\) for the sum, 0 for the difference, and second-order coefficient \(-g^2/l\). It also includes numeric spot values. Teeth: an asymmetric-coupling mutant (\(g\neq g'\)) acquires a first-order term and is rejected.

### Item 5 (s6–s9), appH L3555, sec:status-G "Higher-dimensional non-identifiability of the diagonal moment tuple from the Gram spectrum"

**Definitions in the paragraph.** \(d_i=G_{ii}/\tau\) and \(P_k=\sum_id_i^k\), with \(\tau=\operatorname{Tr}G\) from the preceding \(D=2\) paragraph. The \(\lambda_j\) are the eigenvalues of \(G\): the rank-one spectrum is \((\tau,0,\dots,0)\) and carries the diagonal \((1,0,\dots)\) in \(d\). The \(D=2\) paragraph (L3553) uses the normalised convention consistently: \(\hat\rho_2=\sum(G_{ii}/\tau)^2\) takes the values \(5/8\) and \(1/2\), and the interval endpoint is \((\lambda_1^2+\lambda_2^2)/\tau^2\). The \(D\ge2\) paragraph should therefore follow the normalised convention too, and the repair goes in its four expressions rather than in the definition of \(d\). Changing the definition would break the \(\rho\)-family evaluation at \(d\) and the rank-one example.

**Defects and corrections.** Let \(G(\theta)=R_{ij}(\theta)\Lambda R_{ij}(\theta)^{\mathrm T}\), starting at the eigenbasis-diagonal Gram.

- **s6.** The text has "\(P_{2}=\sum_{j}\lambda_{j}^{2}-2(\lambda_{i}-\lambda_{j})^{2}\sin^{2}\theta\cos^{2}\theta\)". The exact identity is \(\sum_kG_{kk}^2=\sum_k\lambda_k^2-2(\lambda_i-\lambda_j)^2\sin^2\theta\cos^2\theta\), so \(P_2\) needs \(\tau^{-2}\). The printed sum over \(j\) also reuses the pair index \(j\). The corrected display is \(P_{2}=\tau^{-2}\bigl(\sum_{k}\lambda_{k}^{2}-2(\lambda_{i}-\lambda_{j})^{2}\sin^{2}\theta\cos^{2}\theta\bigr)\). "Varies strictly" holds as before, since \(\tau\) is fixed on the fibre.
- **s7.** The text has "\(\sum_{i}d_{i}=\tau\)". Since \(\sum_id_i=\operatorname{Tr}G/\tau=1\), this becomes "\(\sum_{i}d_{i}=1\)".
- **s8.** The text has "Jacobian ... with respect to \((d_1,d_2)\) is \((\lambda_2-\lambda_1)(\lambda_3-(\lambda_1+\lambda_2)/2)\)". I computed it for the rotation in plane (12) by \(a\), then plane (13) or (23) by \(b\), at \(a=b=\pi/4\). The Jacobian of \((G_{11},G_{22})\) is \((\lambda_1-\lambda_2)(\lambda_1+\lambda_2-2\lambda_3)/2\), which equals the printed expression. The Jacobian of \((d_1,d_2)\) carries a further \(\tau^{-2}\), so the expression becomes \(\tau^{-2}(\lambda_2-\lambda_1)(\lambda_3-(\lambda_1+\lambda_2)/2)\). Nonvanishing, which is all that is used, and the relabelling argument are unchanged.
- **s9.** The text has "\(G_{11}/\tau=\sum_{j}\lambda_{j}\lvert u_{1j}\rvert^{2}\)". Since \(G_{11}=\sum_j\lambda_j|u_{1j}|^2\), this becomes "\(G_{11}/\tau=\sum_{j}(\lambda_{j}/\tau)\lvert u_{1j}\rvert^{2}\)". The very next formula, \(t=(G_{11}/\tau-\lambda_3/\tau)/(\lambda_1/\tau-\lambda_3/\tau)\), is already normalised and agrees. The density \(2\min(t/\mu,(1-t)/(1-\mu))\) is unchanged: \(t=x_1+\mu x_2\) on the uniform simplex, and I re-derived it.

**No conclusion depends on the slips.** Every use is qualitative: strict variation, nonzero Jacobian, linearity and non-atomicity. The next paragraph (L3557) writes "\(\sum_j\lambda_j|u_{1j}|^2=G_{11}\)", which is correct, and refers to "the trace hyperplane" without a formula. It needs no change. I re-derived its exponent bounds \(-\tau/(\sigma^2\min g)\) and \(-\tau/(\sigma^2\max g)\) and its \(D=2\) tilt \(\beta\); both are correct.

**Verification.** `verify_138.py` item 5 checks the following symbolically or numerically:
- \(\sum d_i=1\);
- the \(\tau^{-2}\) form of \(P_2\);
- the \(\tau^{-2}\) Jacobian;
- the normalised linear form, checked with a random unitary;
- consistency with the \(D=2\) values \(5/8\) and \(1/2\).

Each correction has a tooth that rejects the old expression.

### Scope of items not bundled

The scan's L3506 (Kuriki–Numata) and L3542 (DHK, HC/IZ, process language) items are left to the separate SME-CONSULT citation package that the scan recommends. Neither is touched here, and the edits do not overlap them: s6–s9 are all on L3555. No NIT-register item is touched.

## Claim classification

- Item 1, \(16-\dim G_{\mathrm{int}}\) values 0, 1, 10, 15: established identity (linear algebra), within the paragraph's conditional assumptions (i)–(iii).
- Item 2, \((-11,86,40)\) recorded in sec:status-D: established identity (Gilkey \(a_2\) traces as pointwise algebraic identities, continuation not fixed), re-derived. "\(\mathcal W_C\), \(\delta_W\) not fixed for the truncation": unresolved step, unchanged.
- Item 3: the pointwise six-dimensionality of the infinitesimal holonomy algebra is the hypothesis of the corrected sentences. It is a conditional result within item 134's class (tree level, supplied backgrounds, simply connected base). "Real-analytic full holonomy implies infinitesimal holonomy full at every point" is a literature statement. It is not independently verified (secondary source only) and not used in the manuscript text.
- Item 4: the expansion of \(\nu_\pm\) is an established identity. The L563 consequence is a conditional result within item 136's class, unchanged.
- Item 5: the four normalisation identities are established (linear algebra). The paragraph's non-identifiability conclusions are established within the named subclass, unchanged.
- Problem labels (B, D, F, G all OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL): unchanged.

## Proposed changes

File: `chapters/appH-microscopic-proofs.tex` only. There are nine in-line replacements; in each, OLD occurs exactly once in appH and exactly once in all 30 `chapters/**/*.tex`, and NEW occurs zero times in PRE. The pinned bytes are in `sK-old.txt` / `sK-new.txt`, which are ASCII with no newline and no trailing whitespace. Everything outside each OLD span is kept byte-for-byte.

| pin | line (PRE) | OLD sha1 / B | NEW sha1 / B | Δ B |
|---|---|---|---|---|
| s1 | 2200 | 0b9eec00b5a01c494ffa954dc86fbb7269434803 / 59 | 8e7cd015940865882aed7edb01af8010233f3fa1 / 59 | 0 |
| s2 | 3360 | 41ad1c9f30ce4d43eb1d105d475bc0fe246bf42a / 38 | 4932986b7802741ebcd78c5a25a251f49b38c6fe / 146 | +108 |
| s3 | 1866 | 94672172ed3b57a7e399da4c2e86532897027d48 / 73 | fbdf4a07ac753134bf4dbbb2e53f0dbafbeca841 / 134 | +61 |
| s4 | 1868 | 4a99d50a961f9fb4362ef3e9b08ec87489e1a91e / 59 | 268e813853288595cbba86796fbf486a9c7b1953 / 120 | +61 |
| s5 | 561 | 4a6720ef48cc2b4cb3f72698be89b953df5a8fe4 / 91 | ae29016dac37a8112bd621161ca9f00e371ff859 / 112 | +21 |
| s6 | 3555 | a88aa4649efe9118be64e18b28884e005cb2f25a / 92 | ed024bb753eab68ee008babc3ab421a5b37f1875 / 113 | +21 |
| s7 | 3555 | 83c7a7ed571d1f0d478936f9098e671dfc31db8d / 39 | 4f434fd68e640594b755db106b998b040c8820ec / 36 | −3 |
| s8 | 3555 | a408010db9f55038ff67128b2dc474c2cccc76c3 / 88 | 03f28b2e83d74a0bb058393f26ebac18cac40c6c / 97 | +9 |
| s9 | 3555 | 4f1b2bddfb1f2309bccfc7175e7452b32b1d9da2 / 58 | 8d5b15a385fc8b760a774ce1cab943977e20c16a / 65 | +7 |

The OLD and NEW strings, verbatim:

```latex
s1 OLD: \(\mathrm{U}(1)\) it is \(4\), \(10\), \(15\) respectively.
s1 NEW: \(\mathrm{U}(1)\) it is \(1\), \(10\), \(15\) respectively.

s2 OLD: are not evaluated, so \(\mathcal W_C\)
s2 NEW: are not used here (they are recorded as pointwise identities, with the continuation not fixed, in Section~\ref{sec:status-D}), so \(\mathcal W_C\)

s3 OLD: On backgrounds of full holonomy the six \(\mathcal S_{cd}\) are generated
s3 NEW: On backgrounds whose infinitesimal holonomy algebra is \(\mathfrak{so}(3,1)\) at every point the six \(\mathcal S_{cd}\) are generated

s4 OLD: On a supplied background of full holonomy the configuration
s4 NEW: On a supplied background whose infinitesimal holonomy algebra is \(\mathfrak{so}(3,1)\) at every point the configuration

s5 OLD: the sum \(\nu_++\nu_-\) has no term of first order in \(n-1\) for any scale of the coupling
s5 NEW: the sum \(\nu_++\nu_-\) differs from \(2\nu_\ell\) only at second order in \(n-1\) for any scale of the coupling

s6 OLD: \(P_{2}=\sum_{j}\lambda_{j}^{2}-2(\lambda_{i}-\lambda_{j})^{2}\sin^{2}\theta\cos^{2}\theta\)
s6 NEW: \(P_{2}=\tau^{-2}\bigl(\sum_{k}\lambda_{k}^{2}-2(\lambda_{i}-\lambda_{j})^{2}\sin^{2}\theta\cos^{2}\theta\bigr)\)

s7 OLD: trace hyperplane \(\sum_{i}d_{i}=\tau\)
s7 NEW: trace hyperplane \(\sum_{i}d_{i}=1\)

s8 OLD: is \((\lambda_{2}-\lambda_{1})(\lambda_{3}-(\lambda_{1}+\lambda_{2})/2)\) at both angles
s8 NEW: is \(\tau^{-2}(\lambda_{2}-\lambda_{1})(\lambda_{3}-(\lambda_{1}+\lambda_{2})/2)\) at both angles

s9 OLD: \(G_{11}/\tau=\sum_{j}\lambda_{j}\lvert u_{1j}\rvert^{2}\)
s9 NEW: \(G_{11}/\tau=\sum_{j}(\lambda_{j}/\tau)\lvert u_{1j}\rvert^{2}\)
```

**Order and commutation.** The stated order is s1 → s9. The nine OLD spans are pairwise disjoint in PRE, and no NEW contains any OLD. As a result:
- every OLD keeps count 1 at every intermediate step;
- the result is order-independent.

The generator checks this mechanically: the reverse order, 200 random orders and a direct span splice all give byte-identical POST. Intermediate hashes in the stated order:

| after | sha1 | bytes |
|---|---|---|
| PRE | 2fcc0e50d4847178702b05d6a21c4bfc21089a9b | 922,635 |
| s1 | 83663baf6a25404879fae5690d9db04781a0494d | 922,635 |
| s2 | c67f1501789ba6333efb45d436efc1598cf8c51d | 922,743 |
| s3 | cec3dbfdffb18fefce2b920831997eaf71758bfc | 922,804 |
| s4 | 08c672b5b5068f355f998beca395a60fe4c83684 | 922,865 |
| s5 | 3d8e3805330581ab85d75d81aeea16e79a20ce8a | 922,886 |
| s6 | 0a8634cacf76be8597a55776656e5b586762841f | 922,907 |
| s7 | 369c001b999e6a47b66408f46775728a007ed5fe | 922,904 |
| s8 | 8b5e7fbfc41f1be53ac463621ab78ceff6f4c629 | 922,913 |
| s9 = POST | 90412cc2ab5863e3d59267b835f9e3d24930c237 | 922,920 |

**POST.** `appH-spliced-138-r1.tex`, sha1 90412cc2ab5863e3d59267b835f9e3d24930c237, 922,920 B (+285 = ΣΔ), 4,282 newlines (unchanged).
- Lines changed: 561, 1866, 1868, 2200, 3360, 3555.
- Line endings: all CRLF, with no bare LF.
- No trailing whitespace. The guard `[ \t]\r?\n` passes a positive-control self-test (`b"x \r\n"`, `b"x\t\n"`).
- Changed lines are ASCII. The 3 pre-existing non-ASCII bytes elsewhere are unchanged.
- Keyword counts are unchanged: `Status:` 11, `CRITICAL PATH` 11, `PROGRAMME CONDITIONAL` 54, `remains OPEN` 8, `remain open` 44, `remains open` 47, `CLOSED CONDITIONALLY` 1, `\label{` 16, `\cite{` 215.
- `\ref{` goes from 353 to 354; the added reference is `sec:status-D`, which is verified.

**Stale passages elsewhere.** None.
- The SU(4) count is mentioned nowhere else.
- "not evaluated" for the vector ghost appears only at L3360.
- "full holonomy" appears only at L1866 and L1868.
- The \(\nu_++\nu_-\) statement appears only at L561. The other "has no term of first order" at L423 concerns a different quantity, the Dirac holonomy contact, and is not touched.
- The \(\sum d_i\) formula appears only at L3555.

**Right margin.** The new inline math is breakable at top-level relations and binary operators. The longest piece, s6, is broken at "−" inside `\bigl(\bigr)`, which creates no group. The compile scan below shows no new Overfull box.

## Verification scripts

Folder: `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\138-appH-scan-corrections\`.

| file | sha1 | role |
|---|---|---|
| make_pins_138_r1.py | ae7adf2bd813c746deca6757ce7698f355c65636 | writes s1–s9 old/new pin files |
| make_138_r1.py | 4fb712f4843a84a2999f008466a5ddac6cb1de51 | PRE pin, counts, disjointness, ordered application with intermediate hashes, commutation, hygiene guards with positive controls, keyword invariance, writes POST |
| make_138_r1.out | | generator output (ends `ALL GENERATOR CHECKS PASS`) |
| verify_138.py | f0349d8d5eff340450f8024360de7c1b00c82ddd | sympy/numpy checks for items 1, 2, 4, 5 with mutation teeth |
| verify_138.out | | `FAILS 0`, `ALL PASS` (21 PASS lines, 8 of them TEETH) |
| probe_138_pdf.py | 680ca5f8ca73efbd5dae838e6390731cd8a2fefd | pdftotext probe counts |
| cert-138-r1.txt | | compile and whitespace certificate |
| appH-spliced-138-r1.tex | 90412cc2ab5863e3d59267b835f9e3d24930c237 | POST |

**Reproduction pack.** Run from `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\138-appH-scan-corrections`:

1. `python make_pins_138_r1.py` prints `wrote 9 pairs`. It is idempotent; the pin hashes are as in the table.
2. `python make_138_r1.py` expects:
   - `PRE 2fcc0e50... 922635`;
   - each `sK OLD count appH 1 chapters 1 | NEW count in PRE 0`;
   - the intermediate hashes as tabulated;
   - `commutation: reverse + 200 random orders + direct splice identical`;
   - `changed lines [561, 1866, 1868, 2200, 3360, 3555]`;
   - `POST 90412cc2ab5863e3d59267b835f9e3d24930c237 922920 lines 4282`;
   - `ALL GENERATOR CHECKS PASS`.
3. `python verify_138.py` expects:
   - `item 1 counts {'U(4)': 0, 'SU(4)': 1, 'SO(4)': 10, 'U(1)': 15}`;
   - `[eps^1](nu_+ + nu_-) = -2*l`, `[eps^1](... - 2 nu_l) = 0`, `[eps^2] = -g**2/l`;
   - Jacobian `(l1 - l2)*(l1 + l2 - 2*l3)/(2*(l1 + l2 + l3)**2)`;
   - `FAILS 0`, `ALL PASS`.
4. Compile cert (out of repo):
   - Copy `namcg-book7.tex chapters bib figs frontmatter graphic-*.png namcg-book.jpg namcg-cover2.pdf` to a scratch directory.
   - Replace `chapters/appH-microscopic-proofs.tex` with POST.
   - Run pdflatex, bibtex, pdflatex, pdflatex.
   - Expect rc 0 on every pass, 0 undefined, 0 multiply defined, 0 bibtex warnings, and a single `Overfull \hbox (1.215pt too wide) in paragraph at lines 3565--3566`. That is the baseline box: its line numbers are unmoved because there is no line-count change, and it is not on an edited line.
   - Expect 458 pages.
   - `python -I probe_138_pdf.py book.txt` on the pdftotext output expects every NEW probe at 1 and every OLD probe at 0. On a PRE build, the counts are reversed for every discriminating probe; this is the teeth.
5. Whitespace, build_check form:
   - Create a throwaway git repo with `core.autocrlf=input` and commit PRE as `appH.tex`.
   - Overwrite it with POST and run `git diff --check`. Expect rc 0 and no output; the diffstat is 6 insertions and 6 deletions.
   - Positive control: append `x \r\n`. Expect rc 2 and `trailing whitespace`.

## Decisions Taken

- **Item 3, citation clause.** The KN Thm II.10.8 content could be confirmed only through a fetched secondary source (Pálfia, arXiv:1208.5603, Sec. 13), not from the book itself. Per the dispatch preference, I took the qualifier-only form. Rejected alternative: keeping the "for example real-analytic ..." clause with `\cite{KobayashiNomizu1963}`, which would add a citation-backed claim whose primary support is unverified. The text stays true without it, and the clause can return through the SME citation package.
- **Item 5, normalisation direction.** I kept \(d_i=G_{ii}/\tau\) and normalised the four expressions. Rejected alternative: redefining \(d\) as unnormalised. That would conflict with the rank-one example \((1,0,\dots)\), the \(\rho\)-family "evaluated at \(d\)", and the \(D=2\) paragraph's values.
- **Item 5, scope.** The scan named two expressions; two more in the same paragraph (s8, s9) carry the same slip. I included them, because leaving them would make the paragraph internally inconsistent after s6 and s7. I also fixed the dummy-index clash in s6, since it is inside the same OLD string and is needed for the formula to be well formed. No conclusion changes.
- **Item 2 wording.** I adopted the scan's S3 smallest fix rather than the longer S2 variant. It is shorter, accurate and uses a verified label.
- **Item 4 wording.** I adopted the scan's fix unchanged; it is correct as derived above.
- **Item 1.** I adopted "\(1\), \(10\), \(15\)" unchanged.

## Milestone assessment

Routine. This is a correction package; no trigger applies.

## Status-label recommendation

The current critical-path list, from sec:ch17-done and the ledger, is A, B, C, D1, E, F, G-derived and N. Affected sections are B, D, F and G. All labels are unchanged, and no change is recommended.

## Author decision needed

None.

## Remaining open step

- The original targets of B, D, F and G are unaffected and remain OPEN.
- Follow-up packages:
  - an SME-CONSULT citation package for L3506 (Kuriki–Numata) and L3542 (DHK, HC/IZ, process language), as recommended by the scan;
  - optionally in the same package, re-adding "for example real-analytic backgrounds of full holonomy~\cite{KobayashiNomizu1963}" at L1866 once the SME confirms KN Vol. I Ch. II Thm 10.8 (infinitesimal holonomy equals restricted holonomy for analytic connections).
- The NIT register is untouched.

## Special instructions for the gatekeeper

- Re-hash live appH. It must be 2fcc0e50d4847178702b05d6a21c4bfc21089a9b / 922,635 B. If it has drifted, the generator asserts and stops; re-anchor before ACCEPT.
- Re-derive the s8 Jacobian yourself. I identified the construction as rotation (12), then (13) or (23), both at π/4. The printed expression matches the \((G_{11},G_{22})\) Jacobian for those planes and not for the other plane orders (see the computation in `verify_138.py`). If you read "the two-angle plane-rotation construction" differently, check that the \(\tau^{-2}\) relation between the \(G\) and \(d\) Jacobians still holds; it does for any construction, since \(\tau\) is fibre-constant.
- Do not let the item-3 text be read as asserting real-analytic generation. The manuscript text carries only the pointwise qualifier.
- Check that s2's parenthetical names sec:status-D correctly: the table at L1834 lies before `\section{Problem E: signature}` and after `\label{sec:status-D}` at L829.
- The OLD probe "has no term of first order" alone also matches L423, which is not touched. The discriminating probe includes "in n − 1 for any scale".
- No label change, no closer change, and no new mathematics beyond the corrections.
