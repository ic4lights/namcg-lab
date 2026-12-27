# Proposal 287-b-kref-normal-boundary, round 2

## Result

The substance is unchanged from round 1. Review-r1 returned ACCEPT WITH REQUIRED REVISIONS with OPEN 0/1, and no re-derivation was required. Round 2 makes four changes and nothing else:

- It applies the gatekeeper's snippets A–D of `review-r1.md` verbatim. Each is a whitespace-insensitive, exactly-once replacement, checked by machine against the sha1-pinned review.
- It applies the optional Q1 wording "with respect to the background".
- It re-wraps only the three paragraphs these changes touch.
- It tiers the "carries over to A" remark, in this proposal only and not in the payload.

**Headline.** This is the r1 headline, with H1 and H3 now stated as hypotheses in the payload. Consider normal-dependent boundary densities ∮Y(u,m,u,m)dA_G that are:

- pointwise in the value of ω;
- quadratic in u∧m;
- covariant under joint O(4).

Require stationarity at the constant blocks. Then the only compatible densities change c to c + κ(ρ)/3. That is the item-270 class, and it does not supply the required term.

This is a bounded obstruction with a classification sub-lemma. Nothing is closed. Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

### How each round-1 finding was addressed

| Finding | Action in r2 |
|---|---|
| M1 (major): joint O(4) covariance read as derived | Snippet A applied verbatim. It reads "Let the density be covariant under the transformations of O(4) that act on the chart and the matrix index together, as every term built from the Yang--Mills term and η alone is." |
| m1: H1 presented as a consequence | Snippet B applied verbatim. It reads "Let such a term … be a contribution in addition to c A_G(∂D) whose part of that order is ∫Y(u,m,u,m)dA_G, with Y a smooth function of the value of ω …". |
| m2: stationarity written at fixed v | Snippet C applied verbatim. It uses the conormal k and Ric♯_Y = G⁻¹Ric_Y G⁻¹, with stationarity of Ric♯_Y(k,k)/G⁻¹(k,k). |
| m3: "polynomial", and Pf < 0 left implicit | Snippet D applied verbatim. It covers rational entries, the rank not dropping near a point, the Zariski-open set within Pf > 0, and the reflection for Pf < 0, which exchanges W₊ and W₋. |
| Optional: Q1 "with respect to G" | **Applied.** "Their variations with respect to \(G\) and their canonical tensors" became "Their variations with respect to the background and their canonical tensors". I judge the new wording exact; see D6. The later sentence "whose variation with respect to \(G\) gives t^{ij} proportional to G^{ij}" is about the χ-presentation, which is written in G. It is exact there and is left unchanged. |
| Optional: make the cubic-term exclusion explicit | Not applied. It lies outside the snippets, and the dispatch says to change nothing else. The exclusion is already carried by "the Yang--Mills term" in the opening and scope sentences, as the review itself notes. |
| Tiering of "carries over to A" | Done in this proposal (claim C13, Research and reasoning, Remaining open step). Proposal only; the payload is unchanged by it. |

### Snippet check: two points stated rather than silently altered

1. **Snippet C exceeds the inline-length guard.** This is not a mathematical error.
   - The snippet's inline formula `\(\delta\mathrm{Ric}^\sharp_Y(k,k)\,G^{-1}(k,k)=\mathrm{Ric}^\sharp_Y(k,k)\,\delta G^{-1}(k,k)\)` has a 92-byte body. The kit's default `max_inline` is 90.
   - I kept the snippet verbatim and set `max_inline=92` for this payload only. The generator asserts that the longest inline body is exactly 92 bytes.
   - The kit's long-inline control is built from `max_inline`, and it still FIRES.
   - The binding right-margin test is the Overfull scan in the cert. It reports **0 Overfull \hbox, max 0.000pt**.
   - Alternative: if the gatekeeper wants the default limit, the formula can go in a display. I did not do this, because the instruction was to apply the snippets verbatim.
2. **The untouched scope sentence still says "joint rotations".** This is not an error in any snippet, and I flag it rather than change it.
   - The scope sentence still reads "covariant under the joint rotations".
   - Snippet A says "transformations of O(4)", which include elements of determinant −1. Snippet D derives the Pf < 0 case "by a reflection".
   - So the scope sentence names the weaker SO(4) hypothesis, while the Pf < 0 conclusion uses reflection covariance.
   - I left the sentence as it is, because the dispatch says to change nothing else.
   - Fix ready for r3 if the gatekeeper wants it: "covariant under the joint rotations" → "covariant under the joint transformations of \(\mathrm O(4)\)".
   - The reflection argument itself is sound. A joint element R of determinant −1 sends Pf to −Pf and leaves ρ = |Pf|, the transformation law of G and the Yang–Mills term unchanged. It maps the G-self-dual part of ω to the anti-self-dual part. So W₊ ↔ W₋ and f_±(ω) = f_∓(Rω). Hence f_± = 0 on Pf > 0 implies f_± = 0 on Pf < 0.

### Re-check of the snippets' mathematics

- **C.** The unit normal is u = G⁻¹k/|k|_{G⁻¹}, so Ric_Y(u,u) = Ric♯_Y(k,k)/G⁻¹(k,k).
  1. Stationarity at fixed k gives the displayed identity between quartics in k.
  2. G⁻¹(k,k) is positive definite in four variables, so it is irreducible.
  3. δG is not proportional to G. Since δG⁻¹ = −G⁻¹δG G⁻¹, δG⁻¹ is not proportional to G⁻¹. As both quadratics have the same degree, G⁻¹(k,k) does not divide δG⁻¹(k,k).
  4. G⁻¹(k,k) is irreducible and divides the right-hand side. By step 3 it therefore divides Ric♯_Y(k,k).
  5. So Ric♯_Y = κG⁻¹, which is Ric_Y = κG. The snippet is correct.
- **D.** The argument has four parts, and the snippet states it correctly.
  - Rank is lower semicontinuous.
  - The condition rank[C;F] ≥ 45 says some minor does not vanish. The entries are rational functions whose denominators are powers of Pf and det h, so the condition is Zariski-open.
  - The open set is non-empty, by the samples.
  - The restricted rank is ≤ 12 everywhere (review-r1, check 6).
- **A and B.** These restate hypotheses. No mathematical content changes.

## Target and status

The same as round 1; see proposal-r1.md.

- **Problem B** (problem-ledger appendix, `sec:status-B`): Status **OPEN**, Priority **CRITICAL PATH**, Completion **PROGRAMME CONDITIONAL**.
  - Missing step: derive δS_D = 0 for the allowed fixed-volume variations from the microscopic dynamics, together with the area term and its relation to the emergent metric.
  - ch17 (Problem B entry, and the order-of-work passage): a B derivation that invokes `ass:dictionary` is DERIVED only after Problem A.
  - No discrepancy between ch17 and the ledger.
- **Edge:** `B.kref-boundary-operators-smatrix-fluctuations-tnn-phi2`.
- **Sub-target:** the "further first-order contribution" that the \(\LUV^2\)-defect paragraph requires, tested here on the class of normal-dependent boundary densities.
- **Dependencies:** Problem F (the value of c); Problem A (DERIVED gate).
- **Classification:** PROGRAMME-CONDITIONAL setting. A derivation within the class, plus a bounded obstruction.

## Source reading

Digest + targeted reads (round 2).

- Live appH was re-hashed at the start and again before writing: 3aa45e0ba8ae645d9308567a0eee02d87d2afe94 / 1607401. This matches the dispatch pin, so there was no abort.
- Read in full this round:
  - `review-r1.md`, pinned at sha1 f88babab47694b121edd6864856e55d613a59d18 (16176 B);
  - `proposal-r1.md`;
  - `payload_src_r1.tex`;
  - `make_payload_r1.py` and its outputs.
- PRE is unchanged since r1, so the targeted reads of r1 (listed in proposal-r1.md, Source reading) still stand.
- No full scan: no definition, assumption, scope or status passage is changed.

## Research and reasoning

The derivations are unchanged from round 1 (proposal-r1.md: Q1, Q2, the ℓ² lemma, the classification, the ℓ⁴ test about a constant block, the fork list, literature). The gatekeeper verified them in review-r1, checks 1–6, including the symbolic universality of the two constraint relations at generic ω. This round changes only the wording of the payload, as recorded under Result, plus the tiered remark below.

**Tiered "carries over to A" remark.** This replaces the transfer sentence in r1's ranked avenue 1.

- **Hypotheses:**
  - (H6) stationarity holds at the constant blocks;
  - (H1) the edge density is pointwise in the value of ω;
  - (H2) the edge density is quadratic in the binormal;
  - (H5) the setting of the defect paragraph.
- **Conclusion:** a Jordan-cut regulator density for nonconstant Θ either breaks joint O(4) covariance, or depends on the normal only through the isotropic κ(ρ)/3 class.
- **Tier:** conditional on H1, H2, H5 and H6. It constrains what a Problem-A construction would have to supply. It is not a result about Problem A, and it is not in the payload.

## Claim classification

Unchanged from r1 (C1–C12), except as follows.

| # | Claim | Class |
|---|---|---|
| C9 | The ℓ⁴ test about a constant block forces f± = 0 (general and covariant classes, with a non-adapted normal) | Derived within the class under H3, which is now stated as a hypothesis (snippet A). Exact at 7 non-adapted blocks. Pf > 0 by Zariski-openness of the rank condition (rational entries) and continuity, verified by the gatekeeper. Pf < 0 by a joint reflection (snippet D). |
| C13 | "Carries over to A": with constant-block stationarity, a Jordan-cut density that is pointwise and quadratic in the binormal either breaks joint covariance or depends on the normal only through κ(ρ)/3 | Conditional on H1, H2, H5 and H6. Proposal only, not in the payload. Not a result about A. |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`.

**Position, anchor and kept text:** exactly as in round 1.

- A new paragraph goes immediately before the unique anchor line `\paragraph{Replica insertion identity (conditional; not closure).}` (PRE line 4925).
- That places it directly after the item-199 paragraph "Boundary terms of the reference modular Hamiltonian and the vacua of neighbouring backgrounds". That paragraph ends `...derive Assumption~\ref{ass:EE}. Problem~B remains open and PROGRAMME CONDITIONAL.` and is followed by a blank line.
- Nothing is replaced or deleted.
- Labels used: `eq:Smatrix` (ch03:143) and `ass:EE` (ch06:71). No new labels, no citations, no status-label change.

**Differences from r1.** All are whitespace-insensitive, and `make_payload_r2.py` asserts each one:

- snippets A, B, C and D;
- the optional Q1 wording;
- line re-wrapping in paragraphs 1–3 only.

The scope paragraph (paragraph 4) is byte-identical to r1.

```latex
\paragraph{Normal-dependent boundary densities and the \(\LUV^2\) defect (derivation within the class; bounded obstruction; not closure).}
Keep the setting of the preceding paragraph and of the paragraph on the \(\LUV^2\) defect about nonconstant
backgrounds as a first-law term, with the Yang--Mills term of Equation~\eqref{eq:Smatrix}. With \(X^a=x^a+A^a\) in the
matrix chart and the trace weighted by \(\rho\), the part of \(\rho\,\eta_{ac}\eta_{bd}\{X^a,X^b\}\{X^c,X^d\}\)
quadratic in \(A\) is bilinear in the first derivatives of \(A\), with coefficients algebraic in the value of
\(\omega\) (exact; the first derivatives of \(\Theta\) enter only its Euler--Lagrange operator). So are the scalar
density \(\rho\,G^{\mu\nu}\partial_\mu\phi\,\partial_\nu\phi\) and the Maxwell--axion form of the connection sector in
the paragraph on Moser variables. Their variations with respect to the background and their canonical tensors
therefore contain no term \(t^{ij}\partial_i\partial_j\phi^2\), and relative to them the Bisognano--Wichmann form of
the preceding paragraph has no boundary term of the kind of \(2\pi\xi\int\phi^2\). Such terms arise from a change of
presentation: with \(\chi=\rho^{-1/2}\phi\) and \(\rho=(\det G)^{1/4}\) the scalar density acquires
\(\tfrac12\sqrt G\,G^{\mu\nu}V_\mu\partial_\nu\chi^2\), whose variation with respect to \(G\) gives \(t^{ij}\)
proportional to \(G^{ij}\) and a boundary density that does not depend on the normal; and by the fixed-algebra
identity of the preceding paragraph a change of presentation adds nothing to \(\mathrm dS_D\).

\emph{Normal-dependent densities.} An improvement \(\partial^\alpha\partial^\beta(Y_{\mu\alpha\nu\beta}\phi^2)\) of
the stress, with \(Y\) a tensor with the symmetries of a curvature tensor, changes the boost integral of the flat
half-space by a boundary term proportional to \(\int Y(u,m,u,m)\,\phi^2\), with \(u\) the normal of the slice and
\(m\) that of the boundary in it; for
\(Y_{\mu\alpha\nu\beta}=\xi(G_{\mu\nu}G_{\alpha\beta}-G_{\mu\beta}G_{\alpha\nu})\) it is the term of the preceding
paragraph. Let such a term, with \(\langle\phi^2\rangle\) of order \(\LUV^2\), be a contribution in addition to
\(c\,A_G(\partial D)\) whose part of that order is \(\int_{\partial D}Y(u,m,u,m)\,\mathrm dA_G\), with \(Y\) a smooth
function of the value of \(\omega\) with values in curvature-type tensors. For geodesic balls its term of order
\(\ell^2\) is \(\tfrac{4\pi}3\ell^2\,\mathrm{Ric}_Y(u,u)(p)\), with \(\mathrm{Ric}_Y\) the contraction of \(Y\) with
\(G\). On the directions of the paragraph on the defect the values \(\delta\omega(p)\) fill the tangent space of the
level set of \(\operatorname{Pf}\omega\), which contains values with \(\delta G\) not proportional to \(G\); with
\(k\) the conormal of the slice and \(\mathrm{Ric}^\sharp_Y=G^{-1}\mathrm{Ric}_YG^{-1}\),
\(\mathrm{Ric}_Y(u,u)=\mathrm{Ric}^\sharp_Y(k,k)/G^{-1}(k,k)\); its stationarity for every \(k\) gives
\(\delta\mathrm{Ric}^\sharp_Y(k,k)\,G^{-1}(k,k)=\mathrm{Ric}^\sharp_Y(k,k)\,\delta G^{-1}(k,k)\), and since
\(G^{-1}(k,k)\) is an irreducible polynomial in \(k\), \(\mathrm{Ric}_Y=\kappa G\) with \(\kappa\) a function of
\(\rho\). So \(Y(u,m,u,m)=\kappa(\rho)/3+W(u,m,u,m)\), with \(W\) of zero contraction with \(G\); the first term is a
coefficient of the class of the paragraph on configuration-dependent area coefficients.

\emph{Order \(\ell^4\) about a constant block.} With \(E(v,w)=W(u,v,u,w)\), traceless on the slice, geodesic balls of
a smooth three-metric give
\[
  \int_{\partial D}E(m,m)\,\mathrm dA=\frac{4\pi}{15}\,\ell^4\Bigl[\nabla^i\nabla^jE_{ij}-\frac13R^{ij}E_{ij}\Bigr](p)
  +O(\ell^6),
\]
with no terms of order \(\ell^2\) or \(\ell^3\) (exact in Riemann normal coordinates). Let the density be covariant
under the transformations of \(\mathrm O(4)\) that act on the chart and the matrix index together, as every term built
from the Yang--Mills term and \(\eta\) alone is. At a value of \(\omega\) with \(\operatorname{Pf}\omega>0\) and
distinct block values, the curvature-type tensors invariant under its stabiliser form a four-dimensional space, and
those of zero contraction are spanned by the parts \(W_\pm\) of zero contraction of \(\omega_\pm\otimes\omega_\pm\),
with \(\omega_\pm\) the parts of \(\omega\) self-dual and anti-self-dual for \(G\) (exact at the blocks below). So
\(W=f_+W_++f_-W_-\) with \(f_\pm\) smooth functions of the value of \(\omega\). About a constant block the defect and
the change of the term \(\kappa(\rho)/3\) vanish at order \(\ell^4\) on the directions of the paragraph on the defect,
so stationarity there requires the first-order change of the bracket to vanish at \(p\). Take a slice whose normal
lies in no plane invariant under \(G^{-1}\omega\). In exact arithmetic at seven constant blocks (four random values
and three rotated block forms with block ratios \(2\), \(\tfrac{11}{10}\) and \(100\)), on the 38-dimensional space of
two-jets at \(p\) of closed \(\delta\omega\) with \(\delta\rho\) vanishing to second order and \(\delta\mathfrak J\)
to first order, this condition, with \(f_\pm\) and their first derivatives as unknowns, has rank \(12\) of \(14\), and
its null space consists of the derivatives along \(\mathrm d\operatorname{Pf}\), which these two-jets do not see; so
\(f_+=f_-=0\) there. On the same two-jets \(\delta R_\Pi(p)\) and the change of the term \(\kappa(\rho)/3\) vanish,
and without \(\delta\mathfrak J=0\) they do not; for a normal in an invariant plane the rank is \(6\). The constraints
have rank \(33\) of \(35\) at every block tested, with two relations that hold at every value of \(\omega\), the
divergence of \(\delta(\rho\mathfrak J)\) fixed by the second derivatives of \(\delta\rho\) and the gauge identity
\(\Theta^{\nu\lambda}\partial_\lambda\delta(\rho\mathfrak J^\nu)=0\); since the entries are rational in the value of
\(\omega\) and the rank of a matrix does not drop near a point, the rank \(12\) holds off a proper algebraic subset of
the values with \(\operatorname{Pf}\omega>0\), so \(f_\pm=0\) at every such value by continuity, and at the values
with \(\operatorname{Pf}\omega<0\) by a reflection, which exchanges \(W_+\) and \(W_-\). A density of this form with a
nonzero part \(W\) would therefore break at order \(\ell^4\) the stationarity of the constant blocks, and the only
densities of the class compatible with it change \(c\) to \(c+\kappa(\rho)/3\), the class of the paragraph on
configuration-dependent area coefficients, in which no coefficient supplies the required term.

These statements are for the Poisson limit, the Euclidean section with \(\eta=\delta\), four matrix coordinates, the
Yang--Mills term, first order about the backgrounds stated, the balls, directions and two-jets of the paragraph on the
defect, and densities that are pointwise in the value of \(\omega\), quadratic in \(u\wedge m\) and covariant under the
joint rotations, with the order counting of the preceding paragraph; the reading of the improvement terms is by the
form of the flat half-space. Densities with other dependence on the normal or on derivatives of \(\omega\), regulator
data that break the joint covariance, the Gauss-law edge terms and the contact terms of the connection and tensor
blocks, extrinsic-curvature terms, non-pointwise terms and a change of the covariance of the state are not covered.
They do not compute the boundary terms of the modular Hamiltonian about nonconstant backgrounds, do not supply a
further first-order contribution that cancels the defect, and do not derive Assumption~\ref{ass:EE}.
Problem~B remains open and PROGRAMME CONDITIONAL.
```

The fenced block equals `payload_src_r2.tex` (sha1 d981f11d70ac4a2ebd3d60a57d34b8f2a5f756fd, 7650 B, LF). The generator converts it to CRLF.

**Stale passages elsewhere:** none edited, as in r1.

## Verification scripts

All scripts are in `proposals/287-b-kref-normal-boundary/`.

The mathematical scripts are unchanged from r1, and r1's reproduction pack (proposal-r1.md, items 1–5) still stands. The gatekeeper re-ran them with off-default parameters in review-r1, check 1.

| Script (sha1) | Role |
|---|---|
| `verify_287.py`, `check_direct_287.py`, `q1_action_287.py`, `explore_noncov_287.py` | Unchanged from r1. |
| `build_src_r2.py` (79398b28a4a067590b8cca31f9310c7841b747f7) | Builds `payload_src_r2.tex` from the pinned `payload_src_r1.tex` (87410126efdfe05fa8c6d0b15788e4caf5578929 / 7233). It extracts snippets A–D from the pinned `review-r1.md` and applies them, plus Q1, as whitespace-insensitive exactly-once replacements. It then re-wraps the touched paragraphs without splitting any inline math, keeping the `\paragraph` and display lines fixed. |
| `make_payload_r2.py` (a4d5d0fc681ab5888c57eecc32ea397e9635193a) | The r2 generator. It pins PRE and the review sha1; runs the snippet guards with their positive controls; keeps every r1 guard and control; performs the splice; and writes the spliced copy and the CRLF payload. |

**Reproduction pack (round 2).**

1. **Source build** (from the repo root): `python proposals/287-b-kref-normal-boundary/build_src_r2.py`. Expected output:
   - `touched paragraphs (0-based): [0, 1, 2]`;
   - `payload_src_r2.tex sha1 d981f11d70ac4a2ebd3d60a57d34b8f2a5f756fd 7650 B`;
   - `max line length: 138`. That longest line is the unchanged `\paragraph` title.
2. **Payload** (from the repo root): `python proposals/287-b-kref-normal-boundary/make_payload_r2.py`. The output is saved in `make_payload_r2.out`. Expected:
   ```
   anchor follows the item-199 paragraph directly: OK
   review-r1.md pinned: f88babab47694b121edd6864856e55d613a59d18
   snippet A verbatim mod whitespace: True   (B, C, D likewise)
   optional Q1 wording applied: True
   r2 = r1 + {A,B,C,D,Q1} mod whitespace: True
   CTRL-FIRED snippet-verbatim
   CTRL-FIRED nothing-else-changed
   longest inline math body: 92 bytes
   payload guards: CLEAN
   CTRL-FIRED bom / bare-lf / bare-cr / control-byte / double-blank / trailing-ws / label:no-such-label-kit /
     display-balance / inline-balance / brace-balance / long-inline / non-ascii / start / closer / closer-count /
     closure-claim / process-language / new-label / escape-tail / inline-split / double-backslash-cmd / orphan-name
   backslash-survival: CLEAN ; CTRL-FIRED backslash-survival
   status-vocabulary: [b'PROGRAMME CONDITIONAL'] ; CTRL-FIRED status-vocabulary
   preceding-count guard: CLEAN ; CTRL-FIRED preceding-count
   next paragraph refers to "preceding paragraph": False
   PRE   sha1 3aa45e0ba8ae645d9308567a0eee02d87d2afe94  1607401 B
   INS   sha1 70e6fd071322c9d72473c8eb1154c440e68f6db9  7727 B  CRLF=76
   POST  sha1 7105b9afb2784b8f45b0f96a962d27a682a05927  1615128 B
   anchor PRE line 4925, POST line 5001
   payload POST lines 4925-5000
   POST slice check: OK
   ```
   The two new controls work as follows.
   - `snippet-verbatim` reverts A's "transformations of" to "rotations of". The snippet check must then fail.
   - `nothing-else-changed` alters an untouched scope word ("four matrix coordinates" → "five matrix coordinates"). The snippet check must still pass, but the equality "r1 + replacements" must fail.
3. **Cert** (from the repo root):
   `python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/287-b-kref-normal-boundary/appH-microscopic-proofs-spliced-r2.tex --probe "Normal-dependent boundary densities" --probe "about a constant block" --probe "Replica insertion identity"`
   The log is `cert-r2.log`:
   ```
   7105b9afb2784b8f45b0f96a962d27a682a05927 chapters/appH-microscopic-proofs.tex (1615128 B)
   sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
   undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
   bibtex Warning--: 0
   Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
   Output written: 655 pages, 4595234 bytes
   probe 'Normal-dependent boundary densities': 1 ; 'about a constant block': 4 ; 'Replica insertion identity': 1
   throwaway repo: git diff --check rc=0, 0 lines ; control FIRED ; scratch trees removed: True
   CERT PASS
   ```
4. **The r1 artefacts are untouched.** `payload_r1.crlf.tex` is still 3c927ef91829cf01d2ea56858acf23f650502fc8 / 7309. `appH-microscopic-proofs-spliced-r1.tex` is still 330e3dad2e18f70415da1ca757e05de586cb8b5a / 1614710.

## Decisions Taken

- D1–D5 of round 1 stand.
- **D6. Optional Q1 wording: applied.**
  - Reason: the new wording is exact for all three presentations. Their coefficients are algebraic in the background values (Θ; G and ρ; b). Varying any of them, not only G, leaves a bilinear in the first derivatives of the fluctuation, so no t^{ij}∂_i∂_jφ² term can appear.
  - Rejected: keeping "with respect to G", which is loose for the matrix-chart density.
- **D7. Snippet C's inline length: kept verbatim, with the limit raised to 92 for this payload only.**
  - Reason: verbatim application was the instruction, the formula is mathematically correct, and the cert shows 0 Overfull boxes.
  - Rejected: moving the formula into a display, which would alter the snippet.
- **D8. Scope sentence "joint rotations": left unchanged and flagged.**
  - Reason: it is outside the snippets, and the dispatch says to change nothing else.
  - A one-word fix is recorded under Result for the gatekeeper to decide on.
- **D9. Cubic-term exclusion: not made explicit.**
  - Reason: it is optional and outside the snippets, and it is already implicit in "the Yang--Mills term".

## Milestone assessment

Routine. This is a bounded obstruction with a classification sub-lemma. No critical-path step is derived.

## Status-label recommendation

- Current critical-path list (ch17 and the ledger): A, B, C, D1, E, F, G-derived, N.
- Affected label: Problem B only, which stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.
- No change recommended.

## Author decision needed

None.

## Remaining open step

As in r1. To close the defect sub-target, a first-order contribution to dS_D that cancels c·(4π/15)ℓ⁴δ[𝔖_nn](p) must still be derived.

**Open avenues, ranked derivation-first (per review-r1):**

1. **Covariance-breaking regulator or cut data (relaxes H3).**
   - This is the only pointwise class that survives the constant block. The evidence is exploratory: floating-point runs at two seeds.
   - It needs a span test about nonconstant backgrounds, and it is gated on Problem A.
   - What transfers to A is only the tiered conditional statement C13 (on H1, H2, H5 and H6). It is not a result about A.
2. **Covariance-changing state families that preserve the vacuum character.** The overlap with the 271 class must be settled first.
3. **Gauss-law edge and contact terms,** including the Belinfante term found in Q1. F-coupled.
4. **Non-pointwise UV/IR terms (relaxes H1).**
5. **Extrinsic-curvature terms of the ABCH type.**
6. **(Bottom) harmonics with l ≥ 4 (relaxes H2).** Expected to repeat the no-go. Not proposed.

Problem B's Missing step is untouched: dS_D = 0 from the microscopic dynamics, and the map from the area term to the emergent metric.

## Special instructions for the gatekeeper

- Confirm that the r2 diff is exactly snippets A–D plus the Q1 wording, modulo whitespace. `make_payload_r2.py` asserts this against the pinned review. The `nothing-else-changed` control shows the equality check can fail.
- Decide whether the scope sentence should say "joint transformations of O(4)" rather than "joint rotations" (Result, point 2). A one-word r3 fix is ready if wanted.
- Confirm that the 92-byte inline formula from snippet C is acceptable. The cert reports 0 Overfull boxes, max 0.000pt.
- Must not be asserted (as in r1):
  - that the boundary terms of K_ref about nonconstant backgrounds were computed;
  - anything about covariance-breaking densities beyond "not covered";
  - that the flat-half-space improvement/BW statement is a statement about G;
  - that the A-transfer remark is a result about A.
