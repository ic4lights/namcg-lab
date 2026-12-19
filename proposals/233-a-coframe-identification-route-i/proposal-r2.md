# Proposal 233-a-coframe-identification-route-i, round 2

Frontier edge: `A.coframe-identification-route-i` (gap A, chain-4 head, rank 1).
Round 2, revising round 1 per `review-r1.md` (ACCEPT WITH REQUIRED REVISIONS;
the core bounded negative is accepted as sound). Disposition unchanged:
**RECORD-ONLY** (bounded negative; no payload; see "Proposed changes").

## Round 2 revisions (response to review-r1)

Word-only corrections. No new physics, no new assumptions, and no change to any
claim, conclusion, verdict, or status/priority/completion label; the
RECORD-ONLY disposition stands and no payload is engaged. `proposal-r1.md` is
preserved byte-unchanged for the gatekeeper's diff; this file is that copy plus
exactly the three edits below, taking the review's "Corrected snippet" text
word-for-word (math notation as in this document).

- **Finding 2 (REQUIRED) - item 122 corrected to item 059, at both locations
  the review names.** (a) Sec. 4.7 route R3: the quotation-marked caveat
  "noncompact SO(3,1) NOT established" is item 059's hypothesis class (the
  Elitzur / Fradkin-Shenker compact-group caveat), not item 122's. (b) The
  Claim-classification row 9 carries the same D1 noncompactness open point and
  is now attributed to the item-059 record. The substance of R3 is unchanged -
  item 059 is already inside the cited chain "items 059, 114-122, 126", so the
  chain reference stays accurate - and no other passage of this proposal refers
  to item 122's record.
- **Finding 1 (OPTIONAL; applied because the folder is being touched) -
  "Result" item 2.** "the complement, which is where the rank-six
  \(\Theta\mapsto G\) construction of appH L5148-5151/L5268 lives" is replaced
  by "the complement, on which the construction's six-parameter family is
  generic", so the Result no longer implies that the rank-six construction is
  defined only off the consistent class. Sec. 4.5(iv) records the displayed
  datum "the map \(\Theta\mapsto G\) has rank six at every \(\Theta\) with
  \(\operatorname{Pf}\Theta\ne0\)" - a set that contains the consistent class -
  and is unchanged; Sec. 4.5(iii) mentions "the complement" without any such
  claim and is unchanged.
- No other change of any kind. The verification script and its recorded output
  are untouched (`verify233_r1.py`, sha1
  `cce695f2babbd4981809a69c1686f0ba302fe10b`, 14,943 B;
  `verify233_r1_output.txt`, sha1
  `492ad677cfdc67ff663ff995fc3e783bde4ea8af`, 5,301 B; both re-hashed this
  round), and no claim in the reproduction pack depends on either corrected
  phrase.

## Result

The route-(i) coframe identification - that the matrix VEV \(\langle\Phi\rangle/v\)
of `eq:vev-is-frame` equals the \(\Theta\)-built coframe
\(e^A{}_\mu=\eta^{AB}\omega_{\mu B}\), \(\omega=\Theta^{-1}\) (the undelivered
sentence at appH L5152-5155) - is **not derivable from the displayed
matrix/condensate data, and for generic \(\Theta\) it is not merely undelivered
but excluded** by the displayed vacuum manifold of `eq:V`. Precisely:

1. **(Established; displayed content independently re-verified.)** The
   identification is consistent with the vacuum manifold
   \(\Phi^\dagger\Phi=v^2\mathbb I\) (internal index contracted with \(\delta\),
   locked block real) **iff** \(\hat\omega^2=-\mathbb I\), i.e. \(\hat\omega=(\Theta/\ell^2)^{-1}\)
   is an orthogonal complex structure (displayed, appH L5272). On that class the
   operator metric is a restricted reflection metric,
   \(G=\mathbb I-2nn^T\) with \(n=-Je_0\) a spatial unit vector, and only two of
   the six antisymmetric \(\delta\Theta\) directions are tangent to the class.
   This package re-derives all of it independently (checks A-F of
   `verify233_r1.py`: the iff is an exact algebraic identity, signature- and
   reading-robust; the tangent count is exactly 2 by exact integer rank and on
   8 random class members).

2. **(Established; contrapositive of the displayed iff, teeth machine-checked.)**
   The consistent \(\Theta\) form a **2-parameter subvariety (codimension 4)**
   of the 6-dimensional space of real antisymmetric bivectors. For generic
   \(\Theta\) - the complement, on which the construction's six-parameter
   family is generic - the identification
   **contradicts** the displayed vacuum structure: \(e^Te\ne\mathbb I\) and
   \(\hat\omega^2\ne-\mathbb I\) simultaneously (checks B3/E1, 20 random
   samples, both \(\eta\) readings, with positive controls). Route (i)
   therefore cannot deliver `ass:emergent-op` for the condensate frame on
   generic \(\Theta\) within the displayed class.

3. **(Established inventory of displayed data; bounded negative.)** No displayed
   equation, variation principle or identity determines the condensate profile
   \(\langle\Phi^A{}_\mu(x)\rangle\) from matrix data: the \(\Phi\) field
   equation `eq:Phi-eom` is \(\Theta\)-free; the only matter coupling
   \(S_{\mathrm{matter}}(\Psi,\hat X)\) in `eq:Smatrix` is an unspecified
   placeholder; the cubic \(C_{\mu\nu\lambda}\)-term is pure \(\hat X\) with
   symmetries "constrained by the requirement", not derived; the representative
   vacuum `eq:VEV` and `ass:frame-lock` are recorded assumptions; the
   dictionary `ass:dictionary` is an assumed "matching condition, not an
   established result"; and the Poisson-limit \(\Theta\) itself is chosen "by
   hand" in `rem:ch3-varying-theta`. Hence the identification is not derivable
   from the displayed data (Sec. 4.4).

4. **(Synthesis; conditional.)** Sharpening of the item-231 C7 boundary:
   "deriving the tie from matrix/condensate data" (review-r2 L133, the only
   route \(\mathcal C_B\) leaves open) requires data the manuscript does not
   contain - a specified matter coupling, a vacuum-selection mechanism, a
   derived scale tie \(\ell\), or a derived frame-lock (Sec. 4.6, routes
   R1-R3). Even a successful tie would discharge `ass:emergent-op` only on the
   consistent subclass (reflection metrics, 2-dimensional tangent family), not
   on the full six-parameter \(\Theta\)-built family.

**Nothing is closed.** The identification remains undelivered (appH L5155 and
L5274 stand); route (i) remains the only live positive avenue for the
`ass:emergent-op` discharge, now with a precise missing-input list and a
bounded exclusion for generic \(\Theta\). Any future positive result on this
edge stays PROGRAMME-CONDITIONAL (ch17 L671-676: dictionary-invoking
derivations are DERIVED only after Problem A).
## Target and status

**Edge (frontier, grep-verified).** `A.coframe-identification-route-i`: Problem A,
gap A, chain-4 head, rank 1, `state: untried`, `prior_attempts: []`. Its
`requires_symbols` name the identification itself as the missing object ("DERIVED
from matrix/condensate data, not posited"), the already-displayed
operator-construction half (appH L5100-5151, quotable, NOT to be re-derived),
the consumer (the Problem-F `ass:emergent-op` discharge clause, appH
L5092-5095, route (i)), and the DERIVED-status gate (ch17 L671-676). Its
`missing_inputs`: "the identification itself: no source derives it - appH
L5155 states 'This identification is not derived'" and "no source names the
derivation route past the displayed construction".

**Target sentence (appH L5152-5155, verbatim).** "If
\(\langle\Phi\rangle/v\) of~\eqref{eq:vev-is-frame} were identified with
this coframe, the operator above would be that of
Assumption~\ref{ass:emergent-op} for the metric \(G\). This
identification is not derived." The operator-construction half is displayed
manuscript content (appH L5120-5151: scalar sector of the form `eq:O-eta` on
\(G\); \(\sqrt{|G|}(\tfrac16R_G-E)=\tfrac16\rho R[g_\rho]\) pointwise; the frame
map has rank six with no pure-gauge perturbation of \(G\) in its tangent
space). This package does not re-derive that half.

**Problem status (current manuscript, verbatim).** Problem A (appH L15-20):
"Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.
Completion: PROGRAMME CONDITIONAL." Problem F (consumed edge; item-231 record,
ledger ## 231): OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. The upstream
gate (ch17 L671-676, read live): "A derivation of B or F that still invokes
Assumption~\ref{ass:dictionary} is DERIVED only after Problem~A is." Any
positive result on this edge is therefore **PROGRAMME-CONDITIONAL**, never
DERIVED.

**Scope discipline.** This package addresses the single named edge only.
Problem A's Missing step (appH L2190-2197: the error-controlled modular
identification of \(K_0\) or \([\hat X,\Phi]\) with \(H_D\) or
\(U_{\mathrm{ent}}\), before the composite metric is defined) is **untouched**
and remains blocked (`A.identification-and-continuum`); the frontier records
this edge as not routing that gap, and this package keeps that boundary.
Item 231's accepted bounded no-go (class \(\mathcal C_B\), clauses C1-C7) is
**not** re-proposed: route (i) is Presentation-A/Theta-built and lies outside
\(\mathcal C_B\) by C7 and by the non-extension list ("Presentation A actions
(`eq:Smatrix`, Moyal/\(\Theta\) objects); any action containing a frame,
coframe, \(\Theta\) or composite-metric object"). This package operates on the
Presentation-A side of that boundary.

## Source reading

**Mode: digest + targeted reads** (no full scan; this package changes no
definition, assumption, scope statement or status passage, so protocol 3(c)
does not fire). Digest status: compact, tree-hash bb00f6f9d7c87c84;
`python scripts/make_digest.py --check` printed `DIGEST CURRENT` before the
targeted reads (noting the standing caveat that the tree is permanently dirty,
so the appH pin below was re-hashed directly). Pins verified this pass:
`chapters/appH-microscopic-proofs.tex` sha1
`969868f3808857c3351b1ffa0e6d761311bc0b44`, 1,353,883 bytes, 6778 lines -
byte-unchanged from the dispatch pin. No unreadable files.

**Read in full (ranges).**

- appH L5015-5098: the scaffold-rotation paragraph and the F conditional
  paragraph (class description, discharge clause L5092-5095, not-covered list).
- appH L5100-5263: the Poisson-limit paragraphs in full (scalar sector; frame
  construction L5143-5147 and rank-six datum L5148-5151; the target sentence
  L5152-5155; connection sector; quadratic form; beyond-quadratic; closing
  scope L5249-5263).
- appH L5265-5283: "what four matrix coordinates can supply" (image of
  \(\Theta\mapsto G\), rank six; linear response; **"Metric seen by the
  operators" L5272** - the displayed consistency analysis of exactly this
  identification, integrated via items 008/009; closing scope L5274) and the
  \(D\ge4\) paragraph L5276-5281 (operator metric vs induced metric; the
  \(G=c\,g\) exclusion for every \(D\ge4\)).
- appH L13-72: Problem A ledger entry (status verbatim) and the free/Poisson
  sector lemma (\(K_0\); the modular identification not performed).
- appH L2180-2197: the Problem A Missing step (modular identification).
- ch03-matrix-action.tex: L97-196 (def:matrix-coords, `eq:NC`, `eq:LUV-def`,
  `eq:Smatrix` with the cubic term and the \(S_{\mathrm{matter}}\) placeholder,
  def:matrix-coords-ext); L240-294 (`eq:V`, `eq:vacuum-manifold`, `eq:VEV`,
  `ass:frame-lock`, `eq:Phi-transform`); L306-372 (`eq:Phi-eom`,
  `eq:gauge-eom`, sec:ch3-relate, `ass:dictionary`); L373-395+
  (`rem:ch3-moyal-check`); L585-660 (`rem:ch3-varying-theta`: \(\Theta\)
  chosen by hand, "conditional; not a matrix derivation").
- ch04-vierbein-emergence.tex L60-169: `eq:polar`, Repair I/II,
  `eq:higgs-frame`, `eq:vev-is-frame`, def:vierbein, the two-repairs remark,
  def:composite-metric, `eq:g-from-e`.
- ch08-heat-kernel.tex L40-99, L270-324: `eq:O-eta`, `eq:split-loop`,
  `ass:emergent-op`, `rem:ch8-scaffold-vs-emergent`, `ass:laplace`.
- ch17-agenda.tex L663-682: the A/E gate and the critical-path sequence.
- proposals/231-f-emergent-op-discharge/proposal-r2.md Sec 5.1-5.3 (class
  \(\mathcal C_B\), C1-C7, non-extension list, Lemma 1, the \(\omega\)
  nuance) and review-r2.md L110-154 (avenue ranking; L133 "the only route this
  class leaves open"); reports/ledger.md ## 231 (routing verdicts; the
  trigger-2 non-firing precedent; the RECORD-ONLY precedent).
- reports/sme-scout-20261215-1733.md L19, L86-88 (Task 4).
- reports/graph/frontier.yaml: the edge `A.coframe-identification-route-i`
  (grepped, not read whole) and the post-232 dispatch order.
- Provenance of L5265-5274: proposals/008-auto-target (r1/r2) and
  proposals/009-matrix-coords-N8 (r1/r2), where the displayed analysis and the
  exact-rational checks were originated and integrated.

**Label use-sites checked** (via grep; the passages bearing on this package
were read): `eq:vev-is-frame` (16 sites; definition ch04 L91, target appH
L5152, and the appH L3217-3222/L3748/L3840/L3885/L3963/L3978/L5037 uses are
assumption-level), `ass:frame-lock` (appH L3184/3245/3292/3740/4126-4297/4494/
4591; ch03 L265 def, L849; assumption-level at every site; **no site ties
frame-lock to \(\Theta\)**), `ass:emergent-op` (ch08 L288 def; appH L5088;
ch16), `eq:O-eta` (ch08 L63 def; appH L5086/L5124/L5167), `def:composite-metric`
/`eq:g-from-e` (ch04 L156/L161; appH L3217/L5146/L5272).

**Literature.** No external citations are used in this package. The SME scout's
Task-4 statement ("no route reaches the Missing step ... do not manufacture an A
edge", L86-88) is weighed with the standing caveat: its Assessment text is
about Problem B's Missing step (\(\delta S_D=0\), the area term), not Problem
A's identification - the A/B conflation recorded as carry-over F4 in the
ledger's item-231 entry. It does not block this edge, and this package does
not rely on it.

## Research and reasoning

### 4.1 What is at stake, and the displayed consistency analysis

The target sentence makes route (i) a two-halves claim. The operator half is
displayed: the Poisson-limit scalar operator
\(\mathcal O_s=-\rho^{-1}\partial_\mu(\rho K^{\mu\nu}\partial_\nu\,\cdot\,)\)
has the form `eq:O-eta` on the metric \(G\) with \(G^{\mu\nu}=K^{\mu\nu}\),
\(\rho=1/|\operatorname{Pf}\Theta|\), \(G=\rho\,g_\rho\),
\(|\det g_\rho|=1\) (appH L5100-5141), and the frame
\(e^A{}_\mu=\eta^{AB}\omega_{\mu B}\), \(\omega_{\mu B}\Theta^{B\nu}=\delta_\mu{}^\nu\),
builds \(G_{\mu\nu}=\eta_{AB}e^A{}_\mu e^B{}_\nu\), "the form~\eqref{eq:g-from-e}
of Definition~\ref{def:composite-metric}" (L5143-5147). The identification
half is not displayed: that \(\langle\Phi\rangle/v\) of `eq:vev-is-frame`
**equals** this coframe. Only with the identification does the displayed
operator become "that of Assumption~\ref{ass:emergent-op} for the metric
\(G\)" - i.e. an operator built from the same emergent metric that
`def:composite-metric` defines from the condensate frame, which is what
`ass:emergent-op` (ch08 L287-294: built "from the emergent metric
\(g_{\mu\nu}\) of Chapter~\ref{ch:vierbein-emergence} ... and not from the
scaffold") asserts.

The manuscript already contains a conditional analysis of this identification,
in the paragraph "Presentation~A in the Poisson limit: what four matrix
coordinates can supply" (L5265-5274, integrated via items 008/009). Two
readings of "\(\Phi\) determined by matrix data" are treated there:

- **Embedding reading** (L5272, "an assumed dictionary not contained in the
  four-matrix class"): \(\Phi^I{}_\mu:=\partial_\mu x^I\), \(g:=\Phi^T\eta\Phi\),
  \(K=\theta^Tg\,\theta\) exactly. Result: the operator metric \(G=K^{-1}\) is
  **not** \(c\,g\) for any real Lorentzian \(g\), pointwise; the exclusion
  extends to every \(D\ge4\) (L5279: "for a Euclidean induced \(g\) an
  orthogonal complex structure gives \(G\propto g\), but then \(G\) is
  Euclidean"). So on this reading `ass:emergent-op` is not discharged either.
- **Identification reading** (L5272, the target of this edge): with
  \(\ell\) "the fixed length scale in \(\Theta/\ell^2\)",
  \(e=\eta^{-1}\hat\omega\), \(\hat\omega=(\Theta/\ell^2)^{-1}\), "If \(e\) is
  identified with \(\langle\Phi\rangle/v\) as in~\eqref{eq:vev-is-frame},
  then, with the internal index contracted with \(\delta\) and the locked block
  real, \(e^Te=\mathbb I\) on the vacuum manifold of~\eqref{eq:V} holds iff
  \(\hat\omega^2=-\mathbb I\), i.e. \(J:=\hat\omega\) is an orthogonal complex
  structure. Then \(G=\mathbb I-2nn^T\) with \(n=-Je_0\) ... so \(n\) is a
  spatial unit vector, and only two of the six directions of \(\delta\Theta\)
  are tangent to that manifold." The paragraph closes (L5274): "It does not
  derive \(\langle\Phi\rangle/v\) as a coframe and gives no value or sign of
  \(G_{\mathrm{eff}}\)."

The frontier's `missing_inputs` for this edge is accurate: no source derives
the identification and no source names a derivation route past the displayed
construction. This package's question is therefore exactly the frontier's:
can the identification be **derived** from matrix/condensate data
(\(\Theta=[\hat X^\mu,\hat X^\nu]/i\), the \(\Phi\) VEV)? The answer is no, on
two independent grounds, developed in 4.4 (no mechanism) and 4.5 (exclusion
for generic \(\Theta\)).

### 4.2 Independent verification of the displayed algebra (check script)

The displayed statements are quotable record, but the bounded negative in this
package rests on their exact content, so `verify233_r1.py` re-derives them from
matrix conventions fixed by the quoted lines (header of the script records the
conventions: \(T=(\Theta^{\mu\nu})\), \(\Omega=T^{-1}\), \(K=T^T\eta T\),
\(G=K^{-1}\), the rows-A reading \(e=\eta^{-1}\hat\omega\) of L5272, and the
vacuum-manifold condition \(e^Te=\mathbb I\) with the internal index contracted
with \(\delta\)). Results (all PASS; controls listed):

- **Check A** (first-paragraph chain, L5143-5147): \(G_{\mu\nu}=\eta_{AB}
  e^A{}_\mu e^B{}_\nu=(F_1\eta F_1^T)_{\mu\nu}\) with \(F_1=\Omega\eta\) equals
  \(K^{-1}\) identically (5 random + 1 exact-integer antisymmetric samples),
  and \(\eta_{AB}e^B{}_\mu=\Omega_{\mu A}\) is antisymmetric in \((A,\mu)\)
  because \(\Omega=T^{-1}\) is. Control: the perturbed identity fails.
- **Check B** (the displayed iff): \(e^Te+\hat\omega^2=0\) **identically** for
  general antisymmetric \(\hat\omega\) (symbolic, 6 free parameters; and random
  samples for both \(\eta=\mathrm{diag}(-1,1,1,1)\) and \(\eta=\delta\)) - the
  iff \(e^Te=\mathbb I\iff\hat\omega^2=-\mathbb I\) is an exact algebraic
  identity using only \(\eta^2=\mathbb I\). Check B2: the rows-\(\mu\) reading
  \(F_1=\hat\omega\eta\) gives \(F_1^TF_1=-\eta\hat\omega^2\eta\), whose
  \(=\mathbb I\) condition is **equivalent** to \(\hat\omega^2=-\mathbb I\)
  (conjugation by \(\eta\)); so the iff is reading-robust too, and the
  sign convention \(e\to-e\) is irrelevant (F2). Controls: a generic
  \(\hat\omega\) fails both sides simultaneously (non-vacuity); a class member
  satisfies both.
- **Check C** (the displayed consequences): on the class \(\hat\omega^2=-\mathbb
  I\) (so \(\tilde\Theta=\Theta/\ell^2=-J\)), \(G=-J\eta J\) is symmetric,
  \(G^2=\mathbb I\), \(\operatorname{tr}G=2\), \(\det G=-1\); \(n=-Je_0\)
  satisfies \(Gn=-n\), \(n_0=0\) (antisymmetry of \(J\) kills the time
  component), \(n^Tn=1\), \(n^T\eta n=+1\) (spatial unit); and
  \(G=\mathbb I-2nn^T\) exactly (6 random SO(4)-conjugated class members at
  machine precision + the canonical member symbolically). Algebraic reason the
  displayed form holds: a symmetric involution with \(-1\)-eigenspace spanned
  by a unit vector \(n\) is \(\mathbb I-2nn^T\). Control: the timelike \(e_0\)
  in place of the spatial \(n\) does not reproduce \(G\).
- **Check D** (the displayed tangent count): the space
  \(\{\delta:\ \delta^T=-\delta,\ J\delta+\delta J=0\}\) - the tangent space of
  the class, from differentiating \((\tilde\Theta+t\delta)^2=-\mathbb I\) - has
  **exact dimension 2** (integer-rank nullity for the canonical member; 2 on 8
  random conjugated members), inside the ambient 6-dimensional antisymmetric
  bivector space. This is the precise content of "only two of the six
  directions of \(\delta\Theta\) are tangent". Controls: a generic
  \(\delta\Theta\) leaves the class.
- **Check E** (the exclusion's teeth): on 20 random real antisymmetric \(T\)
  with \(\det T\ne0\) (both \(\eta\) readings), \(e^Te\ne\mathbb I\) **and**
  \(\hat\omega^2\ne-\mathbb I\) simultaneously - the contrapositive of the iff:
  for generic \(\Theta\) the identified frame violates the vacuum manifold.
  E2: the consistent \(\Theta\) form a 2-dimensional subvariety, codimension 4
  in the 6-dimensional space. E3: the class condition is
  \(\ell\)-independent - \(\ell\) enters only as an input scale.
- **Check F** (scale bookkeeping): \(G(\Theta/\ell^2)=\ell^4G(\Theta)\) on the
  class, which is why the dimensionally consistent identification is
  \(\langle\Phi\rangle/v=e(\Theta/\ell^2)\) (4.3).

Tool output is a check, not a proof: the algebraic reasons are stated above
each numeric line (identity \(e^Te=-\hat\omega^2\); involution-plus-unit-eigen-
vector decomposition; anticommutant dimension count: for the script's
canonical member \(J=J_2\oplus J_2\), a \(\delta\) antisymmetric with
\(J\delta+\delta J=0\) has vanishing diagonal blocks and off-diagonal block
\(B\) symmetric traceless, \(\delta=\begin{psmallmatrix}0&B\\-B&0\end{psmallmatrix}\),
dimension 2; the alternate canonical form
\(J'=\begin{psmallmatrix}0&-\mathbb I_2\\\mathbb I_2&0\end{psmallmatrix}\)
gives \(\delta=\begin{psmallmatrix}A&B\\B&-A\end{psmallmatrix}\),
\(A,B\) antisymmetric 2x2, also dimension \(1+1=2\) - same variety,
different coordinates).

### 4.3 The scale tie: \(\ell\) is an input, not a derived object

By `eq:NC` (ch03 L107-114) \(\Theta^{\mu\nu}\) "is an antisymmetric tensor with
dimensions of length squared", and \(\LUV\sim\Theta^{-1/2}\) (`eq:LUV-def`).
The Repair~II frame \(\langle\Phi\rangle/v\) is dimensionless by the
normalisation clause of ch04 L134-136 ("The factor \(1/v\) is the normalisation
the notes use when \(\Phi\) has the engineering dimension of \(v\)"), and the
composite metric `eq:g-from-e` built from it is an ordinary metric. The
\(\Theta\)-built coframe \(e^A{}_\mu=\eta^{AB}(\Theta^{-1})_{\mu B}\) carries
mass dimension two relative to that convention (check F: the rescaling
\(G(\Theta/\ell^2)=\ell^4G(\Theta)\)). The identification with
\(\langle\Phi\rangle/v\) therefore requires the \(\ell\)-normalised form of
L5272, and \(\ell\) is introduced there as "the fixed length scale" - an
**input**. No displayed relation derives \(\ell\) (equivalently, the tie
between the Higgs scale \(v\) and the noncommutativity scale \(\Theta\)) from
matrix data: not from the spectrum of \(\hat X^\mu\), not from the cubic
condensate scale \(C_{\mu\nu\lambda}\), not from \(\LUV\). This is a necessary
ingredient of any derivation of the identification, and it is missing data
(route R2 in 4.7).

### 4.4 The derivability inventory: no displayed mechanism determines the profile

The question is whether matrix/condensate data **determine**
\(\langle\Phi^A{}_\mu(x)\rangle\) so that the identification could be a
theorem. Every displayed ingredient was checked; the inventory of what is
present, with verbatim anchors:

1. **The \(\Phi\) field equation is \(\Theta\)-free.** Varying `eq:Smicro`
   gives `eq:Phi-eom` (ch03 L308-316):
   \(D_\mu(\sqrt{-g^{(0)}}\,g^{(0)\mu\nu}D_\nu\Phi)
   -\sqrt{-g^{(0)}}\,\tfrac{\lambda}{2}\Phi(\Phi^\dagger\Phi-v^2\mathbb I)=0\).
   No \(\Theta\), no \(K\), no \(G\), no scaffold-independent source appears.
   The constant profile \(\Phi=v\mathbb I\) solves it for any \(g^{(0)}\) and
   any \(\Theta\); nothing in the displayed dynamics singles out a
   \(\Theta\)-aligned profile.
2. **The only coordinate-matter coupling displayed is an unspecified
   placeholder.** `eq:Smatrix` (ch03 L143-157) contains
   \(S_{\mathrm{matter}}(\Psi,\hat X^\mu)\), and ch03 L166-170 says only:
   "Matter fields \(\Psi\) ... are functions of the matrices \(\hat X^\mu\) in
   the sense of the Weyl map ... The existence of such a map is enough for
   now." No coupling form is supplied anywhere in the manuscript.
3. **The cubic term is pure \(\hat X\).** The
   \(C_{\mu\nu\lambda}[\hat X^\mu,\hat X^\nu]\hat X^\lambda\) term "selects a
   preferred vacuum condensation structure; its detailed index symmetries are
   constrained by the requirement that the vacuum preserve a Lorentzian
   interpretation after Chapter~4" (ch03 L161-164) - a constraint, not a
   derived symmetry, and it contains no \(\Phi\). The ledger records the
   related selection gap: item 120, "the datum selecting Equation (eq:V) is
   relocated outside the class rather than supplied" (frontier D1 history).
4. **The vacuum representative is an assumption.** The vacuum manifold
   \(\Phi^\dagger\Phi=v^2\mathbb I\) (`eq:vacuum-manifold`) is degenerate;
   ch03 L261-262: "The source notes assume that a vacuum of the form
   (eq:VEV) exists. This book records that as an assumption." The basis
   identification is `ass:frame-lock` (ch03 L264-271), an assumption;
   `eq:vev-is-frame` itself is valid only "after the internal and tangent
   bases have been identified" (ch04 L96), and Repair~II is the move to
   "treat \(e^I{}_A\) as the fundamental condensate profile" (ch04 L87) - a
   promotion, not a derivation. The remark "The two repairs do not agree"
   (ch04 L139-150) records that no Lorentz-equivariant linear contraction of
   \(\partial_\mu\Lambda\) yields a vierbein (Problem C content).
5. **The only \(\Phi\)-to-\(\hat X\) correspondence is the assumed
   dictionary.** `ass:dictionary` (ch03 L345-364):
   \([\hat X_\mu,\Phi]\longleftrightarrow i\Theta_{\mu\nu}D^\nu\Phi\) "plus
   higher-derivative corrections", with the kinetic-term matching "a matching
   condition, not an established result"; and ch03 L341-342: the
   matrix-to-continuum derivation "is not supplied in full in the source
   notes". A correspondence of operator forms does not determine the
   condensate profile; if it did, it would be a theorem, and it is not.
6. **The Poisson-limit \(\Theta\) is itself hand-chosen in the displayed
   examples.** `rem:ch3-varying-theta` (ch03 L599-637): "As a geometric
   example, choose by hand \(\Theta=a\,\partial_0\wedge\partial_1+
   b(y)\,\partial_2\wedge\partial_3\)", with the metric identification
   \(K_\Theta=\ell_*^4\tilde g\) "an additional normalization and
   metric-identification assumption"; the remark is titled "conditional; not a
   matrix derivation". In `def:matrix-coords-ext` (ch03 L172-196) the
   semiclassical tensors are "defined from the configuration, not from the
   action".

Conclusion (established, bounded by the displayed data): within the displayed
class there is **no mechanism** - no field equation, no variation principle,
no identity, no selection principle - that determines
\(\langle\Phi^A{}_\mu\rangle\) in terms of \(\Theta\). The identification
cannot be derived from the displayed data; it can at best be posited, and
4.5 shows that positing it is inconsistent for generic \(\Theta\).

### 4.5 The bounded negative: exclusion for generic \(\Theta\)

Combining the displayed consistency analysis (4.1) with the vacuum structure
gives the package's headline bounded result.

**Statement (bounded negative; established given the displayed hypotheses).**
Work in the four-coordinate Poisson-limit setting (appH L5100-5155,
L5265-5274): real nondegenerate \(\Theta^{\mu\nu}(x)\), matrix/frame indices
contracted with \(\eta=\mathrm{diag}(-1,1,1,1)\), fixed length scale \(\ell\),
the identification reading with the internal index contracted with \(\delta\)
and the locked block real, and the \(\Phi\) sector of `eq:Smicro` with the
potential `eq:V` (vacuum manifold `eq:vacuum-manifold`). Then:

- (i) The identification \(\langle\Phi\rangle/v=e(\Theta/\ell^2)\) is
  consistent with the vacuum manifold **iff**
  \((\Theta/\ell^2)^2=-\mathbb I\) as a matrix square (orthogonal complex
  structure class; displayed iff, re-verified in check B - the identity
  \(e^Te+\hat\omega^2=0\) is exact).
- (ii) The consistent \(\Theta\) form a 2-parameter subvariety of the
  6-dimensional antisymmetric bivector space (checks D1/D2; codimension 4).
- (iii) For every \(\Theta\) outside that subvariety - generic \(\Theta\) -
  the identification **contradicts** the vacuum manifold: the identified frame
  satisfies \(e^Te\ne\mathbb I\) (check E1, both \(\eta\) readings, controls).
  Route (i) is therefore excluded, not merely undelivered, on the complement.
- (iv) On the consistent subclass the operator metric is the restricted
  reflection metric \(G=\mathbb I-2nn^T\), \(n=-Je_0\) spatial unit (checks C;
  displayed), and only two \(\delta\Theta\) directions are tangent (check D).
  Since the displayed construction's image is six-dimensional (rank six,
  L5148-5150 and L5268: "the map \(\Theta\mapsto G\) has rank six at every
  \(\Theta\) with \(\operatorname{Pf}\Theta\ne0\)"), a derived identification
  would discharge `ass:emergent-op` for the condensate frame **only on a
  two-parameter family of reflection-type metrics**, not for the six-parameter
  \(\Theta\)-built family of the operator construction.

**Hypothesis class of the negative (exact).** The exclusion uses: the displayed
`eq:V` vacuum manifold with the internal index contracted with \(\delta\) (the
grammar of `eq:V`; item-231 C2-type potentials
\(\mathrm{Tr}[(\Phi^\dagger\Phi)^k]\) carry the same contraction); the locked
block real (displayed hypothesis of the iff); the four-coordinate real setting
with real Lorentzian \(\eta\)-contractions (L5266; the \(D\ge4\) paragraph
L5276-5281 extends the \(G=c\,g\) exclusion but its complex-structure escape is
Euclidean only); the identification reading of \(\Phi\) (not the embedding
reading, which is excluded separately at L5272/L5279); and the displayed
scale-tying convention \(\Theta/\ell^2\). It does **not** assert that the
identification is impossible in any extension, that a different matter sector
could not align the condensate, or that route (i) is dead as a research
direction: 4.7 lists what would be needed.

### 4.6 Sharpening the item-231 C7 boundary

Item 231 (accepted, RECORD-ONLY) proved a bounded structural no-go inside
\(\mathcal C_B\) and recorded that route (i) - the \(\Theta\)-built
Presentation-A route - is the only live positive avenue for the
`ass:emergent-op` discharge, "gated on Problem A's coframe identification
(appH L5152-5155)" (ledger ## 231; review-r2 L127). Its L133 names the open
mechanism: "A derivation that supplies the tie from matrix/condensate data
(route (i) or avenue 2) relaxes C7 *by deriving* the missing object rather
than by assuming it, which is the only route this class leaves open."

This package sharpens that statement from the Presentation-A side, where route
(i) lives:

- **The tie is not in the displayed data at all.** \(\mathcal C_B\)'s C7
  excludes \(\Theta\)/coframe/composite-metric objects; the non-extension list
  says such actions "presuppose the tie". This package shows what the
  Presentation-A data actually contain: a hand-chosen \(\Theta\)
  (`rem:ch3-varying-theta`), an operator construction on the \(\Theta\)-built
  metric (displayed), and a \(\Phi\) sector whose dynamics never sees
  \(\Theta\) (4.4). "Presupposes the tie" is now precise: the tie requires
  (a) a specified matter coupling filling the `eq:Smatrix` placeholder,
  (b) a vacuum-selection mechanism beyond the assumed `eq:VEV`/`ass:frame-lock`,
  (c) a derived scale tie \(\ell\), and/or (d) a derived frame-lock/basis
  identification (avenue 2, the D1 chain). None is displayed.
- **The tie, even posited, is consistent only on a codimension-4 subclass**
  (4.5), and its discharge would cover only reflection-type metrics. So a
  future derivation of the tie cannot, without further ingredients, deliver
  `ass:emergent-op` for the full six-parameter family that the displayed
  operator construction covers.
- **The scaffold-rotation paragraph's relaxation list already anticipated
  this route.** appH L5070-5075: "a regulator or kinetic metric built from
  \(\Theta^{\mu\nu}\) in Presentation~A (`rem:ch3-varying-theta`) ... relaxes
  one of these hypotheses and is not covered." Item 231's verdict (i): "the
  Theta-built Presentation-A route is the only live positive avenue, gated on
  Problem A's coframe identification". This package keeps that verdict and
  supplies the gate's precise structure: missing-input list (a)-(d) plus the
  subclass restriction.

### 4.7 Relaxations a within-core route could pursue, ranked (derivation-first)

Per the 2026-11-20 directive, avenues whose exploration could yield positive
derivation-grade data for the named missing step ("the identification itself";
frontier `missing_inputs`) are ranked first; avenues whose only plausible
outcome is the same no-go in a further named class go on the record at the
bottom and are not proposed as the next package while anything positive-aimed
is open.

- **R1 (positive-aimed, first): specify the matter coupling and derive the
  alignment.** Fill the displayed placeholder `eq:Smatrix`/ch03 L166-170 with
  a minimal grammar-consistent matter coupling of \(\Phi\) to \(\hat X\)
  (e.g. a term whose stationarity condition ties \(\langle\Phi\rangle\) to
  \(\Theta\)-data, or a Yukawa-type locking term of the kind ch03 L259-260
  already contemplates for \(N>4\)), then derive from the coupled field
  equations whether \(\langle\Phi^A{}_\mu\rangle\) aligns with
  \(e(\Theta/\ell^2)\), and whether the selected vacuum lies in the
  orthogonal-complex-structure class or whether the coupling deforms the
  vacuum manifold so that the \(e^Te=\mathbb I\) obstruction is evaded in a
  derived way. Success criterion: an alignment lemma (derivation-grade data
  for the missing step) or an exact obstruction inside the coupling class.
  This is the only avenue whose plausible outcome is a positive derivation;
  it keeps the coframe emergent (the tie arises from matrix/condensate
  dynamics, never from a fundamental metric). Caveat: any such result stays
  PROGRAMME-CONDITIONAL (ch17 L671-676 gate) and would be conditional on the
  specified coupling being part of the theory - a model choice that needs its
  own justification path.
- **R2 (positive-aimed, necessary but not sufficient): derive the scale tie.**
  Derive \(\ell\) (equivalently the \(v\)-to-\(\Theta\) normalisation) from
  matrix data: the spectrum spread of \(\hat X^\mu\), the condensate scale
  \(C_{\mu\nu\lambda}\), \(\operatorname{Pf}\Theta\), or \(\LUV\). A derived
  \(\ell\) is derivation-grade input the identification consumes (4.3), but
  alone it does not align the profile.
- **R3 (positive-aimed, gated): the derived frame-lock - avenue 2 / D1 chain.**
  The identification presupposes the basis identification (`eq:vev-is-frame`
  "after the internal and tangent bases have been identified";
  `ass:frame-lock`; the displayed iff assumes "the locked block real"). The
  D1 chain (items 059, 114-122, 126) builds locked-frame structures, but its
  accepted record is bounded by compact toy hypotheses: item 059's hypothesis
  class records the Elitzur/Fradkin-Shenker compact-group caveat
  ("noncompact SO(3,1) NOT established"), and item 119 records
  underdetermination instances. A noncompact extension tied to
  \(\Theta\) would supply the basis identification as derived data. Gated on
  that D1 open point; item 231's queued avenue-2 verification
  (`D1.locked-frame-dictionary-independence`) is the cheap first step and
  stays gated on the chain-7 author-park per the frontier.
- **R4 (record only, bottom: same no-go expected in a wider named class).**
  Extending the displayed iff's hypothesis relaxations one by one - complex
  locked block, \(\eta\) internal contraction, \(D\ge4\) embeddings (already
  displayed: L5276-5281 excludes \(G=c\,g\) for every \(D\ge4\); the
  Euclidean-complex-structure escape gives a Euclidean \(G\)), Moyal
  corrections at the cutoff (displayed as not small at momenta of order
  \(\LUV\), L5113-5116), fermionic or additional scalar fields (displayed as
  not treated, L5253-5254) - maps the full consistency class of the
  identification. The plausible outcome is the same bounded negative in each
  named class (the exclusion mechanism - vacuum-manifold orthonormality vs
  \(\hat\omega^2=-\mathbb I\) - is structural), so per the directive this is
  not proposed as the next package while R1-R3 are open. It is recorded here
  because the gatekeeper may want the class map when reviewing any future R1
  payload.

**Upstream gating note.** None of R1-R3 touches Problem A's Missing step
(the modular identification, appH L2190-2197); `A.identification-and-continuum`
stays blocked and unrouted. The finding that transfers upward is structural:
the displayed \(\Phi\) dynamics is \(\Theta\)-free and the only bridge is the
assumed dictionary (4.4 items 1 and 5) - the same fact that keeps
`ass:dictionary` an assumption for the modular identification as well. Any
positive result here remains downstream of the ch17 gate: DERIVED status for
B or F requires Problem A first.

### 4.8 Comparison with the original target

The original target of this edge (frontier `requires_symbols`, first item) is
the identification itself, "DERIVED from matrix/condensate data, not posited".
Status after this package: **not derived**; the posited form is consistent
only on a codimension-4 subclass; the displayed data contain no derivation
mechanism; and the precise missing inputs are now listed (4.6 (a)-(d),
ranked 4.7). The consumer edge (`ass:emergent-op` discharge, route (i)) is
unaffected in status: it stays open, with avenue 1 still live and now more
precisely bounded. No problem is closed; no premise of any target is
retained as established that the target requires one to establish.

## Claim classification

| # | Claim | Class |
|---|-------|-------|
| 1 | The displayed operator construction (appH L5100-5151): scalar sector of the form `eq:O-eta` on \(G\); \(\sqrt{|G|}(\tfrac16R_G-E)=\tfrac16\rho R[g_\rho]\); frame/rank-six data; connection sector | Established identity/derivation (displayed manuscript content; quotable record, NOT re-derived here) |
| 2 | The displayed consistency analysis (appH L5272): identification + vacuum manifold \(\iff\) \(\hat\omega^2=-\mathbb I\); then \(G=\mathbb I-2nn^T\), \(n=-Je_0\) spatial unit; two of six \(\delta\Theta\) directions tangent | Established (displayed; items 008/009) AND independently re-verified in this package (checks B, C, D: exact algebraic identity + exact-rank and random-sample counts) |
| 3 | \(e^Te+\hat\omega^2=0\) identically for general antisymmetric \(\hat\omega\), \(\eta^2=\mathbb I\); the iff is signature- and reading-robust | Established derivation (check B/B1/B2, symbolic; the underlying identity \(e^Te=-\hat\omega^2\) is two lines of algebra) |
| 4 | Generic exclusion: for \(\Theta\) outside the 2-parameter class the identification contradicts the `eq:V` vacuum manifold | Established, **conditional** on the displayed hypotheses of 4.5 (\(\delta\) contraction, locked block real, four-coordinate real setting, identification reading, \(\Theta/\ell^2\) convention); machine-checked on random samples with controls (check E) |
| 5 | The consistent \(\Theta\) form a 2-dimensional subvariety, codimension 4 in the bivector space | Established derivation (exact integer-rank nullity + 8 random conjugates; block-form dimension count in 4.2) |
| 6 | No displayed mechanism determines \(\langle\Phi^A{}_\mu\rangle\) from matrix data (the six-item inventory, 4.4) | Established as a **negative existence inventory of displayed data** (each item a verbatim citation); bounded by "displayed data" - NOT a theorem that no derivation exists in any extension |
| 7 | \(\ell\) (the \(v\)-to-\(\Theta\) scale tie) is an input; no displayed relation derives it | Established reading of L5272 + absence inventory (4.3); the dimensional analysis uses `eq:NC`/`eq:LUV-def`/ch04 L134-136 as displayed |
| 8 | The C7 sharpening: deriving the tie requires inputs (a)-(d); a derived tie would discharge `ass:emergent-op` only on the subclass | Conditional synthesis of 4.5/4.6 (given 1-7); routing content, not a manuscript result |
| 9 | Routes R1-R4 (4.7), including "R1 could yield an alignment lemma" and "R4 expects the same no-go in wider classes" | Conjecture/mechanism-level routing; no result claimed; R3 additionally conditional on the D1 noncompactness open point (item-059 record) |
| 10 | "Any positive result on this edge stays PROGRAMME-CONDITIONAL" | Established manuscript policy (ch17 L671-676, read live) applied to this edge |
| 11 | SME scout Task-4 does not bear on this edge (A/B conflation) | Established reading of scout L86-88 vs Problem B's Missing step (appH L2225-2234, read live this pass: its wording matches B's \(\delta S_D=0\)/area-term missing step, not A's modular identification at L2190-2197); consistent with carry-over F4 in the ledger's item-231 entry |

No claim in this package is a phenomenological input or a fit. Nothing is
marked "not independently verified" except by absence: no external citation is
used (Sec. "Source reading", literature paragraph).

## Proposed changes

**None. Disposition: RECORD-ONLY.** No payload, no anchors, no `chapters/`
edit, no bibliography change, no status/priority/completion label touched or
proposed. Reasons:

1. The task dispatch fixes the disposition for a bounded no-go ("RECORD-ONLY"),
   and the item-231 precedent (accepted, gatekeeper disposition) is explicit:
   "a bounded-no-go record stays out of chapters/ per rule 3 and the
   smallest-text rule"; the fallback insertion point after appH L5098 was
   "correctly NOT proposed" there and is not proposed here either.
2. The manuscript already displays the load-bearing content: the target
   sentence and "This identification is not derived" (L5152-5155); the
   consistency analysis, the complex-structure class, the reflection form
   \(G=\mathbb I-2nn^T\) and the two-of-six tangent count (L5272); "It does not
   derive \(\langle\Phi\rangle/v\) as a coframe" (L5274); the \(D\ge4\)
   exclusion (L5276-5281). The new content of this package is the
   contrapositive exclusion reading, the mechanism-inventory synthesis, the
   scale-tie observation and the ranked routing - all of which belong in the
   record (this proposal folder; the frontier edge state via the
   orchestrator), not in new manuscript text.
3. Stale-passage check: no passage of the manuscript is rendered false by this
   package. L5155 ("This identification is not derived") remains accurate and
   is strengthened, not contradicted, by 4.5. No replacement text is needed
   anywhere.

**Optional future cross-reference (NOT proposed; noted for the record only).**
If a future package ever discharges part of this edge (e.g. an R1 alignment
lemma or an R2 derived \(\ell\)), the smallest accurate recording would likely
be one or two sentences at the Frame paragraph (after L5155) or in the
"Metric seen by the operators" paragraph (after L5272) cross-referencing the
consistency class and the new ingredient. That would need its own anchors
against the then-current tree, kit guards and an out-of-repo compile
certificate; nothing of the kind is proposed here.

**Routing actions for the orchestrator (not manuscript changes).** Suggested
frontier/ledger updates, which the orchestrator owns: mark edge
`A.coframe-identification-route-i` "analysed: bounded negative (non-derivability
inventory + generic-\(\Theta\) exclusion + subclass restriction); route (i)
remains the only live positive avenue for the `ass:emergent-op` discharge;
missing inputs (a)-(d); ranked routes R1-R4 recorded"; keep
`A.identification-and-continuum` blocked and unrouted; keep avenue 2
(`D1.locked-frame-dictionary-independence`) queued behind its chain-7 park.

## Verification scripts

**Scripts in this folder.**

- `verify233_r1.py` (sha1 `cce695f2babbd4981809a69c1686f0ba302fe10b`,
  14,943 bytes; three in-place corrections recorded in JOURNAL.md [t6]/[t20] -
  `sp.Int` -> `sp.eye(4)` in the B2 equivalence line, a numpy/sympy type fix
  in the C-wrong-n control, and a comment-only header citation fix
  (L5266 -> L5272 for the l-normalisation). No check logic changed in any of
  them; the re-run after the last fix is byte-identical to the recorded
  output) - checks A-F described in 4.2: the first-paragraph identity chain
  (composite metric = operator metric, antisymmetry condition); the displayed
  iff as an exact algebraic identity (symbolic general antisymmetric
  \(\hat\omega\); random samples for both \(\eta\) readings; reading- and
  signature-robustness); the class consequences \(G=\mathbb I-2nn^T\),
  \(n=-Je_0\) spatial unit (6 random SO(4)-conjugated members + symbolic
  canonical member); the tangent count = 2 (exact integer rank + 8 random
  members); the generic exclusion (20 samples, both readings, controls); the
  scale bookkeeping \(G(\Theta/\ell^2)=\ell^4G(\Theta)\) and sign robustness.
- `verify233_r1_output.txt` (sha1 `492ad677cfdc67ff663ff995fc3e783bde4ea8af`,
  5,301 bytes) - the verbatim output of the green run.

**Reproduction pack.**

- Command (from the repository root, any shell):
  `python proposals/233-a-coframe-identification-route-i/verify233_r1.py`
  (deps: numpy, sympy; deterministic fixed seeds 233/7/2331/2332/2333/2334/
  21/11/12; runtime a few seconds; exit code 0 on success, 1 on any failure).
- Expected invariant outputs (the script prints these five lines at the end;
  each is a re-runnable invariant, and the gatekeeper may substitute
  off-default values by editing the seeds/scales in a copy):
  1. `e^T e + omega^2 == 0 identically` (iff exact; eta^2 = I; signature- and
     reading-robust) - lines `B1[symbolic]` and `B2[symbolic]` PASS.
  2. `class: G = I - 2 n n^T, n = -J e_0, n_0 = 0, n unit spatial, tr G = 2,
     det G = -1, G^2 = I` - the seven `C: class sample k` lines and
     `C[symbolic]` PASS; the symbolic canonical print is
     `G = [[1,0,0,0],[0,-1,0,0],[0,0,1,0],[0,0,0,1]]`.
  3. `tangent dim {delta antisym : J delta + delta J = 0} = 2 (ambient 6)` -
     `D1[symbolic-exact]` nullity = 2 and `D2[numeric]` PASS.
  4. `generic Theta: both iff sides fail (exclusion), all samples, both eta` -
     `E1` PASS (20 samples).
  5. `G(Theta/l^2) = l^4 G(Theta) on the class` - `F1` PASS (l^2 = 2.5,
     l^4 = 6.25).
  Final line: `RESULT: all checks PASS (A-F); all positive controls fired as
  required.`
- Positive controls (each must FIRE; a vacuous check fails its control):
  `CTRL-A-perturbed` (perturbed identity fails), `CTRL-B-generic-both-sides-
  fail` (generic \(\hat\omega\): both iff sides false), `CTRL-B-class-member-
  satisfies` (class member: both sides true - a vacuous iff would fail this),
  `CTRL-C-wrong-n` (timelike \(e_0\) does not reproduce \(G\)),
  `CTRL-D-leaves-class` (generic \(\delta\Theta\) exits the class), plus the
  informational `CTRL-D-perturbation-leaves-class` line recording the ambient
  dimension 6.
- Parameter coverage beyond defaults: both \(\eta\) readings (Lorentzian and
  Euclidean) in B and E; random antisymmetric \(T\) at two scales (1.0, 1.7,
  2.3); an exact-integer antisymmetric sample in A; \(\ell^2=2.5\) rescaling
  in F1 and \(\ell=1.7\) in E3; 8 random SO(4)-conjugated class members in
  D2 and 6 in C. The gatekeeper is encouraged to change the seeds and the
  scales; the five invariants must persist.

**Shared tooling.** Not applicable to this package: there is no payload, no
splice, no `chapters/` edit, so `payload_kit` guards and an out-of-repo compile
certificate are not engaged. No new BibTeX entry is introduced (no external
citations), so `citecheck.py` is not engaged. `label_index.py` was not run as a
script; the label use-sites relied on were enumerated by direct grep and read
(see "Source reading"), which is sufficient for a record-only package that
adds no `\ref`.

## Decisions Taken

Routine choices decided in favour of the NAMCG infrared / full-GR derivation,
per the agent protocol (no `RESEARCHER-DECISION` flag was raised; these are
the package's own decision points).

- **D1 (disposition).** RECORD-ONLY, no payload. Chosen per the dispatch
  ("bounded no-go -> RECORD-ONLY") and the item-231 precedent (bounded-no-go
  records stay out of `chapters/`; the smallest-text rule). Alternative
  rejected: a small insert-only payload after L5155 or L5274 recording the
  exclusion reading - rejected because the manuscript already displays the
  iff, the class, the reflection form and the tangent count, and the new
  content is contrapositive reading + inventory + routing, which the record
  carries without manuscript text.
- **D2 (matrix conventions).** Fixed the reading of the displayed "iff" as
  rows-A (\(e=\eta^{-1}\hat\omega\) with the frame index as row), and proved
  the iff is reading- and sign-robust anyway (checks B2/F2), so no claim in
  this package depends on the convention choice. Alternative rejected: picking
  one reading silently - the robustness check is cheap and removes a
  gatekeeper re-derivation burden.
- **D3 (form of the exclusion).** Stated the generic-\(\Theta\) exclusion as
  the contrapositive of the displayed iff under the displayed hypotheses
  (4.5), not as an unconditional impossibility, with the hypothesis class
  listed explicitly. Alternative rejected: an unconditional "no derivation
  exists" framing - unsupported (the inventory is bounded by displayed data)
  and against rule 6 (no overclaiming).
- **D4 (route ranking).** R1 (specified coupling + alignment derivation)
  above R2 (scale tie) above R3 (frame-lock via D1, gated) above R4 (wider
  class mapping, record-only bottom). Reason: derivation-first ordering by
  positive-aimed potential for the named missing step; R2 is necessary but not
  sufficient alone; R3 is gated on an upstream D1 open point; R4's plausible
  outcome is the same no-go in a further named class, so per the 2026-11-20
  directive it is on the record at the bottom and not proposed as the next
  package. Alternative rejected: ranking R4 first as "completing the
  consistency-class map" - that is statistic-sharpening of an object the
  integrated text already records as carrying no data for the target.
- **D5 (no re-proposal of item 231).** Route (i) is outside \(\mathcal C_B\)
  (C7 + non-extension list); this package operates on the Presentation-A side
  and does not restate or extend the item-231 no-go inside \(\mathcal C_B\).
  The sharpening in 4.6 is explicitly positioned as boundary work on the
  review-r2 L133 statement, not as a new in-class no-go.
- **D6 (scout Task-4).** Weighed with the standing A/B conflation caveat
  (carry-over F4, ledger ## 231): the scout's "no route reaches the Missing
  step" addresses Problem B's \(\delta S_D=0\)/area term, not this edge's
  identification; it is recorded as non-blocking and not relied on (claim 11).
  Alternative rejected: treating the scout as routing this edge closed -
  rejected because its Assessment text does not mention the coframe
  identification, \(\Theta\)-built coframes or appH L5152-5155.
- **D7 (emergence discipline).** Every route in 4.7 keeps the coframe/tie
  emergent: R1 derives alignment from matrix/condensate dynamics; R2 derives
  the scale from matrix data; R3 derives the basis identification from the D1
  locked-frame construction. No route introduces a fundamental metric or
  non-emergent spacetime; none is proposed as an option needing author
  sign-off.

## Milestone assessment

**Routine - no milestone trigger believed to fire.** Grounds: nothing is
derived to closure (the identification remains undelivered); no problem
status, priority or completion label moves; no scope changes; the package is
RECORD-ONLY with no manuscript text. The one candidate to consider is the
"new no-go ruling out routes the manuscript keeps open" trigger: the
generic-\(\Theta\) exclusion touches a route (item-231 avenue 1) the manuscript
keeps open. My assessment is that it does not fire, for the same reasons the
item-231 gatekeeper gave its trigger-2 non-firing verdict: (a) the underlying
consistency analysis is already displayed (L5272) - the exclusion is its
contrapositive reading, not a new obstruction of program-killing force; (b)
the route remains open on the consistent subclass and for every extension in
4.7 (R1-R3 are positive-aimed and untried); (c) the package is RECORD-ONLY
and moves nothing author-level. The gatekeeper makes the call; if a trigger
were found to fire, the full-scan consequences are theirs to assess.

## Status-label recommendation

**None; no label is affected.** The current critical-path list, re-derived
this pass from ch17-agenda.tex L663-676 (read live) and the problem-ledger
appendix entries read: at the current full-GR / matrix-derived scope Chapter
17 requires A, B, C, D1, E, F, G-derived and N; H, I and J remain optional
within their stated scopes. This package touches none of those problems'
labels: Problem A stays OPEN / CRITICAL PATH for the matrix-derived label /
PROGRAMME CONDITIONAL (appH L15-20 verbatim); Problem F stays OPEN / CRITICAL
PATH / PROGRAMME CONDITIONAL (appH L4555-4557, read live this pass;
item-231 record). The edge `A.coframe-identification-route-i` changes from `untried` to
`analysed: bounded negative` in the frontier - a record state, not a manuscript
label. No status, priority or completion classification is proposed for
change anywhere in this package.

## Author decision needed

**None.** No core change is proposed; no critical-path dependency is made
optional; no scope statement changes. R1 (specifying a matter coupling) would
become an author-relevant model choice only if a future package proposes it as
manuscript content - it is recorded here as a routing option, not proposed.

## Remaining open step

For the original target of this edge - the identification derived from
matrix/condensate data, discharging `ass:emergent-op` for route-(i) operators -
the exact remaining work is:

1. **Supply the missing input (a) or (b) of 4.6**: a specified matter coupling
   of \(\Phi\) to \(\hat X\) filling the `eq:Smatrix` placeholder, with a
   derived vacuum selection (R1), or a derived frame-lock/basis identification
   tied to \(\Theta\) from the D1 chain (R3, gated on the noncompact
   SO(3,1) open point). Then derive (or exactly obstruct) the alignment
   \(\langle\Phi^A{}_\mu\rangle \propto e(\Theta/\ell^2)\) from the coupled
   field equations.
2. **Supply (c)**: a derived scale tie \(\ell\) (R2), so the identification is
   dimensionally meaningful without a fixed input scale.
3. **Extend beyond the subclass (only if 1-2 succeed):** show the derived tie
   reaches the six-parameter family, or derive how the vacuum-manifold
   hypothesis is modified - otherwise the discharge covers only the
   two-parameter reflection-metric family of 4.5(iv).
4. **Upstream gate (untouched by this edge):** Problem A's Missing step - the
   error-controlled modular identification (appH L2190-2197) - remains the
   condition for DERIVED status of any B/F derivation invoking
   `ass:dictionary` (ch17 L671-676). `A.identification-and-continuum` stays
   blocked and unrouted.

Until at least one of 1-3 is delivered, the identification remains posited,
and for generic \(\Theta\) it remains excluded within the displayed class.

## Special instructions for the gatekeeper

- **Scope limits.** This package reviews ONE named edge. It must not be read
  as: solving or narrowing Problem A's Missing step; re-proposing or extending
  item 231's \(\mathcal C_B\) no-go; closing or de-prioritizing route (i);
  or asserting that the identification is impossible in any extension. The
  exclusion is bounded by the hypothesis class of 4.5 verbatim (delta
  contraction, locked block real, four-coordinate real setting, identification
  reading, \(\Theta/\ell^2\) convention, displayed `eq:V` vacuum manifold).
- **What must not be asserted.** (i) That route (i) is dead - it remains the
  only live positive avenue, now with listed missing inputs; (ii) that the
  displayed operator construction is affected - it stands as quotable record;
  (iii) that any label moves; (iv) that the scout Task-4 blocks this edge
  (conflation F4).
- **Re-check list.** (1) The quoted anchors: appH L5143-5147, L5148-5151,
  L5152-5155, L5266, L5272, L5274, L5276-5281, L5249-5263, L5070-5075,
  L5092-5095; ch03 L107-114, L143-170, L240-271, L308-316, L341-364,
  L599-637; ch04 L80-96, L134-136, L155-166; ch08 L287-294; ch17 L671-676 -
  against the pinned appH (sha1 `969868f3...`) and the then-current tree.
  (2) The displayed iff and its consequences: re-derive \(e^Te=-\hat\omega^2\)
  (two lines) and the involution decomposition; re-run
  `verify233_r1.py` with substituted seeds/scales (off-default values: the
  five invariants must persist; a control that stops firing means the check
  became vacuous). (3) The dimension count: for the script's canonical member
  \(J=J_2\oplus J_2\), \(\delta\) antisymmetric with \(J\delta+\delta J=0\)
  has zero diagonal blocks and a symmetric-traceless off-diagonal block,
  dimension 2; the alternate canonical form
  \(\delta=\begin{psmallmatrix}A&B\\B&-A\end{psmallmatrix}\), \(A,B\)
  antisymmetric 2x2, also gives 2 - verify by hand or by the exact-rank line.
  (4) The item-231 citations: proposal-r2 Sec 5.1 (C1-C7, non-extension list)
  and review-r2 L127/L133, ledger ## 231 (verdict (i), trigger-2 precedent,
  RECORD-ONLY precedent). (5) The milestone reasoning in "Milestone
  assessment" - in particular whether the contrapositive exclusion reading
  counts as "a new no-go ruling out routes the manuscript keeps open" under
  MILESTONE.md; my argued position is no, on grounds (a)-(c) there.
- **Provenance note.** The displayed L5265-5274 analysis originates from
  items 008/009 (proposals/008-auto-target, proposals/009-matrix-coords-N8);
  this package re-verified it independently rather than re-deriving it as new
  mathematics. If the gatekeeper finds the re-verification redundant, the
  record-only disposition is unaffected - the inventory (4.4), the exclusion
  framing (4.5), the scale observation (4.3) and the routing (4.7) are the
  package's content.
- **Boundary discipline check.** No file outside this proposal folder was
  created or modified; no git write command was run; `scratch/` untouched;
  the repository tree is as the dispatch pinned it (appH byte-unchanged,
  re-hashed this pass).
