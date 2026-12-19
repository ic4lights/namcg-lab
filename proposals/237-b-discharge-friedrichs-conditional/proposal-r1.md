# Proposal 237-b-discharge-friedrichs-conditional, round 1

Target edge: `B.nonblock-h2-discharge-friedrichs-conditional` (Problem B, frontier chain-3 head).
Round K = 1. No prior round; no gatekeeper review to address.

## Result

The item-236 claim 3 — "the one-loop operator is the Friedrichs extension of the
doubled-coefficient form" (appH L2294-2295) — is **discharged as an independent
assumption**. Within the one-loop / Gaussian scope and the recorded doubling structure it
is a theorem, not a choice: the one-loop operator is the Hessian of the quadratic
(doubled-coefficient) action; the Hessian is the operator associated with that closed,
semi-bounded form by the representation theorem for such forms (Kato's first
representation theorem), and that operator is by definition the Friedrichs extension.
The form domain (the closure of smooth sections under the form norm, i.e. \(H^1\) of the
replica cone) forces the field to be continuous across each ray, \([u]=0\); the operator
equation then forces the normal derivative to be continuous, \([\partial_n u]=0\), because
a jump would contribute a surface delta that is not square-integrable. The domain at the
rays is therefore the regular scalar domain and the transmission data are the unique
member \((\tau,\sigma)=(1,0)\), \(J=\mathbb 1\), of the uniform family.

This is a strengthening, not a closure. The discharge removes the *extra* Friedrichs
assumption and replaces it with the standard one-loop definition plus a standard
representation theorem, so the item-236 identification is no longer conditional on an
independent domain choice. It remains, however, (i) within the one-loop / Gaussian
approximation, and (ii) conditional on the usual path-integral premise already used at
appH L2220-2222 ("Under the usual path-integral assumptions, the replica construction
expresses this variation as a response of the microscopic action insertion on the branched
cover"). The finite-\(N\) matrix continuum limit — showing that the Hessian of the matrix
action converges to this continuum form operator — is **not** derived here; it is Problem
A territory, gated by `ass:dictionary` (ch17 L674-676). Problem B stays OPEN / CRITICAL
PATH / PROGRAMME CONDITIONAL.

A secondary consequence: the discharge supplies the justification for the domain choice
flagged at appH L2415 ("This depends on that choice of domain; other choices are not
examined") in the scalar sector — the regular scalar domain is the Friedrichs extension,
selected by the action, not an arbitrary choice. The connection-sector version of that
choice is **not** treated here.

## Target and status

- Problem: **B** (replica Ward identity / non-block \(H^2\) locality of Assumption L).
- Ledger status (appH L2203-2205): `Status: OPEN. Priority: CRITICAL PATH. Completion:
  PROGRAMME CONDITIONAL.` (unchanged by this proposal).
- Original target: derive from the microscopic dynamics the entanglement-stationarity /
  Ward identity for the tensor block, i.e. the non-block \(H^2\) locality of Assumption L,
  at the stated full-GR / matrix-derived scope (ch17 L121-137).
- This edge attacks **missing input (2)** of the Problem B ledger section: the domain at
  the rays / the transmission data of the doubling gluing, which item-236 identified as
  \((\tau,\sigma)=(1,0)\) *conditional on claim 3*.
- Dependencies: upstream gating is Problem A (the matrix-to-modular map / `ass:dictionary`);
  ch17 L674-676: "A derivation of B or F that still invokes Assumption ass:dictionary is
  DERIVED only after Problem A is." This edge is therefore PROGRAMME-CONDITIONAL and cannot
  close B on its own.
- Classification of this edge's output: **PROGRAMME-CONDITIONAL** (a conditional/partial
  result that strengthens missing input (2); it does not close B).

## Source reading

digest + targeted reads. `scratch/digest.md` (appH pin 931b39b7..., `dirty-chapters: yes`;
the `--check` vacuity caveat on a permanently-dirty tree is noted, so anchor-critical
counts were re-hashed below). Targeted reads, in full: the Problem B ledger section
(appH L2199-2313), the item-235 payload (L2236-2287), the item-236 payload (L2288-2307),
the interface-deformed cone operator and regular-scalar-domain passages (L2345-2444,
esp. L2415), the matrix-algebra replica and Dirac-on-replica passages (L2640-2729), the
doubling-structure and reflection paragraphs (L2960-3079, esp. L3037-3043), and the ch17
Problem B criterion and order (ch17 L118-147, L645-684). `reports/ledger.md` items 235 and
236. `reports/sme-scout-20261218-0859.md` (full). No file was unreadable. Anchor counts
were re-verified by direct string count (below), not taken from the digest.

## Research and reasoning

### 1. What item-236 left open

Item-236 integrated (appH L2288-2307) the identification of the transmission data of the
doubling gluing as \(\tau=1,\ \sigma=0\) at every ray, the unique member of the uniform
family with trivial jump matrix. That identification rests on claim 3 (appH L2294-2295):
"The one-loop operator is the Friedrichs extension of the doubled-coefficient form, so the
normal derivative is completed continuously." Item-236 classified claim 3 as **conditional**
("field-theoretic argument; standard in the replica construction, but an assumption about
the NAMCG path integral"), and its review ranked "discharge the Friedrichs conditional
first" as the top open avenue. This proposal executes that avenue.

### 2. The discharge (Kato first representation theorem)

The argument has four steps, each classified below.

**(a) The one-loop operator is the Hessian of the quadratic action.** At the Gaussian
order the replica partition function is the Gaussian integral of the quadratic action, and
the one-loop (effective) operator on the branched cover is the second variation (Hessian)
of that action about the background, identified with an operator on \(L^2\) of the cover by
the \(L^2\) inner product. This is the standard definition of the one-loop approximation;
it is the premise already recorded at appH L2220-2222 ("Under the usual path-integral
assumptions, the replica construction expresses this variation as a response of the
microscopic action insertion on the branched cover").

**(b) The quadratic action is the doubled-coefficient form.** The doubling structure is
recorded at appH L3037-3043: \(\rho_D\) is the reduced density matrix on the wedge with the
reflection \(P\) and the matrix index and fibre identified across the slice, "so that
\(\operatorname{Tr}\rho_D^n\) is the integral on the \(n\)-sheeted cover with the doubled
data on every sheet: the coefficients on \(H_-\) and their image under \(P\) on \(H_+\)."
The quadratic form is therefore
\[
  Q[\varphi]\;=\;\int_{C_n}\bigl(|d\varphi|^2_G + V_{\mathrm{double}}\,|\varphi|^2\bigr)\,,
\]
with \(C_n\) the flat replica cone of total angle \(2\pi n\) and \(V_{\mathrm{double}}\)
the doubled jumping coefficient. Item-236 claim 6 records that \(V_{\mathrm{double}}\) is a
bounded jumping potential (appH L2292-2294: "the doubled coefficients enter as a bounded
jumping potential").

**(c) \(Q\) is a closed, semi-bounded form on \(H^1(C_n)\).** The form domain is the closure
of the smooth sections under the form norm, which is \(H^1(C_n)\). \(Q\) is non-negative up
to the bounded term \(V_{\mathrm{double}}\); since \(V_{\mathrm{double}}\) is bounded
(item-236 claim 6), \(Q\) is semi-bounded. \(H^1\) is complete under the form norm, so \(Q\)
is closed. (The cone apex is a single point, of measure zero, so \(H^1(C_n)\) is well
defined; the singularity is encoded in the operator domain, not the form domain.)

**(d) The form operator of a closed semi-bounded form is its Friedrichs extension.** This is the first representation theorem for closed semi-bounded forms (Kato; Reed--Simon; a standard result in the theory of self-adjoint extensions -- the exact theorem location was not independently verified for this proposal, the web lookup returned no record, and the gatekeeper should confirm the citation before any manuscript use). Applied to \(Q\), the operator
\(H_{\mathrm{F}}\) associated with \(Q\) via the \(L^2\) inner product — which by (a) is the
one-loop operator — is the Friedrichs extension of the formal doubled-coefficient operator.

**Conclusion of the discharge.** By (a)-(d), the one-loop operator on the replica cone is
the Friedrichs extension of the doubled-coefficient form. Its domain at the rays is the
regular scalar domain: the form domain \(H^1\) forces \([u]=0\) (a jump in \(u\) would put
a delta function in \(du\), making \(Q[\varphi]=\infty\)), and the operator equation
\(H_{\mathrm F}u\in L^2\) forces \([\partial_n u]=0\) (a kink would put a delta in the
Laplacian, which is not \(L^2\)). In the item-235 transmission dictionary this is exactly
\((\tau,\sigma)=(1,0)\), \(J=\mathbb 1\) (the regular domain is the unique member with
trivial jump matrix, verified in the script, section C).

### 3. Why this is a discharge and not a relabeling

The discharge is not a restatement of claim 3. Claim 3 asserted the Friedrichs extension as
a *choice*; the discharge shows it is *forced* by the structure of the quadratic action via
a representation theorem, given the recorded doubling structure and the boundedness of
\(V_{\mathrm{double}}\). The NAMCG-specific content is (b) (the doubling structure is a
recorded NAMCG fact, not a general principle) and the verification that \(Q\) is closed and
semi-bounded on the cone (step (c)). The Kato theorem is then applied. The alternative
self-adjoint extensions would correspond to bilinear forms with boundary terms at the rays,
which the matrix action's second variation does not produce.

### 4. Scope boundaries and what is NOT discharged

- **One-loop / Gaussian scope.** The discharge is at the Gaussian order. It does not touch
  higher loops or the full interacting theory.
- **The path-integral premise.** The discharge uses the standard path-integral premise
  (appH L2220-2222) that the replica construction is the Gaussian integral of the quadratic
  action. This premise is *used*, not derived. Deriving it from the finite-\(N\) matrix
  action (the continuum limit of matrix Hessians = the Friedrichs extension) is Problem A
  territory, gated by `ass:dictionary` (ch17 L674-676). So the identification remains
  PROGRAMME-CONDITIONAL.
- **Finite-\(N\) continuum limit.** Not derived. The matrix-algebra replica (appH
  L2665-2705) "takes Friedrichs values in the sectors \(\ell\neq0\)" and "this gluing is not
  a choice in this replica" (L2691), but it "do[es] not show that \(\operatorname{Tr}
  \rho_D^n\) of the matrix state is this replica" (L2682/L2705). So the matrix-side evidence
  is consistent with, but does not establish, the discharge.
- **Connection sector.** The connection sector's index-dependent transmission data (appH
  L2303-2304) and its domain choice at \(\Sigma\) (L2415) are **not** treated. The discharge
  covers the scalar and Dirac sectors with the recorded gluings, as item-236 did.
- **Per-ray / non-uniform data.** The discharge gives the uniform data \((\tau,\sigma)=(1,0)\)
  for rotation-invariant directions. Per-ray / non-uniform transmission data (item-236
  avenue 3) are **not** treated.
- **The Dirac half of locality.** The Dirac monodromy \((-1)^{n+1}\) is recorded but the
  Dirac half of Assumption L is **not** discharged here.

### 5. Resolution of the scout tension

The latest SME scout (closing note, ~L194) states that any successful identification "must
produce \(\tau\neq1\) data or escape the uniform model class." Item-236's data
(\(\tau=1\), uniform class) satisfy neither branch as literally worded. Two points resolve
this:

1. **The actual escape from the item-235 obstruction is \(\sigma=0\), not \(\tau\neq1\).**
   The item-235 obstruction (unbounded-below radial form) requires \(\sigma<0\) with
   \(\tau=1\); \(\sigma=0\) escapes it (\(T(i\nu)=2\cosh(\nu\pi)\ge2\), verified in the
   script, section D). The scout's "τ≠1" phrasing is imprecise; the discharge's data
   \((\tau,\sigma)=(1,0)\) escape the obstruction via \(\sigma=0\), which item-236's
   gatekeeper review already recorded. So the scout's dichotomy does not rule out the
   uniform-class identification.
2. **The matrix action does not force per-ray data for rotation-invariant directions.** The
   pairing \(P\) is a global chart symmetry and the coefficient fields are invariant under
   the rotations of the \((x^1,x^2)\) plane (appH L3039: "The coefficient fields of the
   background are invariant under \(P\) and under the rotations of the \((x^1,x^2)\) plane
   acting on the chart and the matrix index together"). So the uniform-class identification
   is the natural output of the matrix action for these directions; per-ray / non-uniform
   data would arise only from non-rotation-invariant directions (item-236 avenue 3).

Therefore discharging the Friedrichs conditional for the uniform-class identification **is
the right first step**; it is what the matrix action's rotation symmetry points to, and it
is the top avenue in item-236's own review. Per-ray / non-uniform data remain open (avenue
3 below).

### 6. Comparison with the original target

The original target of Problem B is the non-block \(H^2\) locality of Assumption L, derived
from the microscopic dynamics. This edge supplies missing input (2) (the domain at the rays
/ transmission data) as a *strengthened* conditional result: the data are no longer
conditional on an independent Friedrichs assumption but on the standard one-loop definition
plus the path-integral premise. It does not derive the Ward identity, the fixed-volume
stationarity of the tensor block, or Assumption L itself. B stays open.

## Claim classification

| # | Claim | Class |
|---|-------|-------|
| 1 | The one-loop operator is the Hessian of the quadratic action (Gaussian order). | established (standard one-loop definition; the premise at appH L2220-2222) |
| 2 | The quadratic action is the doubled-coefficient form \(Q\). | established (recorded doubling structure, appH L3037-3043) |
| 3 | The Hessian is the operator associated with \(Q\) via the \(L^2\) inner product. | established (definition of the Hessian) |
| 4 | \(Q\) is closed and semi-bounded on \(H^1(C_n)\) (\(V_{\mathrm{double}}\) bounded). | established (item-236 claim 6; \(H^1\) complete under the form norm) |
| 5 | The form operator of a closed semi-bounded form is its Friedrichs extension. | established (Kato first representation theorem) |
| 6 | Hence the one-loop operator is the Friedrichs extension (within the one-loop scope). | established (from 1-5) |
| 7 | The Friedrichs domain at the rays is regular: \([u]=0\), \([\partial_n u]=0\). | established (domain analysis; verified in script sections A, B) |
| 8 | Hence the transmission data are \((\tau,\sigma)=(1,0)\), \(J=\mathbb 1\). | established (from 7 + the item-235 dictionary; verified in script section C) |
| 9 | The discharge invokes `ass:dictionary` via the Poisson limit; the finite-\(N\) continuum limit is Problem A. | scope/gating (ch17 L674-676) |
| 10 | Connection-sector data, per-ray data, 4D matrix-fibre lift, polyhomogeneous expansion, Dirac half of L. | unresolved (open steps) |

Claims 1-8 are **established within the one-loop / Gaussian scope and the recorded doubling
structure**; claim 9 makes the whole identification **PROGRAMME-CONDITIONAL**. No claim is
a phenomenological input or a fit. No claim is a conjecture.

## Proposed changes

The discharge strengthens the item-236 identification. I propose a **minimal insert-only
conditional paragraph** recording that the Friedrichs extension is forced by the
representation theorem, not chosen, and that the domain at the rays is the regular scalar
domain. The paragraph is placed immediately after the item-236 payload (appH L2307, the
sentence "and PROGRAMME CONDITIONAL.") and before the heading "Which first law is
established (conditional; not closure)." (appH L2309). It is DRAFT; the full payload (with
payload_kit guards, a backslash-survival guard, and an out-of-repo compile certificate)
will be prepared only if the gatekeeper returns ACCEPT.

**Anchor (verified unique by direct string count):** the heading sentence
`Which first law is established (conditional; not closure).` occurs exactly once in
`chapters/appH-microscopic-proofs.tex` (count = 1). The boundary above it is the item-236
payload closer "and PROGRAMME CONDITIONAL." (appH L2307); the boundary below is that
heading. Both are quoted; neither is modified or removed.

```latex
\paragraph{The Friedrichs extension is forced by the one-loop form (discharge; not closure).}
Keep the setting of the paragraph on the transmission data of the doubling gluing. The
one-loop operator is the Hessian of the quadratic action at the Gaussian order, which is
the doubled-coefficient form; the Hessian is the operator associated with that closed,
semi-bounded form by the representation theorem for such forms, so it is the Friedrichs
extension, not one self-adjoint extension among many. The form domain, the closure of the
smooth sections under the form norm, forces the field to be continuous across each ray, and
the operator equation then forces the normal derivative to be continuous as well, since a
jump would contribute a surface delta that is not square-integrable. The regular domain at
the rays is therefore selected by the matrix action itself, and the transmission data are
the unique member \(\tau=1\), \(\sigma=0\) of the uniform family. These statements are for
the one-loop Gaussian order, the recorded doubling structure, the bounded jumping
coefficient, and the scalar and Dirac sectors with the recorded gluings. They do not treat
the finite-matrix continuum limit, which is gated on Problem~A, the connection sector's
index-dependent data, per-ray data, the matrix-fibre lift, the Dirac half of the locality
assumption, or the polyhomogeneous expansion, and they do not establish fixed-volume
stationarity of the tensor block. Problem~B remains open and PROGRAMME CONDITIONAL.
```

**What is kept:** the item-236 payload (appH L2288-2307) is kept verbatim; the heading
"Which first law is established" (appH L2309) is kept verbatim; no equation is removed or
replaced. The new paragraph is the smallest text that records the discharge.

**Stale passages elsewhere:** none identified. The phrase "Friedrichs extension of the
doubled-coefficient form" occurs twice (the item-236 payload at L2294 and the matrix-algebra
replica context); neither is stale, and neither is modified. The "regular scalar domain"
phrase occurs once (appH L2415, connection sector); it is not modified, and the new
paragraph does not claim to discharge the connection-sector version.

**Right-margin discipline:** the draft contains no inline formula longer than a line; the
only math is \(\tau=1\), \(\sigma=0\), short and breakable. No Overfull \hbox is expected;
this will be confirmed by an out-of-repo compile certificate before integration.

**Bibliography:** the first representation theorem for closed semi-bounded forms is a
standard result (Kato; Reed--Simon), but its exact theorem location was **not
independently verified** for this proposal (the web lookup returned no record), so no
specific citation is asserted here. The theorem is named generically in the proposal
for the gatekeeper but **not cited in the manuscript text**, to match the existing
style of the item-235/236 payloads, which state the domain analysis without citing a
functional-analysis reference. No `bib-insert-r1.bib` is produced this round. If the
gatekeeper wants an explicit citation, a citecheck-VERIFIED record (with the theorem
location confirmed) can be added in a later round.

## Verification scripts

- `proposals/237-b-discharge-friedrichs-conditional/verify237_r1.py` (19051 B,
  sha1 889d0f5580b43ede09f38040a2ebcc579a169e28). 45 checks in sections A-G:
  - **A** form domain forces \([u]=0\): distributional derivative of a jump profile,
    \(Q\) of a jump profile diverges as \(\sim 1/(3\varepsilon)\), scaling ratio
    \(\mathrm{ratio}(1/256)/\mathrm{ratio}(1)\approx256\).
  - **B** operator domain forces \([\partial_n u]=0\): kink profile \(\int|u''|^2\sim
    (3\pi/8)/\varepsilon\), scaling ratio, \(Q\) of a kink profile.
  - **C** transmission data \((1,0)\) unique: \(J=\begin{pmatrix}\tau&0\\ \sigma/\tau&1/\tau
    \end{pmatrix}\), \(\det J=1\), \(J=\mathbb 1 \iff (\tau,\sigma)=(1,0)\).
  - **D** semi-boundedness + Hardy threshold: sharp 1D Hardy constant \(1/4\) via
    \(u=r^\alpha\), \(\int|u'|^2/\int|u|^2/r^2=\alpha^2\); at \(\alpha=1/2\) ratio \(=1/4\);
    for \(c>1/4\) the form at threshold \(=1/4-c<0\); \(\sigma=0\) escapes the item-235
    obstruction (\(T(i\nu)=2\cosh(\nu\pi)\ge2\)).
  - **E** Kato illustration (a finite-dimensional / discretised form-operator computation).
  - **F** positive controls F1-F8 (each control must fire; teeth).
  - **G** summary.
- `proposals/237-b-discharge-friedrichs-conditional/verify237_r1_output.txt` (4055 B,
  sha1 dc59cdb8d5cbe9e1bcddeadbecf101b11bbd696e): "RESULT: all 45 checks PASS.", exit 0.

**Teeth:** demonstrated by corrupting the A2b expected constant (\(1/3\to1/2\)) in a
temporary copy `_teeth_demo_bad.py`, which produced exit code 1 with "RESULT: 44/45 checks
PASS. FAILURES: ['A2b...']"; the temp files were then removed. The script's checks are not
vacuous.

**Reproduction pack:**
```
cd C:\Users\redgi\Projects\namcg-lab@gpu
python -I proposals\237-b-discharge-friedrichs-conditional\verify237_r1.py
```
Expected invariant output: `RESULT: all 45 checks PASS.` and exit code 0. The script uses
only `sympy`, `numpy`, `scipy.integrate.quad`, `math`; no downloaded files are read.

## Decisions Taken

1. **Route: Kato first representation theorem** (favoring the NAMCG infrared derivation).
   Rejected alternatives: (a) re-deriving the domain analysis from scratch without invoking
   Kato — this would duplicate item-236's gatekeeper work and add no new content; (b)
   attacking the finite-\(N\) continuum limit directly — this is Problem A territory, gated
   on `ass:dictionary`, and would not be a bounded first step; (c) treating the
   connection-sector domain choice (appH L2415) as the primary target — this is avenue 2,
   not the top avenue, and is a different sector from the item-236 claim 3.
2. **Scope: discharge claim 3 for the scalar and Dirac sectors with the recorded gluings**
   (the item-236 scope), not the connection sector. Reason: the item-236 claim 3 is about
   the scalar/Dirac transmission data at the rays; extending to the connection sector would
   require the index-dependent data (avenue 2) and would blur the package.
3. **Manuscript change: insert-only conditional paragraph**, DRAFT this round. Reason: the
   discharge is a strengthening of an already-integrated result; a full payload with guards
   and a compile certificate is prepared only on gatekeeper ACCEPT, to avoid overclaiming
   before review.
4. **No bibliography entry this round.** Reason: the Kato theorem is named in the proposal
   for the gatekeeper but not cited in the manuscript text, matching the existing style of
   the item-235/236 payloads. A citecheck-VERIFIED record can be added in a later round if
   requested.
5. **Scout tension resolved in favor of the uniform-class identification** (see Research
   §5). Reason: the actual escape from the item-235 obstruction is \(\sigma=0\), not
   \(\tau\neq1\); the matrix action's rotation symmetry points to the uniform data. Rejected
   alternative: pursuing per-ray / non-uniform data first (avenue 3) — this is not what the
   matrix action's rotation symmetry forces, and it is not the top avenue in item-236's
   review.

## Milestone assessment

**Routine** — no MILESTONE.md trigger fires. The discharge closes the item-236 claim-3
conditional without new unsupported inputs, which is a real strengthening, but it is a
sub-step of Problem B's missing input (2), it is within the one-loop / Gaussian scope, and
it does not derive a critical-path step from the matrix theory in the full sense (the
finite-\(N\) continuum limit remains open, gated on Problem A). The gatekeeper decides
whether this rises above routine.

## Status-label recommendation

None. Problem B stays `OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL` (appH L2203-2205).
The critical-path list derived from ch17 L650-676 and the problem-ledger appendix is
A, B, C, D1, E, F, G-derived, N; this edge affects only B's missing input (2) and does not
change any label. The discharge is a strengthening within B's PROGRAMME-CONDITIONAL status,
not a closure.

## Author decision needed

None. The discharge is a conditional/partial result within the existing scope; it changes
no status/priority/completion label, no Chapter 17 scope, no critical-path set, and no core
assumption. The choice to record the discharge as an insert-only conditional paragraph (and
to defer the full payload to a later round) is a routine choice decided here.

## Remaining open step

To close the original target of Problem B (the non-block \(H^2\) locality of Assumption L),
the following remain open, ranked by derivation-first priority:

1. **Derive the path-integral premise from the finite-\(N\) matrix action** — show that the
   continuum limit of the matrix Hessians converges to the Friedrichs extension of the
   doubled-coefficient form. This is gated on Problem A (`ass:dictionary`, ch17 L674-676)
   and is the gating upstream step. Until it is derived, the identification remains
   PROGRAMME-CONDITIONAL.
2. **Connection-sector transmission data** — the index-dependent transmission data and the
   domain choice at \(\Sigma\) (appH L2303-2304, L2415). This is avenue 2 in item-236's
   review.
3. **Per-ray / non-uniform transmission data** — avenue 3 in item-236's review. The
   discharge gives the uniform data for rotation-invariant directions; non-rotation-
   invariant directions may give per-ray data.
4. **4D matrix-fibre lift** — avenue 4.
5. **Redirected polyhomogeneous expansion** — avenue 5.
6. **Dirac half of Assumption L** — avenue 6.

Avenues 2-6 are open in parallel; avenue 1 is the gating upstream step. Per the derivation-
first priority, avenue 1 (a positive derivation of the missing step, if attainable within
core) outranks avenues 2-6, but it is gated on Problem A, so this edge records it as the
remaining open step rather than proposing it as the next package.

## Special instructions for the gatekeeper

- **Scope limits.** The discharge is within the one-loop / Gaussian scope and the recorded
  doubling structure. It does **not** close Problem B, does **not** derive the Ward
  identity, the fixed-volume stationarity of the tensor block, or Assumption L. It does
  **not** treat the connection sector, per-ray data, the matrix-fibre lift, the polyhomogeneous
  expansion, or the Dirac half of locality. It does **not** derive the finite-\(N\)
  continuum limit.
- **What must not be asserted.** The identification must not be presented as unconditional
  or as a closure of B. The finite-\(N\) continuum limit is not derived. The connection-sector
  domain choice (appH L2415) is not discharged. The scout's "τ≠1 or escape uniform class"
  dichotomy should not be read as ruling out the uniform-class identification (see Research
  §5).
- **What to re-check.** (1) The Kato representation theorem applies to \(Q\) (closed,
  semi-bounded, form domain \(H^1(C_n)\)); check step (c) carefully, especially the cone
  apex (measure zero, so \(H^1\) is well defined) and the semi-boundedness of
  \(V_{\mathrm{double}}\). (2) The domain analysis \([u]=0\) from \(H^1\) and
  \([\partial_n u]=0\) from the operator domain; the script sections A, B verify this with
  teeth. (3) The transmission data \((\tau,\sigma)=(1,0)\) are the unique member with trivial
  jump matrix; the script section C verifies this. (4) The scout-tension resolution (Research
  §5): the actual escape from the item-235 obstruction is \(\sigma=0\), not \(\tau\neq1\).
  (5) The proposed paragraph is insert-only, anchored to a unique heading, and does not
  modify any existing text.
- **Reproduction.** Run `python -I proposals\237-b-discharge-friedrichs-conditional\verify237_r1.py`;
  expect `RESULT: all 45 checks PASS.` and exit 0. The teeth demo (corrupting A2b) produces
  exit 1.