# Proposal 147-a-dictionary-semiclassical-hypothesis, round 2  [STRUCTURAL - author only]

Mode F (reformulation: an extension of a hypothesis class), with a bounded N component (N1). Frontier edge
`A.map.rank4-commutative-bridge`, structural half. This round answers review-r1-pass1.md (ACCEPT WITH
REQUIRED REVISIONS, provisional | M5); see "Response to review" at the end. r1 files are untouched. All r2
artefacts carry `_r2` or `-r2` in their names.

## Result / negative result (what is established; no overclaiming)

1. **N1 (established, bounded to a stated reading).** Hypotheses:
   - (S) the leading-order coordinate operators, their fluctuations and the fields Phi lie in C(M) (x) M_n
     (commutative functions tensored with internal matrices), acting by multiplication;
   - (a) eq:dictionary holds for every field configuration in a class containing phi*delta^I_A;
   - (b) "<->" is read as an equality order by order in Theta.

   Under (S), (a) and (b): [X_mu, phi*1] = 0. With the left action of eq:Dmu-Phi, phi = 1 gives
   Theta_{mu nu} A^nu = 0. General phi then gives Theta_{mu nu} d^nu phi = 0 for all phi, hence Theta = 0.
   **Under this strict reading the dictionary is empty.** Without (a), N1 gives only
   Theta_{mu nu} D^nu Phi = 0 for the one field; that still removes the kinetic transfer but does not force
   Theta = 0. N1 is a theorem about one reading of the printed clause, not about the clause as such. The
   words "to leading order" already admit semiclassical readings.
2. **Three readings of the hypothesis (established by reading; corrected from r1).**
   - **Strict (S):** empty by N1. Leaned on only by ch03 L68-71 ("eigenvalue data of a complete commuting
     subset") and ch06 L128-131 (spectral projections "whose eigenvalues lie in D").
   - **R1, semiclassical with a c-number Theta:** stated explicitly by def:matrix-coords (ch03 L111-114:
     "the notes treat the leading infrared analysis with a \(c\)-number \(\Theta^{\mu\nu}\)"). It is
     consistent with rem:ch3-moyal-check, the ch03 exercise, appH L120 and L1951. Under R1 the appH
     sentences L162 and L174 are correct as written, because the A_{4,12} bivector is noncentral.
   - **R2, semiclassical with Theta not necessarily central:** allowed by the same definition ("In the fully
     dynamical theory it may itself be an operator").

   There is no contradiction to resolve. The structural decision is whether to **extend** the hypothesis
   class from R1 to R2.
3. **Under R2 (conditional on the author adopting it):**
   - The rank-4 A_{4,12} stationary point is in the hypothesis class on Omega, as a formal series in l.
   - In (u, p) = (l zeta, p) the coordinates x_k are l-independent and [u_j, p_j] = i l. So Q is a Weyl
     quantization with hbar = l, pulled back by an l-independent chart, and Theta/l is Lie-Poisson.
     (Re-derived by the gatekeeper and checked on quartic symbols.)
   - The paragraphs 142/143/145 then exhibit the four data listed in ch17 Problem A for the coordinate part
     of eq:dictionary at a nonconstant, noncentral bivector, with the quadratic-symbol requirement as an
     input.
   - This is the same coordinate-background kinematic identity as rem:ch3-moyal-check, at noncentral Theta.
4. **What this does not do.** It supplies no field Phi^I_A, no connection (the appH L1951 left-action
   negative stands), no kinetic sign (a datum since 127), no fluctuations, no selection by the matrix
   integral, no Lorentzian contraction, and no modular Missing step. Problem A stays OPEN and PROGRAMME
   CONDITIONAL.

## Target and status (problem(s), current problem-ledger appendix status/priority, original target, dependencies)

Unchanged from r1:
- Problem A: OPEN; CRITICAL PATH for the matrix-derived label; PROGRAMME CONDITIONAL (appH L16-20; ch17
  L378-394).
- Completion item ch17 L704-706.
- Gating ch17 L671-676: B and F are DERIVED only after A.
- Missing step appH L210-217.

Scope discrepancy, report only: the appH "matrix-to-modular" Missing step versus the ch17 "infrared
dictionary" target.

## Source reading (what was read in full vs skimmed; digest status)

- PRE pins re-hashed live for r2: ch03 sha1 97f4fd9c3ea626606767870ccb8d7a672147d0ac, 38011 B; appH
  d442e4e23f46f55d5ce8159de52dca8545a2fe61, 971672 B. Both are unchanged, and item 148 has not landed.
- r2 reads added beyond r1:
  - review-r1-pass1.md, in full;
  - ch03 L99-115, re-read for the c-number sentence;
  - the 148 payload source `proposals/148-b-h8-relational-edge-sector/payload_src_r1.tex`. I grepped it for
    ass:dictionary and wedge; its wedge sentence has the L743 form.
- Everything else is as in r1. **Not a full scan.** The coordinator directed that the gatekeeper's pass 2
  performs the 3(c) scan on this r2 text. `scan-S1.txt` remains a keyword journal only.

## Core-aspect register delta (aspects examined/changed; file:line; dependents)

`core-aspect-register.md` (r1) holds, with these corrections:
- **Item 1:** the readings are S / R1 / R2, not two. R1 rests on def:matrix-coords L111-114. The flag changes
  from INCONSISTENT READINGS to UNDER-SPECIFIED HYPOTHESIS: R1 is stated and R2 is admitted.
- **Item 3 (def:matrix-coords):** now consumed for both readings. The c-number default and the operator
  allowance are both quoted in E2.
- **Item 14 (ch03 L337-341) and item 12 (ch06 L128-131):** recorded for the author, not edited (F6); see the
  author-only section.
- The 148 wedge sentence is consistent with E2 (A-6).

## Research and reasoning (the derivation or obstruction chain; literature checked vs not verified)

- The N1 proof is as in Result 1, with (S), (a) and (b) now stated. The Bopp escape x + (i/2)Theta d lies
  outside (S), because it is not a multiplication operator.
- The rank-4 argument is as in Result 3.
- **Why extend to R2 rather than stay at R1 (reasoning, not a derivation):**
  - (i) appH L144 (integrated) shows that in finite dimension a scalar commutator must vanish. So every
    finite-N matrix regularization with noncommuting coordinates is noncentral, and R1 contains no
    finite-dimensional configuration at all.
  - (ii) The only on-shell rank-4 background of eq:Smatrix exhibited in the book (142) is noncentral.
  - (iii) def:matrix-coords already admits operator Theta.
  - Cost: R2 makes ass:dictionary assert more (a larger domain). Completion item 1 becomes no easier, so
    there is no closure by scope; the gatekeeper's check 4 concurs.
- **Adversary tests A-3 to A-6:** answers unchanged from r1. A-6 is now checked against the actual 148
  payload: its wedge sentence ("region of the chart of the Poisson limit, which uses Assumption
  ass:dictionary ... uses Assumption ass:emergent-op") is consistent with E2.
- **Literature:** no new citation. Steinacker arXiv:2009.03400 is a lead only and is not independently
  verified here.

## Claim classification (established / conditional / input / conjecture / unresolved)

- **Established:**
  - N1 under (S), (a) and (b);
  - the l-independence of the chart in (l zeta, p) and its consequences (formal l-series, odd commutator
    orders, commutative limit on Omega);
  - that the text admits three readings.
- **Conditional on the R2 extension:** rank-4 membership, coordinate part only, as a formal series on Omega.
- **Input:** the quadratic-symbol requirement (appH L188); the kinetic sign.
- **Unresolved:** Phi, connection, sign, fluctuations, selection, Lorentzian contraction, modular
  identification.
- Symbolic checks are checks, not proofs.

## Structural impact and compatibility ledger (commitments preserved by derivation / conditionally / at risk; downstream stale passages)

The r1 table holds; every row is unchanged. The emergent metric, the primacy of Presentation A, the ch17
criterion, the gating, ass:aux-metric, ass:lorentzian, ass:emergent-op, 061 (conditional on the wording), the
kinetic-sign datum and L1951 are all preserved.

r2 changes:
- **E2 now names the c-number default of def:matrix-coords**, so the extension is visible at the definition
  site and does not override it silently.
- **Under R1 nothing in appH is stale.** E3-E5 are consequential only if the author adopts O1 (R2).
- **Downstream consumers:** ch04 vierbein, ch08, the appH B/F chains and the 148 wedge sentence use the
  assumption's conclusion, not its hypothesis. The pass-2 scan must confirm this.
- **At risk, pre-existing, not edited:**
  - ch06 L128-131;
  - ch03 L337-341 ("from the spectra"), which is spectral wording for the derivation target.
  Both are in the author-only section.

## Proposed changes (exact anchors, fenced latex blocks; what is kept; retirement/redaction list)

Pins:
- PRE: ch03 97f4fd9c..., 38011 B; appH d442e4e2..., 971672 B.
- POST (`mk_payload_147_r2.out`): ch03 f752311831ba5825a58d83c5993e2d9f4460267f, 39817 B; appH
  c1e98a43254dabec1145ac461f60f3934e22dd5b, 973707 B.
- Payloads: `payload-ch03-r2.tex` 1759 B sha1 4b640a96fd67d76cfe4b397e0808f3f6547775ac;
  `payload-appH-r2.tex` 1850 B sha1 1b482ae9983ad9c4613bd9a8f7d41fc929064a38.
- Spliced: `ch03-spliced-r2.tex`, `appH-spliced-r2.tex`.

**E1 (ch03 L347-349, in-line, once-occurring; F5 adopted).** Old:
```latex
  In a condensate phase in which the matrices \(\hat X^\mu\) are,
  to leading order, commutative coordinates \(x^\mu\mathbb{I}\) plus
  fluctuations, there exists a slowly varying field
```
New:
```latex
  In a condensate phase in which the matrices \(\hat X^\mu\) are,
  to leading order in \(\Theta\), quantizations of commutative
  coordinates \(x^\mu\), times \(\mathbb{I}\), plus fluctuations, there
  exists a slowly varying field
```

**E2 (ch03, insert before the once-occurring anchor**
`\begin{remark}[Constant-\(\Theta\) Moyal check (conditional; not closure)]`, preceded by a blank line;
F1, F2 and F4 applied):
```latex
\paragraph{Reading of the condensate hypothesis.}
The commutativity in the hypothesis of Assumption~\ref{ass:dictionary} is
that of the limit \(\Theta\to0\), not that of the leading-order operators.
If the coordinate operators and their fluctuations lie in a commutative
algebra of functions tensored with internal matrices, then every field
\(\phi\,\mathbb{I}\), with \(\phi\) a function, commutes with every
\(\hat X_\mu\). Equation~\eqref{eq:dictionary}, read as an equality order by
order in \(\Theta\) for every field configuration, applied to \(\mathbb{I}\)
and to \(\phi\,\mathbb{I}\) then requires \(\Theta_{\mu\nu}\partial^\nu\phi=0\)
for every \(\phi\), hence \(\Theta=0\), and the dictionary is empty. In the
reading used here, the \(x^\mu\) are commuting functions on a
four-dimensional manifold of one-point values \(\omega(\hat X^\mu)\) of
states \(\omega\), the matrices are their images under a quantization map
\(Q\) with \([Q(f),Q(g)]=\mathrm iQ(\{f,g\}_\Theta)\) to leading order in
\(\Theta\), and \(\Theta\) is the bivector induced by the commutator.
Definition~\ref{def:matrix-coords} treats the leading infrared analysis
with a \(c\)-number \(\Theta^{\mu\nu}\); the hypothesis here also admits a
bivector that is not central, as that definition allows in the dynamical
theory. This manifold is built from matrix data; its identification with a
region of the emergent spacetime is not part of the assumption. The
constant-\(\Theta\) class of Remark~\ref{rem:ch3-moyal-check} and the
noncentral rank-\(4\) stationary point of Appendix~\ref{app:status}, on
\(\Omega\), have this form. Neither supplies the field \(\Phi^I{}_A\), its
connection or the sign of its kinetic term, and neither derives the
assumption.
```

**E3 (appH L162, in-line, once-occurring; F4 optional qualification adopted).** Old:
`The background is not of the commutative form of Assumption~\ref{ass:dictionary}, and fluctuations about it are not treated.`
New:
```latex
In the reading recorded after the statement of Assumption~\ref{ass:dictionary}, on \(\Omega\) the background has the form of its hypothesis, with commutative limit \(\ell\to0\) at fixed \(x\) as a formal series; fluctuations about it, the field \(\Phi^I{}_A\) and its connection are not treated.
```

**E4 (appH L174), unchanged from r1.** Old:
`the trace, fluctuations about the background, or the commutative condensate of Assumption~\ref{ass:dictionary}.`
New: `the trace, fluctuations about the background, or the field \(\Phi^I{}_A\) of Assumption~\ref{ass:dictionary}.`

**E5 (appH L208), unchanged from r1.** Old: `not the commutative condensate of Assumption~\ref{ass:dictionary}.`
New: `not the field \(\Phi^I{}_A\) or the connection of Assumption~\ref{ass:dictionary}.`

**E6 (appH, insert before the once-occurring anchor** `\paragraph{Missing step.}` plus
`An error-controlled identification of the algebraic inclusion generated`; F3 and F4 applied):
```latex
\paragraph{The rank-\(4\) stationary point in the hypothesis class of the dictionary.} In the reading of the hypothesis of Assumption~\ref{ass:dictionary} recorded after its statement, the paragraphs above exhibit, for the coordinate part of Equation~\eqref{eq:dictionary} at a nonconstant and noncentral bivector, the four data listed in Section~\ref{sec:ch17-coeff}, as a coordinate-background kinematic identity of the kind checked at constant \(\Theta\) in Remark~\ref{rem:ch3-moyal-check}. The Hilbert space is \(L^2(\mathbb R^2)\). The quantization map is the map \(Q\) of a Weyl pair, fixed, with the quadratic-symbol requirement as an input, up to the family \(Q_{\alpha,n}\), whose members differ at order \(\ell^3\). The commutative limit is \(\ell\to0\) at fixed \(x\) in \(\Omega\): as functions of \((\ell\zeta,p)\), whose commutator is \(\mathrm i\ell\), the coordinates \(x_k\) do not depend on \(\ell\), so \(Q\) is a Weyl quantization with deformation parameter \(\ell\), pulled back by an \(\ell\)-independent chart, and \(\Theta/\ell\) is the Lie--Poisson bivector of the algebra. The error is zero for the commutator with the coordinates, is at most \(s/r_*\) times the leading term in the Hilbert--Schmidt norm when the bivector is frozen at \(x_*\), and, for the commutator of two symbols, is of order \(\ell^3\) with odd powers of \(\ell\) only, as a formal series. These data concern the coordinate background alone. They do not supply the field \(\Phi^I{}_A\), its connection, the sign of its kinetic term, fluctuations, the selection of the background by the matrix integral, the Lorentzian contraction, or the identification of the Missing step below, and the noncommutativity between time and space of this background is untouched. This paragraph does not derive the dictionary assumption and does not close Problem~A.
```

**Kept:** everything kept in r1, including def:matrix-coords verbatim, ch03 L337-341 and ch06.
**Retired:** the phrase "to leading order, commutative coordinates \(x^\mu\mathbb{I}\)" and the three appH
"commutative form / commutative condensate" clauses (only under O1).

## Verification scripts (paths and what each checked)

- `s147_semiclassical_class_r2.py` (sha1 063df050e2d47320e4d153772f73c53e2ac99272; output `.out`; exit 0).
  - 12/12 checks PASS; 4/4 controls FIRED.
  - F7: control 4 is now a real commutator zero-test. With phi*diag(1,-1), which is non-central in M_2,
    [X_mu, Phi_bad] = [A_mu, Phi_bad] is not identically zero, and the N1 zero-test detects it.
  - Other checks are as in r1. The gatekeeper's independent quartic-symbol run (review check 3) covers the
    single-pair limitation of R4(c).
- `mk_payload_147_r2.py` (sha1 579fe8e6d7b03210ecdd99a8dc6fcbdb0eb31c83; output `.out`; exit 0):
  - PRE pins asserted;
  - escape survival OK for both payloads;
  - `check_payload` CLEAN on E2 and E6, with 44 positive controls FIRED and 0 dead, including the escape
    guards;
  - sentence guards CLEAN on E1 and E3-E5;
  - canonical splices with byte accounting.
- `cert_147_r2.out` (fresh, out of repo):
  - rc [0,0,0,0];
  - 0 undefined citations or references, 0 multiply defined;
  - 0 Overfull hbox; 477 pp;
  - probes 1/1/1/1/1 ("Reading of the condensate hypothesis", "in the hypothesis class of the dictionary",
    "read as an equality order by order", "with the quadratic-symbol requirement as an input",
    "quantizations of commutative");
  - throwaway `git diff --check` clean, with its control FIRED. Result: **CERT PASS**.
  - A first cert run reported CERT FAIL only because I mistyped a probe string ("quantization requirement as
    an input", which is not in the text). It was re-run with correct probes; the output file holds the
    passing run.

## Decisions Taken (routine choices only; core decisions are never taken by you)

- **F5:** adopted ("quantizations of commutative coordinates \(x^\mu\), times \(\mathbb{I}\)").
- **F4:** the optional E3 qualification is adopted.
- **F6:** ch03 L337-341 is recorded for the author, not re-worded. Re-wording the derivation-target
  description is itself a scope edit, and a smaller footprint was preferred.
- E2's closer guard pin was updated to the new line break. This is mechanical.

## Milestone assessment (which MILESTONE.md trigger, especially M5, you believe applies and why)

- **M5:** an extension of the hypothesis class of a load-bearing assumption.
- **Not M2:** I accept the review's reasoning that no route the manuscript keeps open depends on the strict
  reading. r1's "M2 arguably" is withdrawn.
- **Not M3:** under R1 the appH sentences are correct. r1's M3 note is withdrawn.

## Status-label recommendation (expected: none; report only)

None.

## Author decision needed (ALWAYS non-empty for F/N: the structural decision, options, and your reasoned recommendation)

**Exact structural decision:** whether to **extend** the hypothesis class of Assumption ass:dictionary from
semiclassical condensates with a c-number Theta (R1, the default stated in def:matrix-coords ch03 L111-114)
to semiclassical condensates whose state-induced bivector need not be central (R2). The extension uses the
text of E1 (clause rewording) and E2 (reading paragraph). E2 does five things:
- records N1 under its hypotheses;
- puts the coordinates on a manifold of one-point values of states, built from matrix data and not
  identified with emergent spacetime;
- names the c-number default;
- admits a noncentral Theta;
- places the rank-4 point in the class on Omega.

The appH consequences E3-E6 come with the decision.

**Options:**
- **O1 (recommended): adopt R2 (E1-E6).**
  - Gain: the integrated rank-4 data become an in-class instance of the coordinate part of eq:dictionary,
    and the frontier "bridge" edge is replaced by the concrete remaining items.
  - Cost: the assumption asserts more, and completion item 1 is unchanged.
- **O-R1: keep R1 and record it explicitly.**
  - The wording would be E1 with "with a c-number \(\Theta\)" added, and E2 without the noncentral sentences
    and the rank-4 instance. E3-E6 would be dropped. This variant is described here but not drafted or
    certified.
  - The rank-4 data stay out of class, as the current appH text says, and the frontier edge remains an open
    question about a different class.
- **O2:** state the strict reading plus N1 only. Under it the ch03 Moyal remark and exercise, appH L120 and
  L1951 describe an empty setting. Not recommended.
- **O3:** no manuscript change; the readings are recorded in reports only.

**Recommendation: O1.** R1 excludes every finite-dimensional configuration, since a scalar commutator
vanishes in finite dimension (appH L144). The only exhibited on-shell rank-4 background is noncentral, and
def:matrix-coords already admits operator Theta. Spacetime stays emergent under every listed option. An
option making the manifold or a metric on it input geometry is excluded and not offered.

**Recorded for the author (STRUCTURAL - author only; not edited in this package):**
- (i) ch06 L128-131 defines Presentation-A diamond algebras by spectral projections of X^mu "whose
  eigenvalues lie in D". This leans on the strict reading and is not a joint condition for noncommuting X^mu
  (already so at constant Theta).
- (ii) ch03 L337-341 describes the derivation target as constructing "from the spectra of \(\hat X^\mu\), a
  commutative manifold". Under O1 the manifold of the hypothesis is built from one-point values of states;
  under R1 this sentence also predates the construction in E2.
- (iii) The Problem A scope discrepancy (appH Missing step versus ch17 target).

## Remaining open step (what the original target still requires, under old or new core)

Unchanged:
- (a) Phi^I_A and its connection;
- (b) fluctuations with per-order error;
- (c) selection by the matrix integral;
- (d) the Lorentzian contraction;
- (e) the modular Missing step.

Next researcher edge, per the review's avenue 1: whether the L1951 left-action incompatibility persists at
noncentral Theta on A_{4,12}.

## Special instructions for the gatekeeper (3(c) full scan required; what must not be asserted)

- **Pass 2 performs the mandatory 3(c) full scan on this r2 text.** This package did not. Use the target
  list of review-r1-pass1, and classify every ass:dictionary site as S, R1 or R2.
- **Verify:**
  - E2 states (a) and (b) and the c-number default without overriding def:matrix-coords;
  - "on \(\Omega\)" appears in E2 and E6;
  - E6 says "exhibit ... listed in" and "with the quadratic-symbol requirement as an input";
  - control 4 is a commutator test.
- **Must not be asserted:**
  - that A is closer to DERIVED;
  - that any part of ass:dictionary beyond the coordinate background is derived;
  - that a cut, local algebras or the modular step are supplied;
  - any label change.
- **Integration** requires the author's explicit approval of the exact decision above.

## Response to review (review-r1-pass1)

- **F1 (major):** done.
  - R1 (c-number Theta, def:matrix-coords L111-114) is an explicit option (O-R1).
  - O1 is framed as an extension, and "contradiction" and "5 loci vs 3" are dropped (Result 2, Author
    decision).
  - E2 now names the c-number default.
  - The M2 and M3 notes are withdrawn.
- **F2 (major):** done. N1 states (S), (a) and (b). E2 uses the review's snippet "read as an equality order
  by order in \(\Theta\) for every field configuration".
- **F3 (major):** done. E6 uses "exhibit ... the four data listed in", "with the quadratic-symbol
  requirement as an input", and the mirrored "coordinate-background kinematic identity" phrasing.
- **F4 (minor):** done. "on \(\Omega\)" is added in E2 and E6, and the optional E3 qualification is
  adopted.
- **F5 (minor):** adopted in E1.
- **F6 (minor):** recorded for the author, not re-worded (see Decisions Taken).
- **F7 (minor):** control 4 is replaced by a real commutator zero-test.
