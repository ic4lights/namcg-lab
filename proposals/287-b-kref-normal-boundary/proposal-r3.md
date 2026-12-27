# Proposal 287-b-kref-normal-boundary, round 3

## Result

The substance is unchanged from rounds 1 and 2. Review-r2 returned ACCEPT WITH REQUIRED REVISIONS (OPEN 0/0) with one minor finding, m4. Round 3 makes exactly one change:

- It applies snippet E of `review-r2.md` verbatim, as a whitespace-insensitive, exactly-once replacement checked by machine against the sha1-pinned review: "covariant under the joint rotations," becomes "covariant under the joint transformations of \(\mathrm O(4)\),".
- It re-wraps paragraph 4 of the payload (the scope paragraph) only. Paragraphs 1-3 are byte-identical to r2.

The scope sentence now names the hypothesis that snippet A states (joint O(4), including the det -1 reflection that snippet D uses for Pf < 0). No mathematics changes, so nothing was re-derived.

**Headline (unchanged).** Consider normal-dependent boundary densities ∮Y(u,m,u,m)dA_G that are pointwise in the value of ω, quadratic in u∧m and covariant under joint O(4). Require stationarity at the constant blocks. Then the only compatible densities change c to c + κ(ρ)/3. That is the item-270 class, and it does not supply the required term. This is a bounded obstruction with a classification sub-lemma. Nothing is closed. Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

### How the round-2 finding was addressed

| Finding | Action in r3 |
|---|---|
| m4 (the scope sentence says "joint rotations", but the result is proved for joint O(4)) | Snippet E applied verbatim, exactly once, modulo whitespace; paragraph 4 re-wrapped; INS, POST and the cert regenerated. `make_payload_r3.py` asserts that r3 = r2 + E (mod whitespace) and that paragraphs 1-3 are byte-identical to r2, each with a positive control. |
| M1, m1-m3 | Closed in review-r2; untouched. |

## Target and status

Unchanged from round 2 (see proposal-r2.md).

- **Problem B** (problem-ledger appendix, `sec:status-B`): Status **OPEN**, Priority **CRITICAL PATH**, Completion **PROGRAMME CONDITIONAL**. ch17 and the ledger agree.
- **Sub-target:** the "further first-order contribution" required by the \(\LUV^2\)-defect paragraph, tested on normal-dependent boundary densities.
- **Dependencies:** Problem F (value of c); Problem A (DERIVED gate).
- **Classification:** PROGRAMME-CONDITIONAL; a derivation within the class plus a bounded obstruction.

## Source reading

Digest + targeted reads (round 3).

- Live appH re-hashed before any work: 3aa45e0ba8ae645d9308567a0eee02d87d2afe94 / 1607401. This matches the dispatch pin, so there was no abort.
- Read in full this round: `review-r2.md` (sha1 03a3d6fbd2f7815e172c82e3e9f19e5a88cd0014, 9020 B), `payload_src_r2.tex`, `make_payload_r2.py`, `build_src_r2.py`, `cert-r2.log`, and the relevant sections of `proposal-r2.md`.
- PRE is unchanged since r1, so the targeted reads of r1 still stand. No full scan: no definition, assumption, scope or status passage of the manuscript changes.

## Research and reasoning

Unchanged from rounds 1 and 2. The only edit is wording: the scope sentence now matches hypothesis H3 (joint O(4) covariance) as stated by snippet A and as used by snippet D's reflection argument for Pf < 0. As review-r2 notes, densities that are covariant under SO(4) but not O(4) on Pf < 0 are not covered. They fall under open avenue 1 (covariance-breaking data).

## Claim classification

Unchanged from r2 (C1-C13). The scope wording of C9 now matches its hypothesis H3 = joint O(4).

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`.

- **Position, anchor and kept text:** exactly as in rounds 1-2. A new paragraph goes immediately before the unique anchor line `\paragraph{Replica insertion identity (conditional; not closure).}` (PRE line 4925). That places it directly after the item-199 paragraph "Boundary terms of the reference modular Hamiltonian and the vacua of neighbouring backgrounds".
- Nothing is replaced or deleted.
- Labels used: `eq:Smatrix` and `ass:EE` (both exist). No new labels, no citations, no status-label change.

**Difference from r2.** Snippet E only, in paragraph 4. That paragraph is re-wrapped (width 118, inline math unsplit). Paragraphs 1-3 are byte-identical to r2.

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
defect, and densities that are pointwise in the value of \(\omega\), quadratic in \(u\wedge m\) and covariant under
the joint transformations of \(\mathrm O(4)\), with the order counting of the preceding paragraph; the reading of the
improvement terms is by the form of the flat half-space. Densities with other dependence on the normal or on
derivatives of \(\omega\), regulator data that break the joint covariance, the Gauss-law edge terms and the contact
terms of the connection and tensor blocks, extrinsic-curvature terms, non-pointwise terms and a change of the
covariance of the state are not covered. They do not compute the boundary terms of the modular Hamiltonian about
nonconstant backgrounds, do not supply a further first-order contribution that cancels the defect, and do not derive
Assumption~\ref{ass:EE}. Problem~B remains open and PROGRAMME CONDITIONAL.
```

The fenced block equals `payload_src_r3.tex` (sha1 86ec4ea67517b0031a6597693eec1f38d1c8df4c, 7676 B, LF). The generator converts it to CRLF and appends one CRLF.

## Verification scripts

| File (sha1) | Role |
|---|---|
| `build_src_r3.py` (d970f40276e2b19f15404ce7b4670219bd08784a) | Builds `payload_src_r3.tex` from the pinned `payload_src_r2.tex` (d981f11d70ac4a2ebd3d60a57d34b8f2a5f756fd / 7650). It extracts snippet E, the only Replace/with snippet, from the pinned `review-r2.md` and applies it whitespace-insensitively exactly once. It asserts that the match lies in paragraph 4 (block index 3) and re-wraps that paragraph only, with the r2 wrapper. Output: `build_src_r3.out`. |
| `make_payload_r3.py` (595ef69edff12c56850440d7ef857dff285a6a0f) | The r3 generator. It is derived from `make_payload_r2.py` and keeps every r2 guard and control. It pins PRE, `review-r1.md` and `review-r2.md` (sha1). The r2 cumulative check now reads r3 = r1 + {A,B,C,D,Q1,E}. New r3 guards: r3 = r2 + E exactly once mod whitespace (old text absent, new text once); paragraphs other than 4 byte-identical to r2. New controls: `snippet-E-applied` (reverts E); `r3-only-E` (adds an extra one-word change); `rewrap-paragraph-4-only` (a whitespace-only change in paragraph 2 that passes the mod-whitespace check but must fail the byte check). It writes `payload_r3.crlf.tex` and `appH-microscopic-proofs-spliced-r3.tex`. Output: `make_payload_r3.out`. |
| `build_src_r2.py`, `make_payload_r2.py` | Unchanged r2 files. `build_src_r2` is imported for the pinned r1 snippets and the wrapper. |

Inside `make_payload_r3.py`, the variable `src2` (kept from r2 to keep the diff small) holds the r3 source text.

**Reproduction pack** (all commands from the repository root):

1. `python proposals/287-b-kref-normal-boundary/build_src_r3.py`. Expected output:
   - `blocks other than paragraph 4 byte-identical: True`;
   - `payload_src_r3.tex sha1 86ec4ea67517b0031a6597693eec1f38d1c8df4c 7676 B`;
   - `max line length: 138`.
2. `python proposals/287-b-kref-normal-boundary/make_payload_r3.py`. Expected: rc 0, output saved as `make_payload_r3.out` (sha1 a8010fb1b6a22951a63b42ab3298a91f500ce771). Key lines:
   ```
   review-r1.md pinned: f88babab47694b121edd6864856e55d613a59d18
   r3 = r1 + {A,B,C,D,Q1,E} mod whitespace: True
   CTRL-FIRED snippet-verbatim
   CTRL-FIRED nothing-else-changed
   review-r2.md pinned: 03a3d6fbd2f7815e172c82e3e9f19e5a88cd0014
   r3 = r2 + snippet E (exactly once) mod whitespace: True
   paragraphs other than paragraph 4 byte-identical to r2: True
   CTRL-FIRED snippet-E-applied
   CTRL-FIRED r3-only-E
   CTRL-FIRED rewrap-paragraph-4-only
   longest inline math body: 92 bytes
   payload guards: CLEAN
   (22 kit CTRL-FIRED lines, bom ... orphan-name)
   backslash-survival: CLEAN / CTRL-FIRED backslash-survival
   status-vocabulary: [b'PROGRAMME CONDITIONAL'] / CTRL-FIRED status-vocabulary
   preceding-count guard: CLEAN / CTRL-FIRED preceding-count
   next paragraph refers to "preceding paragraph": False
   PRE   sha1 3aa45e0ba8ae645d9308567a0eee02d87d2afe94  1607401 B
   INS   sha1 2b22cab0e041fd989d4f4846bb2bc83e02686ad1  7753 B  CRLF=76
   POST  sha1 8144b31ba4c0dbfc18103e0104f262da6f98c735  1615154 B
   anchor PRE line 4925, POST line 5001
   payload POST lines 4925-5000
   POST slice check: OK
   ```
   **Independent byte accounting.**
   - The source grows from 7650 to 7676 bytes (+26): "transformations of \(\mathrm O(4)\)" is 26 bytes longer than "rotations".
   - The line count is unchanged (CRLF=76), so there is no CRLF delta.
   - INS = 7727 + 26 = 7753.
   - POST = 1607401 + 7753 = 1615154.
3. **Cert:** `python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/287-b-kref-normal-boundary/appH-microscopic-proofs-spliced-r3.tex --probe "Normal-dependent boundary densities" --probe "about a constant block" --probe "Replica insertion identity"`. Log: `cert-r3.log` (sha1 941c0091b982786de50f9e68ec000cc61568153f).
   ```
   8144b31ba4c0dbfc18103e0104f262da6f98c735 chapters/appH-microscopic-proofs.tex (1615154 B)
   sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
   undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
   bibtex Warning--: 0
   Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
   Output written: 655 pages, 4595238 bytes
   probe 'Normal-dependent boundary densities': 1
   probe 'about a constant block': 4
   probe 'Replica insertion identity': 1
   control (trailing space injected): git diff --check rc=2 -> FIRED
   scratch trees removed: True
   CERT PASS
   ```

**Artefact hashes:**
- `payload_r3.crlf.tex`: 2b22cab0e041fd989d4f4846bb2bc83e02686ad1 (7753 B);
- `appH-microscopic-proofs-spliced-r3.tex`: 8144b31ba4c0dbfc18103e0104f262da6f98c735 (1615154 B).

## Decisions Taken

- D1-D7 and D9 stand.
- **D8 (superseded). Scope sentence:** snippet E applied as m4 requires. The r2 decision to leave the sentence unchanged is withdrawn.
- **D10. Re-wrap scope:** only paragraph 4 is re-wrapped. After the re-wrap, the closing status sentence shares a line with the sentence before it. Its text and its position at the end of the payload are unchanged, and the `closer` and `closer-count` guards pass.

## Milestone assessment

Routine. This is a bounded obstruction with a classification sub-lemma. No critical-path step is derived.

## Status-label recommendation

- Current critical-path list (ch17 and the ledger): A, B, C, D1, E, F, G-derived, N.
- Affected label: Problem B only, which stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.
- No change recommended.

## Author decision needed

None.

## Remaining open step

As in r2. A first-order contribution to dS_D that cancels c·(4π/15)ℓ⁴δ[𝔖_nn](p) must still be derived.

**Open avenues, ranked derivation-first (per review-r2):**

1. Covariance-breaking regulator or cut data (relaxes H3), including densities covariant only under SO(4) on Pf < 0. A-gated.
2. Covariance-changing state families. Settle the overlap with the 271 class first.
3. Gauss-law edge and contact terms. F-coupled.
4. Non-pointwise UV/IR terms (relaxes H1).
5. Extrinsic-curvature terms of the ABCH type.
6. (Bottom) Harmonics with l ≥ 4 (relaxes H2). Expected to repeat the no-go; not proposed.

Problem B's Missing step is untouched.

## Special instructions for the gatekeeper

- Confirm that the r3 diff against r2 is exactly snippet E modulo whitespace, confined to paragraph 4. `make_payload_r3.py` asserts both, with positive controls.
- Re-compute INS and POST:
  - INS = CRLF(payload_src_r3) + CRLF = 2b22cab0e041fd989d4f4846bb2bc83e02686ad1 / 7753;
  - POST = 8144b31ba4c0dbfc18103e0104f262da6f98c735 / 1615154.
- Must not be asserted (as in r1-r2):
  - that the boundary terms of K_ref about nonconstant backgrounds were computed;
  - anything about covariance-breaking densities (including SO(4)-only ones) beyond "not covered";
  - that the flat-half-space statement is a statement about G;
  - that the A-transfer remark is a result about A.
