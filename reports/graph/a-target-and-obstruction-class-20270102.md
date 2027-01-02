# Problem A route (a): target theorem and obstruction classification

Date 2027-01-02. Author: orchestrator.

**Status of this file: LEAD, not a finding.** Every classification below is the orchestrator's reading of the
quoted source. It is source extraction and bookkeeping, not a derivation and not a verdict. It must be confirmed
by the pathfinder obstruction audit and, where it carries a dispatch, by the gatekeeper, before anything is built
on it. The orchestrator has already been wrong once this session about this same paragraph; the correction is
recorded in section 4 rather than quietly dropped.

---

## 1. The target theorem

Route (a) of the Problem A missing step, `chapters/appH-microscopic-proofs.tex` L4709-4714:

> "(a) a derivation of Assumption~\ref{ass:dictionary} from the matrix model that specifies the Hilbert space,
> the Weyl map, the continuum limit and the error at each order in \(\Theta\), and that supplies the
> Presentation-A carrier, that is the origin in the matrix model, of the field \(\Phi^I{}_A\) whose existence
> that assumption asserts, with its left action in Equation~\eqref{eq:Dmu-Phi}"

As `chapters/ch17-agenda.tex` L400-402 restates it:

> "A derivation must specify the Hilbert space, Weyl map, continuum limit, and error at each order in \(\Theta\)."

The dictionary itself, `eq:dict-again` at ch17 L394-399:

> "[\hat X_\mu,\Phi] \longleftrightarrow i\Theta_{\mu\nu}D^\nu\Phi"

plus higher-derivative corrections.

`chapters/appH-microscopic-proofs.tex` L4740 names the decomposition:

> "Route~(a) of the missing step above decomposes into five named supplies, plus one further content of
> Assumption~\ref{ass:dictionary}: the Hilbert space, the Weyl map, the continuum limit, the error at each
> order in \(\Theta\), and the Presentation-A carrier of \(\Phi^I{}_A\) with its left action in
> Equation~\eqref{eq:Dmu-Phi}."

The sixth content is the kinetic-sign clause: the requirement that the quadratic commutator term of `eq:Smatrix`
generate the kinetic term of `eq:Smicro` including its sign in signature (-,+,+,+).

**Dispatch rule that follows.** A dispatch on this target is answered only by a proof of the whole statement or
by the name of the single clause that fails. A result that improves an adjacent sub-lemma does not answer it.

---

## 2. Obstruction inventory and classification

All rows are from `chapters/appH-microscopic-proofs.tex` L4740 unless another src is given.

| # | Content | What the source says | Classification |
|---|---------|----------------------|----------------|
| 1 | Hilbert space | "recorded as realizations on \(L^2(\mathbb R^2)\) rather than as constructions from the matrix integral itself"; held in two named classes only | Missing construction + scope restriction |
| 2 | Weyl map | "the Weyl ordering being recorded as a two-parameter family of equivalences that closedness with respect to the matrix trace does not select" | Missing selection principle |
| 3 | Continuum limit | "no integrated statement makes the matrix integral select a background, the rank-\(4\) background is not shown to be selected, and no noncentral condensate of the matrix model of this book is exhibited, so that verdict is an absence over the integrated corpus and not a proof that no dynamical continuum limit exists" | Missing ingredient. **Explicitly not a no-go, in the source's own words** |
| 4 | Error at each order in \(\Theta\) | the \(\Theta^2\) correction is "supplied by formality for every smooth Poisson bivector, while what remains open is its selection by the matrix theory"; "the recorded error statements do not extend beyond order \(\Theta^2\) for generic nonconstant \(\Theta\)" | Missing selection + scope restriction |
| 5a | Carrier, left action, rank-4 background | under (H1)-(H4): "the left-action half is a derivation of unattainability: it is realizable only where \(A(x)=0\), in every class where the other four supplies hold on a nondegenerate bivector". Two escapes are named and explicitly not excluded | Conditional no-go, with two named escapes |
| 5b | Carrier, left action, constant-\(\Theta\) Abelian class | "takes the embedding ansatz as an input, reads the connection in the adjoint sense, and records the printed left action as exactly incompatible with that class, the mismatch being a right-action product no commutator produces" | Conditional incompatibility, given two recorded choices |
| 5c | Carrier, origin half | "has no candidate specified in the integrated corpus"; \(S_{\mathrm{matter}}\) is "a symbolic placeholder that has never been specified"; "a specified matter sector is not excluded and Assumption~\ref{ass:frame-lock} ... remains an unexcluded mechanism" | Missing ingredient, explicitly unexcluded |
| 6 | Kinetic sign | "not derivable within the quadratic transfer class on real data and as a datum, free in sign for every class member" | Bounded no-go within a named class |

**Count: four of the eight rows are missing ingredients, not obstructions. Two are bounded or conditional
no-gos. Two are scope restrictions.**

### The two named escapes on 5a, verbatim from L4740

> "Both escapes are named: a realization that is not unital or does not preserve the product lies outside (H1),
> and dropping product preservation forfeits the product-level matching content of Assumption~\ref{ass:dictionary}
> because Equation~\eqref{eq:Smicro} is built from products; a remainder that could carry a multiplication part
> lies outside the first two cases of (H3) and is unspecified rather than excluded."

And on the third case of (H3):

> "Under the third case of (H3) the same half is not supplied by anything in the integrated corpus; that is a
> corpus-absence claim and not a theorem, and the two conclusion types are not interchangeable."

So 5a is a no-go **under four stated hypotheses**, and the source itself says two of the escape routes are not
excluded. It is not an unconditional no-go.

---

## 3. The one source-named unexcluded entry point

Row 5c is the only content for which the manuscript names both the gap and a route that is not excluded.

`chapters/appH-microscopic-proofs.tex` L9352, verbatim:

> "At tree level nothing fixes this slice: the matter term \(S_{\mathrm{matter}}\) of Equation~\eqref{eq:Smatrix}
> is a symbolic placeholder that has never been specified"

`chapters/appH-microscopic-proofs.tex` L9359, the scope of that paragraph, verbatim:

> "closing the selection would require an explicit \(S_{\mathrm{matter}}\) or lift, or a specified group, fermion
> content and ultraviolet boundary condition on \((c_3,c_2,c_1)\) at the cutoff \(\LUV\) of
> Equation~\eqref{eq:LUV-def}, or a non-renormalizable double-trace completion, none of which
> Equation~\eqref{eq:Smatrix} supplies; a dynamical-\(\Theta\) or strongly coupled branch is not evaluated here,
> and none of the listed data, if specified, is excluded from realizing the slice."

`ass:frame-lock` is real and located at `chapters/ch03-matrix-action.tex` L280-287. `eq:Smatrix` is at
`chapters/ch03-matrix-action.tex` L142-157 and carries the term \(+S_{\mathrm{matter}}(\Psi,\hat X^\mu)\) at
L155.

**What this is not.** Specifying \(S_{\mathrm{matter}}\) is a supplied input. Under CLAUDE.md rule 3 a supplied
input does not close a problem, so this is not a route to closing Problem A by itself. What it would change is
the status of the origin half of the carrier from *absent* to *specified and tested*, which is the difference
between an attack and a re-run of a route that has no candidate.

**The open question, which must not be assumed away.** `chapters/appH-microscopic-proofs.tex` L9349 closes by
saying the selection paragraph "closes none of Problem~D, Problem~D1, or Problem~A". The matter-sector material
is therefore currently recorded as bearing on the Higgs-potential slice selection, **not** on the dictionary.
Whether it transfers to the carrier origin is a question for the researcher to answer with a src, not for the
orchestrator to assume. If it does not transfer, that is a negative result worth recording.

---

## 4. Correction on the record

The orchestrator told the author, twice, that "all five supplies carry recorded obstructions" and that route (a)
has "no source-named entry point". Both statements are wrong.

- The supplies are **unsupplied**, not obstructed. L4740 explicitly disclaims no-go status for the continuum
  limit: the verdict "is an absence over the integrated corpus and not a proof that no dynamical continuum
  limit exists."
- There **is** a source-named unexcluded entry point, for row 5c, at L4740 and L9359.

The error came from carrying a summary forward across segments without re-reading L4740. It is recorded here
because a dispatch was built on it.

---

## 5. Still outstanding

- The pathfinder obstruction audit, including the assembly check over proposals 339-351 (whether the thirteen
  sub-results assemble into the target theorem or each improves a piece the target does not use), is **queued
  behind proposal 356** on the concurrency limit of 1. It has not run.
- The SME literature scout on dictionary-derivation mechanisms is **queued** on the same limit. It has not run.
- Nothing in this file has been verified by a second reader.