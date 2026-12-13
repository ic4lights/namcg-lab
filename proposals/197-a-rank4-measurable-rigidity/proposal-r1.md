# Proposal 197-a-rank4-measurable-rigidity, round 1

## Result

The measurable almost-everywhere character rigidity on the multiplicative group is
**derived**: every Haar-measurable map \(\psi:\mathbb C^{*}\to S^1\) satisfying the
homomorphism equation \(\psi(\mathsf r_1)\psi(\mathsf r_2)=\psi(\mathsf r_1\mathsf r_2)\) on a
conull subset of \(\mathbb C^{*}\times\mathbb C^{*}\) agrees Haar-almost-everywhere with a
continuous homomorphism, hence with a lifted character
\(\psi(\mathsf r)=\lvert\mathsf r\rvert^{\mathrm i\alpha}e^{\mathrm in\arg\mathsf r}\),
\(\alpha\in\mathbb R\), \(\mathrm n\in\mathbb Z\). The proof is originated in this package
(Shape 2, below): a Fubini good set, constancy of the directional quotients via a four-pair
chain, the homomorphism \(\pi\) equal to \(\psi\) almost everywhere, measurability transfer to
the completed Haar measure, the Steinhaus–Weil automatic-continuity step, and the
classification recorded in the manuscript.

Via the equivalence of the integrated item-196 paragraph (appH L1712, established and
gatekeeper-verified in items 196 r1/r2), this proves the rigidity side and therefore
**derives the breaking statement in the almost-everywhere reading**: every measurable
unimodular family member that does not agree almost everywhere with a lifted member breaks
the cubic term. This is the live remainder of frontier edge
`A.map.rank4-general-breaking-statement` (the single remaining step between item 196's
proved continuous case and the full breaking statement).

Nothing in Problem A is closed by this package: the head edge (the selection datum, input
(a)) stays open, the full-family characterization and the fixes-background reading are
untouched, and no status, priority or completion label is changed anywhere.

## Target and status

- **Frontier edge**: `A.map.rank4-general-breaking-statement` (rank 4, chain-4, first entry
  of `dispatch_order_post120` in `reports/graph/frontier.yaml`). Its `requires_symbol`:
  the analytic non-vanishing — a proof that the cocycle defect
  \(D=\varphi(\mathsf q_1)\varphi(\mathsf q_2)-\varphi(\mathsf q_3)\) does not vanish almost
  everywhere for every non-lifted measurable unimodular \(\varphi\) (equivalently: the defect
  functional vanishes identically iff the cocycle equation holds). The edge's remaining step,
  per `reports/ledger.md` item 196 and appH L1714: "this rigidity is not established, so the
  breaking statement remains open beyond the continuous case."
- **Problem A** (problem-ledger appendix, appH L15-20): "Status: OPEN. Priority: CRITICAL
  PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." Chapter 17
  (`chapters/ch17-agenda.tex`, Problem A entry): "OPEN; CRITICAL PATH for the matrix-derived
  label." Both sources agree; no discrepancy.
- **Original target** (Ch. 17 / ledger): derive the matrix-to-dictionary map for Problem A;
  the rank-4 family-defect breaking statement is one of its recorded components.
- **Dependencies**: item 195 (the defect functional and the composition law), item 196 (the
  Möbius transport reduction, the equivalence, and the continuous-case rigidity — all
  integrated, uncommitted on top of 1c00ed2), and the item-193 classification of continuous
  characters of \(\mathbb C^{*}\) (integrated).
- **Classification of this package**: PROGRAMME-CONDITIONAL component derivation. It derives
  a sub-step of the rank-4 edge; it does not touch Problem A's label.

## Source reading

Digest + targeted reads. `scratch/digest.md` reported DIGEST CURRENT at head 1c00ed2 with
`dirty-chapters: yes` (the three accepted integrations 194-196 await the author's commit);
per the memory note, DIGEST CURRENT is not evidence of freshness on this tree, so every
pin below was re-hashed live before use. Read in full this round:

- `chapters/appH-microscopic-proofs.tex` L1-40 (Problem A ledger label), L1636-1657 (item
  193 paragraph: the classification at L1648), L1658-1699 (item 195 paragraph), L1701-1717
  (item 196 paragraph, the direct parent), L1718-1726 (the two-line Missing-step anchor),
  L1727+ (Problem B head). PRE pin re-verified live: sha1
  `f9543bad52a0281b7b4b658c01a9ff42af19335d`, 1,188,066 B, 6,057 CRLF, 0 bare LF, no BOM.
- `chapters/ch17-agenda.tex` L377-441 (Problem A entry).
- `reports/ledger.md` L4464-4816 (items 194/195/196; item 196 is the direct parent; the
  next-avenue ranking).
- `reports/sme-scout-20261212-0052.md` (the routing input: Rosendal v1 record, the v2
  removal, the unresolvable overlap, the route ranking).
- `reports/sme-scout-20261211-2002.md` (the prior record corrected by the new scout).
- `reports/graph/frontier.yaml` L2057-2084 (the target edge) and L4609-4663 (chain-4,
  `dispatch_order_post120`).
- `proposals/196-a-rank4-general-breaking/`: `make196_r1.py`, `payload_src_r2.tex`,
  `splice-r2.txt`, `cert196_r1.py`, `review-r1.md` (F-1/F-2/F-3), `review-r2.md` (ACCEPT),
  `proposal-r2.md` (the a.e.-class rationale and the F-2/F-3 derivations).
- `scripts/payload_kit.py` in full (GuardConfig, guards, splice_before, compile_cert,
  selftest); `scripts/label_index.py` run for `def:rhoD` (ch06 L133) and `def:Uent`
  (ch06 L293); `bib/namcg.bib` grepped (no harmonic-analysis or measurable-homomorphism
  entries exist; appH L1648's classical theorem is uncited and has no bib key).

## Research and reasoning

### A. The citation-hygiene resolution and the Shape decision

The scout routed this package to C. Rosendal, "Almost homomorphisms and measurable
cocycles", arXiv:2502.01581v1 (3 Feb 2025), Theorem 1.1 + Corollary 1.2: for \(\varphi:G\to H\)
from a locally compact second-countable \(G\) into an arbitrary \(H\), a conull
\(Z\subseteq G\times G\) with \(\varphi(xy)=\varphi(x)\varphi(y)\) on \(Z\) forces a
homomorphism agreeing with \(\varphi\) a.e.; adding "φ Haar measurable" and "H second
countable", the agreeing homomorphism is continuous. I verified Theorem 1.1 and Corollary 1.2
**verbatim from the v1 PDF** (statements match the dispatch's description exactly).

Version 2 (12 Sep 2025; published in the Journal of Symbolic Logic, DOI
10.1017/jsl.2025.10168) removed the almost-homomorphism material. The v2 comment, verified
verbatim via the arXiv API this round:

> "This version differs from the previous one entitled 'Almost homomorphisms and measurable
> cocycles' in several regards. First of all, the part on almost homomorphisms has been
> eliminated due to an overlap with the literature. Secondly, the results on measurable
> cocycles have been strengthened"

The overlap is **not identified** anywhere I could reach. My documented search (all
negative):

- Kleppner, "Measurable homomorphisms of locally compact Polish groups" (Proc. AMS 106,
  1989; abstract verified via OpenAlex): everywhere-defined measurable homomorphisms are
  continuous — a different theorem, not the a.e.-equation rigidity, not the overlap.
- "Yongle Jian" (the only other candidate name surfaced by the scout's context): 0
  publications found via Crossref/OpenAlex/arXiv.
- arXiv full-text searches: "almost homomorphism" (12 irrelevant hits), "measurable cocycle"
  (25 irrelevant), "Cauchy functional equation almost everywhere" (0 hits).
- Crossref title searches: the functional-equations a.e. line (Tabor–Tabor 2008 Hyers–Ulam
  stability; Járai–Lajkó–Mészáros 2012 and its 2018 follow-up; Jabłoński 2006
  homogeneity/Pexiderized) — none matches the LCSC/arbitrary-target theorem.
- Semantic Scholar: 0 citations of 2502.01581. Rosendal's 2024 survey "Aspects of automatic
  continuity" (arXiv:2406.12143, with Luis Carlos Suarez): no a.e.-equation material.
- The v2 PDF and the published JSL version (Cambridge page) carry no identifying note and no
  candidate citation (the JSL bib has 7 items: Becker, Effros, Kechris, Leibman,
  Meyerovitch–Solan, Pettis, Rosendal 2009 — none matches).

**Decision (Shape 2 — origination).** The payload originates the proof itself rather than
consuming arXiv:2502.01581v1. Reasons: (i) the overlap is unresolvable after the documented
search, so a Shape 1 citation would rest on an unresolved hygiene question; (ii) citing a
preprint version whose published successor deleted the cited material is citation-unstable —
the record a referee checks does not support the claim; (iii) the derivation-first dispatch
priority favours packages that derive a missing step over packages that consume a published
input; (iv) the proof is standard-level (Fubini + Steinhaus–Weil) and is fully re-derived
below, with every checkable step verified symbolically or numerically. The Rosendal v1 record
is kept as corroboration (statement verified verbatim by me), not as the package's authority.
**Rejected alternative**: Shape 1 (consume Cor 1.2 with an explicit version note) — rejected
for reasons (i)-(ii); recorded here so the gatekeeper can see the alternative was considered.

The precise classical instrument the proof uses is pinned and verified: Rosendal–Suarez,
"Aspects of automatic continuity", arXiv:2406.12143 (v2, 13 Sep 2025), **Theorem 16**
(Steinhaus 1920 / Weil 1940): "Let G be a locally compact Polish group with (left) Haar
measure µ. Then, for any µ-measurable set of positive measure, A ⊆ G, the product AA⁻¹ is an
identity neighbourhood." **Corollary 17**: "Let G and H be Polish groups with G locally
compact. Then every Haar measurable homomorphism G → H is continuous." Both statements were
re-verified verbatim from the current arXiv text this round, and Corollary 17's proof was
read in full (dense sequence \((h_n)\) in \(H\); \(H=\bigcup Vh_n\); countable covering plus
σ-finiteness gives some \(\pi^{-1}(Vh_m)\) of positive measure; Steinhaus–Weil;
\(\pi^{-1}(Vh_m)(\pi^{-1}(Vh_m))^{-1}\subseteq\pi^{-1}(VV^{-1})\subseteq\pi^{-1}(U)\)). The
proof works verbatim for completion-measurable homomorphisms (a completion-measurable set of
positive measure contains a Borel set of the same measure; apply Theorem 16 to it). The v2
erratum note ("a mistake in the proof of Lemma 45 (Lemma 57 in the new version)") concerns a
later lemma and does not touch Theorem 16 or Corollary 17.

### B. The rigidity theorem: statement and originated proof

**Theorem (measurable a.e.-character rigidity on \(\mathbb C^{*}\)).** Let
\(\psi:\mathbb C^{*}\to S^1\) be measurable with respect to the completed Haar measure and
suppose there is a conull set \(\Omega\subseteq\mathbb C^{*}\times\mathbb C^{*}\) with
\(\psi(\mathsf r_1)\psi(\mathsf r_2)=\psi(\mathsf r_1\mathsf r_2)\) on \(\Omega\). Then
\(\psi\) agrees Haar-almost-everywhere with a continuous homomorphism
\(\pi:\mathbb C^{*}\to S^1\), hence with a lifted character
\(\pi(\mathsf r)=\lvert\mathsf r\rvert^{\mathrm i\alpha}e^{\mathrm in\arg\mathsf r}\),
\(\alpha\in\mathbb R\), \(\mathrm n\in\mathbb Z\).

*Proof (originated; every step checked below).*

**Step 0 (Borel envelope).** \((\mathbb C^{*}\times\mathbb C^{*})\setminus\Omega\) is null,
hence contained in a Borel null set \(B\) (Haar \(\times\) Haar is σ-finite: \(\mathbb
C^{*}\) is σ-compact). Set \(\Omega'=(\mathbb C^{*}\times\mathbb C^{*})\setminus B\): Borel,
conull, \(\Omega'\subseteq\Omega\), so the equation holds on \(\Omega'\).

**Step 1 (Fubini good set).** By Fubini for the σ-finite product measure,
\(\Lambda:=\{\mathsf r:\ \Omega'_{\mathsf r}\text{ and }\Omega'^{\,\mathsf r}\text{ both
conull}\}\) is conull, where \(\Omega'_{w}=\{s:(w,s)\in\Omega'\}\) and
\(\Omega'^{\,w}=\{s:(s,w)\in\Omega'\}\). \(\mathbb C^{*}\) is abelian, so inversion and
translation are measure-preserving automorphisms of Haar measure: \(\Lambda^{-1}\) and all
left/right translates of \(\Lambda\) are conull; conull sets are nonempty (Haar measure is
positive on nonempty open sets).

**Step 2 (constancy of the directional quotient).** For every \(x\in\mathbb C^{*}\),
\(\Delta_x\psi(s):=\psi(xs)\psi(s)^{-1}\) is constant on the conull set
\(\Lambda\cap x^{-1}\Lambda\). Let \(y,z\in\Lambda\cap x^{-1}\Lambda\) (so \(y,z\in\Lambda\)
and \(xy,xz\in\Lambda\)). The four sets
\[
A_1=\Omega'^{\,xy},\quad
A_2=\Omega'^{\,y}x^{-1},\quad
A_3=\Omega'^{\,xz},\quad
A_4=\Omega'^{\,z}x^{-1}
\]
are conull: \(A_1,A_3\) because \(xy,xz\in\Lambda\); \(A_2=\{u:(ux,y)\in\Omega'\}\) and
\(A_4=\{u:(ux,z)\in\Omega'\}\) because \(y,z\in\Lambda\) and right translation preserves the
null ideal (translate-direction check: \(u\in\Omega'^{\,y}x^{-1}\iff ux\in\Omega'^{\,y}\iff
(ux,y)\in\Omega'\)). Set \(A=A_1\cap A_2\cap A_3\cap A_4\): conull, nonempty. For
\(u\in A\), the four pairs \((u,xy)\), \((ux,y)\), \((ux,z)\), \((u,xz)\) lie in \(\Omega'\),
and the equation at them chains
\[
\Delta_x\psi(y)=\psi(u)^{-1}\psi(uxy)\psi(y)^{-1}
=\psi(u)^{-1}\psi(ux)\psi(y)\psi(y)^{-1}=\psi(u)^{-1}\psi(ux)
\]
\[
=\psi(u)^{-1}\psi(ux)\psi(z)\psi(z)^{-1}
=\psi(u)^{-1}\psi(uxz)\psi(z)^{-1}
=\psi(u)^{-1}\psi(u)\psi(xz)\psi(z)^{-1}=\Delta_x\psi(z).
\]
Since \(y,z\) were arbitrary, \(\Delta_x\psi\) is constant on \(\Lambda\cap x^{-1}\Lambda\).

**Step 3 (definition of \(\pi\); \(\pi=\psi\) on \(\Lambda\); \(\pi(1)=1\)).** Define
\(\pi(x)\) as this constant value (well-defined by Step 2). (i) For \(x\in\Lambda\), pick
\(y\in\Omega'_{x}\cap\Lambda\cap x^{-1}\Lambda\) (conull intersection, nonempty):
\(\pi(x)=\Delta_x\psi(y)=\psi(xy)\psi(y)^{-1}=\psi(x)\), the equation at \((x,y)\in\Omega'\).
(ii) \(\Delta_1\psi(s)=\psi(s)\psi(s)^{-1}=1\) for all \(s\) (\(\psi\) is defined
everywhere), so \(\pi(1)=1\).

**Step 4 (\(\pi\) is a homomorphism).** (iv) *Inverse identity on \(\Lambda\cap\Lambda^{-1}\)*:
for \(x\in\Lambda\cap\Lambda^{-1}\), pick \(y\in\Omega'_{x^{-1}}\cap x\Omega'_{x}\)
(conull, nonempty; \(x^{-1}\in\Lambda\) since \(x\in\Lambda^{-1}\)). The equation at
\((x^{-1},y)\) gives \(\psi(x^{-1}y)=\psi(x^{-1})\psi(y)\); the equation at
\((x,x^{-1}y)\in\Omega'\) gives \(\psi(y)=\psi(xx^{-1}y)=\psi(x)\psi(x^{-1}y)\). Chaining,
\(\psi(y)=\psi(x)\psi(x^{-1})\psi(y)\), so \(\psi(x)\psi(x^{-1})=1\) (S¹ values are
nonzero); by (i), \(\pi(x)\pi(x^{-1})=1\) on \(\Lambda\cap\Lambda^{-1}\).
(v) *Product identity for all \(x,y\)*: pick \(z\in\Lambda\cap\Lambda^{-1}\cap(xy)^{-1}\Lambda\)
(conull, nonempty), so \(\pi(xy)=\psi(xyz)\psi(z)^{-1}\). Pick
\(u\in x^{-1}\Lambda\cap y\Lambda\cap\Lambda\cap y\Omega'_{z^{-1}}\cap
yz\Omega'_{xyz}\) (conull, nonempty), so \((z^{-1},y^{-1}u)\in\Omega'\) and
\((xyz,(yz)^{-1}u)\in\Omega'\). Since \(\mathbb C^{*}\) is abelian,
\(xyz\cdot z^{-1}y^{-1}u=xu\), and the equation at the two pairs gives
\[
\psi(xu)=\psi(xyz)\psi(z^{-1}y^{-1}u)=\psi(xyz)\psi(z^{-1})\psi(y^{-1}u)
=\psi(xyz)\psi(z)^{-1}\psi(y^{-1}u)=\pi(xy)\,\psi(y^{-1}u),
\]
using (iv) for \(\psi(z)^{-1}=\psi(z^{-1})\). Then, since \(u\in\Lambda\cap x^{-1}\Lambda\)
and \(u\in\Lambda\cap y\Lambda\),
\[
\pi(x)=\Delta_x\psi(u)=\psi(xu)\psi(u)^{-1}=\pi(xy)\,\psi(y^{-1}u)\psi(u)^{-1}
=\pi(xy)\,\Delta_{y^{-1}}\psi(u)=\pi(xy)\,\pi(y^{-1}).
\]
With \(x=1\): \(\pi(y)\pi(y^{-1})=\pi(1)=1\), so \(\pi(y^{-1})=\pi(y)^{-1}\) for **all**
\(y\); substituting back, \(\pi(xy)=\pi(x)\pi(y)\) for all \(x,y\in\mathbb C^{*}\).

**Step 5 (measurability transfer).** \(\pi=\psi\) on the conull set \(\Lambda\), so
\(\{\pi\neq\psi\}\subseteq\mathbb C^{*}\setminus\Lambda\) is null. For open \(U\subseteq
S^1\): \(\pi^{-1}(U)\,\triangle\,\psi^{-1}(U)\subseteq\{\pi\neq\psi\}\) is null, so
\(\pi^{-1}(U)\) differs from the Haar-measurable set \(\psi^{-1}(U)\) by a null set:
\(\pi\) is measurable with respect to the **completed** Haar measure. (This is the technical
point the scout flagged; it is exactly what Corollary 17's proof consumes.)

**Step 6 (continuity).** By the Steinhaus–Weil automatic-continuity theorem (Corollary 17 of
Rosendal–Suarez, verified above; the \(\mathbb C^{*}\to S^1\) instance is recorded in the
manuscript at appH L1648: "measurable homomorphisms are continuous"), \(\pi\) is continuous.

**Step 7 (classification).** \(\pi:\mathbb C^{*}\to S^1\) is a continuous homomorphism.
\(\mathbb C^{*}\cong\mathbb R_{>0}\times S^1\) via \(\mathsf r\mapsto(\lvert\mathsf
r\rvert,\mathsf r/\lvert\mathsf r\rvert)\); the continuous homomorphisms
\(\mathbb R_{>0}\to S^1\) are \(t\mapsto t^{\mathrm i\alpha}\) (\(\alpha\in\mathbb R\)) and
\(S^1\to S^1\) are \(z\mapsto z^{\mathrm n}\) (\(\mathrm n\in\mathbb Z\)); hence
\(\pi(\mathsf r)=\lvert\mathsf r\rvert^{\mathrm i\alpha}
e^{\mathrm in\arg\mathsf r}\). This is the classification recorded at appH L1648 (item 193,
integrated). The **radial factor is delivered by the same step** — no separate a.e.-Cauchy
argument is needed (the appH L1714 remark that the radial factor "reduces to the
almost-everywhere Cauchy equation on \(\mathbb R\)" describes the continuous-case proof
strategy's residual, which this proof bypasses; check C1 of the verification pack verifies
the radial factor \(\lvert\mathsf r\rvert^{\mathrm i\alpha}\) is part of the delivered
character at off-default \(\alpha\)). ∎

### C. Domain and measure bookkeeping

- **The transported domain.** The transport \(\mathsf r=(1+\mathsf q)/\mathsf q\) is a
  bijection \(\mathbb C\setminus\{0\}\to\mathbb C\setminus\{1\}\), inverse
  \(\mathsf q=1/(\mathsf r-1)\). The lifted family's q-formula (appH L1651) is defined on
  \(\mathbb C\setminus\{0,-1\}\); the transported \(\psi\) lives on
  \(\mathbb C^{*}\setminus\{1\}\). The missing point \(\mathsf r=1\) is null.
- **Null-set extension.** The equation set \(\Omega\subseteq(\mathbb C^{*}\setminus\{1\})^2\)
  extends to a conull subset of \(\mathbb C^{*}\times\mathbb C^{*}\): remove the null lines
  \(\{\mathsf r_i=1\}\) (codimension-2 submanifolds of \(\mathbb C^{*}\times\mathbb C^{*}\))
  and the antidiagonal \(\{\mathsf r_1\mathsf r_2=1\}\) (codimension 2; the image of the
  singular locus \(\{1+\mathsf q_1+\mathsf q_2=0\}\), verified symbolically as check A3:
  \(1+\mathsf q_1+\mathsf q_2=(\mathsf r_1\mathsf r_2-1)/((\mathsf r_1-1)(\mathsf r_2-1))\)).
  Extend \(\psi\) arbitrarily across \(\mathsf r=1\) (say \(\tilde\psi(1):=1\)); on the
  resulting conull set \(\tilde\psi=\psi\) and the equation holds. The theorem applies to
  \(\tilde\psi\); its conclusion restricts back: \(\psi=\pi\) a.e. on
  \(\mathbb C^{*}\setminus\{1\}\), i.e., the family member agrees a.e. with the transported
  lifted member on \(\mathbb C\setminus\{0,-1\}\).
- **Which "a.e."**. Haar measure on \(\mathbb C^{*}\) in polar coordinates:
  \(\mathrm d\mu=(\mathrm dr/\mathrm r)\mathrm d\theta=\mathrm d A/\lvert\mathsf
  r\rvert^2\) (\(\mathrm d A=\mathrm r\,\mathrm dr\,\mathrm d\theta\), check A5) — the same
  null ideal as planar Lebesgue (positive continuous density \(\mathrm r^{-2}\)). Under the
  transport: \(\mathrm d^2\mathsf r=\lvert\mathsf r-1\rvert^4\mathrm d^2\mathsf q\)
  (\(\lvert\mathrm d\mathsf r/\mathrm d\mathsf q\rvert^2=\lvert\mathsf r-1\rvert^4\), checks
  A4/B2) — the same null ideal on the domain (positive continuous density). Haar measure is
  Lebesgue in log-polar coordinates (\(\mathrm dr/\mathrm r=\mathrm ds\), check A6). So the
  family's L²-measurability on \((\mathfrak K,\mathrm d^2\mathsf q)\) carries to Haar
  measurability on \(\mathbb C^{*}\), and the a.e. readings of the item-195 (q-side) and
  item-197 (r-side) paragraphs agree — matching appH L1707's "almost-everywhere conditions
  pass in both directions". The scout's claim that the Lebesgue-null and Haar-null readings
  agree on \(\mathbb C^{*}\) is **verified** (checks B1/B2).

### D. The equivalence chaining and the a.e.-class reading

The integrated item-196 paragraph states (appH L1712, verbatim):

> "the statement that every member that is not almost-everywhere lifted breaks the cubic term
> is therefore equivalent to the rigidity that every measurable \(\psi\) solving that equation
> almost everywhere agrees almost everywhere with a continuous character."

This equivalence is established content (item 196, integrated; gatekeeper-verified in r1 and
r2, including the F-1 correction that it holds only under the **a.e.-class reading**). The
theorem of Section B proves the rigidity side for **every** measurable
\(\psi:\mathbb C^{*}\to S^1\) with the equation on a conull set — in particular for the
transported multiplier of every measurable unimodular family member whose defect vanishes
almost everywhere. Hence the breaking statement holds in the a.e.-class reading: **every
measurable unimodular family member that does not agree almost everywhere with a lifted
member breaks the cubic term.**

Direct chain (for the record; the equivalence is the published route): suppose
\(\varphi\) is a measurable unimodular family member, not a.e. lifted, whose defect vanished
almost everywhere. Then the transported \(\psi\) satisfies the equation on a conull set; by
the theorem \(\psi\) agrees a.e. with a continuous character \(\chi\); \(\chi\) is a lifted
member (appH L1708-1711); so \(\varphi\) agrees a.e. with a lifted member — contradiction.
Hence the defect does not vanish almost everywhere. The transfer of "does not vanish a.e." to
"breaks the cubic term" (the defect functional not identically zero) is the content of the
established equivalence's breaking-statement side; it is **not re-proved here** (it is item
196's integrated, twice-verified content).

**The a.e.-class reading is load-bearing** (item 196 F-1): under the pointwise reading the
breaking statement is FALSE — the counterexample \(\varphi_0=\mathrm i\) on the upper half of
the null circle \(N=\{\lvert\mathsf q+1/2\rvert=1/2\}\), \(-\mathrm i\) on the lower half,
\(1\) elsewhere, is measurable, unimodular, obeys the family condition, has \(D=0\) a.e., and
is a.e. lifted (it agrees a.e. with the lifted member \(\varphi\equiv1\)) but is not
pointwise lifted. The payload states the reading explicitly ("lifted" read modulo null sets)
and phrases the conclusion for it ("does not agree almost everywhere with a lifted member").
The counterexample's a.e.-defect structure is re-verified in this package (check C3).

### E. Hypothesis audit

1. \(G=\mathbb C^{*}\): locally compact (open subgroup of \((\mathbb C,+)\)), second
   countable, hence Polish; abelian (so inversion/translation preserve Haar exactly; the
   non-abelian case would need only the standard mutual absolute continuity of left/right
   Haar). ✓
2. \(H=S^1\): compact metric, Polish, second countable. ✓
3. Measurability of \(\psi\): completed-Haar measurability. The family members'
   measurability is L²-multiplier measurability = Lebesgue measurability on
   \((\mathfrak K,\mathrm d^2\mathsf q)\); the transport carries it (Section C). ✓
4. Conull equation set: the defect \(D=0\) a.e. (appH L1693, L1712) gives the equation on a
   conull set (transport; a.e. passes both ways, appH L1707). ✓
5. Unimodularity \(\lvert\psi\rvert=1\): part of the theorem's statement
   (\(\psi:\mathbb C^{*}\to S^1\)); the family members are unimodular (appH L1638, L1702 —
   the item-195 trace-cancellation note pairs the family condition
   \(\varphi(\mathsf q)=\overline{\varphi(-1-\mathsf q)}\) with \(\lvert\varphi\rvert=1\)).
   Used at Step 7 (the character is S¹-valued). The family condition is **not** needed by
   the theorem itself (it applies to any \(\psi\) with the equation a.e.); it is extra
   structure of the members, and the equivalence's reverse direction used the automatic
   lemma (item 196, established). ✓
6. The equation's domain: conull in \(\mathbb C^{*}\times\mathbb C^{*}\) after the null-set
   removal (Section C). ✓

### F. Literature checked vs not verified

- **Verified this round** (records fetched, statements read verbatim): arXiv:2502.01581 v1
  (Thm 1.1 + Cor 1.2, from the v1 PDF) and v2 (metadata + comment via the arXiv API; the v2
  PDF and the Cambridge JSL page carry no identifying note); arXiv:2406.12143 v2 (Rosendal–
  Suarez, "Aspects of automatic continuity": Thm 16 + Cor 17 verbatim, Cor 17's proof read
  in full; the v2 erratum concerns Lemma 45/57, not Thm 16/Cor 17); Kleppner 1989 (abstract
  via OpenAlex — verified NOT the overlap); the functional-equations a.e. line (Tabor–Tabor
  2008; Járai–Lajkó–Mészáros 2012/2018; Jabłoński 2006 — none matches).
- **Not independently verified**: the identity of the v2 overlap (unresolvable after the
  documented search — recorded as unresolved, not as a negative result); the JSL published
  version's full text (only the Cambridge abstract page and the 7-item bib were checked).
- No \cite is added to the manuscript: the payload references the classical Steinhaus–Weil
  line by name and the manuscript's own recorded instance (appH L1648), following the
  item-193 precedent (the classical theorem is stated there without citation; `bib/namcg.bib`
  contains no harmonic-analysis entry). `citecheck.py` is therefore not applicable; no bib
  change is proposed.

### G. The scout-report correction record

- The prior record at `reports/sme-scout-20261211-2002.md` L107 ("No published theorem
  matches the general-breaking target ... the researcher must originate it") was CORRECTED
  by `reports/sme-scout-20261212-0052.md` (Rosendal v1 Thm 1.1/Cor 1.2 exists).
- Checked per the dispatch: does appH L1701-1717 (the integrated item-196 paragraph) make
  any literature claim? **No** — L1714 says only "this rigidity is not established" (no
  literature claim). So there is **no prior-claim-error candidate in `chapters/`**. The "no
  published theorem" claim exists only in the scout report and `frontier.yaml` (outside
  `chapters/`); those are advisory records, and the correction is recorded here for the
  orchestrator.
- This package's Shape 2 decision (Section A) makes the correction moot for the manuscript:
  the proof is originated, so neither the prior nor the corrected scout record is load-bearing
  for the payload.

## Claim classification

| Claim | Classification |
|---|---|
| The rigidity theorem (Steps 0-7) | **Established derivation** (originated here; standard-level measure theory; statement corroborated by Rosendal v1 Thm 1.1/Cor 1.2, verified verbatim) |
| Steinhaus–Weil automatic continuity (Cor 17 instrument) | **Established** (classical; current statement + proof verified verbatim from arXiv:2406.12143 v2) |
| Classification of continuous characters of \(\mathbb C^{*}\) | **Established** (recorded in the manuscript, appH L1648, integrated) |
| Transport identities (composition law, family condition, singular locus ↔ antidiagonal, Jacobians) | **Established** (symbolic checks A1-A6) |
| Measure bookkeeping (null-ideal coincidences; domain extension) | **Established** (positive continuous densities; numeric checks B1-B3) |
| The equivalence chaining (rigidity side ⟹ breaking statement) | **Established** via item 196's Theorem 1 (integrated, twice-verified); this package supplies its rigidity side |
| The breaking statement in the a.e.-class reading | **Established derivation**, conditional on the established equivalence's content (including its "breaks" reading for measurable members — item 196's, not re-proved here) |
| The Rosendal v2 overlap identity | **Unresolved** (documented search; not found) |
| The a.e.-class reading's necessity (F-1 counterexample) | **Established** (item 196 F-1; structure re-verified in check C3) |

## Proposed changes

### Primary: the insert-only payload (one paragraph, before the Missing-step anchor)

- **File**: `chapters/appH-microscopic-proofs.tex`.
- **Anchor** (unique, verified): the two-line form
  `\paragraph{Missing step.}` + the line beginning
  `An error-controlled identification of the algebraic inclusion generated` (PRE L1718; the
  single-line heading occurs 9 times and is never the anchor). The payload is inserted
  immediately before the anchor, i.e., directly after the integrated item-196 paragraph
  (which ends at PRE L1716 with its scoped closer, blank line L1717).
- **What is kept**: every byte of PRE outside the insertion (proved insert-only by the
  POST-minus-payload slice check); the item-196 paragraph untouched by the primary change;
  the Missing-step anchor and everything after it untouched.
- **Payload source**: `proposals/197-a-rank4-measurable-rigidity/payload_src_r1.tex` (LF on
  disk; the CRLF insertion is produced by the kit and pinned). Full text in the fenced block
  below (identical to the source file).

```latex
\paragraph{The family defect as character rigidity: the measurable case.}
Keep the transport \(\mathsf r=(1+\mathsf q)/\mathsf q\) with inverse \(\mathsf q=1/(\mathsf r-1)\), the lifted family as the continuous characters of the preceding paragraph, and the equivalence of the preceding paragraph, in which ``lifted'' is read modulo null sets: a family member is almost-everywhere lifted exactly when it agrees almost everywhere with a member of the displayed lifted family.
The transported multiplier of a family member is defined on \(\mathbb C^{*}\setminus\{1\}\); the missing point is null, and after removing the null lines \(\{\mathsf r_i=1\}\) and the antidiagonal \(\{\mathsf r_1\mathsf r_2=1\}\), the equation set is a conull subset of \(\mathbb C^{*}\times\mathbb C^{*}\) on which the multiplier, extended arbitrarily across \(\mathsf r=1\), satisfies the homomorphism equation.
The null sets of Haar measure on \(\mathbb C^{*}\) coincide with those of planar Lebesgue measure, \(\mathrm d\mu=\mathrm d A/\lvert\mathsf r\rvert^2\), and, under the transport, with those of the Lebesgue measure on the \(\mathsf q\)-domain, so the almost-everywhere readings of the two paragraphs agree.
Let \(\psi\) be a Haar-measurable map \(\mathbb C^{*}\to S^1\) satisfying \(\psi(\mathsf r_1)\psi(\mathsf r_2)=\psi(\mathsf r_1\mathsf r_2)\) on a conull subset of \(\mathbb C^{*}\times\mathbb C^{*}\); then \(\psi\) agrees almost everywhere with a continuous homomorphism \(\mathbb C^{*}\to S^1\), hence with a lifted character.
The proof: the complement of the equation set is contained in a Borel null set; replacing the equation set by a conull Borel subset \(\Omega'\), Fubini gives a conull set \(\Lambda\) of \(\mathsf r\) for which both sections \(\{s:(\mathsf r,s)\in\Omega'\}\) and \(\{s:(s,\mathsf r)\in\Omega'\}\) are conull, and inversion and translation preserve the null ideal, so \(\Lambda\), its inverse and its translates are conull.
For every \(x\in\mathbb C^{*}\) the quotient \(\psi(xs)\psi(s)^{-1}\) is constant on the conull set \(\Lambda\cap x^{-1}\Lambda\): for \(y,z\) in this set, the four pairs \((u,xy)\), \((ux,y)\), \((ux,z)\), \((u,xz)\) lie in \(\Omega'\) for every \(u\) in the conull set obtained by intersecting the corresponding sections and section translates, and the equation at these four pairs chains the two quotients through \(\psi(u)\).
Defining \(\pi(x)\) as this constant value gives \(\pi(x)=\psi(x)\) on the conull set \(\Lambda\) by the equation at \((x,y)\) and \(\pi(1)=1\), and, by the equation at the pairs \((z^{-1},y^{-1}u)\) and \((xyz,(yz)^{-1}u)\) for \(u\) in a further conull set, the identity \(\pi(xy)=\pi(x)\pi(y)\) for all \(x,y\); thus \(\pi\) is a homomorphism equal to \(\psi\) almost everywhere.
Being equal almost everywhere to a Haar-measurable map, \(\pi\) is measurable with respect to the completed Haar measure; the Steinhaus--Weil automatic-continuity theorem, which asserts that a Haar-measurable homomorphism from a locally compact Polish group into a Polish group is continuous and whose instance for \(\mathbb C^{*}\) is recorded above, forces \(\pi\) to be continuous, and the classification recorded above then gives \(\pi(\mathsf r)=\lvert\mathsf r\rvert^{\mathrm i\alpha}e^{\mathrm in\arg\mathsf r}\) with \(\alpha\in\mathbb R\), \(\mathrm n\in\mathbb Z\).
This proves the rigidity side of the equivalence of the preceding paragraph, and therefore the breaking statement in the almost-everywhere reading: every measurable unimodular family member that does not agree almost everywhere with a lifted member breaks the cubic term.
These are an exact measurable almost-everywhere character rigidity theorem on the multiplicative group, an exact derivation of the breaking statement for every measurable unimodular family member in the almost-everywhere reading, and exact symbolic and finite-grid verification of the transport, of the measure bookkeeping and of the rigidity instances.
They do not derive the selection of \(\mathsf j_{\mathrm P}\), prove that the stated symmetry class is the full symmetry group of the action, resolve the reading of a background fixed when the flow shifts \(X_0\), treat a regulated trace, the full family beyond multiplication subgroups, symbols of higher degree, identify \(-\mathrm iK_0\) or \(\mathrm d\Gamma_{\mathrm F}(k)\) with \(H_D\) of Definition~\ref{def:rhoD} or with \(U_{\mathrm{ent}}\) of Definition~\ref{def:Uent}, derive the dictionary assumption, and close nothing in Problem~A.
```

- **Closer**: the final sentence is the single scoped status line, ending "and close nothing
  in Problem~A." (the mandated wording).
- **Labels used**: `def:rhoD`, `def:Uent` — both verified defined (`scripts/label_index.py`:
  ch06 L133, ch06 L293); no new label; no duplicate introduced.
- **Right margin**: the compile certificate reports 0 Overfull \hbox above 2pt (max 0.000pt).

### Secondary: the stale clause in the item-196 paragraph (minimal, one clause)

The integrated item-196 paragraph's L1714 ends with the bare present-tense claim

> "this rigidity is not established, so the breaking statement remains open beyond the
> continuous case."

Immediately followed (after this package's insertion) by the new paragraph's "This proves the
rigidity side ... and therefore the breaking statement holds" — a direct contradiction in
adjacent paragraphs. Minimal correction (one clause; the informative structural remark in the
same sentence stays):

- **Anchor** (verified unique, PRE L1714): `this rigidity is not established, so the breaking
  statement remains open beyond the continuous case.`
- **Replacement**: `this rigidity is established in the next paragraph.`
- **What stays**: the whole sentence's opening and middle — "The remaining step is the
  measurable rigidity: an almost-everywhere homomorphism on \(\mathbb C^{*}\) need not
  restrict to the unit circle, where a Fourier argument would force a single character, and
  its radial factor reduces to the almost-everywhere Cauchy equation on \(\mathbb R\);" —
  which remains true and explains the structure of the problem.
- **Not touched**: the item-196 closer (L1716) — its "They do not derive ... prove the
  breaking statement for measurable non-lifted members that are not continuous" is scoped to
  "They" (the item-196 paragraph's own content) and remains accurate; the item-196 "These
  are" sentence (L1715) — accurate as a record of what that paragraph establishes.
- **Scope note**: this secondary change is NOT in the spliced file or the compile certificate
  (which cover the payload-only splice). If the gatekeeper rejects it in favour of strict
  insert-only, the adjacent-paragraph contradiction stands — that is the gatekeeper's call,
  recorded here. If accepted, the integrator applies it as a `replace_once` with the quoted
  anchor and re-runs the build; the payload pins are unaffected (the clause at L1714
  precedes the anchor at L1718, so the replacement shifts the anchor's byte offset but not
  its uniqueness; the make script's anchor logic is offset-independent).

## Verification scripts

All scripts and outputs live in `proposals/197-a-rank4-measurable-rigidity/`.

- `payload_src_r1.tex` — the LF payload source (4,506 B; sha1
  `30d3b15f4450d3e3bfdc04482dcfaf393e76b73c`).
- `make197_r1.py` — the generator: kit selftest first; PRE pin fail-closed; two-line-anchor
  vs 9× heading bookkeeping; SRC/INS pins; independent CRLF re-derivation without the kit;
  escape-survival guard + control; 10 content pins each with a mutation control + a
  closer-removal control + a rigidity-conclusion control; negative pins (no closure
  language, no new label, no cite, no status tokens); kit guards + `check_payload` (all 23
  kit positive controls fire) + a status-token control + a label control; canonical splice
  with POST = PRE + payload accounting and an independent POST-minus-payload == PRE slice
  check; anchor-uniqueness, wrong-anchor, blank-line-join and idempotence controls; output
  pin. Output: `splice-r1.txt`, `appH-spliced-r1.tex`.
- `verify197_r1.py` + `verify197_r1_output.txt` — 27 checks (Parts A-D), every numeric check
  with a positive control that fires, parameter coverage at off-default values (5 (α,n)
  pairs incl. α = √2, π; 5 disk centres incl. near the q = 0 density singularity; 5
  Jacobian points incl. near q = 0 and q = −1; ε ∈ {10⁻², 10⁻³, 10⁻⁴} scalings; the F-1
  counterexample; the non-integer-n branch-cut control; the fat-set controls). Fixed seed
  1970197. Final line: `VERIFY PASS`.
- `cert197_r1.py` + `cert197_r1_output.txt` — out-of-repo pdflatex compile certificate
  (scratch `namcg197cert-*` in %TEMP%, removed afterwards): 3 pdflatex passes rc 0; 0
  undefined citations/references; 0 multiply-defined references; **0 Overfull \hbox above
  2.0pt (total 0, max 0.000pt)**; 533 pages; 8 probes present (7 unique-to-payload probes
  at count 1 each + the shared closer at 17); `git diff --check` clean with the
  trailing-space control firing. Final line: `CERT PASS`.

### Reproduction pack (exact commands, expected invariant outputs)

Run from the repository root (Windows; `python` 3.11.9 — `python3` is not available):

1. `python proposals/197-a-rank4-measurable-rigidity/make197_r1.py`
   Expected invariant lines:
   - `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`
   - `PRE    sha1 f9543bad52a0281b7b4b658c01a9ff42af19335d  1188066 B`
   - `PAYLOAD source 4506 B -> CRLF INS 4521 B, CRLF=13`
   - `GUARD  two-line anchor unique at PRE line 1718; heading-only occurs 9 times`
   - `GUARD  content pins present exactly once (10): ...`
   - `POST   sha1 dea37ea3f16a6f7ca2c9c33e4bb7272084f0ca47  1192587 B  (PRE + 4521 B)`
   - every `CTRL` line fires; no `FAIL`.
2. `python proposals/197-a-rank4-measurable-rigidity/verify197_r1.py`
   Expected: 27 `PASS` lines; final line `VERIFY PASS`. Invariant values: A1-A6 symbolic
   differences all `0`; B2 Jacobian matches (e.g., `|q|=0.071 det=40000 formula=40000`);
   C1 failure fractions all `0`; C1-ctrl non-integer-n failure fraction `0.252 > 0.05`;
   C4 failure fraction `0.839 > 0.5`.
3. `python -X utf8 proposals/197-a-rank4-measurable-rigidity/cert197_r1.py`
   Expected: `POST pin verified: dea37ea3f16a6f7ca2c9c33e4bb7272084f0ca47  1192587 B`;
   `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`; `Output written: 533 pages`; all 8
   probes present; final line `CERT PASS`.

### PRE / INS / POST pin record (re-hashed live before pinning)

| Quantity | Value |
|---|---|
| PRE (chapters/appH-microscopic-proofs.tex) | sha1 `f9543bad52a0281b7b4b658c01a9ff42af19335d`, 1,188,066 B, 6,057 CRLF, 0 bare LF, no BOM |
| Anchor | two-line, PRE L1718, unique; heading-only occurs 9× |
| SRC (payload_src_r1.tex, LF) | sha1 `30d3b15f4450d3e3bfdc04482dcfaf393e76b73c`, 4,506 B |
| INS (CRLF payload) | sha1 `adb8b1a0a8252e5b69b29ab7733c98373f0ebcad`, 4,521 B, CRLF 13 |
| POST (appH-spliced-r1.tex) | sha1 `dea37ea3f16a6f7ca2c9c33e4bb7272084f0ca47`, 1,192,587 B = PRE + 4,521 B |
| Insert-only proof | POST minus the INS slice == PRE byte-exact (verified by slicing in make197_r1.py) |

## Decisions Taken

1. **Shape 2 (origination) over Shape 1 (consumption of arXiv:2502.01581v1)** — decided in
   favour of the NAMCG infrared/full-GR derivation route that produces a self-standing
   derivation. Evidence: the v2 overlap is unresolvable after the documented search
   (Section A); citing a preprint version whose published successor deleted the cited
   material is citation-unstable; the derivation-first directive favours deriving the missing
   step. Rejected alternative: Shape 1 with an explicit version note — rejected for the same
   two hygiene reasons; the Rosendal v1 statement is kept as corroboration only.
2. **The classical instrument is referenced by name, not by \cite** — the payload names the
   Steinhaus–Weil theorem and references the manuscript's own recorded instance (appH L1648),
   following the item-193 precedent (the classical theorem stated without citation; no bib
   entry exists). Rejected alternative: adding a `\cite` to Rosendal–Suarez 2024 — rejected
   because it would require a new bib entry for a result the manuscript already records in
   its own voice, and the ledger-appendix convention for classical results is uncited
   statement. The full citation record lives in this proposal (Section F), verified.
3. **The proof bypasses the radial a.e.-Cauchy route** flagged at appH L1714 — the
   Steinhaus–Weil step delivers the full continuous character including the radial factor
   (verified in check C1 at off-default α). Rejected alternative: reducing the radial factor
   to the a.e.-Cauchy equation on ℝ and solving it separately — longer, and unnecessary once
   Corollary 17 is invoked.
4. **The secondary stale-clause replacement is proposed, not applied** — the primary change
   stays insert-only; the one-clause replacement of the L1714 stale claim is specified with
   its exact anchor for the gatekeeper's decision (Section, Proposed changes). Rejected
   alternative: leaving the clause untouched — rejected because it creates a direct
   contradiction in adjacent paragraphs; the gatekeeper may still prefer strict insert-only.
5. **The measurability hypothesis is stated as completed-Haar measurability** — matching
   both the family's L²-measurability (via the transport) and Corollary 17's consumption.
   Rejected alternative: Borel measurability — stronger than the family's hypothesis and
   unnecessary.

## Milestone assessment

Candidate for **trigger 1** ("derives (not assumes) an important remaining step for a problem
required by the current Chapter 17 completion criterion and recorded in the problem-ledger
appendix"): the measurable a.e.-character rigidity is the item-196-recorded remaining step
for Problem A's rank-4 component, and it is derived here from scratch (no new unsupported
inputs; the only consumed ingredient is the integrated item-196 equivalence). Honest scope
limits: this is a **sub-step** of Problem A, not a problem closure — the head edge (the
selection datum, input (a)) and the full-family characterization remain open, and Problem A's
label stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. Whether trigger 1 fires at this
granularity is the gatekeeper's call; I do not inflate it to a problem-level milestone.

## Status-label recommendation

Critical-path list re-derived from the current sources: Chapter 17 requires A, B, C, D1, E,
F, G-derived and N at the full-GR / matrix-derived scope; the problem-ledger appendix records
A as "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion:
PROGRAMME CONDITIONAL." (appH L15-20), and Chapter 17's Problem A entry agrees. **Affected
labels: none.** Problem A's label is unchanged by this package (the head edge and other
steps remain open); no label edit is made or proposed anywhere. The frontier edge
`A.map.rank4-general-breaking-statement` is not a manuscript label; its status handling is
the orchestrator's.

## Author decision needed

None. (The Shape decision was a RESEARCHER-DECISION, resolved in Decisions Taken item 1; the
payload's scope, the closer wording and the secondary-replacement proposal are within the
researcher's mandate. No structural change to the NAMCG core is proposed; spacetime stays
emergent.)

## Remaining open step

To close the original target of Problem A (the matrix-to-dictionary map at the full-GR /
matrix-derived scope), still open after this package:

1. **The head edge** `A.map.rank4-selection-datum` (input (a)): the selection datum for
   \(\mathsf j_{\mathrm P}\) among all candidate one-particle spaces — unchanged, still an
   input.
2. The full-family characterization beyond multiplication subgroups.
3. The fixes-background reading (the flow shifts \(X_0\) by \(2\ell t\)).
4. (Recorded, not blocking this package): the identity of the Rosendal v2 overlap remains
   unresolved; the package does not cite it.

## Special instructions for the gatekeeper

- **Scope limits**: the payload proves the rigidity theorem and invokes the integrated
  item-196 equivalence. It must not be read as closing Problem A, the head edge, or any
  label. The closer says so explicitly.
- **What must not be asserted**: (i) that the breaking statement holds under the *pointwise*
  reading (it is FALSE — item 196 F-1, counterexample re-verified in check C3); (ii) that the
  selection datum is derived (it stays an input); (iii) that the full symmetry class or the
  fixes-background reading is resolved.
- **Re-derive independently**: Steps 0-7 of Section B. The technical points to re-check:
  (a) Step 0's Borel envelope for a conull non-Borel equation set; (b) Step 2's four-pair
  chain and the translate-direction check
  (\(u\in\Omega'^{\,y}x^{-1}\iff ux\in\Omega'^{\,y}\iff(ux,y)\in\Omega'\)); (c) Step 4(iv)-(v)
  — the inverse identity is proved only on \(\Lambda\cap\Lambda^{-1}\) and extended to all
  \(y\) via \(x=1\); (d) Step 5's measurability transfer to the **completed** Haar measure
  (the point the scout flagged; Corollary 17's proof consumes exactly this); (e) Step 6's
  application of Corollary 17 (verified verbatim from arXiv:2406.12143 v2; the proof works
  for completion-measurable homomorphisms).
- **Domain bookkeeping**: the transported \(\psi\) lives on \(\mathbb C^{*}\setminus\{1\}\);
  re-check the extension across \(\{1\}\) and the null-set removal (lines + antidiagonal;
  the antidiagonal is the image of the singular locus — check A3).
- **Measure bookkeeping**: re-check the null-ideal coincidences (Haar vs planar Lebesgue on
  \(\mathbb C^{*}\); the transport densities \(\mathrm d^2\mathsf r=\lvert\mathsf
  r-1\rvert^4\mathrm d^2\mathsf q\)) — symbolic checks A4-A6, numeric checks B1-B2.
- **The equivalence chaining**: the payload's conclusion consumes appH L1712 (integrated,
  twice-verified). Re-derive the chaining only if you doubt the equivalence; its internals
  (including the "breaks" reading for measurable members) are item 196's established content
  and are not re-proved here.
- **Re-check the pins**: the tree is dirty with the three accepted integrations 194-196
  awaiting the author's commit; the PRE pin `f9543bad...` was re-hashed live this round.
  The anchor is unique (two-line form); the heading-only form occurs 9×.
- **Secondary replacement**: if you accept the L1714 one-clause replacement, apply it as a
  `replace_once` with the quoted anchor and re-run the build; the payload pins are
  unaffected (the clause precedes the anchor; uniqueness is offset-independent).