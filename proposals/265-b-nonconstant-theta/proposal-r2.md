# Proposal 265-b-nonconstant-theta, round 2

## Result

Round 2 makes the wording changes asked for in review-r1 (ACCEPT WITH REQUIRED REVISIONS | M2 | none | first | OPEN 0/2). The mathematics is the same as in r1. I added no new derivation, so there is no new mathematics to re-review.

What the package establishes, now worded as the review requires:

1. **C1. An off-shell covariant Ricci identity.** It holds in the Poisson limit, on the Euclidean section with eta = delta, with four matrix coordinates, for every closed nondegenerate omega:

       Ric(G) = sym[-nabla nabla ln rho + Tq + T J - omega d(omega J)]

   - The proof is computer algebra over Q(theta1). The gatekeeper re-implemented it independently.
   - It reduces to (I2) of item 256 at the constant block.
2. **C3. The Einstein form, as an implication.** Where the tree-level equation J = 0 holds, Ein(G) = S. S is built from rho and the torsion. It is a function of the same omega, so it is **not an independent source**. The tree-level equation **implies** Ein = S; I have not shown that the two are equivalent. S is conserved where J = 0.
3. **C4-C5. Small balls.** For geodesic balls in hypersurfaces with K-bar(p) = 0:

       delta A|_V = (4 pi/15) l^4 delta Ein(n,n)(p) + O(l^6)

   - On delta rho = 0 and the linearised shell, this equals delta S(n,n)(p).
   - It is zero at the constant block.
   - It is nonzero at the two-jets tested at p (54 cases).
   - **I do not show** that every such two-jet extends to a solution near p of the tree-level equation and of its linearisation (F1, option (b)).
4. **C6-C7 (conditional).** Assume:
   - item 257's local expansion, extended to this background and to regions of Pi;
   - constant proper-time limits.

   Then the LUV^2 term is not stationary about nonconstant tree solutions, on the directions whose two-jets at p are of the kind tested.

   The factor (4 pi/15) l^4 is stated only as a ball integral. No stress tensor or modular Hamiltonian is identified with S.

**Net.** The positive sub-lemma is C1 together with its consequence C3. In this class, the microscopic tree-level equation implies an Einstein form Ein(G) = S for the emergent-metric candidate G, where S is a function of omega built from the dilaton rho and the torsion. Implication is all that is claimed: no independent source and no equivalence.

The bounded obstruction is M2, qualified to two-jets. Away from the constant block, the LUV^2 area term together with the tree-level equation does not give fixed-volume stationarity. This is shown at the tested two-jets at p, within H1-H8.

Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. Nothing is closed.

## Target and status

The target is unchanged from r1, and I re-read it for this round.

- **Problem.** Problem B, appH `sec:status-B`, L2199-2234.
- **Labels (L2203-2205).** "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL."
- **Original target (L2225-2234).** Derive delta S_D = 0 from the microscopic dynamics for the allowed fixed-volume variations, with the area term related to the emergent metric.
- **Chapter 17.**
  - L663-664 and L704-707: B counts as a lemma only if all three hold:
    - it holds without ass:EE;
    - the non-conformal tensor block is included;
    - ass:dictionary is not invoked.
  - L671-676: a result that still uses ass:dictionary is DERIVED only after A.
- **Dependencies.** F (c_A), A (ass:dictionary), E (ass:lorentzian), ass:emergent-op, ass:EE.
- **Discrepancies.** None between appH and ch17.
- **Classification.** PROGRAMME CONDITIONAL sub-lemma plus a bounded obstruction. This is not DERIVED.

## Source reading

Digest plus targeted reads; this is not a full scan.

- **PRE pins, re-hashed live this round.**
  - appH: `54c307bed6c549dda45b5718a149a777c1bd5cb4`, 1,511,349 B.
  - bib: `750790b3ac8285856d8625a875338139dc0f3a64`, 44,451 B.
  - Both are unchanged since r1.
- **Anchor.** `\paragraph{The interface-deformed cone operator (model classification; not closure).}` occurs exactly once, at PRE L3561.
- **Re-read for this round:**
  - review-r1.md in full;
  - my proposal-r1.md and JOURNAL.md;
  - appH L3126-3215, the paragraph on the relative heat trace for perturbed data, including the constant-rho sentence at L3182-3188 and its scope sentence at L3205-3215. I read this for O1.
- The r1 reads are unchanged: appH L2199-2915, L4210-4232, L7068-7069; ch17 L650-712; ledger ## 252-264.
- 3(c) is not triggered: the change is a pure insertion.
- No file was unreadable.

## Research and reasoning

The derivations are those of r1, sections R0-R7, and are unchanged: the identity and its proof, the (I2) reduction, the Einstein form, the small-ball constants, and the numerical nonvanishing. The gatekeeper re-derived C1, C3, the constant (4 pi/15) l^4 and the off-block nonvanishing independently (review-r1, checks 1-6). Below I explain only how each finding changes what is claimed.

**F1 (two-jets).** The nonvanishing evidence consists of two parts:
- background two-jets at p with J = dJ = 0 at p;
- direction two-jets at p with delta J = d delta J = 0 at p and delta rho vanishing to second order.

To conclude something about actual solutions near p, every such pair of two-jets would have to extend to a solution of the tree-level equation and of its linearisation. That needs formal integrability modulo the Noether identity (the gatekeeper saw rank 15 of 16 in the second derivatives of dJ) and then Cauchy-Kovalevskaya in a gauge. Option (a), supplying that argument, is new mathematics; following the orchestrator's instruction it is not attempted here. It is listed as an open relaxation below.

The payload now says:
- the extension "is not shown here";
- the iff-statement is against "the conditions imposed at p by the linearised tree-level equation";
- the entropy non-stationarity holds "whenever their two-jets at p are of the kind tested";
- the scope sentence lists the extension as not proved.

The pointwise sentence "every term of the change carries a factor V, nabla V or T of the background: it vanishes at the constant block ... and it does not vanish in general" stays as it was. It is a statement about delta S(n,n)(p) as a function of the two-jets at p, which is exactly what was computed. The inserted sentence two sentences later bounds what follows from it for solutions.

**F2 (implication, not equivalence; no independent source).** C1 gives Ein = S + (terms linear in J and dJ), identically in omega. So J = 0 on an open set implies Ein = S. The converse is not available: Ein - S = 0 is a condition on the J-terms, and I have not shown that it forces J = 0. S is a polynomial in the jets of the same omega, so calling it a "source" in the matter sense would be wrong. The payload now uses the review's snippet. The next sentence began "It gives Ricci flatness …"; after the snippet, which ends with "…equivalent to it", the pronoun "It" became ambiguous, so it now reads "The tree-level equation gives Ricci flatness …". This is the only edit not taken verbatim from a snippet, and it changes only the referent; the content is unchanged.

**F3 (no mixed term).** The proof needs Delta = L(j2) + Q(j1) with no j1 j2 term, because L is checked at j1 = 0. The reason is the derivative-weight count: Ric and each right-hand-side term carry exactly two derivatives at p, so a j1 j2 product (three derivatives) cannot occur (r1 R3(iii)). The payload now states this, using the review's snippet. "780 sums of two of them" is now "780 sums of two distinct first-derivative directions", that is, 40·39/2 pairs.

**F4 (extension of item 257 to Pi).** Item 257's readings are built for the chart slice. Here Pi is any hypersurface with K-bar(p) = 0. The premise is therefore extended twice: to this background, and to regions of Pi. Both extensions are now stated, in the Entropy sentence and in the scope list.

**F5 (neutral weight).** The energy-density phrase is withdrawn. The weight is stated only as the ball integral, and the payload says explicitly that S is not identified with any stress tensor or modular Hamiltonian. In the proposal I also dropped "plays the part of matter" (r1 R7) and "has exactly the form of a first-order energy density" (r1 Result 4). The open-avenue list keeps "S as a stress tensor" only as an untested question.

**O1 (pointer to L3182-3188): not applied.** Reasons:
1. The constant-rho sentence covers only the scalar and ghost operators, which are the Laplacian of G when rho is constant. It does not cover the connection sector.
2. Its own scope sentence (L3205-3209) says the parametrix remainder is not bounded there.
3. Its setting is "the setting of the preceding paragraph", the chart slice with data on the cover smooth across Pi. This package's Pi is any hypersurface with K-bar(p) = 0.
4. The directions tested here have delta rho vanishing only to second order at p, not on a neighbourhood. So even about a constant-rho-bar background, the varied G does not stay in the constant-rho class to which that sentence applies.

A clause in the scope sentence pointing there would read as partial coverage of the H7 premise for the tested directions. That coverage is not verified, so a one-clause pointer is not a "smallest-text, verifiable" change. I record the constant-rho-bar subclass as open relaxation 5. That route is a constant-rho-bar background with directions satisfying delta rho = 0 on a neighbourhood: V-bar = 0, and T-bar is nonzero in general.

**O2 (LF/CRLF).** r1 described `payload_src_r1.tex` as LF. In fact it is byte-identical to `payload_r1_crlf.tex`: CRLF, 92 line ends (checked in `recompute_r2_out.txt`: `payload_src_r1 == payload_r1_crlf: True CRLF 92`). In r2, `payload_src_r2.tex` is LF, 101 LF line ends, no CR, 9,116 B. `pk.to_crlf_payload` converts it to `payload_r2_crlf.tex`: CRLF, 102 line ends including the closing blank line.

**Literature.** Steinacker, arXiv:2002.02742 / JHEP 04 (2020) 111. The body was read in r1, and the gatekeeper re-read pp. 25-26. citecheck re-run this round: `Steinacker2020torsion VERIFIED doi ok; arxiv ok`. The payload's attribution sentence is unchanged.

### r1 -> r2 diff table (payload)

| # | r1 text (whitespace-normalized) | r2 text | Finding |
|---|---|---|---|
| 1 | "At a point both sides are affine in the second derivatives of \(\omega\) and quadratic in its first derivatives, with coefficients rational in the value of \(\omega\)." | the F3 snippet, verbatim | F3 |
| 2 | "on the 780 sums of two of them" | "on the 780 sums of two distinct first-derivative directions" | F3 |
| 3 | "The tree-level equation of the Yang--Mills term is therefore the Einstein equation of \(G\) with the source \(\mathfrak S\), built from \(\rho\) and the torsion." | the F2 snippet, verbatim | F2 |
| 4 | "It gives Ricci flatness …" | "The tree-level equation gives Ricci flatness …" | F2 (referent only, after the snippet) |
| 5 | (none) after "…while it vanishes for the constant block." | the F1(b) snippet "That every such two-jet … is not shown here." | F1 |
| 6 | "which the linearised tree-level equation does not imply" | "which the conditions imposed at \(p\) by the linearised tree-level equation do not imply" | F1 |
| 7 | "With the local expansion of the paragraph on locality of the \(\LUV^2\) term for this background and constant proper-time limits" | the F4 snippet, verbatim | F4 |
| 8 | "…not stationary on the directions with \(\delta\rho=0\) that solve the linearised equation." | "…that solve the linearised equation, whenever their two-jets at \(p\) are of the kind tested." (the snippet's trailing comma becomes the full stop that ends the sentence) | F1 |
| 9 | "Its change has the form of a first-order energy density at \(p\) weighted by \(\tfrac{4\pi}{15}\ell^4\), the integral of … radius \(\ell\)." | the F5 snippet, verbatim | F5 |
| 10 | "the local expansion and the proper-time limits stated" | "the local expansion, its extension to \(\Pi\) and the proper-time limits stated" | F4 |
| 11 | "They do not prove the local expansion about nonconstant backgrounds, do not compute …" | "They do not prove the extension of two-jets at \(p\) to solutions near \(p\), or the local expansion about nonconstant backgrounds, do not compute …" (snippet verbatim with its list comma; "or" added for the grammar of the list) | F1 |
| — | everything else, including the title, the displays, the attribution and the closing status sentence | unchanged apart from line reflow | — |

### r1 -> r2 diff table (proposal text)

| Location | Change | Finding |
|---|---|---|
| Result 2 / C3 | "derived to be the Einstein equation of G with a source" becomes "implies Ein = S; S not an independent source; equivalence not shown" | F2 |
| Net paragraph | "fix the geometric side … as an Einstein equation with a derived torsion source" becomes "implies an Einstein form … implication only" | F2 |
| Result 3 / C5, Milestone | "nonzero in general" is qualified to "at the tested two-jets at p"; the extension is not shown | F1 |
| Result 4, R7, D6 | energy-density and "plays the part of matter" wording removed | F5 |
| C6, Remaining step 2 | extension of item 257 to Pi added | F4 |
| Hypothesis class | H1-H8 copied verbatim from review-r1 | review |
| Open avenues | re-ranked following review-r1; option (a), the two-jet extension, added | F1 / directive |
| Source reading | LF/CRLF description corrected | O2 |

## Claim classification

| # | Claim | Tier |
|---|---|---|
| C1 | Off-shell identity Ric = sym[-nabla nabla ln rho + Tq + T J - omega d(omega J)] for every closed nondegenerate omega (Poisson limit, Euclidean, eta = delta, four coordinates) | established: computer-assisted proof over Q(theta1), independently re-implemented by the gatekeeper |
| C2 | Its linearisation is (I2) | established |
| C3 | Where J = 0 on an open set, Ein(G) = S and nabla.S = 0. S is a function of the same omega, not an independent source. The tree-level equation implies Ein = S; equivalence is not shown. S does not vanish at random two-jets with J = dJ = 0 at a point | established (implication); nonvanishing numerical at two-jets |
| C4 | delta A\|_V = (4pi/15) l^4 delta Ein(n,n)(p) + O(l^6), for geodesic balls in hypersurfaces with K-bar(p) = 0 | established (Gray + Gauss) |
| C5 | On delta rho = 0 and the linearised shell, the bracket is delta S(n,n)(p); every term carries a background factor; it is zero at the constant block and nonzero at the tested two-jets at p (54 cases). Vanishing over all hypersurfaces and points is equivalent to delta S = 0, which the conditions imposed at p by the linearised equation do not imply | structure established; nonvanishing numerical at two-jets; extension of two-jets to solutions near p **unresolved** |
| C6 | LUV^2 entropy change = c_A (4pi/15) l^4 delta S(n,n)(p); not stationary about nonconstant tree solutions on directions whose two-jets at p are of the kind tested | conditional: item 257's local expansion extended to this background and to regions of Pi, constant proper-time limits, ass:dictionary, ass:emergent-op, ass:lorentzian, plus the two-jet qualifier |
| C7 | Stationarity needs the other terms of delta S_D to supply minus that change at order l^4. (4pi/15) l^4 is the ball integral of (l^2 - r^2)/(2l); no stress tensor or modular Hamiltonian is identified with S | conditional on C6; the compensating term is unresolved |
| C8 | The whole-plane w-cover carries no new datum for a nonconstant radial Theta^{12} | established for A_G(Sigma); route justification only, not in the payload |

## Proposed changes

### chapters/appH-microscopic-proofs.tex

**Insertion only.** No existing sentence is replaced or removed.
- **Anchor:** `\paragraph{The interface-deformed cone operator (model classification; not closure).}`. It occurs exactly once (PRE L3561); the generator and the recompute both assert this.
- **Placement:** immediately before the anchor, which is directly after the item 257-264 run of Problem B paragraphs.
- **Payload:** `payload_r2_crlf.tex`, sha1 `480e3cbf4808454777adaead689c788f3c87f702`, 9,219 B, 102 CRLF.
  - It is ASCII, with no bare LF or CR, and ends `L.\r\n\r\n`.
- **Source:** `payload_src_r2.tex` (LF), reproduced verbatim below.
  - The LaTeX block below equals the payload, except that the payload has CRLF line ends and a closing blank line.

**Labels.** No new labels. The references are unchanged from r1, each defined once:

| Label | Defined at |
|---|---|
| `sec:status-F` | appH L6262 |
| `eq:Smatrix` | ch03 L143 |
| `ass:dictionary` | ch03 L346 |
| `ass:EE` | ch06 L71 |
| `ass:emergent-op` | ch08 L288 |
| `ass:lorentzian` | ch04 L328 |

The cert reports 0 undefined references and 0 multiply defined. There is one new citation key, `Steinacker2020torsion`.

```latex
\paragraph{The fixed-volume area change about nonconstant backgrounds: the Einstein tensor of \(G\) and the torsion source (derivation within the class; bounded obstruction; not closure).}
The small-ball statements of the paragraphs on small balls in a reflection plane and on locality of the \(\LUV^2\)
term are first order about the constant block. Keep the Poisson limit, the Euclidean section with \(\eta=\delta\), four
matrix coordinates, a closed nondegenerate \(\omega=\Theta^{-1}\), \(G=\omega^{\mathrm T}\omega\), so that
\(G^{-1}=\Theta\Theta^{\mathrm T}\), \(\rho=\lvert\operatorname{Pf}\omega\rvert\), \(V_\mu=\partial_\mu\ln\rho\), the
tree-level current \(\mathfrak J^\nu=\rho^{-1}\partial_\mu(\rho G^{\mu\nu})\) of the paragraph on Moser variables below, and
the coframe \(e^A{}_\mu=\omega_{\mu A}\) with the torsion \(T_{\lambda\mu\nu}\) of the paragraph on the
connection-sector term \(X\) as a torsion invariant in Section~\ref{sec:status-F}, for which \(T^A{}_{\mu\nu}=-\partial_A\omega_{\mu\nu}\) since
\(\omega\) is closed. Indices of \(T\) are raised with \(G\), and the repeated index \(\alpha\) in
\(\omega_{\mu\alpha}\partial_\alpha\) is summed with \(\delta\), as for the matrix index. For every such \(\omega\), at
every point and with no field equation imposed, the Ricci tensor of \(G\) is the symmetric part of
\[
  -\nabla_\mu\nabla_\nu\ln\rho+\mathfrak T_{\mu\nu}+T_{\mu\nu\lambda}\mathfrak J^\lambda
  -\omega_{\mu\alpha}\,\partial_\alpha\bigl(\omega_{\beta\nu}\mathfrak J^\beta\bigr),
\]
where \(\mathfrak T_{\mu\nu}\) is the symmetric part of
\[
  \tfrac14T_{\mu\alpha\beta}T_\nu{}^{\alpha\beta}-\tfrac12T_{\alpha\beta\mu}T^{\alpha\beta}{}_\nu
  -\tfrac12T_{\alpha\mu\beta}T^{\beta}{}_\nu{}^{\alpha}-T_\mu{}^{\alpha\beta}T_{\alpha\nu\beta} .
\]
At a point every term carries two derivatives, so both sides are the sum of a linear form in the second
derivatives of \(\omega\) and a quadratic form in its first derivatives, with no mixed term and with coefficients
rational in the value of \(\omega\). Every term is covariant under a constant rotation of
\(\mathrm O(4)\) that acts on the chart and the matrix index together, and invariant under \(\omega\mapsto c\,\omega\)
for a constant \(c\), so the value of \(\omega\) may be taken in block form with \(\theta_2=1\). In exact arithmetic
over the rational functions of \(\theta_1\) the identity then holds on 80 directions that span the second
derivatives, on 40 directions that span the first derivatives and on the 780 sums of two distinct first-derivative
directions, which proves it (computer algebra); with \(\tfrac13\) in place of \(\tfrac14\), or with the sign of the
last term reversed, it fails.
About the constant block \(T\) and \(\mathfrak J\) are of first order, so \(\mathfrak T\) and the term in
\(T\mathfrak J\) are of second order, \(-\nabla_\mu\nabla_\nu\ln\rho\) becomes
\(\tfrac12\partial_\mu\partial_\nu\tau\), and the identity reduces to the linearised Ricci tensor of the paragraph on
small balls in a reflection plane. For the frame of the IKKT model on a cosmological quantum space-time, an analogous
expression of the Ricci tensor through the torsion on the shell, written as Einstein equations with an
energy-momentum tensor quadratic in the torsion, is Equations~(5.69)--(5.73) of~\cite{Steinacker2020torsion}; the
identity above is for the Poisson limit of the coordinate matrices of Equation~\eqref{eq:Smatrix} and holds off the
shell.

\emph{Einstein form.} Where \(\mathfrak J=0\) on an open set, the identity and its trace give
\[
  R_{\mu\nu}-\tfrac12G_{\mu\nu}R=\mathfrak S_{\mu\nu},\qquad
  \mathfrak S_{\mu\nu}=-\nabla_\mu\nabla_\nu\ln\rho+\tfrac12G_{\mu\nu}\Box_G\ln\rho+\mathfrak T_{\mu\nu}
  -\tfrac12G_{\mu\nu}G^{\alpha\beta}\mathfrak T_{\alpha\beta},
\]
and \(\nabla^\mu\mathfrak S_{\mu\nu}=0\) there by the contracted Bianchi identity. Where the tree-level equation of
the Yang--Mills term holds, the Einstein tensor of \(G\) is therefore
\(\mathfrak S\), built from \(\rho\) and the torsion; \(\mathfrak S\) is a function of the same \(\omega\) and not an
independent source, and the equation implies \(R_{\mu\nu}-\tfrac12G_{\mu\nu}R=\mathfrak S_{\mu\nu}\) without being
shown equivalent to it. The tree-level equation gives Ricci flatness to first order about the constant block on
\(\delta\rho=0\), where \(\mathfrak S\) has no first-order part, and not in general: at random two-jets with
\(\mathfrak J=\partial\mathfrak J=0\) at a point, \(\mathfrak S\) does not vanish there.

\emph{Small balls.} Let \(\bar\omega\) solve the tree-level equation near \(p\), let \(\Pi\) be a hypersurface through
\(p\) whose extrinsic curvature for \(\bar G\) vanishes at \(p\), for example the one swept by the geodesics of
\(\bar G\) tangent to it at \(p\), with unit normal \(n\), and let \(D\subset\Pi\) be a geodesic ball of radius \(\ell\)
about \(p\). The expansions of the volume and the area of small geodesic balls of a three-metric hold about every smooth
background, so at first order the area change at fixed volume is
\(-\tfrac{2\pi}{15}\ell^4\delta R_\Pi(p)+O(\ell^6)\), and by the Gauss equation, whose extrinsic terms are quadratic and
have no first-order part at \(p\),
\[
  \delta A_G(\partial D)\big|_V=\frac{4\pi}{15}\,\ell^4\,
  \delta\bigl[(R_{\mu\nu}-\tfrac12G_{\mu\nu}R)\,n^\mu n^\nu\bigr](p)+O(\ell^6).
\]
On the directions with \(\delta\rho=0\) that solve the linearised tree-level equation near \(p\) the bracket is
\(\delta[\mathfrak S_{\mu\nu}n^\mu n^\nu](p)\). There \(\delta(\nabla_\mu\nabla_\nu\ln\rho)\) is
\(-\delta\Gamma^\lambda_{\mu\nu}V_\lambda\), so every term of the change carries a factor \(V\), \(\nabla V\) or
\(T\) of the background: it vanishes at the constant block, where the statement of the paragraph on small balls in a
reflection plane is recovered, and it does not vanish in general. At exact rational two-jets of \(\bar\omega\) with
\(\mathfrak J=\partial\mathfrak J=0\) at \(p\) and with zero extrinsic curvature of the slice \(x^2=0\) at \(p\), on
first-order directions computed in floating point with \(\delta\rho\) vanishing to second order and \(\delta\mathfrak J\) to first order at
\(p\), the curvature \(\delta R_\Pi(p)\) of the slice equals \(-2\,\delta[\mathfrak S_{\mu\nu}n^\mu n^\nu](p)\) and
is not zero, while it vanishes for the constant block. That every such two-jet of \(\bar\omega\) and of the direction
is the two-jet at \(p\) of a solution near \(p\) of the tree-level equation and of its linearisation is not shown
here. Over all such hypersurfaces through all points, the fixed-volume area changes at order \(\ell^4\) therefore
vanish on these directions if and only if \(\delta\mathfrak S=0\), which the conditions imposed at \(p\) by the
linearised tree-level equation do not imply.

\emph{Entropy.} With the local expansion of the paragraph on locality of the \(\LUV^2\) term, extended to this
background and to regions of the hypersurface \(\Pi\), and constant proper-time limits, the \(\LUV^2\) term of \(S_D\)
is the coefficient of \(A_G(\partial D)\) recorded there times \(A_G(\partial D)\), and its first-order change at
fixed volume on these balls is that coefficient times
\(\tfrac{4\pi}{15}\ell^4\,\delta[\mathfrak S_{\mu\nu}n^\mu n^\nu](p)\). About a nonconstant solution of the tree-level
equation the \(\LUV^2\) term is therefore not stationary on the directions with \(\delta\rho=0\) that solve the
linearised equation, whenever their two-jets at \(p\) are of the kind tested. The factor \(\tfrac{4\pi}{15}\ell^4\) is
the integral of \((\ell^2-r^2)/(2\ell)\) over a flat ball of radius \(\ell\);
no stress tensor or modular Hamiltonian is identified with \(\mathfrak S\) here.
Stationarity of \(\delta S_D\) on these directions requires the other terms of \(\delta S_D\) to supply minus that
change at order \(\ell^4\); no such term is computed here.

These statements are for the Poisson limit, the Euclidean section with \(\eta=\delta\), four matrix coordinates, the
Yang--Mills term for the tree-level equation, backgrounds that solve it near \(p\), first order about them, geodesic
balls in hypersurfaces with vanishing extrinsic curvature at \(p\) to order \(\ell^4\), and, for the entropy, the local
expansion, its extension to \(\Pi\) and the proper-time limits stated. The balls are regions of the chart of the
Poisson limit, which uses
Assumption~\ref{ass:dictionary}; their identification with the diamonds of Assumption~\ref{ass:EE}, like that of \(G\)
with the emergent metric, uses Assumption~\ref{ass:emergent-op}, and the reading of \(\Pi\) as a time slice uses
Assumption~\ref{ass:lorentzian}. They do not prove the extension of two-jets at \(p\) to solutions near \(p\), or the
local expansion about nonconstant backgrounds, do not compute a
term of the state, the cover \(w\) for nonconstant \(\Theta\) or a bounded-region subsystem of the matrix algebra for
nonconstant \(\Theta\), and do not treat the Lorentzian signature, the order-\(\LUV\), logarithmic and finite terms or
second order; they do not derive Assumption~\ref{ass:EE}. Problem~B remains open and PROGRAMME CONDITIONAL.
```

**Stale passages elsewhere: none.** The review confirmed this: items 254-257 are constant-block statements, and their scope sentences exclude nonconstant backgrounds.

### bib/namcg.bib

The entry is unchanged from r1. It is appended with `append_bib`.
- `bib_payload_r2_crlf.bib` is byte-identical to `bib_payload_r1_crlf.bib`: sha1 `7624cb67612750c009a202488bdcd1dcb3239f39`, 413 B.
- BIB PRE: `750790b3ac8285856d8625a875338139dc0f3a64`, 44,451 B.
- BIB POST: `f41cd0c0461d0c7574b3d0dd38da216a6cd87629`, 44,866 B.

```bibtex
@article{Steinacker2020torsion,
  author  = {Steinacker, Harold C.},
  title   = {Higher-spin gravity and torsion on quantized space-time in matrix models},
  journal = {Journal of High Energy Physics},
  volume  = {2020},
  number  = {4},
  pages   = {111},
  year    = {2020},
  doi     = {10.1007/JHEP04(2020)111},
  eprint  = {2002.02742},
  archivePrefix = {arXiv},
  primaryClass  = {hep-th}
}
```

`python scripts/citecheck.py proposals/265-b-nonconstant-theta/namcg-spliced-r2.bib Steinacker2020torsion` gives `Steinacker2020torsion        VERIFIED       doi ok; arxiv ok`. The citecheck confirms the record. The support for the claim comes from the body read in r1, which the gatekeeper re-read.

## Verification scripts

**r1 mathematics scripts, unchanged and not re-run for r2.** The mathematics is unchanged, and the gatekeeper reproduced them in review-r1. The r1 reproduction pack still applies verbatim:
- `prove_identity_field.py L / Q a b / teeth`
- `verify_identity_exact.py 10`
- `check_einstein_onshell.py`
- `check_ball_constants.py`
- `variation3.py`
- `exact_example.py 5 0 1 3`

**New r2 files.** The r1 artifacts are kept and not overwritten.

| File | What it does |
|---|---|
| `payload_src_r2.tex` | payload source (LF) |
| `make_payload_r2.py` | generator. It pins PRE and runs: all kit guards with their positive controls; the HTML-entity guard and its control; backslash survival and its control; the review-snippet presence check (5 fenced snippets parsed from review-r1.md plus 5 inline strings, each also asserted to occur in review-r1.md) and its control; NEED placement (4 strings) and its control; the forbidden withdrawn-r1 wording (9 phrases, each asserted present in r1 and absent in r2); the quote check and its control; the splice; and the bib append with the INS pin asserted |
| `make_payload_r2_out.txt` | generator output |
| `recompute_r2_out.txt` | independent POST recompute, plus the O2 byte facts |
| `cert_r2_out.txt` | out-of-repo certificate with both spliced files |
| `payload_r2_crlf.tex`, `bib_payload_r2_crlf.bib`, `appH-spliced-r2.tex`, `namcg-spliced-r2.bib` | generated files |

### Reproduction pack

```
cd C:/Users/redgi/Projects/namcg-lab@gpu
python proposals/265-b-nonconstant-theta/make_payload_r2.py
  anchor count: 1
  payload guards: CLEAN ; CTRL-FIRED bom bare-lf bare-cr control-byte double-blank trailing-ws label:no-such-label-kit
    display-balance inline-balance brace-balance long-inline non-ascii start closer closer-count closure-claim
    process-language cite:NoSuchKeyKit1999 new-label escape-tail inline-split double-backslash-cmd orphan-name html-entity
  backslash survival: CLEAN; CTRL-FIRED backslash-survival
  review snippets: 5 fenced + 5 inline present verbatim (whitespace-normalized); CTRL-FIRED snippet-missing
  NEED placement: 4 CLEAN; CTRL-FIRED need-missing
  forbidden r1 wording: 9 phrases, each present in r1 and absent in r2; CTRL-FIRED forbidden (r1 payload trips all 9)
  quoted numbers: ['0','1','15','2','4','40','5','6','69','73','780','80'] all sourced; CTRL-FIRED unsourced-number
  PRE   sha1 54c307bed6c549dda45b5718a149a777c1bd5cb4  1511349 B
  INS   sha1 480e3cbf4808454777adaead689c788f3c87f702  9219 B  CRLF=102
  POST  sha1 6f43d09160d8c32a2de68688978f2a1cd94162cc  1520568 B
  anchor PRE line 3561, POST line 3663 ; payload POST lines 3561-3662
  bib guards: CLEAN ; BCTRL-FIRED bib-non-ascii bib-bare-lf bib-trailing-ws bib-end bib-key bib-brace
  BIB PRE  sha1 750790b3ac8285856d8625a875338139dc0f3a64  44451 B
  BIB INS  sha1 7624cb67612750c009a202488bdcd1dcb3239f39  413 B
  BIB POST sha1 f41cd0c0461d0c7574b3d0dd38da216a6cd87629  44866 B
independent recompute pre[:i]+payload+pre[i:] (recompute_r2_out.txt):
  POST 6f43d09160d8c32a2de68688978f2a1cd94162cc 1520568 == spliced file True
  BIB POST f41cd0c0461d0c7574b3d0dd38da216a6cd87629 44866 == spliced True
python scripts/payload_kit.py cert <scratch outside repo> \
   chapters/appH-microscopic-proofs.tex=proposals/265-b-nonconstant-theta/appH-spliced-r2.tex \
   bib/namcg.bib=proposals/265-b-nonconstant-theta/namcg-spliced-r2.bib \
   --probe "without being shown equivalent" --probe "of the kind tested"
  sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
  undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
  bibtex Warning--: 0 ; Overfull hbox: total 0, > 2.0pt 0, max 0.000pt ; 623 pages
  probes 1 / 1 ; git diff --check rc=0 ; control FIRED ; scratch trees removed: True ; CERT PASS
python scripts/citecheck.py proposals/265-b-nonconstant-theta/namcg-spliced-r2.bib Steinacker2020torsion
  Steinacker2020torsion        VERIFIED       doi ok; arxiv ok
```

The only new numbers in r2 are hashes and sizes, all produced by the scripts above. The payload's digit runs are the same set as in r1, with the same provenance table (see the generator).

## Decisions Taken

- **D-r2-1 (F1).** I took option (b), as the orchestrator directed, and applied the four edits verbatim.
  - Option (a), the formal-integrability and Cauchy-Kovalevskaya extension argument, was rejected for this round: it is new mathematics and would need a fresh review. It is listed as open avenue 6.
- **D-r2-2 (F2 follow-on).** "It gives Ricci flatness" became "The tree-level equation gives Ricci flatness".
  - Reason: after the snippet the pronoun's referent was ambiguous.
  - Rejected alternative: leaving "It", which would read as "S" or "the identity".
- **D-r2-3 (F1 list grammar).** The snippet is inserted with its own comma, and "or" is added before "the local expansion".
  - Rejected alternative: an asyndetic "do not prove A, B, do not compute", which reads as a broken list.
- **D-r2-4 (F1 entropy).** The snippet's trailing comma is used as the sentence-final full stop, because the r1 sentence ended at "linearised equation".
- **D-r2-5 (O1).** No pointer was added, for the four reasons in Research (O1). The constant-rho-bar subclass is open avenue 5.
- **D-r2-6 (title).** The title "the torsion source" is kept.
  - Reason: the F2 snippet now states in the body that S is not an independent source. The title names S's ingredients, not an independence claim. The review did not flag the title.
  - If the gatekeeper prefers, "the torsion term" is a one-word swap; no other text depends on the title.
- **D-r2-7 (avenue ranking).** I adopted review-r1's ranking, which puts the one-loop source first. It is positive-aimed: the induced rho R and kappa_X rho^2 X terms enter at exactly the order LUV^2 of the defect. Following the 2026-11-20 directive, the extension argument (a) sits below the positive-aimed avenues, because it only firms up the obstruction.
- **Unchanged from r1:** D1-D5. D6 now reads: "No Jacobson input. (4pi/15) l^4 is stated only as a ball integral; S is not identified with a stress tensor or modular Hamiltonian."

## Milestone assessment

**M2**, as the gatekeeper assessed in review-r1, with the two-jet qualifier. The gatekeeper decides.

- **The obstruction.** The route "LUV^2 area term alone + tree-level equation => fixed-volume stationarity" (items 256-257, follow-up lead (2) of review-256-r2) fails away from the constant block at the tested two-jets at p. The defect is identified exactly as delta S(n,n), built from torsion and dilaton.
- **Positive component.** The off-shell identity C1 and the implication C3. This is not M1 and not a BREAKTHROUGH candidate: the missing step delta S_D = 0 is not derived.

**No-go hypothesis class (verbatim from review-r1).** H1 Poisson limit; H2 Euclidean section with η = δ; H3 Yang–Mills term only; H4 background solving the tree-level equation near p, with no source; H5 first order; H6 geodesic balls in hypersurfaces with K̄(p) = 0, to order ℓ⁴; H7 the entropy is the ΛUV² area term only; H8 δρ = 0 plus the linearised equation. Under F1 the no-go is subject to the two-jet extension.

**Order counting (from review-r1).**
- The defect is c_A (4pi/15) l^4 delta S, of order LUV^2 l^4.
- In item 257's one-loop replica entropy, the only LUV^2 term is the area term.
- So a compensator must scale as LUV^2 and come from outside that class.

**Open relaxations, ranked derivation-first.**
1. **One-loop source at order LUV^2** (relaxes H4; F-coupled). The induced rho R and kappa_X rho^2 X terms enter the field equation at exactly the order of the defect. C1 then gives Ein = S + (one-loop J-terms). Test whether these cancel delta S(n,n) on small balls.
2. **State or first-law term** (relaxes H7). It must supply -c_A (4pi/15) l^4 delta S(n,n) at order LUV^2, which excludes O(1) matter-state contributions of the fluctuation vacuum.
3. **S as the stress of the Maxwell-axion fluctuation sector, or of the tree density.** This is an untested question. A positive answer would fix the form a compensator must take.
4. **Lorentzian section** (relaxes H2). E-gated for the reading only; the algebra of C1 can be repeated with eta = diag(-1,1,1,1).
5. **The constant-rho-bar subclass** (narrows the H7 premise through L3182-3188). Take directions with delta rho = 0 on a neighbourhood. The defect then comes from T-bar only, and the scalar and ghost local expansion is in the manuscript. The connection sector and the parametrix remainder stay open, and so does the transfer from the chart slice to a hypersurface Pi with K-bar(p) = 0.
6. **Two-jet extension, F1 option (a)** (removes the qualifier). Prove formal integrability of J = 0 and of its linearisation modulo the Noether identity, then use Cauchy-Kovalevskaya in a gauge. This firms up the obstruction and does not by itself yield positive data.
7. **delta rho ≠ 0: the conformal or tau sector** (relaxes H8; touches C).
8. **Cubic term** (relaxes H3).
9. **Record only:** second order, chart balls, and the order-LUV kink term. These would repeat the obstruction.

## Status-label recommendation

The critical-path set (ch17 and the appH ledger) is A, B, C, D1, E, F, G-derived and N. Only B is affected, and its labels are unchanged: OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change is proposed.

## Author decision needed

None.

## Remaining open step

1. A compensating LUV^2-order term in delta S_D on small balls about nonconstant backgrounds equal to -c_A (4pi/15) l^4 delta S(n,n)(p), from the one-loop source or a state term (avenues 1-2), or another mechanism giving delta S_D = 0 on the fixed-volume tensor-block class.
2. Item 257's local expansion about nonconstant backgrounds, extended to regions of Pi, and the proper-time limits, both from the matrix theory.
3. The extension of the tested two-jets to solutions near p (avenue 6). Only the strength of the obstruction depends on it.
4. c_A against G_eff (Problem F).
5. A bounded-region subsystem away from the constant block, which touches Problem A.
6. The Lorentzian reading (Problem E), removing ass:dictionary (Problem A), and ass:EE itself.

## Special instructions for the gatekeeper

- **Snippets.**
  - Check the five fenced snippets and the five inline strings against the payload. The generator does this mechanically, parsing the fenced blocks straight from review-r1.md.
  - The only non-snippet wording changes are diff rows 4, 8 (comma to full stop) and 11 ("or").
- **Withdrawn wording.** Confirm that the nine withdrawn r1 phrases are absent, and that the r1 payload trips all nine.
- **What the payload must not assert:**
  - that the nonvanishing holds for solutions beyond the tested two-jets;
  - that S is an independent source or a stress tensor;
  - that J = 0 is equivalent to Ein = S;
  - that item 257's expansion holds on Pi without the stated extension;
  - stationarity of delta S_D, a value of c_A, or any Lorentzian statement.
- **O1.** O1 was declined; re-check the four reasons. If you judge a pointer verifiable after all, the natural place is the scope sentence's "local expansion about nonconstant backgrounds".
- **Title.** "the torsion source" is kept (D-r2-6).
- **Status.** No label change; one scoped closing status sentence; insertion only, so 3(c) is not triggered.
