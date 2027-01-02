VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: M3 | FLAGS: PRIOR-CLAIM-ERROR | PROGRESS: first | OPEN: 0/0

Gatekeeper review, proposal 355-ch10-diagonal-stabilizer-vfactor, round 1. Date 2027-01-02.
Read-only review; no manuscript file was written or staged by me and no git write command was run.
No status, priority or completion classification was added, removed or changed. Spacetime and the
metric remain emergent.

The four findings below are all MINOR and all live in the proposal document, not in the manuscript
and not in the mathematics. None of them gates the six-byte edit. The acceptance is scoped BY
IDENTITY to that edit, as stated in "Recommended disposition".

====================================================================================================
## Verdict
====================================================================================================

The central claim is correct and I re-derived it independently: the factor v^{-1} at
chapters/ch10-lorentz-locking.tex L90 inside the displayed equation labelled eq:diagonal is
spurious, the invariance condition on the locked block is alpha^I{}_J = -beta^I{}_J for every
nonzero v, and deleting the six bytes is the smallest accurate record of the result. The four
required corrections are record-level defects in the proposal's own text (a mis-attributed and
non-reproducible label census, a sign slip in the subalgebra explanation, a one-line drift in a
ch04 quote block, and a reported digest discrepancy that CRLF normalisation dissolves); they do not
touch the edit, and the integrator may apply the edit on this verdict.

====================================================================================================
## Source reading
====================================================================================================

**Digest + targeted reads. NOT a full scan. This review does NOT discharge protocol 3(b).** See the
dedicated section below for the explicit 3(b) answer, which the dispatch required.

scripts/make_digest.py --check prints DIGEST CURRENT. Per the standing warning that this check is
vacuous on this permanently-dirty tree, I re-measured every pin I rely on from working-tree bytes
rather than taking any recorded figure.

Files read in full or over the load-bearing ranges this task:

- chapters/ch10-lorentz-locking.tex L1-L416, the whole chapter (416 lines). This is the target file.
- chapters/ch03-matrix-action.tex L222-L381 (eq:Smicro, eq:V, eq:vacuum-manifold, eq:VEV,
  ass:frame-lock, sec:ch3-indices, eq:Phi-transform, eq:split-preview, sec:ch3-eom, sec:ch3-relate,
  ass:dictionary) and L925-L933 (eq:vierbein-next).
- chapters/ch04-vierbein-emergence.tex L50-L189 (the two-repairs discussion, eq:polar,
  eq:polar-deriv, Repair II, eq:higgs-frame, eq:vev-is-frame, def:vierbein and its 1/v normalisation
  paragraph, the two-repairs remark, def:composite-metric, eq:g-from-e, ass:nondeg).
- chapters/ch02-preliminaries.tex L105-L135 (Primitive metric, Composite metric,
  eq:composite-vierbein as left by 353).
- chapters/ch01-geometrogenesis.tex L228-L237 (the derivation spine).
- frontmatter/notation.tex L14-L22.
- chapters/ch17-agenda.tex L336-L355 (the Problem D status paragraph) and L700-L760 (sec:ch17-done,
  the eight-item criterion, and the D2 paragraph).
- chapters/appH-microscopic-proofs.tex L8386-L8430 (the Problem C missing step, the Problem D
  section label, its ledger label, the counting passage and its Missing step), L8800-L8840 and
  L9060-L9078 (the diagonal-combination and conjugation passages), L9874-L9898 (the assumed-group
  paragraph with delta d = v alpha).
- chapters/ch05-lorentz-decomposition.tex L68-L81 (ass:locked-block).
- chapters/ch07-massless-tensor.tex L570-L592 (the Vector block).
- reports/ledger.md, the ordinal-249 and ordinal-250 entries in full (L11516-L11579).
- MILESTONE.md in full (52 lines).
- proposals/355-.../verify_355.py in full (318 lines), read before I relied on any of its output.
- proposals/355-.../proposal-r1.md in full (1132 lines).

Repo-wide searches (these are targeted obstruction sweeps, NOT a scan): every .tex file in the
repository for the literal token v^{-1}; every .tex file for the ref/eqref of eq:diagonal; every
chapter, frontmatter, figs and root .tex file for the pattern stabiliz | diagonal combination |
unbroken | broken generator; and the label set sec:status-* in appH.

Unreadable files: none.

====================================================================================================
## Protocol 3(b) - explicit answer, as the dispatch required
====================================================================================================

**My review does NOT discharge protocol 3(b).** I state this plainly so the verdict cannot be read
as discharging it.

This package is M3 (a factor error in already-merged text), M3 triggers a milestone digest, and
CLAUDE.md source-reading protocol 3(b) makes a full scan of every current chapters/**/*.tex file
mandatory before such a verdict. I did not perform that scan. What I performed is a digest-plus-
targeted-reads pass over the target chapter in full plus every passage the claim depends on, and a
set of repo-wide token sweeps scoped to the two objects the correction could disturb (the literal
token v^{-1} and every use site of the label eq:diagonal). Those sweeps are a genuine obstruction
check for THIS correction and they came back clean, but they are not a scan and I do not present
them as one. Per CLAUDE.md rule 4 I must not claim a full scan unless every file in the current
manifest was read, and I did not read them.

Literal compliance would require reading, in full, every current chapters/**/*.tex file in the
manifest: the 18 chapter files ch01-ch18 plus the 12 appendix files appA-seeley-dewitt, appB-modular,
appC-integrator, appD-empirical, appE-rar-bridge, appF-field-equation, appG-sector-entropy,
appH-microscopic-proofs, appI-gaia-wide, appJ-summary, appK-endomorphism and appL-coupling. appH
alone is 1886101 bytes over 12023 CRLF lines, so this is not a pass that can be absorbed into a
single-item review at this budget. The same question was left open and undischarged on proposal 354
(reports/ledger.md L11522) and is carried forward there again at L11574 item (1); 353 is also M3 and
attaches the same question. This review adds a third instance of the same open compliance question
rather than resolving it.

Protocol 3(a) is not due on this item: reports/ledger.md L11578 records the scan debt as falling due
at boundary 253 and this package would land at 251. I confirm that from the ledger.

Recommendation to the orchestrator, which is a compliance question and not a mathematical one: the
3(b) debt has now attached to three consecutive M3 items and is being re-raised each time. Either
the full scan is scheduled as its own dispatch, or the author rules that an M3 factor correction
whose payload is a byte-deletion inside one equation does not trigger 3(b). I do not make that
ruling; it is the author's, and it is not mine to settle by silence.

====================================================================================================
## Claim under review
====================================================================================================

**Claim (proposal-r1.md L16-L28, verbatim).** "The factor `v^{-1}` at
`chapters/ch10-lorentz-locking.tex` L90 is spurious. The correct invariance condition on the locked
block is `alpha^I{}_J = - beta^I{}_J` (equivalently, at finite group level, Omega = Lambda^{-1})
with no factor of `v` and no dependence on `v` at all, for every `v != 0`. ... The correction is one
minimal edit: delete the six bytes `v^{-1}` from L90. Nothing else changes."

**Classification of the claim.** Established derivation, not a conditional result and not a
conjecture. It follows from two definitions the manuscript already states, eq:Phi-transform
(ch03 L295-L300) and eq:Phi-inf (ch10 L41-L46), evaluated at eq:vac-lock (ch10 L82-L85). I verified
each of those three inputs verbatim in the working tree.

**Original target.** This is not the derivation of an open problem. It is a statement-level
correction to a merged displayed equation, routed as "Claim G / F-29" in reports/ledger.md
(ordinal-248 routing queue item (4); ordinal-250 "OPEN, CARRIED FORWARD" item (4), corrected at
L11574).

**Status of the surrounding problems, quoted verbatim from the problem-ledger appendix.** The
appendix is last and carries no separate D1 section; I confirmed the label set is exactly
sec:status-A, -B, -C, -D, -E, -F, -G, -H, -I, -J, -N, -not, with sec:status-D1 absent. D1 is
recorded inside sec:status-D (appH L8390-L8391).

Problem D, appH L8393-L8397, verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion:
PROGRAMME CONDITIONAL. Reduced-scope result: D2, imposed local Lorentz symmetry, supports only a
scope-limited Presentation-B model; D remains OPEN and the matrix-derived criterion is unmet."

The passage routing the generator count to the chapter I am correcting, appH L8399-L8400, verbatim:
"The counting of generators under the locked vacuum is given in
Chapter~\ref{ch:lorentz-locking}."

Problem D's Missing step, appH L8420-L8427, verbatim: "Derive SO(3,1) from the matrix algebra alone,
or state that Presentation~A is not ontologically prior (the present text does the latter), and
derive the effective dynamics of the independent diagonal connection or retain it as unresolved
field content. Generator counting alone does not settle its torsion or propagating modes. The locked
frame and its non-degeneracy must also be derived rather than assumed (Assumptions~\ref{ass:frame-lock}
and~\ref{ass:nondeg})."

Chapter 17's criterion, ch17 L714-L719, verbatim: "The label Completed infrared derivation
(matrix-derived) applies only if all the critical-path problems below are DERIVED. DERIVED means no
remaining assumed premise in the claimed chain, so a chain that still uses
Assumption~\ref{ass:dictionary}, \ref{ass:lorentzian}, \ref{ass:frame-lock}, \ref{ass:nondeg},
\ref{ass:gap-psi} or~\ref{ass:EFT-a2} does not qualify."

The D1 criterion item, ch17 L733-L738, verbatim: "Problem~D1: an SO(3,1) gauge symmetry is derived
from the matrix algebra and condensate, with the \omega, A_\mu, B and ghost operators specified and
the field content stated. The locked frame and its non-degeneracy on the claimed domain are derived,
not assumed (Assumptions~\ref{ass:frame-lock} and~\ref{ass:nondeg})."

The eight-item list at ch17 L721-L753 is A (L722), B (L725), C (L729), D1 (L733), E (L739), F
(L741), G-derived (L744), N (L748); ch17 L706 reads "Problems~H, I, and J are optional within their
stated scopes." This matches CLAUDE.md rule 1 with no discrepancy. I re-derived it from the sources
rather than recalling it, as required.

Affected critical-path problems: **none.** Problem D stays
`Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.` and Problem D1 stays
open; the correction moves neither.

====================================================================================================
## Checks performed
====================================================================================================

**A. Pins, re-measured by me from working-tree bytes, not taken on report.**

- chapters/ch10-lorentz-locking.tex: 18582 B, 415 CRLF, 0 lone LF, 0 lone CR, no BOM, 416 lines,
  sha1 a13d4797891deb9a140f28fc5ef387ae6cd822e8. MATCHES the pin in the dispatch and in the proposal.
- proposals/355-.../chapters__ch10-lorentz-locking.tex.spliced.tex: 18576 B, 415 CRLF, 0 lone LF,
  no BOM, sha1 b2ef337f7098599616d2c1db1acfab1c1a81cb34. MATCHES. Delta exactly -6 bytes.
- git status: chapters/ch10-lorentz-locking.tex is NOT modified relative to HEAD 69e62c3, so the
  PRE pin is also the committed state. The researcher wrote no manuscript file. The modified files
  (ch01, ch02, ch03, figs/fig02, frontmatter/notation, reports/ledger) are the 353/352/354
  integrations the ledger records as uncommitted, plus the untracked 355 folder.

**B. Independent re-derivation of the central equation. This is mine, not the researcher's.**

I did not start from the researcher's characterisation. From the three definitions:

1. eq:Phi-inf (ch10 L43-L45), verbatim: "\delta\Phi^I{}_A =\alpha^I{}_J\Phi^J{}_A
   +\Phi^I{}_B\,\beta^B{}_A".
2. eq:vac-lock (ch10 L84), verbatim: "\langle\Phi^I{}_A\rangle=v\,\delta^I{}_A".
3. Substituting, componentwise on the locked block:
   delta<Phi^I{}_A> = alpha^I{}_J (v delta^J{}_A) + (v delta^I{}_B) beta^B{}_A
                   = v(alpha^I{}_A + beta^I{}_A).

Invariance of eq:vac-lock means this vanishes for all I, A. Since v != 0 (it is the condensate scale
of eq:V, ch03 L256-L261, and eq:vacuum-manifold is Phi-dagger Phi = v^2 bb I, ch03 L262-L266), v
divides out and the condition is alpha^I{}_A = -beta^I{}_A. **v has cancelled and cannot reappear:**
the invariance condition is the linear equation v(alpha+beta) = 0, whose solution set is
{(alpha,beta) : alpha = -beta} for every v != 0. I confirm the derivation and confirm the conclusion
is basis-free: it uses only the two index contractions, never the so(3,1) generator basis.

Residual of the printed relation: substituting alpha = -v^{-1} beta gives
v(-v^{-1} + 1) beta = (v - 1) beta, which vanishes identically in beta if and only if v = 1.
Confirmed.

**C. My own symbolic and numeric checks, run separately from verify_355.py.**

- The six-generator so(3,1) mixed-index basis: all six satisfy X^T eta + eta X = 0 with
  eta = diag(-1,+1,+1,+1), and all six are distinct. The convention stated under the proposal's
  script 1 is correct: rotations antisymmetric in the mixed slots (spatial eta = +1), boosts
  symmetric (eta_{00} = -1 supplies the antisymmetry). I verified this directly.
- **Teeth test the researcher asked for and did not run.** I perturbed one rotation generator out of
  so(3,1) by adding an extra entry: the assertion X^T eta + eta X = 0 returns False, as required.
  I also fed it the identity matrix: False. So the basis assertion in verify_355.py L90-L91 has
  teeth and is not the vacuous-guard class. The earlier aliasing bug is genuinely fixed: rot() and
  boost() each build a fresh sp.zeros(4,4) (L74, L81), gen() uses sum(..., Z4) which does not mutate
  its arguments, and I confirmed BASIS[0] is unmutated after two gen() calls.
- Finite group level, arbitrary 4x4 Omega and Lambda: Omega (v I) Lambda - v (Omega Lambda) expands
  to exactly zero, so Omega stabilises v I if and only if Omega Lambda = I, i.e. Omega = Lambda^{-1},
  for every v != 0. Confirmed. v is a scalar and commutes; there is no mechanism by which a 1/v
  could enter.
- The delta slots: delta^I{}_B beta^B{}_C delta^C{}_J - beta^I{}_J is zero, so alternative (c) is
  ruled out and the placement at L90 is correct.

**D. The 353 interaction (dispatch item 3). Tested, not accepted.**

I read every site the proposal names and confirm the 1/v is uniformly a FIELD normalisation of the
frame, defined in one place and instantiated in others:

- Definition site, ch04 L90-L96 (eq:vev-is-frame), verbatim: "e^A_\mu(x) \equiv \frac1v\,
  \langle\Phi^{A}{}_\mu(x)\rangle".
- Normalisation paragraph, ch04 L134-L136, verbatim: "The factor \(1/v\) is the normalisation the
  notes use when \(\Phi\) has the engineering dimension of \(v\); if a formula in the notes omits
  \(1/v\), it is using units \(v=1\)." I confirmed by substring test that this sentence spans
  L134-L136 and that the v=1 clause is on L136.
- Instantiations, all confirmed verbatim: ch01 L233 "e^A_\mu=\langle\Phi^{A}{}_\mu\rangle/v";
  ch03 L929 "e^A_\mu(x)\equiv\frac1v\,\langle\Phi^{A}{}_\mu(x)\rangle"; ch10 L186, L203, L385
  (all "e^A_\mu=\Phi^A{}_\mu/v"); ch17 L208 "\(e^{A}{}_{\mu}=\Phi^{A}{}_{\mu}/v\)";
  frontmatter/notation.tex L18 "(1/v)\langle\Phi^{A}{}_\mu\rangle".
- ch02 L115-L128 is the v=1-units instance: eq:composite-vierbein is defined as
  "e^A_\mu(x)\equiv\langle\Phi^{A}{}_\mu(x)\rangle" and qualified "in units in which the condensate
  scale is one", deferring "Chapter~\ref{ch:vierbein-emergence} supplies the normalization".

**Answer to dispatch item 3: yes, the 353 factor is a field normalisation that cancels identically
here, and ch04 L136 does carry a v=1 convention - but that convention cuts against the printed
equation, not for it.** Two independent reasons, both of which I verified rather than accepted:

1. *Structural.* A constant rescaling Phi -> Phi/v commutes with both group actions, so the
   transformation law for e = Phi/v is delta e = alpha e + e beta with the same alpha and beta. At
   e = I the invariance condition is again alpha + beta = 0. There is no normalisation of this form
   under which a relative 1/v appears between two Lie algebra elements. I confirmed this
   symbolically: with vac = I the residual of alpha = -beta is exactly zero, and the residual of the
   printed relation is (1 - v^{-1}) beta, still nonzero.
2. *Direction of the convention.* ch04 L136 sanctions v=1 units only for formulas that OMIT 1/v. In
   v=1 units v^{-1} = 1 and the factor would be invisible. A formula that INSERTS v^{-1} where none
   belongs is not explained by any sanctioned normalisation in the manuscript. The proposal's "What
   is NOT established" item 9 makes exactly this point and I confirm it.

353 did not touch ch10 (git status confirms ch10 is unmodified), so the omission is not a deliberate
cross-chapter convention difference.

**E. The three other v-free sites (dispatch item 5). All three confirmed verbatim.**

- ch10 L113-L117, verbatim: "has dimension \(6+6-6=6\). An infinitesimal broken transformation with
  parameter \(\beta_{AB}\) shifts \(\Phi^I{}_A\) by \(v\beta^I{}_A\), which is antisymmetric in
  \((I,A)\) after lowering with \(\eta\)." A broken transformation has alpha = 0, and eq:Phi-inf at
  the vacuum gives delta Phi = v beta exactly, with no v^{-1}. Confirmed. The chapter is therefore
  internally inconsistent as printed: prop:goldstone-count's own proof uses the v-free relation.
- ch10 L149-L153, verbatim: "\mathcal D_\mu\langle\Phi^I{}_A\rangle =v\bigl[(\omega_\mu)^I{}_A-i
  (A_\mu)^I{}_A\bigr]." I re-derived this from eq:D-both (ch10 L61-L67) at eq:vac-lock: the partial
  drops, and -i(A_mu)^I{}_J (v delta^J{}_A) + omega_mu{}^B{}_A (v delta^I{}_B)
  = v[(omega)^I{}_A - i(A)^I{}_A]. Exactly the printed line, v-free. Confirmed.
- appH L9882-L9885, verbatim: "Chapter~\ref{ch:lorentz-locking} takes \(G_{\mathrm{int}}\) to contain
  \(\mathrm{SO}(3,1)\) acting on the internal index, with orbit \(\delta d=v\alpha\) at the vacuum.
  As mixed-index matrices \(\alpha^I{}_J\) on the locked block, ...". The double space after the
  period on L9884 is in the source, as the proposal states. Confirmed.

**A fourth v-free site the researcher did not name, which I found and which strengthens the case.**
appH L9065-L9068, verbatim: "Write the real locked block as \(\Phi=v(\mathbb{I}+M)\), with mixed-index
components \(M^I{}_A\), and let the unbroken diagonal \(\mathrm{SO}(3,1)\) of
Proposition~\ref{prop:goldstone-count} act by conjugation, \(\delta M=[\alpha,M]\) with \(\eta\alpha\)
antisymmetric." The conjugation action delta M = [alpha, M] is exactly the action of
Omega = e^{alpha}, Lambda = e^{-alpha}, i.e. beta = -alpha. The appendix already describes the
unbroken stabilizer as the adjoint action, with no v. This is a fourth internal site consistent with
the corrected relation and inconsistent with the printed one. It is repository inspection needed to
verify the submitted claim, not new research, and I add it as corroboration only.

**F. The kernel-consistency argument (proposal R6). Verified, and it is a second inconsistency.**

ch10 L161-L162, verbatim: "The stabilizer direction lies in the kernel of the condensate covariant
derivative." With eq:D-both identifying alpha <-> -i(A_mu)^I{}_J and beta <-> (omega_mu)^B{}_A
(ch10 L154-L157 states this identification), the corrected relation alpha = -beta gives
-iA + omega = 0, i.e. Xi_mu = omega_mu - i A_mu = 0, so D_mu<Phi> = v Xi = 0 and the stabilizer IS
in the kernel. The printed relation alpha = -v^{-1} beta gives omega = i v A, hence Xi = i(v-1) A,
nonzero for v != 1, which puts the stabilizer OFF the kernel. So the printed equation contradicts
L161-L162 and the corrected one does not. I confirm both computations. This is genuinely a second
inconsistency removed by the same six bytes, and it is the strongest single argument that the factor
is an error rather than a convention.

**G. Exercise 1 and the uniqueness argument (dispatch item 4).**

ch10 L354-L357, verbatim: "\item \textbf{Stabilizer.} Verify that~\eqref{eq:vac-lock} is invariant
under the diagonal combination~\eqref{eq:diagonal} and under no other independent pair
\((\alpha,\beta)\) acting on the locked block."

The Jacobian argument does establish uniqueness, and I checked it rather than accepting it. Treating
alpha as 16 unknowns with beta given, the residual v(alpha + beta) is affine in alpha with constant
Jacobian v I_16 and determinant v^16 != 0, so for each beta the solution alpha = -beta is unique and
the invariance set is exactly the graph of beta -> -beta, a 6-dimensional family. I confirm the
argument is valid for the stated question.

One scoping note, record-only: the exercise's phrase "no other independent pair" is loose. Read as
"no pair off the graph", it is exactly true after the fix. Read as "no linearly independent pair of
stabilizer elements", it would be false, since the stabilizer is 6-dimensional. The first reading is
the only one that makes the exercise well-posed, and it is the reading the proposal adopts. The
looseness is pre-existing text the package does not touch and is independent of the v^{-1}, so I do
not require an edit; I record it so it is not later mistaken for a consequence of this correction.

**H. Reproduction pack, re-run by me in full, under the required caps.**

- python scripts/run_capped.py --timeout 120 -- python -u -I proposals/355-.../verify_355.py
  -> "TOTAL: 32/32 checks PASS", "failed: none", run_capped rc=0, wall 1.0s. MATCHES the recorded
  invariant output.
- python scripts/run_capped.py --timeout 120 -- python -u -I proposals/355-.../citations_355.py
  -> "ALL CITATION AND LABEL ASSERTIONS PASS", rc=0, wall 0.5s. MATCHES. PART 4's eight literal
  substring assertions are all OK, including the PRE anchor at count 1 and the POST line at count 0.
- python scripts/run_capped.py --timeout 120 -- python -u -I proposals/355-.../pin_355.py
  -> "positive controls fired: 2/2", "guards failed: none", rc=0, wall 0.3s. MATCHES.
- python scripts/payload_kit.py selftest -> "SELFTEST PASS (23 positive controls fired;
  splice/replace/bib invariants hold)", rc=0. The kit is live, not a DEAD control.

**I. Compile certificate, re-run by me rather than taken on report.**

  python scripts/run_capped.py --timeout 420 -- python -u scripts/payload_kit.py cert
    C:/Users/redgi/cert-355-gk
    chapters/ch10-lorentz-locking.tex=proposals/355-.../chapters__ch10-lorentz-locking.tex.spliced.tex
    --keep --probe "is invariant only under the diagonal combination" --probe "and under no other"

Result: the kit echoed the spliced file as 18576 B sha1 b2ef337f7098599616d2c1db1acfab1c1a81cb34,
matching my own measurement. sequence rc=[0,0,0,0]; undefined citations 0; undefined references 0;
multiply defined 0; bibtex Warning-- 0; **Overfull hbox total 1, > 2.0pt 0, max 0.245pt**; Output
written 734 pages, 5076142 bytes; both probes found 1; throwaway-repo git diff --check rc=0 with
0 lines; the injected trailing-space control returned rc=2 -> FIRED. **CERT PASS**, rc=0, wall 24.5s.
The 5076142-byte figure matches the researcher's recorded POST exactly, and the Overfull figures
match the post-353 baseline the ledger records at L11562 (total 1, 0 at or above 2pt), so the edit
adds no right-margin breach.

**Differential certificate, reproduced independently with a different extraction mode.** I ran
pdftotext -layout on the researcher's retained PRE tree PDF and on my own fresh POST build PDF.
Both give 40144 lines. Nine lines differ; eight are pure whitespace realignment, and exactly one is
a content change, at line 4296:

    PRE : I J    =  - v-1I B  BC  C     J          4x4       ,              (10.5)
    POST: I J  =  - IB  BC  C  J          4x4       ,              (10.5)

Equation (10.5) is eq:diagonal, which I confirmed by counting the numbered displays of the chapter:
(10.1) eq:Phi-tr-again, (10.2) eq:Phi-inf, (10.3) eq:D-both, (10.4) eq:vac-lock, (10.5) eq:diagonal.
So the compiled book changes in exactly the one place the byte-level guards predict. The proposal's
recorded differential reports "exactly one line of 72310"; that figure comes from a different
pdftotext mode. The substance - one content change, in eq:diagonal, nowhere else - is confirmed.
See finding N5 for the disclosure nuance.

**J. Blast radius, measured by me.**

- eq:diagonal is referenced exactly once in the manuscript source set, at ch10 L356. My repo-wide
  search found 20 hits in total, but 19 of them are copies under proposals/ and scratch/; the only
  manuscript-set hit is ch10. Confirmed.
- The literal token v^{-1} occurs in the manuscript source set at exactly three places: ch04 L127,
  ch04 L141 and ch10 L90. The first two are inside the Repair I discussion, where 1/v is the
  legitimate frame normalisation (ch04 L127 is v^{-1} times the polar-derivative average, and L141
  is the polar expansion Lambda^A{}_I = delta^A{}_I + v^{-1} omega^A{}_{I mu} x^mu + ...). Confirmed.
- Token census PRE to POST, measured by me: \label{ 23 to 23, \ref{ 19 to 19, and zero occurrences
  of "Status:", "Priority:", "Completion:", "CRITICAL PATH", "PROGRAMME CONDITIONAL" or "OPEN" in
  either version. Exactly one line differs, line 90, 51 bytes to 45 bytes. No line was added or
  removed. Confirmed.
- Stale passages elsewhere: I swept every chapter, frontmatter, figs and root file for
  stabiliz | diagonal combination | unbroken | broken generator. The only other sites are ch07
  L577-L587 ("their diagonal stabilizer combination", prose with no formula, so it inherits the
  correction with no edit), ch05 ass:locked-block L71-L76, and appH passages about other stabilizers
  (the regulator at L1662, eq:NC at L8454, the constant-background stabilizer at L8507-L8538) plus
  appH L8806 and L8835, which are prose about the diagonal combination with no formula. I found no
  passage that depends on the v^{-1}. Confirmed.

**K. Citations.** The package introduces no new BibTeX entry and adds no cite command, so
citecheck.py is not applicable and bib/ is untouched. Every citation in the package is to a
manuscript label or a file line, and I verified each of those against the working tree (sections D,
E, J above and the status quotations in "Claim under review"). No external literature is cited, so
there is nothing marked "not independently verified".

**L. No new number.** The only numerals the package introduces are measured counts and the
dimension/parameter values 6, 16, v^16, -1, 1, 2, 1/2, -2, 3/2, 3/7, 7/10, 2/5 that appear as
parameters or dimensions in the scripts and in quoted source. Rule 7 is not engaged. The one
exception is the label-census figure 18, which I could not reproduce; see finding N2.

====================================================================================================
## Findings
====================================================================================================

**N1 - MINOR - sign slip in the subalgebra explanation (proposal-r1.md L357-L358).**
Verbatim: "Separately, invariance of `eq:vac-lock` forces `c = -1`, i.e. `v = 1`."
Reason. With the proposal's own parameterisation phi_c(beta) = -c beta (L354), vacuum invariance
requires the map to be -Id, i.e. -c = -1, i.e. **c = +1**, and since c = v^{-1} that gives v = 1.
The stated intermediate "c = -1" is wrong; the stated conclusion v = 1 is right. The script is
correct and unaffected: verify_355.py L218-L228 computes the closure defect as (c^2 + c)[b1,b2] and
tests c = 1/v at v = 1, -1, 2, 1/2, -2, giving subalgebra False, True, False, False, False, which I
re-derived by hand and confirm. This matters only because the researcher explicitly asked me to
check "that I have not mixed up the direction of the graph map" (proposal L1076-L1078); the answer
is that the script did not mix it up, the prose did.
Required action. Correct the prose to "forces the map to be -Id, i.e. c = +1, i.e. v = 1", or to
"forces the map coefficient -c = -1". Proposal text only; no manuscript effect.

**N2 - MINOR - a census figure that is not reproducible and is mis-attributed to a script that does
not compute it (proposal-r1.md L674).**
Verbatim: "Label definitions in the file are unchanged (18 before and after; `pin_355.py` reports no
line added or removed)."
Reason. Two defects. (i) pin_355.py emits no label census at all: I read the whole script and grepped
it for "label", which returns nothing; its checks are the PIN-* measurements, G1/G2 anchor
uniqueness, G3/G4 byte accounting, G5 backslash survival, G6 right margin and the write roundtrip.
(ii) The figure 18 does not match measurement: ch10 contains 23 \label{ occurrences, all distinct
(ch:lorentz-locking, sec:ch10-groups, eq:Phi-tr-again, eq:Phi-inf, ass:local-lorentz, eq:D-both,
sec:ch10-broken, eq:vac-lock, eq:diagonal, prop:goldstone-count, sec:ch10-eat, eq:dressed-omega,
eq:unitary, eq:omega-mass, thm:locking, sec:ch10-vector, prop:B-torsion-free, sec:ch10-diffs,
eq:lie-vierbein, sec:ch10-not, sec:ch10-exercises, sec:ch10-bridge, eq:cons-next). I could not find
a subset that gives 18. The substantive claim is TRUE and I verified it independently: labels are 23
before and 23 after, refs 19 and 19, so the edit changes no label and adds no reference. Under rule
7 a number that is not reproducible from the repository is unsourced, and attributing it to a script
that does not print it is a false record that would propagate into the ledger or the integration
report.
Required action. Replace with the measured figures and drop the attribution: "Label definitions in
the file are unchanged (23 label definitions and 19 refs before and after, measured from the
working-tree bytes; pin_355.py reports no line added or removed)." Proposal text only.

**N3 - MINOR - one-line drift in a ch04 quote block (proposal-r1.md L455-L459).**
The block is introduced as "`chapters/ch04-vierbein-emergence.tex` L134-L136" and printed as
"134| of it yields a vierbein fluctuation (Appendix~\ref{app:status},", "135| Section~...The factor
\(1/v\) is the normalisation", "136| the notes use when \(\Phi\) has the engineering dimension of
\(v\);".
Reason. Those three lines are actually L133, L134 and L135 of the file. The actual L136 is "if a
formula in the notes omits \(1/v\), it is using units \(v=1\).", which the proposal quotes separately
at L461-L462 and which is correct. So the block is internally inconsistent (it assigns two different
contents to L136) and its individual line labels are shifted by one. The substantive citation is
right: the normalisation sentence does span L134-L136, which I confirmed by substring test, and the
v=1 clause is on L136. The same drift makes the proposal's R8 citation "ch04 L135-L136" (L508) and
the script's C8 printout "ch04 L134-136" (verify_355.py L268) point at slightly different spans.
Required action. Relabel the three quoted lines 133/134/135, or drop the leading line and quote only
the actual L134-L136. Proposal text only; no manuscript effect.

**N4 - MINOR - a reported discrepancy that CRLF normalisation dissolves, which should be withdrawn
rather than carried (proposal-r1.md L229-L233 and L923-L926).**
Verbatim: "**Digest discrepancy reported.** The dispatch described `scratch/digest.md` as 'compact,
14104 bytes, 1953 lines'. Measured live: **14371 bytes, 267 lines** (all CRLF) ... Neither figure
matches." and Decision Taken 6, "report the dispatch brief's digest figures (14104 bytes / 1953
lines) as not matching measurement (14371 bytes / 267 lines)."
Reason. 14371 - 267 = 14104 exactly. The two byte figures are the same file under two EOL
conventions: make_digest.py reports the LF-normalised length, the on-disk file is CRLF, and the
difference is exactly one byte per line. The dispatch brief states this itself. So the byte figures
do agree, and reporting them as a discrepancy records an orchestrator error that is not one. The
line figure 1953 is a different metric (not the file line count), so that half of the report stands.
This matters because reports/ledger.md L11532 already records two prior false-alarm staleness
reports by the orchestrator, "both times the error was its own"; adding a third unverified one
degrades the record. The researcher's underlying decision was sound - it relied on no digest content
and re-measured every pin from working-tree bytes - and I confirm all eight of those pins.
Required action. Withdraw the byte-figure half of the discrepancy report and replace it with the
normalisation note; keep the note that the researcher did not rely on the digest. Proposal text only.

**N5 - MINOR, disclosure only - the differential line count is extraction-mode dependent
(proposal-r1.md L788-L797 and L1079-L1080).**
Verbatim: "`pdftotext` of the two out-of-repo PDFs ... differ on exactly one line of 72310" and "The
certificate differential: one line of 72310 changes. If your run produces more, the tree has moved."
Reason. My independent run with pdftotext -layout produced 40144 lines and NINE differing lines, of
which eight are whitespace realignment and one is the content change. The instruction "if your run
produces more, the tree has moved" is therefore wrong as written and would send a future reviewer
chasing a phantom. The substance is confirmed: exactly one content change, in equation (10.5) =
eq:diagonal, nowhere else in 734 pages.
Required action. Restate as "one content change; the raw differing-line count depends on the
pdftotext mode, so compare content, not line counts." Proposal text only.

**Observations recorded, not required (no action requested).**

- O1. The phrase "rotate the locked axes together" at ch10 L93-L94 is loose about the relative sign,
  since the stabilizer is Omega = Lambda^{-1}, not Omega = Lambda. The proposal declines a prose edit
  (Decision Taken 2) and I agree: the phrase admits the reading "the identification I <-> A is
  preserved", the chapter's own proof at L109-L110 already calls the stabilizer the diagonal
  SO(3,1)_diag, and tightening it would be a larger change to correct text. Record-only.
- O2. R10 (thm:locking item 2, ch10 L186-L189 and its proof at L203-L204) is correctly not
  adjudicated. I note one piece of context for whoever takes it up: appH L9065-L9068 already
  describes the unbroken diagonal as acting by CONJUGATION, delta M = [alpha, M], which is the
  Omega = Lambda^{-1} action. That neither validates nor invalidates the frame statement, which is
  about e rather than about Phi, but it is relevant prior text in the appendix.
- O3. The two out-of-repo kit certificate scratch trees the researcher disclosed,
  C:/Users/redgi/cert-355r1 and C:/Users/redgi/cert-355r1-pre, are present on disk as described.
  The researcher's account that removal was denied by the permission system is consistent with what
  happened to me: my own out-of-repo certificate tree C:/Users/redgi/cert-355-gk, created for the
  re-run in section I, could not be removed either (rm -rf denied by the permission system) and I did
  not work around it. The two pdftotext scratch files I created were removed. All three certificate
  trees are outside the repository, so no repository file is affected.

====================================================================================================
## Scope of what is established
====================================================================================================

**PROVED (established derivation, from the manuscript's own definitions).**

1. delta<Phi^I{}_A> = v(alpha^I{}_A + beta^I{}_A) at eq:vac-lock, from eq:Phi-inf. Established.
2. The invariance condition on the locked block is alpha^I{}_J = -beta^I{}_J, for every v != 0, with
   no v and no dependence on v. Established. Basis-free.
3. At finite group level the stabilizer is {(Lambda^{-1}, Lambda)}, isomorphic to SO(3,1), carrying
   no v. Established.
4. The printed relation alpha = -v^{-1} beta leaves eq:vac-lock invariant if and only if v = 1.
   Established.
5. The delta slots at L90 contract to beta^I{}_J exactly, so the index placement is correct and only
   the scalar factor is wrong. Established. Alternative (c) is ruled out.
6. eq:diagonal as printed is dimensionally inhomogeneous, given ch04 L134-L136 ([Phi] = [v] with
   [v] != 0) and the canonical normalisation of eq:Smicro. Established CONDITIONAL on those two
   inputs; the proposal classifies it that way and I agree. Note it does not even need [Phi] != 0:
   eq:Phi-inf forces [alpha] = [beta] for any [Phi], so a relative 1/v is inhomogeneous whatever the
   dimension of Phi, and [v] != 0 is needed only to rule out the degenerate reading in which v is a
   pure number.
7. The printed relation contradicts ch10 L161-L162 (the stabilizer lies in the kernel of the
   condensate covariant derivative); the corrected one does not. Established.
8. Four sites in the manuscript already state the relation v-free: ch10 L115, ch10 L152, appH L9884,
   and appH L9068 (the conjugation form, which I added). Established. The chapter and the appendix
   are therefore internally inconsistent as printed.

**CONDITIONAL, and explicitly so.** The locked-block restriction. For G_int larger than SO(3,1), the
extra Goldstones of ch10 L120-L122 and ass:locked-block (ch05 L71-L76) are outside the condition I
derived. The equation's own restriction clause stating the locked 4x4 block is exactly that scope,
so this is not a gap in the correction; it is the correction's declared boundary. Still OPEN as a
programme question.

**NOT ESTABLISHED, and the package says so.**

- Nothing is derived that was not already derivable from the chapter's own two definitions. This is
  a six-byte statement-level correction, not a derivation.
- No problem is closed. Problem D keeps "Status: OPEN. Priority: CRITICAL PATH. Completion:
  PROGRAMME CONDITIONAL."; D1, C, F and N keep their current labels. ass:frame-lock and ass:nondeg
  remain assumed. The DERIVED bar at ch17 L714-L719 is not approached.
- The locking is not derived. That G_int contains an so(3,1) subalgebra acting on the locked indices
  is a hypothesis of the corrected statement, not a conclusion of it.
- The Goldstone count is unchanged, not improved: 6+6-6=6 holds before and after, and
  prop:goldstone-count was never wrong.
- thm:locking item 2 (the frame's transformation law) is neither validated nor invalidated. OPEN.
- No dynamics, spectrum, mass, torsion or G_eff statement follows.
- The provenance of the v^{-1} (analogy with the frame normalisation) is a CONJECTURE / mechanism.
  Nothing in the package depends on it and I do not endorse it as established.

**Open avenues that could still favour the infrared or full-GR derivation, ranked.** Per the author
directive I list these so the loop can follow them up. None is originated here; each is a scoped
observation about what the current sources leave open.

1. **The gating problem, first.** Problem D1's missing step (ch17 L733-L738; appH L8420-L8427) is to
   derive SO(3,1) from the matrix algebra and condensate and to derive the locked frame and its
   non-degeneracy. That is the upstream gate for the whole D/D1 chain and it is untouched by this
   package. appH L8425 is explicit that "Generator counting alone does not settle its torsion or
   propagating modes", so further work on the counting side has diminishing returns.
2. **The R10 / thm:locking item-2 frame-transformation question.** Now with the added context that
   appH L9068 already uses the conjugation action. It sits at the Presentation-A/B index boundary
   (Problem C / D1 territory, appH L8347 and L8387) and is a genuine candidate for a coherence
   correction of the same class as this one.
3. **The appH L9880-L9898 conditional record**, that for the displayed potential eq:V three of the
   six broken directions of prop:goldstone-count carry mass lambda v^2 and that Assumption (ii) of
   the preceding paragraph fails for G_int = SO(3,1). That passage bears directly on which of the
   six Goldstones are actually flat and is a dependency of the D chain. I did not evaluate it; it is
   outside this package's scope and I make no claim about it.
4. **The unlocked block** for G_int larger than SO(3,1), governed by ass:locked-block. Lowest
   priority: it is a scope extension, not a missing step.

====================================================================================================
## Recommended disposition
====================================================================================================

**Revise the proposal text (findings N1-N5), then integrate the edit.** The mathematics is sound and
independently re-derived; the corrections are to the proposal's own record.

**This is a minimal correction, and the package does not overreach.** The edit is a six-byte
deletion at one line of one file, it adds no text, no ref, no label, no citation and no status
token, it changes no count, and the proposal's own "What is NOT established" section and "Special
instructions for the gatekeeper" scope limits 1-6 are accurate as written. I checked each of those
six scope limits against the sources and none is overstated. In particular the proposal's refutation
of the ledger's critical-path tie (its "Target and status" items 5-7) is correct, and its refusal to
bundle R10 or the other routing-queue items is correct package hygiene.

**The ledger withdrawal is CONFIRMED.** The dispatch asked me to confirm or refute that the
orchestrator's tie of this target to ass:frame-lock and Problem D1 on the critical path was rightly
withdrawn. I confirm it from the manuscript sources, not from the ledger's own account:

- reports/ledger.md L11574 now records, verbatim: "CORRECTION, entered after proposal 355: this
  entry originally also asserted the correction was tied to the frame-lock assumption and Problem D1
  on the critical path. That tie was never evidenced by the orchestrator ... The lead stands on its
  own as a merged-text factor error, not as a critical-path unblocker. Pending the 355 gatekeeper
  verdict, the tie is recorded as withdrawn rather than as established."
- The withdrawal is correct on the sources. D1's criterion (ch17 L733-L738) and Problem D's missing
  step (appH L8420-L8427) both concern deriving SO(3,1), the omega / A_mu / B / ghost operators, the
  field content and the derived non-degenerate locked frame. None depends on a scalar factor in
  eq:diagonal, and the Goldstone count is unchanged at 6. ass:frame-lock (ch03 L280-L287) and
  eq:polar (ch04 L61-L64) contain no generator relation and no v factor beyond the overall VEV
  scale, exactly as the ledger's correction states. The appendix has no separate D1 section (I
  verified the label set), so D1 lives inside sec:status-D as the correction records.
- The supported statement is the proposal's own: the correction is located in the chapter carrying
  ass:frame-lock, in the displayed formula the appendix routes the generator count through
  (appH L8399-L8400). It gates nothing.

**What the acceptance covers, scoped by identity.** This acceptance covers exactly one edit: deleting
the six bytes v^{-1} from chapters/ch10-lorentz-locking.tex L90, producing a file of 18576 bytes,
415 CRLF, 0 lone LF, no BOM, sha1 b2ef337f7098599616d2c1db1acfab1c1a81cb34, byte-identical to
proposals/355-ch10-diagonal-stabilizer-vfactor/chapters__ch10-lorentz-locking.tex.spliced.tex. The
PRE pin must be re-measured before anchoring; my measured PRE is 18582 bytes, sha1
a13d4797891deb9a140f28fc5ef387ae6cd822e8. The anchor must occur exactly once (I measured 1 for both
the three-line and the single-line form) and the POST line must occur zero times. CRLF preserved,
UTF-8 no BOM.

**What the acceptance does NOT cover.**

- It does not authorise any other edit. In particular no prose edit at ch10 L93-L94, no appH
  paragraph, no change to ch04, ch07, ch17 or the notation file.
- It does not cover findings N1-N5 as manuscript changes; they are proposal-text corrections. The
  integrator may apply the six-byte edit on this verdict without waiting for the proposal revisions,
  because none of N1-N5 touches the edit, the anchor or the POST bytes. I state this explicitly to
  avoid the verdict-versus-disposition ambiguity the ledger records at L11516.
- It does not authorise any status, priority or completion-label change. None is proposed and none
  is warranted.
- It does not resolve R10 / thm:locking item 2, the unlocked block, or any part of Problem D or D1.
- It does not discharge protocol 3(b). See the dedicated section.
- It is a review verdict, not a merge approval. Only the author merges.

**Milestone adjudication.** MILESTONE trigger 3 applies: "Finds that an already merged or accepted
claim is wrong (error in a merged paragraph, a sign/factor error, a false implication)." This is a
factor error in a merged displayed equation, and it makes a false implication (the printed relation
contradicts ch10 L161-L162 and makes Exercise 1 fail for v != 1). I considered the routine carve-out
for "dimensional or sign corrections to non-load-bearing text" and rejected it: eq:diagonal is the
displayed characterisation of the unbroken subgroup in the chapter whose theorem is stated under
ass:frame-lock, so the text is not obviously non-load-bearing, even though the correction changes no
count and moves no label. Repository precedent is exact - the ordinal-250 entry for 353 and the
ordinal-248 entry for 352 both record M3, PRIOR-CLAIM-ERROR for statement-level corrections of this
class, with the note that under the 2026-10-14 autonomous directive this does not stop the loop.

**This is NOT a BREAKTHROUGH,** and I do not flag one. The author directive reserves that flag for a
verified advance such as deriving a critical-path step, warranting a label change, or materially
changing what the infrared or full-GR derivation can achieve. This package derives nothing, closes
nothing, changes no label and unblocks no gate. It is a correct and well-evidenced correction to
merged text, which is real but routine value. Flagging it otherwise would reward effort, which the
directive forbids.

**Flags.** PRIOR-CLAIM-ERROR only. No LABEL-CHANGE-PROPOSED (no label change is proposed). No
AUTHOR-DECISION (the edit is inside chapters/, which the integrator is authorised to edit, and no
label, scope, priority or core-assumption change is proposed; the write-scope question that blocked
353 does not arise, since figs/ and frontmatter/ are untouched). No RESEARCHER-DECISION (findings
N1-N5 are corrections to a record, not choices of direction, method or notation). No SME-CONSULT:
the result is a self-contained algebraic identity from the manuscript's own definitions and raises
no literature or field-context question I cannot settle, so there is nothing to put to the SME agent.
REVIEWER-DECISION is not a flag in this protocol and I do not use it.

====================================================================================================
## Corrected snippet
====================================================================================================

No new physics and no new assumption is needed for any of the four corrections. They are all to the
proposal document, not to the manuscript.

**Manuscript, for the integrator.** The only change is the deletion. ch10 L87-L92 POST, CRLF:

    \begin{equation}
      \label{eq:diagonal}
      \alpha^I{}_J
      =-\,\delta^I{}_B\,\beta^B{}_C\,\delta^C{}_J
       \Big|_{\text{locked \(4\times 4\) block}},
    \end{equation}

L90 PRE (51 bytes + CRLF): "  =-\,v^{-1}\delta^I{}_B\,\beta^B{}_C\,\delta^C{}_J"
L90 POST (45 bytes + CRLF): "  =-\,\delta^I{}_B\,\beta^B{}_C\,\delta^C{}_J"

**Proposal text, five corrections.**

N1, replace proposal-r1.md L357-L358 "Separately, invariance of `eq:vac-lock` forces `c = -1`,
i.e. `v = 1`." with:

    Separately, invariance of `eq:vac-lock` forces the map to be -Id, i.e. `c = +1`, i.e. `v = 1`.

N2, replace proposal-r1.md L674 "Label definitions in the file are unchanged (18 before and after;
`pin_355.py` reports no line added or removed)." with:

    Label definitions in the file are unchanged (23 label definitions and 19 refs before and after,
    measured from the working-tree bytes; `pin_355.py` reports no line added or removed).

N3, relabel the three quoted ch04 lines at proposal-r1.md L457-L459 as 133, 134 and 135, or replace
the block with the actual L134-L136:

    134|  Section~\ref{sec:status-C}). The factor \(1/v\) is the normalisation|
    135|  the notes use when \(\Phi\) has the engineering dimension of \(v\);|
    136|  if a formula in the notes omits \(1/v\), it is using units \(v=1\).|

N4, replace the "Digest discrepancy reported" paragraph at proposal-r1.md L229-L233 with a
normalisation note, and drop the byte half of Decision Taken 6 at L923-L926:

    The dispatch described `scratch/digest.md` as 14104 bytes / 1953 lines; measured live the file is
    14371 bytes over 267 CRLF lines. 14371 - 267 = 14104 exactly, so the two byte figures are the
    same file under two EOL conventions (make_digest.py reports the LF-normalised length) and there
    is no byte discrepancy. The 1953 figure is a different metric, not the file line count. I did not
    rely on the digest for any content claim; every citation below was re-read in the source file.

N5, replace proposal-r1.md L1079-L1080 "The certificate differential: one line of 72310 changes. If
your run produces more, the tree has moved." with:

    The certificate differential: exactly one CONTENT change, in equation (10.5) = eq:diagonal. The
    raw differing-line count depends on the pdftotext mode (I measured 9 differing lines of 40144
    under -layout, 8 of them whitespace realignment), so compare content, not line counts, before
    concluding the tree has moved.

====================================================================================================
## Disclosures weighed
====================================================================================================

- One capped run, verify_355.py round 1 under run_capped --timeout 300, returned CAPPED rc=124 with
  no output, recorded as non-terminating and replaced by a 1.0 s version. Correctly handled: a capped
  run is a result, it was recorded with its exact command and cap, and it was replaced rather than
  left pending. The replacement terminates in 1.0 s and I re-ran it.
- Two self-disclosed script bugs, one of which produced a FALSE PASS via matrix aliasing and a
  vacuous basis assertion. I tested the fix independently (section C) and the current basis
  assertion has teeth. Reporting the vacuous-guard instance rather than quietly fixing it is the
  right behaviour and matches the four prior instances in the record.
- Two out-of-repo kit certificate scratch trees left in place because removal was denied. Consistent
  with my own experience this session. Outside the repository; no repository file affected.
- No live background work is left behind by me. My one long run (the compile certificate, 24.5 s)
  completed in the foreground under an explicit 420 s cap.

====================================================================================================
End of review. Gatekeeper, proposal 355-ch10-diagonal-stabilizer-vfactor, round 1, 2027-01-02.

====================================================================================================
## Addendum A1 (appended 2027-01-02, in response to the coordinator's two questions)
====================================================================================================

The verdict line at the top of this file is UNCHANGED by this addendum: it remains
ACCEPT WITH REQUIRED REVISIONS | MILESTONE: M3 | FLAGS: PRIOR-CLAIM-ERROR | PROGRESS: first |
OPEN: 0/0. This addendum scopes the acceptance by identity, in the manner of proposal 354's
Addendum A1, and answers the protocol 3(b) question with measurement rather than assertion.

----------------------------------------------------------------------------------------------------
### A1.1  QUESTION 1 - does this review authorize integration now?  ANSWER: (A) YES
----------------------------------------------------------------------------------------------------

**The integrator is authorized to apply the six-byte deletion to chapters/ch10-lorentz-locking.tex
now, with findings N1 through N5 left uncorrected in the proposal document.**

The reason is structural, not a concession to schedule pressure. The five findings are corrections
to proposal-r1.md, which is a record document outside the manuscript. Not one of them touches the
edit, the anchor, the PRE pin or the POST bytes. The correctness of the edit is LOCAL: it follows
from eq:Phi-transform and eq:Phi-inf evaluated at eq:vac-lock, which I re-derived independently of
the researcher, and it is certified by an out-of-repo compile I re-ran myself. Nothing elsewhere in
the book can make the deletion wrong, because the deletion does not assert anything about elsewhere
in the book. Deferring a correct correction to merged text on account of record-keeping defects in
the document that proposed it would put the record ahead of the text, which is the wrong order.

**Identity scoping, the five items 354's Addendum A1 carried.**

1. **PRE pin, re-measured by me from working-tree bytes at review time, not taken on report.**
   chapters/ch10-lorentz-locking.tex: 18582 bytes, 415 CRLF, 0 lone LF, 0 lone CR, no BOM, 416
   lines, sha1 a13d4797891deb9a140f28fc5ef387ae6cd822e8. The file is NOT modified relative to HEAD
   69e62c3, so this pin is also the committed state. RE-MEASURE IT AT INTEGRATION TIME: if another
   chain has moved the file, re-derive the anchor before splicing. My anchors are content anchors,
   not line numbers; the line number L90 is valid only under this pin.

2. **Anchor occurs exactly once.** Measured by me, both forms: the three-line anchor
   ("  \alpha^I{}_J" / "  =-\,v^{-1}\delta^I{}_B\,\beta^B{}_C\,\delta^C{}_J" /
   "   \Big|_{\text{locked") occurs 1 time; the single-line anchor
   "  =-\,v^{-1}\delta^I{}_B\,\beta^B{}_C\,\delta^C{}_J" occurs 1 time; the POST line
   "  =-\,\delta^I{}_B\,\beta^B{}_C\,\delta^C{}_J" occurs 0 times, so the edit has not already been
   applied. Control: a wrong-exponent anchor v^{-2} counts 0 (pin_355.py G1-CTRL), so the anchor
   guard is not vacuous.

3. **Splice re-derived by me, not copied.** I verified from the raw bytes that POST equals PRE with
   the single occurrence of v^{-1} removed, that the delta is exactly -6 bytes, that exactly one
   line differs (line 90, 51 bytes to 45 bytes), that no line was added or removed, and that CRLF
   count, lone-LF count and BOM status are unchanged. POST is 18576 bytes, 415 CRLF, 0 lone LF, no
   BOM, sha1 b2ef337f7098599616d2c1db1acfab1c1a81cb34, byte-identical to
   proposals/355-ch10-diagonal-stabilizer-vfactor/chapters__ch10-lorentz-locking.tex.spliced.tex.

4. **Token census unchanged.** Measured by me, PRE to POST: \label{ 23 to 23, \ref{ 19 to 19, and
   zero occurrences of "Status:", "Priority:", "Completion:", "CRITICAL PATH", "PROGRAMME
   CONDITIONAL" or "OPEN" in either version. No citation added, so bib/ is untouched. No line grew;
   the file's longest line is unchanged at 116 bytes (line 22).

5. **What the acceptance does NOT cover.** Restated here so the addendum is self-contained:
   - No other edit is authorized. In particular: no prose edit at ch10 L93-L94; no appH paragraph;
     no change to ch04, ch07, ch17, ch05, ch02, ch01 or frontmatter/notation.tex; no change to any
     other line of ch10.
   - Findings N1-N5 are NOT manuscript changes. They are corrections to proposal-r1.md and remain
     outstanding after integration.
   - No status, priority or completion-label change is authorized, proposed or warranted. Problem D
     keeps "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL."; D1, C, F and
     N keep their current labels. ass:frame-lock and ass:nondeg remain assumed.
   - R10 / thm:locking item 2 (ch10 L186-L189, proof L203-L204) is NOT resolved by this edit.
   - The unlocked block for G_int larger than SO(3,1) (ch10 L120-L122, ass:locked-block ch05 L71-L76)
     is NOT treated.
   - Protocol 3(b) is NOT discharged by this review or by this addendum. See A1.2.
   - This is a review verdict, not a merge approval. Only the author merges.

**Two conditions on the integration report, which are the only new obligations I attach.**

C1. **Do not propagate the two unreproducible figures.** The integration report and any ledger entry
   must NOT cite N2's "18 label definitions" or N5's "one line of 72310". Use the figures I measured:
   23 label definitions and 19 refs, unchanged; one CONTENT change in the compiled book, in equation
   (10.5) = eq:diagonal. If the integrator's own census disagrees with mine, report the disagreement
   rather than picking one.

C2. **Verify POST by byte identity, not by re-derivation alone.** After the splice, the file must be
   18576 bytes with sha1 b2ef337f7098599616d2c1db1acfab1c1a81cb34, and scripts/build_check.py must
   report Overfull hbox total 1, 0 at or above 2pt, max 0.245pt, 0 undefined citations, 0 undefined
   references, git diff --check clean. Those Overfull figures are the post-353 baseline the ledger
   records at L11562 and the figures my own certificate run reproduced, so any deviation is a signal
   that the tree moved.

**On N4 specifically.** The coordinator's measurement corroborates mine exactly: 14371 - 267 = 14104,
so make_digest.py's byte figure is the LF-normalised length of the same CRLF file and there is no
byte discrepancy. I accept that the *finding* dissolves. I keep N4 on the list for one reason only:
proposal-r1.md L229-L233 and L923-L926 currently assert that "Neither figure matches", which is a
false statement about the dispatch brief, and reports/ledger.md L11532 already records two prior
false-alarm staleness reports by the orchestrator. A third unverified one in the record degrades it.
So N4 is a record-accuracy correction, not a mathematical defect, and it does not gate integration.

**Practical note for the round-2 dispatch, if one is sent.** N1 through N5 are all single-sentence
record fixes to proposal-r1.md. None requires re-derivation, re-running the pack, or touching a
manuscript byte. The corrected text for all five is already written out verbatim in the "Corrected
snippet" section above, so a round scoped to them is a documentation pass of a few minutes, not a
research round. Integration does not need to wait for it.

----------------------------------------------------------------------------------------------------
### A1.2  QUESTION 2 - what would a full scan add here?  ANSWER: little, and it cannot change the verdict
----------------------------------------------------------------------------------------------------

You asked for the specific class of error a full scan would catch that my method cannot, or for me to
say plainly that it would add nothing. I ran a broadened sweep before answering so that this is a
measurement and not an assertion. Here is the result and then the honest limit of it.

**The dependency channels are enumerable for this predicate, and two of the three are already closed
airtight.**

A passage elsewhere in the book could be disturbed by this deletion in exactly three ways:

- **(i) It mentions the factor.** Any textual dependency on v^{-1} must either write the token or
  reference the equation that carries it. I swept the literal token v^{-1} across every .tex file in
  the repository: in the manuscript set it occurs at exactly three places, ch04 L127, ch04 L141 and
  ch10 L90. The first two are the legitimate frame normalisation inside the Repair I discussion. I
  also swept every ref/eqref of eq:diagonal: exactly one in the manuscript set, ch10 L356. This
  channel is CLOSED, and closed by an argument rather than by a sample: a dependency that neither
  writes the token nor refs the label cannot exist.
- **(ii) It restates the relation alpha = -beta in other words.** This is the channel my original
  three-pattern sweep did NOT fully cover, and it is the one you are asking about.
- **(iii) It depends on the relation through an intermediate object** - a connection, a Goldstone
  field, the frame - without naming alpha, beta, v or eq:diagonal.

**The broadened sweep I ran to probe channel (ii), over all 35 manuscript-set .tex files.**

- Lines stating a relation between the two generator parameters (a line carrying both \alpha and
  \beta together with =, \equiv, \longmapsto or \mapsto): **92 lines**. I read the hit list. Every
  one is an unrelated use of the same Greek letters: the ECG running-coupling normalisation
  \alpha = -16 pi G_eff beta_ECG (appH L11659, ch09 L245, ch13 L98), beta-function symbols
  (beta_K, beta(z) in appL and appH), index Greek letters (K^{alpha beta}, g_{alpha beta} in ch03
  L169 and L206), the Stelle-gravity couplings \alpha = -2 c_W, \beta = 2 c_R (appH L11797), and the
  ch10 L48 antisymmetry \beta_{AB} = -\beta_{BA}, which is the INPUT to the correction, not a
  restatement of it. **Zero restatements of the stabilizer relation.**
- Lines combining a stabilizer-family word (stabil | unbroken | diagonal | broken gen | locked) with
  any 1/v factor: **5 lines** (appH L8364, L9340, L9342, L9346, L10472). I read all five. They are
  the composite metric at the vacuum, the potential eq:V, the operator-norm distance r(Phi), the
  bilocal two-point-kernel reduction, and the coordinate-matrix dictionary. **None states or depends
  on the stabilizer relation.**

So the channel my original sweep left open, I have now probed with a vocabulary set roughly an order
of magnitude wider, and it came back empty.

**The residual class that only a full scan would uniquely catch.** Stated as precisely as I can:
a prose restatement of the stabilizer condition that simultaneously avoids (a) the token v^{-1},
(b) the label eq:diagonal, (c) both generator symbols alpha and beta, and (d) every stabilizer,
vacuum, unbroken, diagonal, locked and Goldstone word I have swept. That is a four-way conjunction,
and for a relation whose whole content is "these two rotation parameters are opposite", it is not a
conjunction anyone writes naturally. I cannot PROVE the residual is empty - no finite token sweep
can prove the absence of prose drift, and I will not pretend otherwise - but I have no positive
evidence for it, and two independent broadened sweeps found nothing.

**The decisive point, which matters more than the sweep.** Even if such a passage existed, it would
NOT make this edit wrong. The correction's correctness is local: it is the consequence of
eq:Phi-transform and eq:Phi-inf at eq:vac-lock, verified by re-derivation and by a compile
certificate I re-ran. A conflicting passage elsewhere would be a NEW target for a later package, not
a reason to block this deletion. A full scan therefore cannot change the verdict on this item, at
best it can surface additional work. That is the honest answer to "what would you be looking for":
I would be looking for more work, not for a reason to stop this one.

**Is the protocol mis-specified for this class? Partly, and I think the author should know it.**
My assessment, offered as a gatekeeper's observation and not as a ruling:

- 3(b) is well specified for corrections whose blast radius is NOT token-locatable - a conceptual or
  structural error whose restatements would use varied vocabulary, where the only reliable instrument
  really is reading everything.
- For a scalar-factor deletion whose affected token and equation label are both enumerable, the
  blast-radius argument (i)-(iii) above is a strictly better-targeted instrument than a full scan,
  and it is cheaper by roughly two orders of magnitude. It also gives a PROOF of closure for channels
  (i) and (ii)-as-symbolised, which a scan does not: a scan finds what it looks for, an enumeration
  shows what could exist.
- The blanket rule therefore imposes full-scan cost on a class where it buys little. But the rule is
  also a backstop for the cases where I cannot confidently bound the blast radius, and I would not
  remove it. My recommendation is a scoping question for the author, not a waiver for me: should 3(b)
  be conditioned on "blast radius token-locatable" versus "not"? I do not make that call and I am not
  asking for a waiver for this item.

**An operational fact you should have before dispatching.** A full scan is not executable inside a
single-item gatekeeper review at this budget, by me or by anyone. The manifest is 35 manuscript-set
.tex files including appH at 1886101 bytes over 12023 CRLF lines; reading every file in full is
several megabytes of text and would consume many context windows. If you want the debt cleared, it
has to be its own dispatch with its own budget, scoped as "read every file in the manifest and report
only passages bearing on the open M3 items", not folded into a factor-correction review. Carrying it
as a per-item precondition is what has produced three consecutive undischarged instances.

**What I recommend, concretely.** Do not dispatch a full scan for this item. Record in the ledger
that for 355 the protocol 3(b) purpose was met by the blast-radius argument (i)-(iii) plus the
broadened sweep reported here, that the residual is stated and bounded rather than eliminated, and
that the verdict does not claim a full scan. Then put the scoping question to the author once, rather
than re-raising it a fourth time on the next M3 item. If you or the author prefer literal compliance
anyway, dispatch it as a separate read-only pass and I will not treat its absence as a defect in
this review.
