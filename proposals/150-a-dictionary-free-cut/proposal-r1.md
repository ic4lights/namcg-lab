# Proposal 150-a-dictionary-free-cut, round 1

## Result

On the rank-4 \(A_{4,12}\) background of Section `sec:status-A` a
rotation-covariant cut is **constructed from matrix-core data alone**:
the half-plane spectral projections \(P_\psi=\mathbf 1_{H_\psi}(X_2,X_3)\)
of the commuting derived pair, which is covariant under the inner
rotation \(\alpha_\theta=\operatorname{Ad}\exp(\mathrm i\theta X_1/\ell)\),
\(\alpha_\theta(P_\psi)=P_{\psi-\theta}\), with \(\alpha_\theta\) the flow
of \(\operatorname{ad}X_1\) (tier: established identities, verified
symbolically and across a parameter grid). The construction invokes no
chart, metric or region: Assumption `ass:dictionary` is not used as a
premise anywhere in it, and no background spacetime enters.

Two bounded rigidity results are established for the same data. (i) The
plane \(V=\langle X_2,X_3\rangle\) is the derived algebra, hence
characteristic, and the rotation generator has exactly two invariant
planes, \(\langle X_0,X_1\rangle\) and \(V\): a rotation-covariant
half-plane cut of this background must use the pair \((X_2,X_3)\)
(tier: established). (ii) Reflection obstruction, stated for the
explicit class of assignments obtained from half-plane spectral cuts of
the background pair under the linear bracket automorphism/
anti-automorphism groups: the stabilizer of \((X_0,X_1)\) in
\(\operatorname{Aut}\) acts complex-linearly on \(V\) (determinant
\(p^2+q^2>0\)), so no element fixing \(X_0,X_1\) induces the all-\(\psi\)
mirror \(P_\psi\mapsto P_{-\psi}\) of the cut family; orientation-
reversing automorphisms exist only with \(X_1\mapsto -X_1\) modulo \(V\)
(e.g. \(\operatorname{diag}(1,-1,1,-1)\), realized by the unitary
\(\zeta_2\mapsto-\zeta_2\)), and anti-automorphisms force
\(X_0\mapsto -X_0\) modulo \(V\) (tier: established for this class;
open beyond it).

What this gives Problem B is a bounded statement, not a release: the cut
family supplies assumption-free operator content (projection, covariance,
state invariance for rotation-invariant states), but (a) \(P_\psi\) is
not trace class and carries no finite number a response computation
could read without a window, and (b) identifying \(P_\psi\) with a region
of the emergent spacetime is exactly what uses
Assumption `ass:emergent-op`/`ass:dictionary`. The Chapter 17 gating
("A derivation of B or F that still invokes Assumption~\ref{ass:dictionary}
is DERIVED only after Problem~A is", ch17 L674-676) is therefore
untouched. Problem A and Problem B stay OPEN, CRITICAL PATH, PROGRAMME
CONDITIONAL; nothing in this package closes anything. Proposal 147
(extending the hypothesis class of `ass:dictionary`, O1) is untouched:
the payload only cites the assumption as not-removed.

## Target and status

- Target (frontier chain 4, edge `A.map.rank4-dictionary-free-cut`,
  rank 2, src review-141 avenue 4): construct (or prove cannot exist
  within an explicit hypothesis class) a region/cut at the rank-4
  background defined purely from matrix-core data, rotation-covariant,
  and determine exactly what it gives Problem B; a genuine
  dictionary-free cut either removes the `ass:dictionary` premise for a
  stated class or bounds why not.
- Problem A ledger label (appH L15-20, read this session): "Status:
  OPEN. Priority: CRITICAL PATH for the matrix-derived label.
  Completion: PROGRAMME CONDITIONAL. The general matrix-to-modular map
  remains unproved." Dependencies: unchanged. This package is a
  conditional/bounded input to A's section; it is not itself a
  derivation of A and does not change A.
- Problem B ledger label (appH, section `sec:status-B`): Status: OPEN,
  Priority: CRITICAL PATH, Completion: PROGRAMME CONDITIONAL. This
  package adds no text under `sec:status-B` and changes no status.
- DERIVED vs PROGRAMME-CONDITIONAL: everything here is matrix-side
  operator/linear-algebra content (DERIVED-grade for the rank-4
  background as stated); its bearing on B is recorded as a bound, so
  the PROGRAMME-CONDITIONAL classification of A and B is unchanged.

## Source reading

digest + targeted reads. Digest was CURRENT at dispatch; appH was
re-hashed directly this session and matches the package pin (sha1
`5d7f55f9ff82b8c96331b7d6ce1efe58e801b020`, 982654 B). Read in full:
`chapters/appH-microscopic-proofs.tex` L1-240 (Problem A ledger label
L15-20; the rank-4 \(A_{4,12}\) bracket paragraph L138-166 including
the L160 statement that the linear automorphisms of the bivector field
"are the derivations of \(A_{4,12}\), all inner, of dimension 4"; the
item-149 paragraph ending "...does not close Problem~A."; the Problem A
"Missing step" paragraph; Problem B ledger label);
`chapters/ch17-agenda.tex` L668-677 (the L674-676 gating sentence);
`scripts/payload_kit.py` in full (guards, controls, `splice_before`,
`compile_cert`, CLI); the live definitions of the two labels used
(`ass:dictionary` at `chapters/ch03-matrix-action.tex:346`,
`ass:emergent-op` at `chapters/ch08-heat-kernel.tex:288`); prior
proposal/review rounds 141, 147, 148, 149 bearing on avenue 4. No
unreadable files. No full scan (this package adds one paragraph; it
changes no definition, assumption, scope statement or status passage).

## Research and reasoning

**Background data (from appH, quoted not re-derived).** The rank-4
background carries brackets \([X_0,X_2]=\mathrm i\ell X_2\),
\([X_0,X_3]=\mathrm i\ell X_3\), \([X_1,X_2]=\mathrm i\ell X_3\),
\([X_1,X_3]=-\mathrm i\ell X_2\), all others zero, realised by
\(X_k=\mathrm i\ell E_k\) on \(\mathbb R^2\) (appH L138-166).

**The cut.** \(V=\langle X_2,X_3\rangle\) is the derived algebra and
\([X_2,X_3]=0\), so the pair generates an abelian (multiplication)
algebra and Borel functional calculus gives
\(P_\psi=\mathbf 1_{H_\psi}(X_2,X_3)\) for the open half-plane
\(H_\psi=\{\sin(\varphi-\psi)>0\}\). Every input is a matrix-core
object (background fields and their bracket); nothing reads a chart, a
metric, or a region of the emergent spacetime.

**Covariance.** With \(U_\theta=\exp(\mathrm i\theta X_1/\ell)\) and
\(\alpha_\theta=\operatorname{Ad}U_\theta\) (equivalently the pullback
by the plane rotation \(R_\theta\), \(U_\theta f=f\circ R_\theta\)):
since \([X_1,X_2]=\mathrm i\ell X_3\), the derivative at
\(\theta=0\) of \(\alpha_\theta(X_2)\) is
\((\mathrm i/\ell)[X_1,X_2]=(\mathrm i/\ell)(\mathrm i\ell X_3)=-X_3\)
; the sign is as written. Thus
\(\alpha_\theta(X_2)=\cos\theta\,X_2-\sin\theta\,X_3\) and
\(\alpha_\theta(X_3)=\sin\theta\,X_2+\cos\theta\,X_3\), while
\(\alpha_\theta\) fixes \(X_0,X_1\). All four laws were verified
symbolically on a generic quadratic polynomial realisation and on a
156-point \((\ell,\theta,\text{point})\) grid for the vector-field
action (script 1). Functional calculus then gives
\(\alpha_\theta(P_\psi)=P_{\psi-\theta}\) (indicator identity
\(\mathbf 1_{H_\psi}\circ R_\theta=\mathbf 1_{H_{\psi-\theta}}\),
checked pointwise on 20k random points x 11 \((\theta,\psi)\) cases,
script 2). \(U_\theta\) is \(2\pi\)-periodic because in the polar
realisation \(X_1\psi_n=\ell n\,\psi_n\), \(n\in\mathbb Z\), so
\(\alpha\) is a genuine circle action (script 1). **Inner covariance:**
\(\alpha_\theta\) is the flow of \(\operatorname{ad}X_1\) and
\(\exp(\theta\,\operatorname{ad}e_1)\) is exactly the plane rotation
(script 3, one-parameter check on the structure constants). The cut's
symmetry is thus an internal symmetry of the matrix data - no
spacetime is input.

**Rigidity of the plane choice.** A rotation-covariant half-plane cut
must attach a plane to the generator \(\operatorname{ad}X_1\). The
exact case split (invariant plane as graph of an intertwiner, kernel/
eigen value analysis) gives exactly two invariant planes,
\(\langle X_0,X_1\rangle\) and \(V\); on \(\langle X_0,X_1\rangle\) the
generator acts trivially, so no rotation acts there and \(V\) is
forced. A 4000-plane random scan corroborates (script 3). \(V\) is
moreover characteristic: the derived algebra is preserved by every
bracket automorphism.

**Aut/AntiAut classification (exact, two components).** Solving
\(\phi[e_i,e_j]=[fe_i,fe_j]\) for the matrix \(f\) of
\(\phi\) on the basis \((e_0,e_1,e_2,e_3)\): the class of \(e_0\) mod
\(V\) is forced, and two branches remain for the \(V\)-block,
\(D=\begin{psmallmatrix}p&-q\q&p\end{psmallmatrix}\) with
\(\det D=p^2+q^2>0\) (\(+\) branch, complex-linear on
\(V\simeq\mathbb C\)) and
\(D=\begin{psmallmatrix}p&q\q&-p\end{psmallmatrix}\) with
\(\det D=-(p^2+q^2)<0\) (\(-\) branch, forcing
\(\phi(e_1)\equiv-e_1\bmod V\));
\(\operatorname{diag}(1,-1,1,-1)\in\mathrm{Aut}\) (verified), realised
on the polar model by the unitary \(\zeta_2\mapsto-\zeta_2\).
Anti-automorphisms force \(a_0=-1\), \(a_1=0\) in the
\(W=\langle e_0,e_1\rangle\)-component, i.e.
\(X_0\mapsto-X_0\bmod V\) (complex conjugation
\(\operatorname{diag}(-1,-1,1,1)\in\) AntiAut, verified). Consequence
for cuts: the stabilizer of \((X_0,X_1)\) in Aut acts complex-linearly
on \(V\), so it commutes with the rotations and preserves the
orientation of \(V\); the reflection of \(V\) - whose action on the
cut family is \(P_\psi\mapsto P_{-\psi}\) for all \(\psi\) at once -
is induced only by maps flipping \(X_1\) (Aut \(-\) branch) or, in
AntiAut, flipping \(X_0\). **Corrections made during work (recorded
for the gatekeeper):** an early draft claimed no symmetry maps
\(P_\psi\) to \(P_{-\psi}\) and that the \(V\)-determinant is always
positive; both are false as stated - \(\alpha_{2\psi}\) sends the
single projection \(P_\psi\) to \(P_{-\psi}\), and the \(-\) branch
exists. The payload states only the verified all-\(\psi\) reflection
claim and the stabilizer-only orientation claim.

**Consistency with appH L160.** L160 records the linear automorphisms
of the bivector field as "the derivations of \(A_{4,12}\), all inner,
of dimension 4". Script 3 re-derives independently: every derivation
is inner (the centre of \(\mathfrak a_{4,12}\) is trivial, so
\(\operatorname{ad}\) is injective), the derivation space has
dimension 4, and \(\exp(t\,\operatorname{ad}e_1)\) is the cut
rotation, \(\exp(t\,\operatorname{ad}e_0)\) a dilation,
\(\exp(t\,\operatorname{ad}e_2)\) a shear - all in Aut. So the
infinitesimal / identity-component reading of L160 is consistent with
this package; the discrete \(-\) branch is global component data
beyond the Lie algebra. L160 is **not edited**, and the payload makes
no "all automorphisms are inner" claim; it only asserts that
\(\alpha_\theta\) is inner.

**Trace dichotomy (what B cannot read off the cut).** In the polar
representation the pair \((X_2,X_3)\) acts by coordinate
multiplication on a nonatomic measure, and for such multiplication
projections \(M_{\mathbf 1_S}\) is trace class iff
\(\operatorname{area}(S)=0\) (then trace \(0\)); the scaling argument
on quadrant sectors gives the dichotomy (script 2, scaling check). So
\(P_\psi\) carries no finite number a response computation could read
without additional data (a window). The item-145 windows
\(Q(\chi)=(2\pi)^{-2}\int\rho\chi\) are separate non-spectral data;
the spectral cut does not replace them. State invariance: for the
Gaussian example state and, axiomatically, for every rotation-invariant
state, \(\langle P_\psi\rangle\) is independent of \(\psi\) (script 2,
all shifts) - a matrix-side shadow of the rotational symmetry of the
background, with no continuum or geometric input.

**Bounded statement on the edge question.** Hypothesis class checked:
(i) region assignments given by half-plane spectral cuts of the
background pair \((X_2,X_3)\) (and no other operators); (ii) symmetry
group the linear bracket automorphisms and anti-automorphisms of
\(\mathfrak a_{4,12}\). Within this class: the rotation-covariant cut
exists, is the spectral half-plane projection above (rigid: forced by
the invariant-plane classification), is covariant under the inner
rotations, its whole-family mirror is bound to a flip of the
background fields, and it carries no finite response number without a
window. Therefore it does **not** release Problem B from
`ass:dictionary`: B's number enters through the region interpretation
(`ass:emergent-op`/`ass:dictionary`), not through the existence of a
cut. Beyond this class (nonlinear symmetries, cuts built from other
operator tuples, nonlinear or full matrix-model completions) no
statement is made - the bounded result is not a general no-go, and it
does not exclude a future dictionary-free derivation of B's number.

## Claim classification

- **Established (verified symbolically/numerically in the scripts):**
  \([X_2,X_3]=0\); the bracket table; the four \(\alpha_\theta\) laws
  and \(\alpha_\theta(P_\psi)=P_{\psi-\theta}\); \(2\pi\)-periodicity
  from the \(\ell\mathbb Z\) spectrum of \(X_1\) in the polar
  representation; \(P_\psi^2=P_\psi=P_\psi^*\); inner covariance
  \(\exp(\theta\,\operatorname{ad}e_1)\) = rotation; exactly two
  invariant planes of \(\operatorname{ad}e_1\) (exact case split);
  \(V\) = derived algebra, characteristic; Aut two-branch reduction
  (a=e0 forced; \(\det D=\pm(p^2+q^2)\)); membership
  \(\operatorname{diag}(1,-1,1,-1)\in\mathrm{Aut}\) and exclusion of
  \(\operatorname{diag}(1,1,1,-1)\in\mathrm{Aut}\); AntiAut forces
  \(a_0=-1,a_1=0\) and \(\operatorname{diag}(-1,-1,1,1)\in\) AntiAut;
  derivations inner, dim 4; trace dichotomy argument on multiplication
  projections; state-invariance lemma (all rotation-invariant states,
  axiomatic) and its Gaussian instance.
- **Conditional / supporting numerics:** the 4000-plane random scan
  (corroborates the exact plane classification, does not replace it);
  the 156-point grid (corroborates the symbolic covariance laws);
  "the pair acts by multiplication on a nonatomic measure" is the
  stated polar representation of this background, not a claim about
  every representation.
- **Input (phenomenology, unchanged):** the \(A_{4,12}\) bracket table
  as the rank-4 background of appH (its status there is unchanged).
- **Conjecture/mechanism (not claimed here):** any identification of
  \(P_\psi\) with an emergent-spacetime region; any response value on
  \(P_\psi\).
- **Unresolved:** the general matrix-to-modular map (Problem A's
  missing step); a finite response/entropy number from the cut without
  a window; extension of the construction beyond this background.

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex` only. One paragraph,
inserted immediately before the Problem A "Missing step" paragraph,
after the item-149 paragraph (which ends "...does not close
Problem~A." and stays). Anchor (verified unique, count 1):

    \paragraph{Missing step.}
    An error-controlled identification

Nothing is removed or replaced. Kept untouched: the entire Missing
step paragraph, all status/priority/completion labels (A and B), the
rank-4 paragraph incl. L160, `ass:dictionary` (ch03 L346),
`ass:emergent-op` (ch08 L288), all of ch17, everything under
`sec:status-B`. No bib changes; no new labels. `\ref` targets used:
`ass:dictionary` (x2), `ass:emergent-op` (x1), both verified to exist.
No stale passages elsewhere are affected (grep for "Missing step",
"rank-4", "A_{4,12}" shows no text contradicted by the insertion).

Payload (`payload_src_r1.tex`, 49 CRLF lines, ASCII, ends CRLFCRLF),
verbatim:

```latex
\paragraph{Dictionary-free rotation-covariant cuts of the rank-4 background.}
Let \(V=\langle X_2,X_3\rangle\) be the derived plane of the
\(A_{4,12}\) brackets, let \(\varphi\) be the polar angle on \(V\), and
let \(H_\psi=\{\xi\in V:\sin(\varphi(\xi)-\psi)>0\}\) be the open
half-plane bounded by the line of angle \(\psi\). Since \([X_2,X_3]=0\),
the spectral projection \(P_\psi=\mathbf 1_{H_\psi}(X_2,X_3)\) is a
nonzero projection in the von Neumann algebra generated by \(X_2,X_3\),
and its definition invokes no chart: no coordinate, metric or region of
the emergent spacetime enters it. Let
\(U_\theta=\exp(\mathrm i\theta X_1/\ell)\), which is \(2\pi\)-periodic
because \(X_1\) has spectrum \(\ell\,\mathbb Z\) in the polar
representation, and set \(\alpha_\theta=\operatorname{Ad}U_\theta\). Then
\(\alpha_\theta\) fixes \(X_0\) and \(X_1\) and
\[
\alpha_\theta(X_2)=\cos\theta\,X_2-\sin\theta\,X_3,\qquad
\alpha_\theta(X_3)=\sin\theta\,X_2+\cos\theta\,X_3,
\]
\[
\alpha_\theta(P_\psi)=P_{\psi-\theta},
\]
so the cut assignment \(\psi\mapsto P_\psi\) is covariant for the
one-parameter rotation group it is built from, and the covariance is
inner: \(\alpha_\theta\) is the flow of \(\operatorname{ad}X_1\), whose
time-\(\theta\) map is the plane rotation above. The data are rigid:
\(V\) is the derived algebra of the brackets, hence preserved by every
bracket automorphism, and the generator of \(\alpha_\theta\) has exactly
two invariant planes, \(\langle X_0,X_1\rangle\) and \(V\), so a
half-plane cut of this background that is rotation-covariant must be
built from the pair \((X_2,X_3)\). The stabilizer of \((X_0,X_1)\) in
the bracket automorphism group restricts to complex-linear maps of \(V\),
of determinant \(p^2+q^2>0\); orientation-reversing automorphisms exist
but send \(X_1\) to \(-X_1\) modulo \(V\), and every bracket
anti-automorphism sends \(X_0\) to \(-X_0\) modulo \(V\).
Hence no bracket symmetry
fixing \(X_0\) and \(X_1\) induces the reflection of \(V\),
whose action on cuts is \(P_\psi\mapsto P_{-\psi}\) for all \(\psi\)
at once: the mirror of the whole cut family is bound to a flip
of the background fields. In the representation of this
background the pair
acts by multiplication on a nonatomic measure, so \(P_\psi\) is not
trace class and carries no finite number that a response computation
could read without a window. These are exact operator identities on the
Schwartz space and exact linear-algebra statements for the
\(\mathfrak a_{4,12}\) bracket of this background, obtained without
Assumption~\ref{ass:dictionary}; they compute no response on \(P_\psi\),
they do not identify \(P_\psi\) with a region of the emergent spacetime,
which would use Assumption~\ref{ass:emergent-op}, and they do not
release Problem~B from its dependence on Assumption~\ref{ass:dictionary}
or close Problem~A.

```

## Verification scripts

All under `proposals/150-a-dictionary-free-cut/`; run from the repo
root with `python -I`. Every guard has an injected positive control
that must fire (item-117/144 lessons); control counts are printed.

1. `check_cut_covariance_r1.py` - bracket table; the four
   \(\alpha_\theta\) laws (symbolic on a generic quadratic
   realisation + 156-point \((\ell,\theta,x)\)-grid); periodicity and
   the polar \(X_1\) spectrum. Re-run:
   `python -I proposals/150-a-dictionary-free-cut/check_cut_covariance_r1.py`
   Expected: `CHECK-CUT-COVARIANCE PASS (6 brackets symbolic on
   generic F, 4 covariance laws symbolic on quadratic pF + numeric,
   156-grid-point parameter coverage, periodicity + polar X1 spectrum;
   266 controls fired)` (saved: `s1.out`).
2. `check_cut_projectors_r1.py` - \(P_\psi\) covariance indicator
   identity (20k random points x 11 \((\theta,\psi)\) cases);
   projection axioms; expectation laws on a 5-level finite model (5
   states x 5 laws); Gaussian + axiomatic rotation-invariant state
   invariance over all shifts; trace dichotomy scaling. Expected:
   `CHECK-CUT-PROJECTORS PASS (covariance of P over 11 (theta,psi)
   cases, expectation 5x(5 laws), Gaussian+state invariance over all
   shifts, trace-dichotomy scaling; 4 controls fired)` (`s2.out`).
3. `check_cut_rigidity_aut_r1.py` - exact invariant-plane case split +
   4000-plane scan; derived/centre structural checks; Aut reduced
   solve (a=e0 forced; two branches \(b_1=\pm1\),
   \(\det D=\pm(p^2+q^2)\); \(v_1=\pm i\,v_0\)); \(+\)/\(-\) family
   verification; rotation and \(\pi\)-rotation membership; exclusion
   \(\operatorname{diag}(1,1,1,-1)\notin\mathrm{Aut}\); AntiAut
   conjugation, \(a_0=-1\) forced,
   \(\operatorname{diag}(-1,1,1,-1)\); inner generators
   (rotation = the cut rotation, dilation, shear) in Aut. Expected:
   `CHECK-CUT-RIGIDITY PASS (planes: exact cases + 4000-plane scan;
   derived/centre structural; Aut reduced solve: a=e0 forced, 2
   branches b1=+-1 with det D = +/-(p^2+q^2); v1=+-i v0 derived; +-
   families verified; rotations/pi-rotation membership+exclusion;
   AntiAut conjugation and diag(-1,1,1,-1), a0=-1 forced; inner
   generators (rotation=cut, dilation, shear) in Aut; 12 controls
   fired)` (`s3.out`).
4. `check_payload_bytes_r1.py` - payload byte hygiene with the same
   predicates as the kit guards (label whitelist with non-vacuity
   control CTRL-label-150, inline balance/split/length, closer token).
   Expected: `inline bodies: n=44, max=45 B, >90B: 0`, `labels used:
   ['ass:dictionary', 'ass:emergent-op']`, `CHECK-PAYLOAD-BYTES PASS
   (kit-predicating hygiene on payload_src_r1.tex)`.
5. `make_payload_r1.py` - PRE-pinned load, `check_payload` (22 kit
   guards, all controls must fire), escape-survival + its control,
   `splice_before`, byte accounting. Expected lines
   (`make_r1.out`; `grep -c FIRED` = 23; CRLF total 50 lines):

       PRE   sha1 5d7f55f9ff82b8c96331b7d6ce1efe58e801b020  982654 B
       INS   sha1 36205cf5365bc6422d4d851b833ff21438bff358  2892 B
       POST  sha1 c92e8ebec25081db01453ce50145c1e24c4eb70a  985546 B
       anchor PRE line 220, POST line 270
       payload POST lines 220-269
       payload guards: CLEAN
       escape-survival: clean (backslash-command multiset src == payload)
       CTRL-escape-survival FIRED (eaten psi reported: (15, 14))

   982654 + 2892 = 985546 exactly (POST recomputed by slicing inside
   the kit). Spliced file: `appH-spliced.tex`, sha1
   `c92e8ebec25081db01453ce50145c1e24c4eb70a`.
6. Compile certificate (`cert_r1.out`), produced out-of-repo by the
   kit CLI `cert` with the repo path `chapters/appH-microscopic-
   proofs.tex` replaced (kit argument form "repo-path=spliced-file")
   by the spliced file above and probe "Dictionary-free
   rotation-covariant cuts", on these exact bytes:

       sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
       undefined citations: 0, undefined references: 0, multiply defined: 0
       Overfull hbox: total 0, at or above 2.0pt: 0, max 0.000pt
       Output written: 477 pages, 3477307 bytes
       probe 'Dictionary-free rotation-covariant cuts': 1
       throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines
       control (trailing space injected): git diff --check rc=2 -> FIRED
       CERT PASS

   (build_check.py and make_digest.py NOT run, per dispatch.)

## Decisions Taken

- **One paragraph, inserted before the Problem A "Missing step"
  paragraph** (inside `sec:status-A`, after the item-149 paragraph),
  not two paragraphs and not near `sec:status-B`: smallest text that
  records the result, and the dispatch forbade touching `sec:status-B`.
  Rejected: separate rigidity paragraph (would need its own status
  line; the source convention allows one per contiguous block).
- **Mirror claim corrected twice during work** (recorded in
  "Research and reasoning"): rotation \(\alpha_{2\psi}\) does send the
  single projection \(P_\psi\) to \(P_{-\psi}\), so the payload states
  only the verified *all-\(\psi\)* reflection obstruction; the blanket
  "\(\det>0\) always" was replaced by the exact two-branch statement.
  Rejected: keeping the stronger original wording.
- **"modulo \(V\)" qualifier added to the anti-automorphism \(X_0\)
  flip**: the solve forces only the \(W\)-component (\(a_0=-1\),
  \(a_1=0\)); the \(V\)-part is free. Rejected: the unqualified claim
  (false).
- **Closer token is single-line** `release Problem~B from its
  dependence` (a multi-line CRLF anchor would be byte-fragile);
  closer paragraph-end `or close Problem~A.` + blank line, CRLF-safe.
- **Dropped** a claimed identity \(P_{\theta+\pi}=\mathbf 1-P_\psi\)
  on the boundary-line measure-zero caveat: correct for this
  representation but adds a verifiable-but-peripheral measure claim;
  not needed for any claim here. The Gaussian state is recorded as an
  example state, not as B's state.
- **Did not edit appH L160** ("all inner, dimension 4"): the package
  is consistent with its infinitesimal reading and L160 is not the
  target passage; a group-component remark would need fundamentality
  review. Consistency is noted for the gatekeeper instead.
- **No literature imported**: no external theorem is used; every
  statement is derived from the appH bracket data (so "not
  independently verified" applies to nothing in the payload).
  Rejected: citing the classification of \(A_{4,12}\) automorphisms
  from the literature (would import unverified support for a fact
  already derived here).

## Milestone assessment

Routine. No milestone trigger: no critical-path step is derived, no
missing link closed without new unsupported inputs; the package adds a
conditional bounded paragraph.

## Status-label recommendation

Derived current critical-path list from ch17 (full-GR / matrix-derived
scope): A, B, C, D1, E, F, G-derived, N - all remain OPEN / CRITICAL
PATH / PROGRAMME CONDITIONAL in the problem-ledger appendix. Affected
labels: **none** (A and B stay exactly as they are; no priority or
completion-classification change is proposed).

## Author decision needed

None.

## Remaining open step

To close the original target of the edge (a dictionary-free route to
B's content) one still needs: (1) a response or entropy functional
that assigns a finite number to the cut family (the projection alone
is trace-class-free, so the number must come from extra structure -
window, relative/difference quantity, or regularized limit); (2) for
that number to be *B's* area-response number, an identification with
the emergent region, which is precisely the content of Problem A's
Missing step (error-controlled identification in the general model)
via `ass:emergent-op`/`ass:dictionary`; (3) generalization beyond the
single rank-4 background and beyond half-plane assignments. The
bounded results here do not achieve any of these.

Open avenues, ranked derivation-first (a bounded obstruction was
reached, so per directive the forks are listed; none of these is a
closure claim): (1) evaluate a regularized cut functional
(e.g. \(\operatorname{Tr}(e^{-tH}P_\psi)\) as \(t\to0^+\), or
differences \(\langle P_\psi\rangle-\langle P_{\psi'}\rangle\) for a
non-invariant regulator state) on the cut family at the rank-4
background, targeting a positive derivation-grade input to B's area
step; (2) check whether the item-145 window \(Q(\chi)\) can be built
from background data (heat kernel of the adjoint action) so the cut
plus window is matrix-defined end to end; (3) extend the cut
construction to other rank-4 backgrounds / to the symbol algebra of
the general matrix model via characteristic planes; (4) examine the
Aut \(-\) branch as a quotient (\(X_1\)-flip) action on
cut-level data. Avenues whose only plausible outcome is repeating the
bounded obstruction in a wider class (e.g. re-running the Aut/AntiAut
classification for nonlinear maps) are recorded at the bottom and are
not proposed as the next package.

## Special instructions for the gatekeeper

- Re-derive the sign conventions: the payload uses
  \(\alpha_\theta=\operatorname{Ad}U_\theta\) with
  \(U_\theta f=f\circ R_\theta\) (pullback), giving
  \(\alpha_\theta(X_2)=\cos\theta X_2-\sin\theta X_3\) and
  \(\alpha_\theta(P_\psi)=P_{\psi-\theta}\); scripts 1-2 use the same
  convention - confirm they agree with the payload (a pushforward
  convention flips \(\theta\to-\theta\) consistently).
- Re-check the mirror sentence specifically: the verified claim is
  that no element of Aut fixing \(X_0,X_1\) induces the reflection of
  \(V\) (all-\(\psi\) mirror), and that \(\alpha_{2\psi}(P_\psi)
  =P_{-\psi}\) for a single \(\psi\) does NOT contradict it. Confirm
  the payload does not claim more.
- Re-verify \(\operatorname{diag}(1,-1,1,-1)\in\mathrm{Aut}\) (minus
  branch) and the AntiAut forcing \(a_0=-1\), and that the payload's
  "modulo \(V\)" wording does not exceed what script 3 forces (only
  the \(W\)-component is forced).
- Consistency with appH L160 ("derivations ... all inner, dimension
  4"): identity-component reading consistent; the discrete \(-\)
  branch is component data; L160 untouched - confirm no payload
  sentence contradicts L160 and that nothing in this package requires
  editing it.
- The 4000-plane scan and 156-point grid corroborate exact
  classifications, they do not replace them; the no-go language is
  bounded to half-plane spectral cuts and linear bracket symmetries -
  confirm no sentence asserts it beyond that class, that B is
  released, that \(P_\psi\) is a spacetime region, or that all
  automorphisms are inner.
- Re-run scripts 1-5 (PASS lines and control counts in the
  reproduction pack) and, if in doubt about the payload, re-run the
  cert on `appH-spliced.tex` out-of-repo. The integrated text must
  not gain any status/priority label change; `ass:dictionary`,
  `ass:emergent-op`, ch17 and `sec:status-B` are byte-identical.
- Note for merge ordering: the cut object (half-plane spectral
  projection of the background pair) is conceptually shared with the
  G.cut-pm and B.relational-wedge chains; this package touches no
  manuscript passage those chains edit (insertion only in
  `sec:status-A` before "Missing step"), but the integrator should
  re-verify the anchor and PRE pin against the current tree at
  integration time.
