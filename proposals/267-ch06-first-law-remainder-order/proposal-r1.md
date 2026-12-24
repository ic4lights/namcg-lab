# Proposal 267-ch06-first-law-remainder-order, round 1

Item type: M3 PRIOR-CLAIM-ERROR CORRECTION (finding F4 of `proposals/266-b-state-term-balance/review-r1.md`, kept as an outside item in `review-r2.md`). **Source-reading protocol 3(c) applies:** the package changes text inside Proposition `prop:ward` and next to Assumption `ass:EE` (ch06), and inside the proof of Lemma `lem:point` (ch07). A full gatekeeper scan is required.

## Result

1. **The error.** On the maximal slice, ξ is of order κℓ (eq:xi-RNC) and the slice volume is of order ℓ³. Both leading terms of the diamond first law are therefore O(ℓ⁴):
   - (2π/κ)∫dΣ ξ δ⟨T⟩ = (8π²/15) ℓ⁴ δ⟨T₀₀⟩(p) + …;
   - δA/(4G) at fixed volume = −(π/15) ℓ⁴ δG₀₀(p)/G + ….

   The manuscript gives remainders "+O(ℓ³)" in ch06 eq:HD-boost, eq:first-law and eq:first-law-zero (and the text at L173), in ch07 eq:deltaA-G and eq:mass-identity, and in appB L142. Each of these is larger than the terms it qualifies. Prop:ward says "to first order in ℓ". The ch07 proof of lem:point concludes that "the O(ℓ³) remainder cannot cancel it as ℓ→0", which does not follow: an O(ℓ³) term can dominate an ℓ⁴ integrand.

2. **What is established (own derivation, checked by exact sympy).** Take first-order variations about Minkowski spacetime, a diamond centered at p with unit timelike axis u, and smooth fields.
   - The ball moment of every smooth symmetric tensor is (4πκ/15) ℓ⁴ X(u,u)(p) + O(ℓ⁶). The ℓ⁶ coefficient is (4πκ/15)(ℓ²/14)ΔX(p). There are no odd powers.
   - The fixed-volume area change is −(4π/15) ℓ⁴ δG(u,u)(p) + O(ℓ⁶). The ℓ⁶ coefficient is −(π/105) ℓ⁶ Δ R⁽¹⁾_Σ(p), and there are no odd powers. A pure gauge perturbation gives exactly zero. The leading coefficient agrees with Jacobson 1505.04753 eq. (7), body-verified.
   - Mechanism: terms of odd degree in the normal coordinates integrate to zero over the ball and over its edge sphere.
   - So for conformal matter, whose entanglement variation has the displayed form, the remainder from expanding the variation about p is O(ℓ⁶). That is a relative factor ℓ²/L² below the leading terms.

3. **Where the order is not uniform.** For non-conformal matter, Jacobson conjectures an extra scalar term δX at order ℓ⁴, which "may carry ℓ dependence and can dominate at small ℓ" (body-verified quote, text after his eq. (21)). There the remainder is not of the stated form, and the first law stays within the conjecture already recorded in ch06 §sec:ch6-role (L51–53). About a curved background, the order of the remainder is stated as not derived.

4. **Repair of the ch07 proof (the conclusion still follows).**
   - Polarization gives a unit timelike axis u with m²T(u,u)(x₀) ≠ 0.
   - The ball moment gives the left side of eq:mass-identity as −(4πκ/15) ℓ⁴ m²T(u,u)(x₀) + O(ℓ⁶).
   - Dividing by ℓ⁴ and letting ℓ→0 gives a contradiction.
   - One added sentence covers an extra term that does not depend on the axis, such as Jacobson's scalar. Taking the difference between two axes removes it. The limit then makes m²T(u,u) independent of u, so m²T is proportional to η, and it vanishes because T is traceless.
   - The theorem's conclusion is unchanged. No weaker conclusion is needed.

No status, priority or completion label changes. Problem B stays OPEN, CRITICAL PATH and PROGRAMME CONDITIONAL.

## Target and status

- **Target.** Correct the stated remainder orders of the diamond first law and its downstream uses. This is a prior-claim error, not a ledger problem.
- **Problems touched.**
  - **Problem B** (appH L2200 ff.): "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL." ch17 L121–135 agrees: "CRITICAL PATH; OPEN"; Assumption ass:EE is "the physical engine of Theorem thm:mT"; "A result that holds only for conformal fluctuations must be flagged as such, because the tensor block is not conformal."
  - **Theorem thm:mT** (ch07) is listed in ch17 L34–35 among the conditional results.
  - **No discrepancy** between the ledger and ch17 was found for B.
- **Original target of B.** Derive δS_D = 0 at fixed volume from the microscopic action for the non-conformal tensor block. This item does not address it.
- **Dependencies.** ass:EE, prop:ward, eq:first-law, eq:deltaA-G (Hypothesis 6 of thm:mT), eq:xi-RNC, eq:RNC, eq:vol-exp.
- **Classification of the change.** DERIVED for the order statements in the stated setting (first order about Minkowski, smooth variations, conformal-matter form). The first law itself remains PROGRAMME-CONDITIONAL (ass:EE) and conjectural for non-conformal matter, as before.

## Source reading

- **Mode.** Digest + targeted reads. `make_digest.py --check` printed DIGEST CURRENT. appH was read from the working tree, which carries the accepted, uncommitted item 266.
- **Read in full:**
  - ch06 (all 461 lines);
  - ch07 L1–40, L120–330 and L436–452;
  - appB L1–12 and L110–170;
  - ch02 L395–425 (eq:RNC);
  - appH L2196–2215, L2725–2760 and L3600–3705 (item-266 moment lemma, unlabelled), L4100–4120, L4171–4196 and L4400–4406;
  - ch01 L260–272;
  - ch17 L28–38, L119–135, L660–668 and L704–710;
  - `review-r1.md` §Findings and `review-r2.md` F4 of item 266;
  - `reports/sme-scout-20261222-0934.md` §0–R2.
- **Not done.** No full scan of the chapters was performed. The gatekeeper's 3(c) full scan is required.

### Use sites checked (grep of `eq:HD-boost`, `eq:first-law`, `eq:first-law-zero`, `prop:ward`, `eq:ward`, `eq:deltaA-G`, `eq:mass-identity`, `lem:point`, and of `O(\ell^3)` / `O(\ell^{3})` / "first order in \(\ell")

| Site | Content | Change? |
|---|---|---|
| ch06 L155–162 eq:HD-boost | +O(ℓ³) | **yes** → O(ℓ⁶) |
| ch06 L169–173 | "absorbed into the O(ℓ³) remainder" | **yes** |
| ch06 L220–229 eq:first-law | +O(ℓ³) | **yes** → O(ℓ⁶) + new paragraph with eq:ball-moment |
| ch06 L238–247 eq:first-law-zero | "up to O(ℓ³)" | **yes** → O(ℓ⁶) |
| ch06 L252, L282, L366, L375, L383, L404–410, L424, L455 | cite first-law / ward with no order statement | no |
| ch06 L387–402 prop:ward | "to first order in ℓ" | **yes** |
| ch06 L104–107 eq:vol-exp | orders ℓ³, ℓ⁵, ℓ⁷ (absolute; consistent) | no (see Observation O2) |
| ch06 L418–419 Exercise 1 | "changes V(D) at order ℓ³" (correct, absolute) | no |
| ch07 L29, L142, L159, L209–213, L250–251, L286, L289, L305, L320–323, L442, L448 | references, no order statement | no |
| ch07 L175–180 eq:deltaA | O(ℓ³‖T‖, ℓ‖T‖²) against a leading ℓ²‖T‖: a valid (loose) bound, not larger than the leading term | no |
| ch07 L186–193 eq:deltaA-G | +O(ℓ³) | **yes** → O(ℓ⁶) |
| ch07 L199–203 hypotheses of eq:deltaA-G | "RNC to the order kept in eq:RNC" (eq:RNC has +O(x³); for the ℓ⁶ remainder the cubic Taylor term must be a homogeneous, hence odd, polynomial, i.e. a smooth metric) | **yes**, minimal |
| ch07 L213–219 eq:mass-identity | +O(ℓ³) | **yes** → O(ℓ⁶) |
| ch07 L258–270 proof of lem:point | invalid limit step | **yes**, repaired |
| appB L7, L133, L138 | references | no |
| appB L139–143 | "error is O(ℓ³) … order dropped in prop:ward" | **yes** |
| appB L145–146 | "exact for free fields in Rindler space" | no (Observation O1) |
| appH L3678, L3700, L4104, L4116, L4175, L4196, L4404, L4406 | use the first law / ward form, no O(ℓ³) statement. L4196 already uses "every unit timelike direction" and "up to a term ∝ η_{μν}", consistent with the repair. L3669 and L2742 already carry the correct O(ℓ⁶) / O(ℓ⁸) expansions. | no |
| ch01 L266 | cites prop:ward, no order | no |
| appH L5076–5084 | O(ℓ²) of an unrelated kernel series | no |

## Research and reasoning

### R1. Leading order of both terms

- **Matter term.** By eq:xi-RNC at t = 0, ξ = (κ/2ℓ)(ℓ² − r²)∂_t. With dΣ^μ = u^μ dV and a smooth X, expand X about p. A monomial of degree n contributes ∫₀^ℓ r^{n+2}(ℓ² − r²) dr ∝ ℓ^{n+5}/ℓ = ℓ^{n+4} times the sphere integral of the monomial. That integral vanishes for odd n. Hence
  - ∫ξ⁰X = (4πκ/15)ℓ⁴X(p) + (4πκ/15)(ℓ⁶/14)ΔX(p) + O(ℓ⁸);
  - the angular average of ½x^ix^j∂_i∂_jX is r²ΔX/6, and ∫(ℓ² − r²)r⁴ dr / ∫(ℓ² − r²)r² dr = (2ℓ⁷/35)/(2ℓ⁵/15) = 3ℓ²/7; together (3/7)(1/6) = 1/14.
  - Check A1–A4.
- **Area term.**
  - Write the induced 3-metric as δ + h with h smooth. Then δV = ½∫_ball tr h and δA = ½∮_{S_ℓ} σ^{ij}h_ij.
  - Restoring the volume by a change δℓ of the radius gives δA|_V = δA − (2/ℓ)δV.
  - Monomials of degree n give ℓ^{n+2}, and odd n vanish.
  - The ℓ⁴ coefficient is −(2π/15)R⁽¹⁾_Σ(p), with R⁽¹⁾ = ∂_i∂_jh_ij − Δh_kk.
  - The ℓ⁶ coefficient is −(π/105)ΔR⁽¹⁾_Σ(p). This reproduces appH L2742.
  - At fixed volume the flat round sphere is critical for the area. A first-order normal displacement f changes A by (2/ℓ)∫f and V by ∫f. So the choice between the coordinate ball and the geodesic ball does not matter at first order. Check B5: a pure-gauge h gives exactly 0.
  - A time displacement of the edge or slice changes area and volume only at second order.
  - The linearised Gauss/Hamiltonian constraint G⁽¹⁾₀₀ = R⁽¹⁾_Σ/2 holds identically for a general h_{μν}(t,x) (check C1). The background extrinsic curvature is zero, so the K² terms are second order.
  - Hence δA|_V = −(4π/15)ℓ⁴δG₀₀(p) + O(ℓ⁶). This is Jacobson eq. (7) for d = 4 (Ω₂ℓ⁴/(d²−1) = 4πℓ⁴/15).
- **Size of the error.**
  - The two leading terms of eq:first-law are (8π²/15)ℓ⁴δT₀₀ and −(π/15)ℓ⁴δG₀₀/G.
  - An additive O(ℓ³) is larger than both. Check A-T3: (I + εℓ³)/ℓ⁴ diverges.

### R2. Remainder order and its scope

- Within the conformal-matter form, every correction from expanding the variation about p is an integral of a smooth local density over the ball or the edge with an even weight. Hence it is O(ℓ⁶): relative ℓ²/L², with L the variation length.
- **Not claimed:**
  - (i) about a curved background. ξ is then only approximately conformal Killing, and the parity of its corrections is not derived here. Jacobson himself states "we neglected terms of order ℓ/L_curv in the geometry calculations" (discussion, body-verified).
  - (ii) entropy terms of other forms, such as higher-curvature or Wald edge terms. These are not counted in the remainder and are said to be "not counted in it".
  - (iii) non-conformal matter: Jacobson eq. (21) and the quote above. Casini–Galante–Myers 1601.00528 and Speranza 1602.01380 (scout R1) are said to give ℓ^{2Δ} and ℓ⁴ log ℓ terms. I did not read their bodies and do not cite them. The manuscript text stays at the body-verified Jacobson level ("may depend on ℓ and can dominate at small ℓ").
- In the ch06/ch07 setting the background is Minkowski at zeroth order (ch06 L93–95). Since δ⟨T⟩ is first order, the flat ξ suffices.

### R3. ch07 proof

- **Old step.** "Pair of indices … time orientation … definite sign … O(ℓ³) remainder cannot cancel" fails for two reasons:
  - (a) on Σ∩D the contraction dΣ^μξ^νT_{μν} selects only T(u,u), so "a pair of indices" must be replaced by a choice of axis u;
  - (b) with an O(ℓ³) remainder, the ℓ⁴ integral is not controlled.
- **Repair.**
  - (i) If m²T(x₀) ≠ 0, then m²T(u,u)(x₀) ≠ 0 for some unit timelike u. A quadratic form that vanishes on an open cone is zero (check D1).
  - (ii) The ball moment gives LHS = −(4πκ/15)ℓ⁴m²T(u,u) + O(ℓ⁶) (check D4).
  - (iii) Divide by ℓ⁴ and take ℓ → 0. This contradicts eq:mass-identity.
- **Robustness sentence.**
  - Suppose an axis-independent term is present, such as Jacobson's scalar. The difference of eq:mass-identity between two axes removes it. Then T(u,u) is constant on the unit hyperboloid, so T = −c₀η (check D2). Tracelessness forces c₀ = 0 (check D3).
  - Tooth D-T1: without tracelessness, T = η survives.
  - The sentence presupposes the conjectured form, with the remainder of the axis-dependent part still O(ℓ⁶). It is a conditional robustness remark inside the proof, not a new hypothesis of the theorem.
- **Why the ch07 hypothesis line changes.** eq:RNC is stated with +O(x³). If only that order is known, a cubic remainder term can give ℓ⁵. Smoothness makes the cubic Taylor term homogeneous, hence odd, so it integrates to zero. The hypothesis sentence therefore says "of a smooth metric, with leading terms eq:RNC".

### Literature

| Source | What I checked | Level |
|---|---|---|
| Jacobson, PRL 116, 201101 (2016), arXiv 1505.04753 (bib key `Jacobson2016`, already in the bib) | eq. (7) δA|_V = −Ω_{d−2}ℓ^d/(d²−1) G₀₀; eq. (19); eq. (21) scalar X; text after (21): "in general X may carry ℓ dependence and can dominate at small ℓ", "(21) refers only to the expectation value, and only to lowest order in the radius of the ball"; discussion "neglected terms of order ℓ/L_curv" | **Body-verified** (arXiv PDF v4 via pdftotext; arXiv abs page: journal ref Phys. Rev. Lett. 116, 201101, DOI 10.1103/PhysRevLett.116.201101) |
| Casini–Galante–Myers 1601.00528; Speranza 1602.01380; Jacobson–Visser 1812.01596 fn. 4 | Not cited in the payload | Not independently verified by me (scout summaries only) |

`citecheck` on a copy of the bib (`Jacobson2016`): `NO-IDENTIFIER  not independently verified`. The existing entry has no DOI or eprint field. Adding `doi = {10.1103/PhysRevLett.116.201101}` and `eprint = {1505.04753}` would let citecheck verify it, but that is a bib edit outside this correction. It is listed as an optional follow-up for the integrator or author. **No new BibTeX entry.**

## Claim classification

| Claim | Class |
|---|---|
| Both leading terms of eq:first-law are O(ℓ⁴); "+O(ℓ³)" exceeds them | established (derivation + A1–A4, B1–B2, A-T3) |
| eq:ball-moment with O(ℓ⁶) remainder (Minkowski, smooth X) | established (A1–A4, teeth A-T1, A-T2) |
| δA|_V = −(4π/15)ℓ⁴δG(u,u)(p) + O(ℓ⁶) (first order about flat, smooth) | established (B1–B5, C1); leading coefficient agrees with Jacobson eq. (7) |
| Remainder of eq:HD-boost / first-law / first-law-zero is O(ℓ⁶) for conformal-form matter, from the expansion about p | established in the stated setting; the first law itself is conditional (ass:EE, conformal form) |
| Order about a curved background | unresolved (stated as not derived) |
| Non-conformal: extra scalar at ℓ⁴, possibly ℓ-dependent and dominant | conjecture (Jacobson 2016, body-verified); unchanged scope of ch06 L51–53 |
| Repaired lem:point proof | established, given eq:mass-identity with O(ℓ⁶) remainder (Hypotheses 4 and 6) |
| Robustness to an axis-independent term | conditional on the conjectured scalar form (D2, D3) |
| thm:mT | unchanged: compatibility statement, conditional on ass:EE |

## Proposed changes

Exact source: `edits_r1.txt` (LF; converted to CRLF by the generator). There are 11 replace-once edits. Each OLD string occurs exactly once in PRE, and the generator asserts this.

### chapters/ch06-entanglement-equilibrium.tex (PRE sha1 b16db838b69c2a9f1a163b7308db940ad5c42a3d, 20384 B)

E1 (eq:HD-boost, L160–161):
```latex
   +H_{\mathrm{area}}
   +O(\ell^6).
```
replaces `+O(\ell^3).` in the same two lines.

E2 (L172–173). The old two lines `expansion on the diamond. Higher terms are absorbed into the` / `\(O(\ell^3)\) remainder and into the definition of \(H_{\mathrm{area}}\).` become:
```latex
expansion on the diamond. Higher terms are absorbed into the
remainder, whose order is stated after~\eqref{eq:first-law}, and into
the definition of \(H_{\mathrm{area}}\).
```
E3 (eq:first-law, L227–228): `+O(\ell^3).` → `+O(\ell^6).` (two-line OLD includes `+\frac{\delta A}{4\Geff}`).

E4. This inserts a new paragraph between L234 (`\(1/(4\Geff)\) is a name for the coefficient of \(\delta A\).`) and L236 (`Assumption~\ref{ass:EE} now reads`). Both boundary lines are kept.
```latex
Orders in \(\ell\) in~\eqref{eq:HD-boost}, \eqref{eq:first-law}
and~\eqref{eq:first-law-zero} are absolute at fixed variation, as
in~\eqref{eq:vol-exp}. Since \(\xi^\mu\) is of order \(\kappa\ell\)
by~\eqref{eq:xi-RNC} and the slice has volume of order \(\ell^3\),
both displayed terms of~\eqref{eq:first-law} are of order \(\ell^4\).
For first-order variations about Minkowski spacetime, take a diamond
centered at \(p\) with unit timelike axis \(u^\mu\), on whose maximal
slice, with \(r\) the distance from \(p\),
\(\xi^\mu=\kappa(\ell^2-r^2)u^\mu/(2\ell)\) and
\(\mathrm{d}\Sigma^\mu=u^\mu\,\mathrm{d}V\). Every smooth symmetric
tensor \(X_{\mu\nu}\) obeys
\begin{equation}
  \label{eq:ball-moment}
  \int_{\Sigma\cap D}
  \mathrm{d}\Sigma^\mu\,\xi^\nu X_{\mu\nu}
  =\frac{4\pi\kappa}{15}\,\ell^4\,X_{\mu\nu}(p)\,u^\mu u^\nu
   +O(\ell^6),
\end{equation}
because the terms of odd degree in the normal coordinates about \(p\)
integrate to zero over the ball. For the same reason the change of
\(A\) at fixed volume under a smooth first-order metric variation is
\begin{equation*}
  \delta A\big|_V
  =-\frac{4\pi}{15}\,\ell^4\,\delta G_{\mu\nu}(p)\,u^\mu u^\nu
   +O(\ell^6),
\end{equation*}
whose leading term is that of~\cite{Jacobson2016}. For conformal
matter, whose entanglement variation has the displayed form, the
corrections from expanding the variation about \(p\) are therefore of
order \(\ell^6\), a factor \(\ell^2/L^2\) below the displayed terms,
with \(L\) the length over which the variation changes; this is the
remainder in~\eqref{eq:HD-boost}, \eqref{eq:first-law}
and~\eqref{eq:first-law-zero}. Entropy terms of other forms are not
counted in it, and about a curved background its order is not derived
here. For non-conformal matter the entanglement variation is
conjectured to carry an additional scalar term at order \(\ell^4\),
which may depend on \(\ell\) and can dominate at small
\(\ell\)~\cite{Jacobson2016}. There the remainder is not of this
form, and~\eqref{eq:first-law} is the conjecture recorded in
Section~\ref{sec:ch6-role}.
```
E5 (L246): `up to \(O(\ell^3)\), for every small diamond and every allowed` → `up to \(O(\ell^6)\), …` (rest of the line kept).

E6 (prop:ward, L399). `  to first order in \(\ell\), at fixed \(V(D)\). The operator` becomes:
```latex
  up to the \(O(\ell^6)\) remainder of~\eqref{eq:first-law}, at
  fixed \(V(D)\). The operator
```
The statement of ass:EE (L70–83) is **not** touched.

### chapters/ch07-massless-tensor.tex (PRE sha1 70e4b582fa14882cfe4321b7791684ac94a2b48d, 20136 B)

E7 (eq:deltaA-G, L191–192): `+O(\ell^3).` → `+O(\ell^6).` (OLD includes `\,\mathcal{E}_{\mu\nu}[T]`).

E8 (L201). `coordinates to the order kept in~\eqref{eq:RNC}, fixed volume, and` becomes:
```latex
coordinates of a smooth metric, with leading terms~\eqref{eq:RNC},
fixed volume, and
```
E9 (eq:mass-identity, L216–218): `+O(\ell^3)` → `+O(\ell^6)`.

E10 (proof of lem:point, L260–269). The nine lines from `Suppose \(m_T^2 T_{\mu\nu}\) is not identically zero. Then there` to `\(O(\ell^3)\) remainder cannot cancel it as \(\ell\to 0\).` are replaced. `\begin{proof}` and `\end{proof}` are kept.
```latex
  Suppose \(m_T^2 T_{\mu\nu}\) is not identically zero, and let
  \(x_0\) be an event at which it is nonzero. A symmetric tensor
  whose contraction with every unit timelike vector vanishes is
  zero, so there is a unit timelike \(u^\mu\) with
  \(m_T^2T_{\mu\nu}(x_0)u^\mu u^\nu\neq0\). For diamonds centered at
  \(x_0\) with axis \(u^\mu\), Equation~\eqref{eq:ball-moment} gives
  the left-hand side of~\eqref{eq:mass-identity} as
  \[
    -\frac{4\pi\kappa}{15}\,\ell^4\,m_T^2T_{\mu\nu}(x_0)u^\mu u^\nu
    +O(\ell^6).
  \]
  Dividing by \(\ell^4\) and letting \(\ell\to 0\) contradicts
  \eqref{eq:mass-identity}. If the left-hand side carries in addition
  a term independent of the axis, as for the scalar term conjectured
  for non-conformal matter in Section~\ref{sec:ch6-first-law}, the
  difference of~\eqref{eq:mass-identity} for two axes at \(x_0\)
  removes it, and the same limit shows that
  \(m_T^2T_{\mu\nu}(x_0)u^\mu u^\nu\) does not depend on \(u^\mu\).
  Then \(m_T^2T_{\mu\nu}(x_0)\) is a multiple of \(\eta_{\mu\nu}\),
  which is zero because \(T_{\mu\nu}\) is traceless.
```

### chapters/appB-modular.tex (PRE sha1 fcf75e5aa65e7f9661f4ab9b480fd8485a2eaf57, 8789 B)

E11 (L140–142). The three old lines `\(\delta A/(4\Geff)\) after Chapter~8 has named \(\Geff\). The` / `error is \(O(\ell^3)\) in the diamond radius, which is the order` / `dropped in Proposition~\ref{prop:ward}.` become:
```latex
\(\delta A/(4\Geff)\) after Chapter~8 has named \(\Geff\). Both
terms of its first variation are of order \(\ell^4\) in the diamond
radius, and the error is of the order stated
after~\eqref{eq:first-law}, which is the order dropped in
Proposition~\ref{prop:ward}.
```

**appH: no change.**

**Labels.**
- New label: `eq:ball-moment`. `label_index.py` reports it UNDEFINED in PRE, and the generator finds it defined once in the spliced tree.
- Labels referenced and verified to exist: eq:HD-boost, eq:first-law, eq:first-law-zero, eq:vol-exp, eq:xi-RNC (ch07), sec:ch6-role, sec:ch6-first-law, eq:mass-identity, eq:RNC (ch02), prop:ward.
- Citation: `Jacobson2016` (existing key).

## Verification scripts

- `orders_check.py`, output in `orders_check.out`. Exact sympy checks:
  - A: ball moment;
  - B: fixed-volume area for general degree-5 h_ij, plus the gauge check;
  - C: linearised G₀₀ = R_Σ/2;
  - D: polarization, axis-independent scalar, tracelessness, leading coefficient of eq:mass-identity;
  - E: observation on eq:vol-exp.
  - Teeth: A-T1 (wrong ℓ⁶ coefficient 1/10 rejected), A-T2 (an odd-weighted ball gives ℓ⁵ ≠ 0), A-T3 (an additive εℓ³ makes (·)/ℓ⁴ diverge), B-T1 (−π/70 rejected), D-T1 (T = η survives without tracelessness), E-T1 (R_Σ/3 rejected).
- `make_payload_r1.py`, output in `make_payload_r1.out`. It is the kit-based generator:
  - it re-hashes the PRE pins live;
  - it parses the 11 edits and runs `check_payload` on every NEW fragment, with all kit positive controls;
  - it adds its own `html-entity` guard with a control, and a backslash-survival check (`escape_survival`) with a control that removes one command backslash;
  - it asserts each OLD count == 1 and applies `replace_once`;
  - it recomputes POST independently by `str.replace` on the decoded text and asserts equality;
  - it checks CRLF/BOM hygiene, that no `O(\ell^3)` is left in the three files, and that the new label is unique across the spliced tree.
- `cert_r1.out`: out-of-repo compile certificate of all three spliced files.
- Spliced files: `ch06-entanglement-equilibrium-spliced.tex`, `ch07-massless-tensor-spliced.tex`, `appB-modular-spliced.tex`.

### Reproduction pack (run from the repository root)

```
python proposals/267-ch06-first-law-remainder-order/orders_check.py
  expected: 22 PASS lines, last line "ALL PASS"; invariants: l^4 coeff 4*pi*kappa/15*X(p); l^6 coeff (4*pi*kappa/15)/14*Lap X(p);
            dA|_V l^4 coeff -(2*pi/15) R1(p), l^6 coeff -(pi/105) Lap R1(p); no odd powers; G00^(1) = R1_Sigma/2
python proposals/267-ch06-first-law-remainder-order/make_payload_r1.py
  expected: "payload guards: CLEAN" x11, "escape-survival: OK" x11, 241 CTRL-FIRED, 0 CTRL-DEAD, "GENERATOR OK"
  PRE  ch06 b16db838b69c2a9f1a163b7308db940ad5c42a3d 20384 B -> POST 063d762f8f9bab724e96ee8ad867506a3e8fc7ba 22561 B (+2177)
  PRE  ch07 70e4b582fa14882cfe4321b7791684ac94a2b48d 20136 B -> POST 55eb989d6d0ad59006190f87c7e8c711aa785bef 20684 B (+548)
  PRE  appB fcf75e5aa65e7f9661f4ab9b480fd8485a2eaf57  8789 B -> POST 0ad481d1d81b5f1c42b09a370c33728f50986423  8887 B (+98)
  per-edit deltas: +0,+38,+0,+2105,+0,+34 | +0,+19,+0,+529 | +98 ; label eq:ball-moment defined 1 time(s); stale O(\ell^3): 0
python scripts/payload_kit.py cert <scratch-outside-repo> \
  chapters/ch06-entanglement-equilibrium.tex=proposals/267-ch06-first-law-remainder-order/ch06-entanglement-equilibrium-spliced.tex \
  chapters/ch07-massless-tensor.tex=proposals/267-ch06-first-law-remainder-order/ch07-massless-tensor-spliced.tex \
  chapters/appB-modular.tex=proposals/267-ch06-first-law-remainder-order/appB-modular-spliced.tex \
  --probe "Orders in" --probe "whose leading term is that of" --probe "removes it, and the same limit shows"
  expected (CERT lines as obtained): rc=[0,0,0,0]; undefined citations 0, undefined references 0, multiply defined 0;
  Overfull hbox: total 0, > 2.0pt 0; 625 pages; probes 1/1/1; git diff --check rc=0, control FIRED; CERT PASS
```

The appH PRE pin was not used because appH is not edited. Its live sha1 at authoring was 85ed18dc29cb0a38d499d0f9831d4d2f8344acca (1,524,996 B, carrying item 266).

## Decisions Taken

- **D1. Write absolute "O(ℓ⁶)" in the equations, with one paragraph fixing the meaning.** Rejected alternatives:
  - "+⋯": this hides the order;
  - "relative O(ℓ²)" inside each equation: this is inconsistent with the absolute convention of eq:vol-exp.

  The O(ℓ⁶) claim is scoped in the paragraph: Minkowski background, smooth variation, conformal-matter form. That is the setting ch06 and ch07 actually use.
- **D2. Cite only Jacobson2016, which I body-verified.** CGM and Speranza are not cited because I have not read their bodies. The ℓ^{2Δ} and ℓ⁴ log ℓ statements are therefore not put in the manuscript, and the non-uniformity is stated at the level of Jacobson's own text. This needs no new BibTeX.
- **D3. Repair rather than weaken the ch07 proof.** The conclusion follows once the remainder is O(ℓ⁶). I added the axis-difference sentence because the tensor block is non-conformal (ch17 L131–133), so the Jacobson scalar term is exactly the case Hypothesis 4 must survive. The sentence shows that the conclusion survives an axis-independent term, which favours the full-GR route. appH L4196 already uses the same "up to a term ∝ η" structure.
- **D4. Edit the ch07 hypothesis line from "to the order kept in eq:RNC" to "of a smooth metric".** This is needed for the ℓ⁵ coefficient to vanish. It does not change a hypothesis of thm:mT, because hypothesis 6 refers to eq:deltaA-G.
- **D5. Do not change ass:EE.** None of the fixes requires changing its statement. The phrase "to first order in variations" in ass:EE concerns the order in δΦ, not in ℓ, and is correct.

## Milestone assessment

**M3 (PRIOR-CLAIM-ERROR correction).** This corrects a materially false order statement in merged text, including the limit step of the lem:point proof underlying thm:mT. It is not a breakthrough and it does not advance Problem B's missing step. The repaired proof does keep Theorem thm:mT's conditional conclusion valid as stated, and it is now also robust to Jacobson's scalar term.

## Status-label recommendation

- **Current critical-path set** (ch17 and the problem-ledger appendix): A, B, C, D1, E, F, G-derived, N.
- **Affected labels:** none. Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL, and thm:mT keeps its conditional character.

## Author decision needed

None for the package. The following observations are for separate items and do not block this one:
- **O1.** ch06 L169–170 and appB L145 say the boost form is "exact only for free fields in Rindler space". The Bisognano–Wichmann theorem holds for the vacuum of any Wightman QFT on the Rindler wedge, and the ball modular Hamiltonian of a flat-space CFT vacuum is also exact (Casini–Huerta–Myers; not fetched here). The sentence understates the theorem and misplaces "free". This is a possible PRIOR-CLAIM item. Not edited here (smallest text).
- **O2.** ch06 eq:vol-exp writes the ℓ⁵ term as −(4πℓ⁵/15)(⅓R + anisotropic Ricci terms). The exact RNC ball volume is −(4πℓ⁵/15)(R_Σ/6), with R_Σ = R + 2R₀₀ in spacetime terms (check E1, and Jacobson eq. (3): −Ω ℓ^{d+1}R/(6(d−1)(d+1))). The isotropic coefficient ⅓ is wrong in either reading of R. Absolute orders are unaffected. This is a possible coefficient correction for a separate item.
- **O3.** The `Jacobson2016` bib entry lacks a DOI and eprint, so citecheck returns NO-IDENTIFIER. Suggested fields: `doi = {10.1103/PhysRevLett.116.201101}`, `eprint = {1505.04753}`, `archivePrefix = {arXiv}` (verified on the arXiv abs page).

## Remaining open step

- **For this correction:** none, beyond review.
- **Still open, unchanged:**
  - the order of the remainder about curved backgrounds (parity of the approximate-CKV corrections);
  - the non-conformal first law (Jacobson's conjecture; the CGM and Speranza ℓ^{2Δ} terms, which a later package could cite after body verification);
  - Problem B's missing step itself: deriving fixed-volume tensor-block stationarity from the microscopic action.
- **Ranked follow-ups (derivation-first):**
  1. Body-verify CGM and Speranza and state which operator content NAMCG's tensor block has. If no relevant scalar with Δ < 2 couples, the ℓ⁴ scalar form is the generic case, and the axis-difference argument then covers it. This is positive data for Hypothesis 4.
  2. O2 coefficient fix.
  3. O1 wording.

## Special instructions for the gatekeeper

- **Full scan required (3(c)).** The package edits prop:ward and text adjacent to ass:EE.
- **Do not let the text assert:**
  - that the first law holds with an O(ℓ⁶) remainder for non-conformal matter or about curved backgrounds;
  - any CGM or Speranza result;
  - any change to ass:EE.
- **Re-check:**
  - (a) the ℓ⁶ coefficients at off-default inputs, e.g. replace DEG = 5 by 6 and confirm no ℓ⁷ term;
  - (b) that a time displacement of the edge and slice does not enter δA|_V at first order;
  - (c) that the "axis-independent term" sentence is read as conditional;
  - (d) the sign and normalization of dΣ^μ = u^μ dV against eq:first-law. Only the modulus of the leading coefficient matters for the proof.
- **Mechanics.** The kit's `start` and `closer` guards are disabled because these are in-line replace-once edits, not a paragraph splice. Every other kit guard ran with its control fired.
