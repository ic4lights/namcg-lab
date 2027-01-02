# Proposal 355-ch10-diagonal-stabilizer-vfactor, round 1

Date 2027-01-02. Researcher. Round 1. Target: the displayed stabilizer condition
`eq:diagonal` in `chapters/ch10-lorentz-locking.tex` L87-L92, the prior-claim-error
routing lead recorded as "Claim G / F-29" in `reports/ledger.md` (ordinal-248 routing
queue item (4); ordinal-250 "OPEN, CARRIED FORWARD" item (4)).

No manuscript file was written. No git write command was run. No status, priority or
completion label was added, removed or changed anywhere, in the manuscript or in this
package. Spacetime and the metric remain emergent.

---

## Result

**The factor `v^{-1}` at `chapters/ch10-lorentz-locking.tex` L90 is spurious. The
correct invariance condition on the locked block is**

```
alpha^I{}_J = - beta^I{}_J        (equivalently, at finite group level, Omega = Lambda^{-1})
```

**with no factor of `v` and no dependence on `v` at all, for every `v != 0`.** This is
an established derivation from the two definitions the chapter itself supplies:
`eq:Phi-transform` (`chapters/ch03-matrix-action.tex` L295-L300) and its infinitesimal
form `eq:Phi-inf` (`chapters/ch10-lorentz-locking.tex` L41-L46), evaluated at
`eq:vac-lock` (L82-L85). The correction is one minimal edit: delete the six bytes
`v^{-1}` from L90. Nothing else changes.

Verdicts on the five alternatives the dispatch required me to rule in or out:

| # | alternative | verdict | decisive evidence |
|---|---|---|---|
| (a) | the `v^{-1}` is genuinely spurious and should be removed | **CONFIRMED** | derivation R1-R3 below; three internal cross-checks R5-R7; dimensional argument R8; verified by `verify_355.py` C1-C3, C9, controls P1-P5 (32/32) |
| (b) | the `v^{-1}` is correct under some normalization used elsewhere | **REFUTED** | the only sanctioned `1/v` conventions are *field* normalizations of the frame `e = Phi/v`, defined at `ch04` L91-L96 and L134-L136; `ch04` L136 states that a formula *omitting* `1/v` is in units `v=1`, which argues against, not for, an inserted `v^{-1}`; in the `e = Phi/v` normalization the `1/v` cancels identically in the stabilizer condition (R7, check C7) |
| (c) | the index placement at L90 is wrong rather than the factor | **REFUTED** | `delta^I{}_B beta^B{}_C delta^C{}_J = beta^I{}_J` exactly (check C9a); the deltas only display the locked-block restriction and are correctly placed |
| (d) | the exercise at L354-L357 is mis-stated | **REFUTED** | Exercise 1 is exactly true once L90 is corrected: the invariance solution set is the unique graph `{(-beta, beta)}`, a 6-dimensional family, so "and under no other independent pair" holds (R3, check C2). The equation is what is wrong, not the exercise |
| (e) | something upstream (`ass:frame-lock`, the polar decomposition) carries the error | **REFUTED** | `ass:frame-lock` (`ch03` L280-L287) and `eq:polar` (`ch04` L61-L64) contain no generator relation and no `v` factor. Three other sites state the same relation `v`-free: `ch10` L115, `ch10` L152, `appH` L9884 (R6) |

The orchestrator's hypothesis, offered to be tested and not as a conclusion, is
**confirmed in its arithmetic and sharpened in its structure**: as printed, the relation
leaves `eq:vac-lock` invariant only at `v = 1` (check C3b, P4), *and* it is not even a
Lie subalgebra of the product algebra unless `v = -1` (check C5), so no value of `v`
makes the printed relation both a subalgebra and a vacuum stabilizer. It therefore
cannot be read as "the diagonal combination" in any group-theoretic sense.

**What this package does not do.** It derives nothing new, discharges no assumption,
closes no problem, and changes no label. It is a statement-level correction to merged
text. See "What is NOT established" at the end of "Research and reasoning".

---

## Target and status

### The target as it stands in the current sources

`chapters/ch10-lorentz-locking.tex` L86-L97, read in full:

```
  86|is invariant only under the diagonal combination
  87|\begin{equation}
  88|  \label{eq:diagonal}
  89|  \alpha^I{}_J
  90|  =-\,v^{-1}\delta^I{}_B\,\beta^B{}_C\,\delta^C{}_J
  91|   \Big|_{\text{locked \(4\times 4\) block}},
  92|\end{equation}
  93|that is, under simultaneous internal and Lorentz rotations that
  94|rotate the locked axes together. If \(G_{\mathrm{int}}\) contains
  95|\(\mathrm{SO}(3,1)\) (or a group large enough to have an
  96|\(\mathfrak{so}(3,1)\) subalgebra acting on the locked indices),
  97|six generators are unbroken and six are broken.
```

Every line above is quoted verbatim from `out-citations.txt` PART 1, emitted by
`citations_355.py` from the working-tree bytes, not transcribed by hand.

`eq:diagonal` is referenced exactly once in the whole manuscript source set: at
`chapters/ch10-lorentz-locking.tex` L356, inside Exercise 1 (measured by
`citations_355.py` PART 3: "total \ref/\eqref of eq:diagonal in the manuscript: 1").
`v^{-1}` occurs in `ch10` only at L90; its only other occurrences in the manuscript
source set are `chapters/ch04-vierbein-emergence.tex` L127 and L141, both inside the
Repair~I discussion, where the factor is the legitimate frame normalization.

### Status from the problem-ledger appendix (re-read this task, not recalled)

The problem-ledger appendix is last and carries **no separate Problem D1 section**.
`grep -n 'label{sec:status' chapters/appH-microscopic-proofs.tex` returns exactly
twelve sections, `sec:status-A`, `-B`, `-C`, `-D`, `-E`, `-F`, `-G`, `-H`, `-I`, `-J`,
`-N`, `-not`; D1 is recorded inside the Problem D section. Its ledger label,
`chapters/appH-microscopic-proofs.tex` L8393-L8397:

```
8393|\paragraph{Ledger label.}|
8394|Status: OPEN. Priority: CRITICAL PATH. Completion:|
8395|PROGRAMME CONDITIONAL. Reduced-scope result: D2, imposed local|
8396|Lorentz symmetry, supports only a scope-limited Presentation-B|
8397|model; D remains OPEN and the matrix-derived criterion is unmet.|
```

and the passage that routes the generator count to the chapter I am correcting,
`chapters/appH-microscopic-proofs.tex` L8399-L8400:

```
8399|The counting of generators under the locked vacuum is given in|
8400|Chapter~\ref{ch:lorentz-locking}. The condensate term supplies a quadratic Higgs-type|
```

Problem D's missing step, `chapters/appH-microscopic-proofs.tex` L8420-L8427:

```
8420|\paragraph{Missing step.}|
8421|Derive \(\mathrm{SO}(3,1)\) from the matrix algebra alone, or state|
8422|that Presentation~A is not ontologically prior (the present text|
8423|does the latter), and derive the effective dynamics of the|
8424|independent diagonal connection or retain it as unresolved field|
8425|content. Generator counting alone does not settle its torsion or|
8426|propagating modes. The locked frame and its non-degeneracy must also be derived rather|
8427|than assumed (Assumptions~\ref{ass:frame-lock} and~\ref{ass:nondeg}).
```

### The current Chapter 17 completion criterion (re-read this task)

`chapters/ch17-agenda.tex` L711-L719, section `sec:ch17-done`:

```
711|\section{What ``finished'' would mean}|
712|\label{sec:ch17-done}|
713||
714|The label \emph{Completed infrared derivation (matrix-derived)}|
715|applies only if all the critical-path problems below are DERIVED.|
716|DERIVED means no remaining assumed premise in the claimed chain, so|
717|a chain that still uses Assumption~\ref{ass:dictionary},|
718|\ref{ass:lorentzian}, \ref{ass:frame-lock}, \ref{ass:nondeg},|
719|\ref{ass:gap-psi} or~\ref{ass:EFT-a2} does not qualify.|
```

The criterion list at `ch17` L721-L753 has exactly eight items: A (L722), B (L725),
C (L729), D1 (L733), E (L739), F (L741), G-derived (L744), N (L748). `ch17` L706:
"Problems~H, I, and J are optional within their stated scopes." This matches the
required set in CLAUDE.md rule 1 (A, B, C, D1, E, F, G-derived and N; H, I, J optional)
with **no discrepancy**.

The D1 criterion item, `chapters/ch17-agenda.tex` L733-L738:

```
733|  \item Problem~D1: an \(SO(3,1)\) gauge symmetry is derived from the|
734|        matrix algebra and condensate, with the \(\omega,A_\mu,B\)|
735|        and ghost operators specified and the field content stated.|
736|        The locked frame and its non-degeneracy on the claimed|
737|        domain are derived, not assumed|
738|        (Assumptions~\ref{ass:frame-lock} and~\ref{ass:nondeg}).|
```

D1 is also item 1 of the recommended order, `ch17` L668-L674, and the Problem D status
paragraph at `ch17` L339-L352 states the D1 closure requirements in prose.

### Does the target touch `ass:frame-lock` and Problem D1 on the critical path?

**Partly yes, in a precise and bounded sense; the ledger's phrasing overstates it, and
I report that as a discrepancy rather than adopting it.**

What is true, from the current sources:

1. `eq:diagonal` is the displayed formula that determines *which* generators are
   unbroken and therefore which are broken. `ass:frame-lock`
   (`chapters/ch03-matrix-action.tex` L280-L287) ends: "Goldstone modes associated
   with the broken generators are available to be eaten by a connection, as in
   Chapter~10." So the assumption's content points at the Chapter 10 broken-generator
   structure, of which `eq:diagonal` is the displayed characterization.
2. `thm:locking` (`ch10` L177-L196) is stated "Under Assumptions~\ref{ass:frame-lock},
   \ref{ass:local-lorentz}, and~\ref{ass:nondeg}" (L179-L181).
3. The problem-ledger appendix routes the generator count to this chapter
   (`appH` L8399-L8400), and `ch17` L340 reports "Generator counting is closed
   conditionally" under Problem D.
4. `ass:frame-lock` is itself listed at `ch17` L718 as a premise whose retention
   disqualifies the DERIVED label.

What is **not** true, and must not be asserted:

5. The correction does not gate D1. D1's missing step (`ch17` L733-L738;
   `appH` L8420-L8427) is to derive `SO(3,1)` from the matrix algebra and to derive
   the locked frame and its non-degeneracy. Neither depends on the scalar factor in
   `eq:diagonal`: the six-Goldstone count is `6+6-6=6` for the corrected stabilizer
   exactly as for the uncorrected one (`ch10` L113), because the corrected stabilizer
   is still the 6-dimensional diagonal.
6. The correction discharges `ass:frame-lock` or `ass:nondeg` in no way. Both remain
   assumed. `appH` L9346 and L9349 each close with "Assumptions~\ref{ass:frame-lock}
   and~\ref{ass:nondeg} remain assumed".
7. `reports/ledger.md` ordinal-250 describes Claim G as "tied to the frame-lock
   assumption and Problem D1 on the critical path". Items 1-4 support "located in the
   chapter carrying `ass:frame-lock`, in text the appendix routes the generator count
   through". They do not support "gating D1". **Discrepancy reported, no label or
   record edited by me.**

Classification of the target: **PRIOR-CLAIM-ERROR correction in already-merged text**
(MILESTONE trigger 3), not a derivation of a critical-path step. The programme state
around it is PROGRAMME CONDITIONAL and unchanged.

---

## Source reading

**Digest + targeted reads.** Not a full scan; a full scan is not triggered (this
package changes no definition, no assumption, no scope statement and no status
passage) and is not due (the ordinal-250 ledger entry records the protocol 3(a) scan
debt as falling due at boundary 253).

`scripts/make_digest.py --check` prints `DIGEST CURRENT`. Per the standing warning
that this check is vacuous on this permanently-dirty tree, I re-measured every pin I
rely on from working-tree bytes. All eight agree with the values the ledger records
for the post-353 / post-352 state, which corroborates that the tree is where the
ledger says it is:

```
chapters/ch10-lorentz-locking.tex           18582 B    415 CRLF  sha1 a13d4797891deb9a...
chapters/ch03-matrix-action.tex             38976 B    934 CRLF  sha1 814c74e6e990aee0...
chapters/ch04-vierbein-emergence.tex        19928 B    454 CRLF  sha1 8900666d5e0f35f5...
chapters/ch17-agenda.tex                    40957 B    811 CRLF  sha1 6437b15a88b238c3...
chapters/appH-microscopic-proofs.tex      1886101 B  12023 CRLF  sha1 2facdcda4aeea619...
chapters/ch01-geometrogenesis.tex           17326 B    400 CRLF  sha1 57aa90e9bd3992e4...
chapters/ch02-preliminaries.tex             24011 B    589 CRLF  sha1 f7e4385476e5fcd4...
frontmatter/notation.tex                     1679 B     35 CRLF  sha1 731c5cf8e0bf8b05...
```

`ch03`, `ch01`, `ch02`, `frontmatter/notation.tex` match the ordinal-250 POST pins
byte-for-byte; `ch04` matches the recorded "ch04 UNTOUCHED" pin; `appH` matches the
ordinal-248 POST pin.

**Digest discrepancy reported.** The dispatch described `scratch/digest.md` as
"compact, 14104 bytes, 1953 lines". Measured live: **14371 bytes, 267 lines**
(all CRLF), sha1 `b21a3f98970cd7ce1671aef8d3b6a4fd0467ca1a`. Neither figure matches.
I did not rely on the digest for any content claim; every citation below was re-read
in the source file and re-verified by substring test.

Files read in full at the relevant ranges this task:

- `chapters/ch10-lorentz-locking.tex` L1-L416 (the whole chapter, 416 lines).
- `chapters/ch03-matrix-action.tex` L222-L374 (eq:Smicro, eq:V, eq:vacuum-manifold,
  eq:VEV, ass:frame-lock, sec:ch3-indices, eq:Phi-transform, eq:split-preview,
  sec:ch3-eom, sec:ch3-relate) and L918-L935 (sec:ch3-bridge, eq:vierbein-next).
- `chapters/ch04-vierbein-emergence.tex` L55-L179 (Repair I, eq:polar,
  eq:polar-deriv, Repair II, eq:higgs-frame, eq:vev-is-frame, def:vierbein and its
  `1/v` normalization paragraph, the two-repairs remark, def:composite-metric,
  eq:g-from-e, ass:nondeg).
- `chapters/ch02-preliminaries.tex` L105-L140 (Primitive metric, Composite metric,
  eq:composite-vierbein as left by 353).
- `chapters/ch07-massless-tensor.tex` L572-L589 (Vector block).
- `chapters/ch17-agenda.tex` L198-L242, L325-L384, L650-L699, L700-L727, L720-L759.
- `chapters/appH-microscopic-proofs.tex` L8385-L8449 (Problem D ledger label, the
  counting passage, Missing step, the Presentation-A symmetry paragraph) and
  L9875-L9896 (the assumed-group paragraph with `delta d = v alpha`).
- `chapters/ch01-geometrogenesis.tex` L228-L236 (the spine, eq at L233).
- `frontmatter/notation.tex` L16-L20.
- `scratch/digest.md` in full (267 lines).
- `reports/ledger.md` last 150 lines.
- `MILESTONE.md` L1-L45.
- `scratch/scan-3a/verify-pass5-major.md` L355-L414 and L595-L624 (the prior Claim G
  record and its line-number correction). I re-derived Claim G independently and did
  not import its conclusion.
- `scripts/payload_kit.py` L328-L424 and L490-L517 (the compile-certificate
  implementation, read before use).

Unreadable files: none.

---

## Research and reasoning

Throughout, `eta = diag(-1,+1,+1,+1)`, signature `(-,+,+,+)` per the manuscript
convention, and indices as in `eq:Phi-transform`: `I,J` internal, `A,B` tangent.

### R1. The transformation law and its infinitesimal form (established identities)

`chapters/ch03-matrix-action.tex` L295-L300 (`eq:Phi-transform`):

```
295|\begin{equation}|
296|  \label{eq:Phi-transform}|
297|  \Phi^I{}_A(x)|
298|  \;\longmapsto\;|
299|  \Omega^I{}_J(x)\,\Phi^J{}_B(x)\,\Lambda^B{}_A(x).|
300|\end{equation}|
```

`chapters/ch10-lorentz-locking.tex` L41-L48 (`eq:Phi-inf`):

```
  41|\begin{equation}|
  42|  \label{eq:Phi-inf}|
  43|  \delta\Phi^I{}_A|
  44|  =\alpha^I{}_J\Phi^J{}_A|
  45|   +\Phi^I{}_B\,\beta^B{}_A,|
  46|\end{equation}|
  47|with \(\alpha\) in the Lie algebra of \(G_{\mathrm{int}}\) and|
  48|\(\beta_{AB}=-\beta_{BA}\) in \(\mathfrak{so}(3,1)\).|
```

Both `\alpha^I{}_J` and `\beta^B{}_A` are the coefficients of the two group elements
in the same linear action on the same field. This is the only input the derivation
needs.

### R2. The vacuum (established identity)

`chapters/ch10-lorentz-locking.tex` L82-L85 (`eq:vac-lock`):

```
  82|\begin{equation}|
  83|  \label{eq:vac-lock}|
  84|  \langle\Phi^I{}_A\rangle=v\,\delta^I{}_A,|
  85|\end{equation}|
```

This is the same object as `eq:VEV` at `chapters/ch03-matrix-action.tex` L269-L272
and as the vacuum manifold representative discussed at L262-L278.

### R3. The derivation (established derivation)

Substituting R2 into R1:

```
delta <Phi^I{}_A> = alpha^I{}_J (v delta^J{}_A) + (v delta^I{}_B) beta^B{}_A
                  = v ( alpha^I{}_A + beta^I{}_A ).
```

Invariance of `eq:vac-lock` means the right-hand side vanishes for all `I, A`. Since
`v != 0` (it is the condensate scale of `eq:V`, `ch03` L256-L261, and the vacuum
manifold `eq:vacuum-manifold` is `Phi^dagger Phi = v^2 bb I`, L262-L266), the factor
`v` divides out and the condition is

```
alpha^I{}_A = - beta^I{}_A      on the locked block.        (*)
```

`v` has cancelled. It cannot reappear: the invariance condition is the linear equation
`v(alpha + beta) = 0`, whose solution set is `{(alpha, beta) : alpha = -beta}` for
every `v != 0`.

**Uniqueness, which is what Exercise 1's second clause asks.** Treat `alpha` as 16
unknowns and `beta` as given. The residual `v(alpha + beta)` is affine in `alpha` with
constant Jacobian `v I_16`, determinant `v^16 != 0`. The solution is therefore unique:
the invariance set is exactly the graph of `beta -> -beta`, a 6-dimensional family
(`beta` ranges over `so(3,1)`), i.e. one copy of `SO(3,1)_{diag}`. No pair off the
graph preserves the vacuum. Verified by `verify_355.py` C1b, C1c, C2a, C2b.

**Finite group level.** `Omega (v bb I) Lambda = v (Omega Lambda)` by associativity
and the commutativity of the scalar `v`, so `Omega` stabilizes `v bb I` if and only if
`Omega Lambda = bb I`, i.e. `Omega = Lambda^{-1}`, for every `v != 0`. The stabilizer
is `{(Lambda^{-1}, Lambda)}`, isomorphic to `SO(3,1)`, and carries no `v`. Verified by
`verify_355.py` C4a (exact, for arbitrary 4x4 `Omega`, `Lambda`) and C4c/C4d (an
explicit boost-times-rotation element of `SO(3,1)` at 40-digit precision, stabilized
at `v = 3/7`).

**Why the printed relation cannot be a stabilizer at all.** The printed relation is
the graph of the linear map `phi_c : beta -> -c beta` with `c = v^{-1}`. A graph of a
linear map is a Lie subalgebra of the product algebra only if `phi_c` is a Lie algebra
homomorphism, i.e. `phi_c([b1,b2]) = [phi_c b1, phi_c b2]`, which gives
`-c = c^2`, i.e. `c in {0, -1}`. With `c = v^{-1}` that forces `v = -1`. Separately,
invariance of `eq:vac-lock` forces `c = -1`, i.e. `v = 1`. **No value of `v` makes the
printed relation both a subalgebra and a vacuum stabilizer**, so it is not "the
diagonal combination" under any reading. Verified by `verify_355.py` C5a and
C5b at `v = 1, -1, 2, 1/2, -2`.

### R4. The printed relation fails, and fails exactly at `v = 1`

Substituting `alpha = -v^{-1} beta` into the residual of R3:

```
v ( alpha^I{}_A + beta^I{}_A ) = v ( -v^{-1} + 1 ) beta^I{}_A = (v - 1) beta^I{}_A .
```

This vanishes identically in `beta` if and only if `v = 1`. Verified by
`verify_355.py` C3a (the per-component ratio `R[0,1]/beta[0,1]` simplifies to exactly
`v - 1`), C3b (zero at `v = 1`), C3c (nonzero at `v = 2, 1/2, -1, 3/2`), and control
P4. The residual matrix printed by the script at symbolic `v` is
`(v-1)` times `beta`, entrywise, with the antisymmetric `so(3,1)` structure intact.

### R5. Internal cross-check 1: the chapter's own Goldstone proof (established)

`chapters/ch10-lorentz-locking.tex` L113-L117:

```
 113|  has dimension \(6+6-6=6\). An infinitesimal broken transformation|
 114|  with parameter \(\beta_{AB}\) shifts|
 115|  \(\Phi^I{}_A\) by \(v\beta^I{}_A\), which is antisymmetric in|
 116|  \((I,A)\) after lowering with \(\eta\). That shift is the|
 117|  fluctuation \(\omega_{AB}\).|
```

The broken shift is `v beta^I{}_A` with no `v^{-1}`. A broken transformation is one
with `alpha = 0`, and R1 gives `delta Phi = v beta` exactly. So the proof of
`prop:goldstone-count` uses the `v`-free relation, and the chapter is internally
inconsistent as printed. This is the corroborating citation the ledger records at
`ch10` L114/L115 (the prior pass-5 record cited L115/L116; the correction to L114/L115
is recorded at `scratch/scan-3a/verify-pass5-major.md` L602-L607 and I re-measured it
here: the strings are on L114 and L115).

### R6. Internal cross-checks 2 and 3: the covariant derivative and the appendix (established)

`chapters/ch10-lorentz-locking.tex` L149-L153:

```
 149|Then~\eqref{eq:D-both} gives|
 150|\[|
 151|  \mathcal D_\mu\langle\Phi^I{}_A\rangle|
 152|  =v\bigl[(\omega_\mu)^I{}_A-i(A_\mu)^I{}_A\bigr].|
 153|\]|
```

With `eq:D-both` (L61-L67), `alpha <-> -i(A_mu)^I{}_J` and `beta <-> (omega_mu)^B{}_A`.
The printed L152 is exactly `v(omega - iA)`, again `v`-free. Combined with
`ch10` L161-L162, "The stabilizer direction lies in the kernel of the condensate
covariant derivative", and L157, `Xi_mu := omega_mu - i A_mu|_{locked}`:

- corrected `(*)`: `alpha = -beta` means `-iA + omega = 0`, i.e. `Xi_mu = 0`. The
  stabilizer **is** the kernel. Consistent.
- printed: `alpha = -v^{-1} beta` means `-iA = -v^{-1} omega`, i.e. `omega = i v A`,
  i.e. `Xi_mu = i(v-1) A_mu`, which is nonzero for `v != 1`. The printed relation puts
  the stabilizer **off** the kernel, contradicting L161-L162.

Verified by `verify_355.py` C6a (L152 reproduced exactly), C6b (corrected relation puts
the unbroken direction on `Xi = 0`), C6c (printed relation gives `Xi = i(v-1)A`).
**The correction therefore removes a second inconsistency, not just the first.**

Third `v`-free site, in the problem-ledger appendix,
`chapters/appH-microscopic-proofs.tex` L9882-L9885:

```
9882|Chapter~\ref{ch:lorentz-locking} takes \(G_{\mathrm{int}}\) to contain|
9883|\(\mathrm{SO}(3,1)\) acting on the internal index, with orbit|
9884|\(\delta d=v\alpha\) at the vacuum.  As mixed-index matrices|
9885|\(\alpha^I{}_J\) on the locked block, its three boost generators are|
```

The orbit of the potential argument under an internal generator is `v alpha`, with no
`v^{-1}`. (Note the double space after the period on L9884 is in the source; quoted
verbatim.)

### R7. Interaction with proposal 353, integrated today at ordinal 250 (established, with the normalization named)

353 did not touch `ch10`. Its convention, as it now stands in the tree, is a **field**
normalization of the frame, and it is defined in exactly one place with the factor
instantiated in five more:

- **Definition site.** `chapters/ch04-vierbein-emergence.tex` L90-L96
  (`eq:vev-is-frame`):
  ```
   90|\begin{equation}|
   91|  \label{eq:vev-is-frame}|
   92|  e^A_\mu(x)|
   93|  \equiv|
   94|  \frac1v\,\langle\Phi^{A}{}_\mu(x)\rangle,|
   95|\end{equation}|
   96|after the internal and tangent bases have been identified.|
  ```
- **The normalization paragraph**, `chapters/ch04-vierbein-emergence.tex` L134-L136:
  ```
  134|  of it yields a vierbein fluctuation (Appendix~\ref{app:status},|
  135|  Section~\ref{sec:status-C}). The factor \(1/v\) is the normalisation|
  136|  the notes use when \(\Phi\) has the engineering dimension of \(v\);|
  ```
  and L136 continues: "if a formula in the notes omits `1/v`, it is using units
  `v=1`." (The full L134-L136 is quoted from `out-citations.txt`; the sentence
  boundaries are as in the file.)
- **Instantiations.** `chapters/ch01-geometrogenesis.tex` L233
  `e^A_\mu=\langle\Phi^{A}{}_\mu\rangle/v`;
  `chapters/ch03-matrix-action.tex` L929
  `e^A_\mu(x)\equiv\frac1v\,\langle\Phi^{A}{}_\mu(x)\rangle` (`eq:vierbein-next`);
  `chapters/ch10-lorentz-locking.tex` L186, L203, L385;
  `chapters/ch17-agenda.tex` L208 `e^{A}{}_{\mu}=\Phi^{A}{}_{\mu}/v`;
  `frontmatter/notation.tex` L18 `\(e^A_\mu\) & emergent vierbein \((1/v)\langle\Phi^{A}{}_\mu\rangle\) & Ch.~4 \\`.
- **353's own new text in ch02**, `chapters/ch02-preliminaries.tex` L115-L131, defines
  `eq:composite-vierbein` as `e^A_\mu(x) \equiv \langle\Phi^{A}{}_\mu(x)\rangle` "in
  units in which the condensate scale is one" and defers: "Chapter~\ref{ch:vierbein-emergence}
  supplies the normalization". So ch02 is the `v=1`-units instance and ch04 is the
  normalization authority.

**The `v^{-1}` at `ch10` L90 is INCONSISTENT with the 353 convention, and 353 does not
license it.** Three independent reasons:

1. *Type.* The 353 `1/v` converts a field of engineering dimension `[Phi]` into the
   dimensionless frame `e`. In `eq:diagonal` the two sides are two Lie algebra elements
   that multiply `Phi` in `eq:Phi-transform` and `eq:Phi-inf` with no `1/v` attached.
   A normalization factor on a field cannot appear as a relative factor between two
   algebra elements.
2. *Computation.* In the 353 frame normalization the condition is the same and the
   `1/v` cancels. With `e = Phi/v`, `delta e = alpha e + e beta`, so at `e = bb I`
   invariance is again `alpha + beta = 0`. Verified by `verify_355.py` C7a (the `1/v`
   cancels identically) and C7b (the printed relation fails in that normalization too,
   residual `(1 - v^{-1}) beta`). So the 353 convention *reinforces* the removal.
3. *The `v=1` convention cuts the other way.* `ch04` L136 sanctions `v=1` units only
   for formulas that **omit** `1/v`. In `v=1` units `v^{-1} = 1` and the factor would
   be invisible. A formula that *inserts* `v^{-1}` where none belongs is not explained
   by any sanctioned normalization in the manuscript.

**Provenance conjecture (labelled conjecture, not established).** The most likely
origin is analogy: `1/v` is the factor the book attaches to `Phi` wherever a frame is
built from it (`ch01` L233, `ch03` L929, `ch04` L94, `ch10` L186, `ch17` L208,
`notation` L18), and it may have been carried into a generator relation where it has
no type. I record this as a mechanism, not a result; nothing in the package depends on
it.

### R8. Dimensional argument, independent of R3-R7 (established, given `ch04` L135-L136)

From `eq:Phi-inf`, `[delta Phi] = [alpha] + [Phi]` and `[delta Phi] = [beta] + [Phi]`,
hence `[alpha] = [beta] = 0` for **any** `[Phi]`. From `eq:V` (`ch03` L256-L261) and
`eq:Smicro` (`ch03` L236-L244, canonical kinetic term
`-g^{(0)mu nu}(D_mu Phi)^dagger D_nu Phi` with `sqrt(-g^{(0))}`), `[Phi] = [v]`.
`ch04` L135-L136 requires `[Phi] != 0`, since the whole point of the factor `1/v` is
to make `e = Phi/v` dimensionless. Therefore `[v^{-1}] = -[Phi] != 0 = [alpha]`, and
`eq:diagonal` as printed equates a dimensionless object to one of dimension `-[Phi]`.
It is dimensionally inhomogeneous, independently of any invariance computation.

### R9. The correction and its blast radius (established by measurement)

- `eq:diagonal` is referenced exactly once, at `ch10` L356 (Exercise 1). No other file
  references it. Measured by `citations_355.py` PART 3.
- The correction does not change the stabilizer's dimension, so `prop:goldstone-count`
  (`ch10` L99-L106), its proof (L108-L118), `thm:locking` (L177-L196), the coset
  dimension `6+6-6=6` (L113), Exercise 2 (L358-L362) and the bookkeeping of
  Section~`sec:ch10-vector` (L219-L237) are all unchanged.
- `chapters/ch07-massless-tensor.tex` L578-L580 refers to "their diagonal stabilizer
  combination" with no formula, so it inherits the correction with no edit.
- `chapters/appH-microscopic-proofs.tex` L8399-L8407 restates the counting and the
  `Xi` combination in prose; both are consistent with the corrected relation (R6) and
  need no edit.
- **Stale passages elsewhere: none.** I found no passage that depends on the `v^{-1}`.

### R10. An observation I do NOT act on (bounded, not adjudicated)

`thm:locking` item 2 (`ch10` L186-L189) says the frame `e^A_mu = Phi^A_mu/v`
"transforms only under the diagonal local Lorentz group, as a vierbein", and the proof
at L203-L204 says `e^A_mu mapsto Lambda_{diag}{}^A{}_B e^B_mu`. Under the corrected
stabilizer condition `Omega = Lambda^{-1}`, the raw action on `e = Phi/v` is
`e -> Omega e Lambda = Lambda^{-1} e Lambda`, an adjoint action, which equals the
vacuum `bb I` but is not of the form `Lambda e` for a fluctuating `e`. Whether item 2
is correct therefore depends on the polar decomposition `eq:polar`
(`ch04` L61-L64), on the Repair~II identification of `Phi^A{}_\mu`, and on the
known Presentation-A/B index question that is Problem C / D1 territory
(`appH` L8347 and the Problem C missing step at `appH` L8387).

**I do not adjudicate this.** It is a separate target, it needs the polar-decomposition
and coordinate-identification machinery I have not read in full this task, and the
proposed edit neither creates nor resolves it. I record it as a routing lead only, with
its boundary stated, so that it is not silently inherited by this package. It is not
claimed to be an error.

---

## Claim classification

| # | claim | classification |
|---|---|---|
| 1 | `eq:Phi-transform` (ch03 L295-L300) and `eq:Phi-inf` (ch10 L41-L46) are the definitions used | established identity (quoted from source) |
| 2 | `delta<Phi> = v(alpha+beta)` at `eq:vac-lock` | established derivation (R3) |
| 3 | invariance on the locked block is `alpha = -beta`, for every `v != 0`, with no `v` | established derivation (R3; checks C1a-C1c, C4a) |
| 4 | the invariance solution set is exactly the 6-dimensional graph; Exercise 1's uniqueness clause is true | established derivation (R3; checks C2a, C2b) |
| 5 | the printed `v^{-1}` leaves the vacuum invariant only at `v = 1` | established derivation (R4; checks C3a-C3c, P4, P5) |
| 6 | the printed map is a Lie subalgebra only at `v = -1`, so no `v` makes it both | established derivation (R3; check C5a, C5b) |
| 7 | `ch10` L115, L152 and `appH` L9884 state the relation `v`-free, so the chapter and the appendix are internally inconsistent as printed | established identity (quoted; R5, R6) |
| 8 | the printed relation contradicts `ch10` L161-L162 (stabilizer in the kernel) | established derivation (R6; checks C6a-C6c) |
| 9 | the delta slots at L90 contract to `beta^I{}_J`; the index placement is correct | established identity (check C9a) |
| 10 | the 353 `1/v` is a field normalization defined at ch04 L91-L96 / L134-L136 and it cancels in the stabilizer condition | established derivation + quoted source (R7; checks C7a, C7b) |
| 11 | `eq:diagonal` as printed is dimensionally inhomogeneous | conditional: established given `ch04` L135-L136 (`[Phi] != 0`) and the canonical normalization of `eq:Smicro` (R8) |
| 12 | the provenance of the `v^{-1}` (analogy with the frame normalization) | **conjecture / mechanism**; nothing depends on it |
| 13 | the correction touches the chapter carrying `ass:frame-lock` and the text the appendix routes the generator count through | established from quoted source (Target and status, items 1-4) |
| 14 | the correction gates Problem D1 | **refuted**; not supported by any cited source (item 5) |
| 15 | the frame-transformation statement at `thm:locking` item 2 | **unresolved step**; not adjudicated here (R10) |
| 16 | the unlocked-block stabilizer when `G_int` is larger than `SO(3,1)` (`ch10` L120-L122, `ass:locked-block` at ch05 L72) | **unresolved / out of scope**: my derivation gives the locked-block condition, exactly as `eq:diagonal`'s restriction clause states |
| 17 | no status, priority or completion label changes | established by measurement (Census below) |

---

## Proposed changes

### One file, one edit

**File.** `chapters/ch10-lorentz-locking.tex` (CRLF, UTF-8 no BOM).

**PRE pin, measured live this task** (not taken from any earlier record):

```
bytes   18582
CRLF      415
lone LF     0
lone CR     0
BOM     False
lines   416
sha1    a13d4797891deb9a140f28fc5ef387ae6cd822e8
```

**Anchor.** The three-line body of `eq:diagonal`, `ch10` L89-L91, quoted verbatim from
the working-tree bytes with CRLF line endings (the `\r\n` are shown as `^M` only in
this description; the anchor bytes are the file bytes):

```
  \alpha^I{}_J\r\n  =-\,v^{-1}\delta^I{}_B\,\beta^B{}_C\,\delta^C{}_J\r\n   \Big|_{\text{locked \(4\times 4\) block}},\r\n
```

This 3-line anchor occurs **exactly once** in the file (measured, `pin_355.py` G1-ctx).
The single-line anchor `  =-\,v^{-1}\delta^I{}_B\,\beta^B{}_C\,\delta^C{}_J\r\n` also
occurs exactly once (G1-line), and the POST line occurs **zero** times (G2-post), so
the edit has not already been applied.

**The edit.** Delete the six bytes `v^{-1}` from L90. Nothing else.

L90 PRE (51 bytes + CRLF):
```
  =-\,v^{-1}\delta^I{}_B\,\beta^B{}_C\,\delta^C{}_J
```
L90 POST (45 bytes + CRLF):
```
  =-\,\delta^I{}_B\,\beta^B{}_C\,\delta^C{}_J
```

**POST pin** (computed by `pin_355.py` from the PRE bytes by an exact-count replacement,
and written to `chapters__ch10-diagonal-stabilizer-vfactor.tex.spliced.tex` in this
folder for the certificate):

```
bytes   18576        (delta -6)
CRLF      415        (unchanged)
lone LF     0
sha1    b2ef337f7098599616d2c1db1acfab1c1a81cb34
```

**The equation as it should read**, for the integrator (LF here; convert to CRLF at
splice per the integrator's own note):

```latex
is invariant only under the diagonal combination
\begin{equation}
  \label{eq:diagonal}
  \alpha^I{}_J
  =-\,\delta^I{}_B\,\beta^B{}_C\,\delta^C{}_J
   \Big|_{\text{locked \(4\times 4\) block}},
\end{equation}
```

**What is kept, sentence by sentence.**

- `ch10` L81-L85 (the sentence "The polar vacuum of Chapter~4, in the Minkowski frame,"
  and `eq:vac-lock`): **kept unchanged**.
- `ch10` L86 ("is invariant only under the diagonal combination"): **kept unchanged**.
- `ch10` L87-L88 (`\begin{equation}`, `\label{eq:diagonal}`): **kept unchanged**.
- `ch10` L89 (`  \alpha^I{}_J`): **kept unchanged**.
- `ch10` L90: **replaced** as above. This is the only replaced line.
- `ch10` L91 (`   \Big|_{\text{locked \(4\times 4\) block}},`): **kept unchanged**.
- `ch10` L92-L97 (`\end{equation}` and the prose "that is, under simultaneous internal
  and Lorentz rotations that rotate the locked axes together. If \(G_{\mathrm{int}}\)
  contains ... six generators are unbroken and six are broken."): **kept unchanged**.
- `ch10` L99-L118 (`prop:goldstone-count` and its proof): **kept unchanged**.
- `ch10` L354-L357 (Exercise 1): **kept unchanged**. It is correct once L90 is
  corrected (R3, uniqueness).
- Every other file: **untouched**.

**On the prose at L93-L94.** "rotate the locked axes together" is loose about the
relative sign (`Omega = Lambda^{-1}`, not `Omega = Lambda`), but it admits the reading
"the identification `I <-> A` is preserved", which is what the corrected equation says.
I propose **no** prose edit: it is not demonstrably false, and tightening it would be a
larger change to correct text. Recorded here so the gatekeeper is not ambushed.

**Rejected alternative POST.** `=-\,\beta^I{}_J` (dropping the redundant delta slots)
is mathematically equivalent (check C9a) and shorter. Rejected: CLAUDE.md prefers the
smallest text that accurately records the result, the delta slots mirror the index
structure of `eq:Phi-inf` and display the locked-block restriction that L91's clause
refers to, and rewriting correct structure is not warranted by a scalar-factor error.

**Stale passages elsewhere.** None. `eq:diagonal` has exactly one use site (`ch10`
L356) and no file depends on the `v^{-1}` (R9, measured).

**Census.** `ch10` contains zero occurrences of `Status:`, `Priority:`, `Completion:`,
`OPEN`, `CRITICAL PATH` or `PROGRAMME CONDITIONAL` before and after; the edit adds no
text, adds no `\ref`, adds no `\label`, adds no citation, and touches no status token.
Label definitions in the file are unchanged (18 before and after; `pin_355.py` reports
no line added or removed). No new number is introduced anywhere: the only numerals in
the package are measured counts and the values `6`, `16`, `v^16`, `-1`, `1`, `2`,
`1/2`, `3/2`, `3/7`, `7/10`, `2/5` that appear as parameters or dimensions in the
scripts and in the quoted source.

---

## Verification scripts

All four scripts live in this folder and were run. All were run under
`scripts/run_capped.py` with an explicit timeout.

### 1. `verify_355.py` - the mathematics (sympy, exact 4x4 matrices)

```
python scripts/run_capped.py --timeout 120 -- python -u -I proposals/355-ch10-diagonal-stabilizer-vfactor/verify_355.py
```

Recorded output: `out-verify.txt`. **Expected invariant output: `TOTAL: 32/32 checks
PASS`, `failed: none`, exit code 0, wall about 1.0 s.** The load-bearing invariants:

- `C1b`: the 16 scalar invariance equations reduce to `v*(alpha_IJ + beta_IJ) = 0`,
  componentwise (the script prints `[0,1]  v*(g4 + zeta1) = 0`).
- `C1c`: `sp.solve` returns the single branch
  `{g1: -theta1, g2: -theta2, g3: -theta3, g4: -zeta1, g5: -zeta2, g6: -zeta3}`.
- `C2a`: the Jacobian of the 16 equations in the 16 `alpha` entries equals `v*I_16`.
- `C3a`: `R[0,1]/beta[0,1]` simplifies to exactly `v - 1`.
- `C5a`: the closure defect factors to `(c^2 + c) [b1,b2]`; `C5b` at `v = 1, -1, 2,
  1/2, -2` gives subalgebra `False, True, False, False, False`.
- `C9a`: `delta^I{}_B beta^B{}_C delta^C{}_J - beta^I{}_J` is zero.
- Controls `P1`-`P5` all fire: `alpha = +beta` gives residual `2 v beta`;
  `alpha = -v beta` gives `v(1-v) beta`; `alpha = 0` gives `v beta`; the printed
  relation at `v = 1` gives zero; at `v = 2` the corrected relation gives zero and the
  printed one gives `zeta1`.

Basis convention, stated so the gatekeeper can re-derive: the six `so(3,1)` generators
are built in the **mixed-index** convention required by `ch10` L48
(`beta_{AB} = -beta_{BA}` after lowering with `eta`). Rotations are antisymmetric in
the mixed slots (`X[i,j] = 1`, `X[j,i] = -1`) because spatial `eta` is `+1`; boosts are
symmetric (`X[0,k] = X[k,0] = 1`) because `eta_{00} = -1` supplies the antisymmetry.
The script asserts `X^T eta + eta X = 0` for all six before using them.

### 2. `citations_355.py` - citation and label integrity

```
python scripts/run_capped.py --timeout 120 -- python -u -I proposals/355-ch10-diagonal-stabilizer-vfactor/citations_355.py
```

Recorded output: `out-citations.txt`. **Expected invariant output: `ALL CITATION AND
LABEL ASSERTIONS PASS`, exit code 0.** PART 1 emits the exact bytes of all 32 cited
line ranges so the proposal's quotes are copied, not transcribed. PART 2 checks 32
labels: **every one defined exactly once**. PART 3 confirms `eq:diagonal` is
referenced exactly once in the manuscript source set (35 `.tex` files scanned across
`chapters/`, `frontmatter/`, `figs/` and the root) and locates every `v^{-1}`: `ch10`
L90 only, plus `ch04` L127 and L141. PART 4 runs eight literal substring assertions on
`ch10`, including the PRE anchor (count 1) and the POST line (count 0).

Supporting file: `patch_citations_355.py`, the one-shot patcher that converted PART 4
from regex to literal substring tests after my first regex was wrong (it required a
backslash between `=` and `-`). It asserts its own anchors occur exactly once and
refuses to patch otherwise. It wrote only inside this folder.

### 3. `pin_355.py` - PRE pin, anchors, splice dry-run, guards

```
python scripts/run_capped.py --timeout 120 -- python -u -I proposals/355-ch10-diagonal-stabilizer-vfactor/pin_355.py
```

Recorded output: `out-pin.txt`. **Expected invariant output: `positive controls fired:
2/2`, `guards failed: none`, exit code 0.** Guards, each with a positive control:

- `PIN-*`: the five PRE measurements above, including the sha1.
- `G1-line`, `G1-ctx`, `G2-post`: anchor counts 1, 1, 0. **Control `G1-CTRL`:** a
  wrong-exponent anchor `v^{-2}` counts 0, so the anchor guard is not vacuous.
- `G3-edited`: POST differs from PRE **before** any battery is run (the join-guard
  self-test lesson).
- `G4-*`: delta exactly -6 bytes, CRLF count unchanged at 415, no lone LF, no BOM,
  POST anchor count 1 and PRE anchor count 0.
- `G5-*`: backslash survival, 6 before and 6 after, plus four token checks.
  **Control `G5-CTRL`:** a deliberately escape-eaten variant (`\delta` -> `delta`)
  loses backslashes and is rejected.
- `G6-*`: no line of POST is longer than the corresponding PRE line; exactly line 90
  shortens, from 51 to 45 bytes; the file's longest line is unchanged at 116 bytes
  (line 22), so the edit cannot add a right-margin breach.
- `W-roundtrip`: the written spliced file re-reads byte-identical, 18576 B,
  sha1 `b2ef337f7098599616d2c1db1acfab1c1a81cb34`.

The script writes exactly one file, `chapters__ch10-lorentz-locking.tex.spliced.tex`,
inside this folder. It never writes to `chapters/` and runs no git command.

### 4. Compile certificate, out of repo, via `scripts/payload_kit.py`

```
python scripts/run_capped.py --timeout 150 -- python -u scripts/payload_kit.py cert C:/Users/redgi/cert-355r1 chapters/ch10-lorentz-locking.tex=proposals/355-ch10-diagonal-stabilizer-vfactor/chapters__ch10-lorentz-locking.tex.spliced.tex --keep --probe "is invariant only under the diagonal combination" --probe "and under no other"
```

Recorded output: `out-cert-post.txt`. **Expected invariant output: `CERT PASS`,
exit code 0.** Measured: sequence `rc=[0,0,0,0]`; undefined citations 0; undefined
references 0; multiply defined 0; bibtex `Warning--` 0; **Overfull hbox total 1, above
2.0pt 0, max 0.245pt** (identical to the baseline the ordinal-250 ledger entry records
for the post-353 tree, so the edit adds no box); `Output written: 734 pages`; both
probes found 1; throwaway-repo `git diff --check rc=0, 0 lines`; the injected
trailing-space control `rc=2 -> FIRED`.

PRE baseline, same command with no replacement argument:

```
python scripts/run_capped.py --timeout 150 -- python -u scripts/payload_kit.py cert C:/Users/redgi/cert-355r1-pre --keep --probe "is invariant only under the diagonal combination"
```

Recorded output: `out-cert-pre.txt`. **Expected: `CERT PASS`**, 734 pages, 5076166
bytes, Overfull total 1 / max 0.245pt.

**Differential certificate** (recorded in `out-cert-diff.txt`). `pdftotext` of the two
out-of-repo PDFs, both built from the same current working tree, differ on exactly one
line of 72310:

```
5214c5214
< − v−1δI B
---
> − δIB
```

with the surrounding rendered display reading, in POST,

```
is invariant only under the diagonal combination

αI J

=

− δIB

βBC

δC

J
```

So the compiled book changes in exactly the one place the byte-level guards predict,
and nowhere else in 734 pages.

**Scratch trees, disclosed.** The kit was run with `--keep`, so
`C:/Users/redgi/cert-355r1` and `C:/Users/redgi/cert-355r1-pre` remain on disk outside
the repository. CLAUDE.md asks that a scratch build be deleted afterwards; my `rm -rf`
of those two directories was **denied by the permission system**, and I did not attempt
to work around the denial. Both are outside the repository, so no repository file is
affected. The author or gatekeeper can remove them.

### Reproduction pack

```
cd C:/Users/redgi/Projects/namcg-lab@gpu

python scripts/run_capped.py --timeout 120 -- python -u -I proposals/355-ch10-diagonal-stabilizer-vfactor/verify_355.py
#   expect: "TOTAL: 32/32 checks PASS", "failed: none", rc=0
#   invariant: C3a prints "R[0,1]/beta[0,1] = v - 1"; C5a factors to (c^2 + c) [b1,b2]

python scripts/run_capped.py --timeout 120 -- python -u -I proposals/355-ch10-diagonal-stabilizer-vfactor/citations_355.py
#   expect: "ALL CITATION AND LABEL ASSERTIONS PASS", rc=0
#   invariant: every one of the 32 labels "defined 1"; eq:diagonal "referenced 1"

python scripts/run_capped.py --timeout 120 -- python -u -I proposals/355-ch10-diagonal-stabilizer-vfactor/pin_355.py
#   expect: "positive controls fired: 2/2", "guards failed: none", rc=0
#   invariants: PRE 18582 B / 415 CRLF / sha1 a13d4797891deb9a140f28fc5ef387ae6cd822e8
#               POST 18576 B / sha1 b2ef337f7098599616d2c1db1acfab1c1a81cb34, delta -6
#               "lines that grew: none"; "lines that shrank: [(90, 51, 45)]"

python scripts/run_capped.py --timeout 150 -- python -u scripts/payload_kit.py cert C:/Users/redgi/cert-355r1 chapters/ch10-lorentz-locking.tex=proposals/355-ch10-diagonal-stabilizer-vfactor/chapters__ch10-lorentz-locking.tex.spliced.tex --keep --probe "is invariant only under the diagonal combination" --probe "and under no other"
#   expect: "CERT PASS", rc=0, 734 pages, Overfull >2.0pt 0, max 0.245pt, control FIRED
```

The kit's own self-test, for the gatekeeper's benefit:
`python scripts/payload_kit.py selftest` (not run by me; the kit is shared tooling and
I read its `compile_cert` implementation at L328-L424 before use rather than
re-implementing it).

### Capped runs, disclosed

1. **First revision of `verify_355.py`** -
   `python scripts/run_capped.py --timeout 300 -- python -I proposals/355-ch10-diagonal-stabilizer-vfactor/verify_355.py`
   - **CAPPED, `rc=124`, wall 300.3 s, tree killed, no output** (stdout was buffered,
   so no partial progress survived). Cause: `sp.simplify` called entrywise on
   4x4 symbolic products, plus a 16x16 `sp.solve`. This run is recorded as
   non-terminating and was **replaced**, not left pending: the current revision uses
   `sp.expand` (every identity in the package is polynomial or rational in its
   symbols), replaces the 16x16 solve with a Jacobian-invertibility uniqueness
   argument (`J - v*I_16 = 0`, determinant `v^16`), evaluates the one trigonometric
   group-membership fact numerically at 40 digits, and runs unbuffered with `-u`.
   The replacement terminates in about 1.0 s.
2. **No other capped or dropped runs.** Every run recorded above terminated with
   `rc=0`. No background work is live: the one command the tool moved to the
   background (the capped run above) completed on its own at its 300 s cap and was
   polled to expiry.

### Two bugs in my own scripts, recorded because one produced a false PASS

- **Matrix aliasing (vacuous-guard class).** The first revision built generators with
  `X = Z4`, aliasing the module-level zero matrix, so every `rot`/`boost` call mutated
  the shared object and `sum(..., Z4)` accumulated. The consequence was not a crash:
  the `so(3,1)` basis assertion **passed on the corrupted object**, i.e. the guard was
  vacuous. Fixed by constructing a fresh `sp.zeros(4,4)` per generator. This is the
  fifth recorded instance of the vacuous-guard class and I report it rather than
  quietly fixing it.
- **Rotation sign and exponential.** With the corrupted basis I also had the rotation
  generator symmetric instead of antisymmetric in the mixed convention, and the
  rotation exponential with the wrong sign on the projector term
  (`(cos-1)R^2` instead of `(1-cos)R^2`). Both were caught by the C4c/C4d checks,
  which FAILED at max |entry| 0.316 before the fix and pass at 1.1e-41 after. The
  checks had teeth.

---

## Decisions Taken

Routine choices, decided here per the author directive, none of which changes a status,
priority or completion label, Chapter 17 scope, the critical-path set or a core
assumption.

1. **Edit form: delete the six bytes `v^{-1}`, keeping the delta slots.** Rejected:
   rewriting the right-hand side as `-\beta^I{}_J` (larger change to correct structure;
   the deltas display the locked-block restriction that L91's clause refers to and
   mirror `eq:Phi-inf`); rewriting the equation to display the cancellation
   `alpha v delta + v delta beta = 0 => alpha = -beta` (changes the equation's content
   and shape, which is a restatement rather than a correction); adding a clarifying
   clause about `v`-independence (scope creep for a factor error).
2. **No prose edit at L93-L94.** The phrase "rotate the locked axes together" is loose
   about the relative sign but admits a reading the corrected equation satisfies.
   Rejected: tightening it (not demonstrably false; larger change to correct text).
3. **No appH paragraph.** CLAUDE.md routes new *conditional* paragraphs to the
   problem-ledger appendix. This package adds no new conditional result: the corrected
   relation is an identity following from two definitions the chapter already states.
   A ledger paragraph would record mathematics the manuscript does not need. Rejected:
   adding an appH paragraph. The existing Claim G record lives in `scratch/scan-3a/`
   and `reports/ledger.md`, which are not mine to edit.
4. **Do not bundle the `thm:locking` item-2 frame-transformation question (R10).**
   Rejected: folding it in. It needs the polar decomposition and the Presentation-A/B
   coordinate identification (Problem C / D1 territory), I have not read those in
   full, and bundling would put an undischarged claim inside a certified 6-byte edit.
   Recorded as a routing lead with its boundary instead.
5. **Do not bundle the other five items of the ordinal-248 routing queue** (core
   definition defect, appI citation integrity, ch17 self-description, ch02-vs-ch04,
   Claim A trace-recall). They share no derivation, no evidence and no manuscript
   passage with `eq:diagonal`. `eq:diagonal` has exactly one use site, so the package
   is verifiable on its own.
6. **Report the ledger's "tied to ... Problem D1 on the critical path" phrasing as
   overstated** rather than adopting it, and report the dispatch's digest figures
   (14104 bytes / 1953 lines) as not matching measurement (14371 bytes / 267 lines).
   Rejected: silently repeating either figure.
7. **Run the certificate twice (PRE baseline and POST) rather than once.** Rejected:
   POST-only. The differential is what certifies that the *edit* is what changed in
   the PDF, and it costs 23 s.
8. **Leave the two out-of-repo cert scratch trees in place** after the permission
   system denied their removal, and disclose the paths, rather than attempting a
   workaround.

No `RESEARCHER-DECISION` or `PRIOR-CLAIM-ERROR` flag was handed to me with an output
path, so no advisory recommendation file is produced by this package.

---

## Milestone assessment

**MILESTONE trigger 3 applies**: "Finds that an already merged or accepted claim is
wrong (error in a merged paragraph, a sign/factor error, a false implication)." The
target is a factor error in a displayed equation already merged into
`chapters/ch10-lorentz-locking.tex`, recorded in the ledger's routing queue and not
yet integrated. Under the 2026-10-14 autonomous directive this does not stop the loop:
it is written up as a proposal and integrated after ACCEPT. The precedent in the
repository is exact: the ordinal-250 entry for 353 records "M3, PRIOR-CLAIM-ERROR.
Under the 2026-10-14 autonomous directive this does not stop the loop", and the
ordinal-248 entry for 352 records the same flag.

I note, for the gatekeeper rather than for myself, that MILESTONE's routine carve-out
("dimensional or sign corrections to non-load-bearing text") does **not** obviously
apply: `eq:diagonal` defines the unbroken subgroup in the chapter whose theorem is
stated under `ass:frame-lock`, and the printed relation contradicts the kernel statement
at `ch10` L161-L162. On the other side, the correction derives nothing, closes nothing
and moves no label, so it is not trigger 1, 2, 4 or 5. Whether an M3 factor correction
of this size counts as a milestone or as routine is the gatekeeper's call, and I do not
inflate it.

No other trigger applies. No status, priority or completion classification is proposed
anywhere (see below). No structural change to the NAMCG core is proposed. Spacetime
stays emergent: nothing in this package touches `ass:lorentzian`, the composite metric
or the emergence of `g`.

---

## Status-label recommendation

**None. No label change is warranted or proposed.**

The current critical-path set, re-derived this task from the two controlling sources
rather than recalled:

- **Chapter 17 criterion** (`ch17` L711-L753, `sec:ch17-done`): eight items, A (L722),
  B (L725), C (L729), D1 (L733), E (L739), F (L741), G-derived (L744), N (L748).
  `ch17` L706 makes H, I, J optional within their stated scopes.
- **CLAUDE.md rule 1** requires A, B, C, D1, E, F, G-derived and N at the current
  full-GR / matrix-derived scope, with H, I and J optional. **The two agree; no
  discrepancy.**
- **Problem-ledger appendix** (last; `app:status`): no separate D1 section exists.
  Problem D is `sec:status-D` at `appH` L8390-L8391 with ledger label L8393-L8397
  "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL." D1's
  criterion is `ch17` L733-L738 and its requirements appear at `ch17` L347-L352 and
  `appH` L8420-L8427. **Structural note reported, not a discrepancy in status:** the
  appendix records D1 inside the Problem D section.

Affected labels: **none**. Problem D, Problem D1, Problem C, Problem F and Problem N
keep their current labels. The correction changes no premise, discharges no assumption
(`ass:frame-lock` and `ass:nondeg` remain assumed, as `appH` L9346 and L9349 each
state), and derives no step. `ch17` L340's "Generator counting is closed conditionally"
remains exactly as accurate after the edit as before it, because the count is unchanged.

---

## Author decision needed

**None.**

The single edit is inside `chapters/`, which the integrator is authorized to edit under
hard rule 4; it touches no file in `figs/` or `frontmatter/`, so the write-scope
question that blocked 353 for eleven days does not arise here. No label, scope,
priority or core-assumption change is proposed. No `RESEARCHER-DECISION` was handed to
me.

---

## Remaining open step

For **this package's target**, the only remaining step is integration: apply the
six-byte deletion at `ch10` L90 after a gatekeeper ACCEPT, with CRLF preserved and
UTF-8 no BOM, then re-run `scripts/build_check.py` and confirm the Overfull figure is
still total 1 / max 0.245pt / 0 above 2pt and that the PDF differential against the
pre-integration build is confined to the `eq:diagonal` display.

For the **programme**, nothing here advances any missing step. The steps that remain
open, quoted from the current sources:

- Problem D1 (`ch17` L733-L738): "an `SO(3,1)` gauge symmetry is derived from the
  matrix algebra and condensate, with the `\omega,A_\mu,B` and ghost operators
  specified and the field content stated. The locked frame and its non-degeneracy on
  the claimed domain are derived, not assumed (Assumptions~`ass:frame-lock` and
  `ass:nondeg`)." Untouched by this package.
- Problem D (`appH` L8420-L8427): derive `SO(3,1)` from the matrix algebra alone, and
  derive the effective dynamics of the independent diagonal connection or retain it as
  unresolved field content. Untouched.
- The routing lead I record and do not pursue (R10): whether `thm:locking` item 2's
  claim that the Repair~II frame "transforms only under the diagonal local Lorentz
  group, as a vierbein" (`ch10` L186-L189, proof L203-L204) is correct as stated,
  given `Omega = Lambda^{-1}` on the stabilizer. Boundary: this needs `eq:polar`
  (`ch04` L61-L64), the Repair~II identification of `Phi^A{}_\mu`, and the
  Presentation-A/B index question of Problem C / D1 (`appH` L8347, L8387). It is not
  claimed to be an error, and this package neither supports nor refutes it.

---

## Special instructions for the gatekeeper

**Scope limits. What must not be asserted after integration.**

1. The correction must not be described as deriving the stabilizer, the locking, the
   Goldstone count, or anything about `G_int`. The corrected relation is an identity
   that follows from `eq:Phi-transform` and `eq:Phi-inf` at `eq:vac-lock`; the locking
   itself remains `ass:frame-lock` and `ass:local-lorentz`, both assumed.
2. It must not be described as touching, gating or advancing Problem D1 or the
   critical path. The supported statement is: it is located in the chapter carrying
   `ass:frame-lock`, in the displayed formula that the problem-ledger appendix routes
   the generator count through (`appH` L8399-L8400). The ledger's ordinal-250 phrasing
   "tied to the frame-lock assumption and Problem D1 on the critical path" is stronger
   than the evidence and I report it as a discrepancy.
3. It must not be described as resolving `thm:locking` item 2 (R10). That question is
   explicitly not adjudicated.
4. It must not be described as settling the unlocked-block stabilizer when `G_int` is
   larger than `SO(3,1)` (`ch10` L120-L122). My derivation gives the locked-block
   condition, which is exactly what `eq:diagonal`'s restriction clause states.
5. It must not be described as a `v=1` units issue. In `v=1` units the factor would be
   invisible (`ch04` L136); the defect is an inserted factor, not a missing one.
6. No closure language of any kind. The edit adds no text beyond the deletion, so this
   is largely automatic, but the integration report should not add a sentence claiming
   coherence gain beyond what R6 establishes (the printed relation contradicted
   `ch10` L161-L162; the corrected one does not).

**What to re-check.**

- The PRE pin: 18582 B, 415 CRLF, 0 lone LF, no BOM,
  sha1 `a13d4797891deb9a140f28fc5ef387ae6cd822e8`. If the tree has moved, re-measure
  before anchoring; my anchors are content anchors, not line numbers, but the line
  numbers in this proposal are L89-L91 as of this pin.
- The anchor occurs exactly once (3-line form) and the POST line occurs zero times.
  Both are asserted by `pin_355.py` with a positive control.
- The mathematics is three lines (R3). The sympy run is a check on my algebra and on
  the four supporting identities, not a proof. In particular please re-derive R3
  independently and check the `so(3,1)` mixed-index basis convention stated under
  script 1, since a wrong convention there would not change the conclusion (the
  conclusion is convention-free: `delta Phi = v(alpha+beta)` holds for any basis) but
  would make my printed component values unreadable.
- The C5 subalgebra claim: `-c = c^2` gives `c in {0,-1}`, and with `c = v^{-1}` that
  is `v = -1`. Please check that I have not mixed up the direction of the graph map
  (`phi_c(beta) = -c beta`), since the printed relation is `alpha = -v^{-1} beta`.
- The certificate differential: one line of 72310 changes. If your run produces more,
  the tree has moved.
- My two script bugs under "Two bugs in my own scripts". In particular the vacuous
  basis assertion: please confirm the current script's basis check has teeth, e.g. by
  perturbing one generator out of `so(3,1)` and confirming the assertion fires. I did
  not run that perturbation.

** artefacts in this folder.** `proposal-r1.md`, `verify_355.py`, `out-verify.txt`,
`citations_355.py`, `out-citations.txt`, `patch_citations_355.py`, `pin_355.py`,
`out-pin.txt`, `out-cert-post.txt`, `out-cert-pre.txt`, `out-cert-diff.txt`,
`chapters__ch10-lorentz-locking.tex.spliced.tex` (the POST bytes, 18576 B).

**Outside the repository, left in place because removal was denied.**
`C:/Users/redgi/cert-355r1` and `C:/Users/redgi/cert-355r1-pre` (the two kit cert
scratch trees, each containing a full out-of-repo copy of the book and a built PDF).

---

## What is NOT established

Stated plainly, because the honest result could have been "nothing is wrong" and the
opposite risk is overclaiming a six-byte fix.

1. **Nothing is derived that was not already derivable from the manuscript's own
   definitions.** R3 is three lines of substitution. The package's value is that a
   merged display is wrong and that three other sites in the same book already use the
   correct relation.
2. **No problem is closed.** Problem D, D1, C, F and N keep their labels. `ass:frame-lock`
   and `ass:nondeg` remain assumed. `ch17` L714-L719's DERIVED bar is not approached.
3. **The locking is not derived.** That `G_int` contains an `so(3,1)` subalgebra acting
   on the locked indices (`ch10` L94-L97) is a hypothesis of the corrected statement,
   not a conclusion of it. `appH` L9337 records that the expectation value of `eq:VEV`
   is gauge-covariant and that Elitzur's theorem and Fradkin-Shenker bear on the
   reading; none of that is touched here.
4. **The Goldstone count is unchanged, not improved.** `6+6-6=6` holds before and
   after. `prop:goldstone-count` was never wrong; only the formula defining the
   stabilizer was.
5. **The frame's transformation law is not settled** (R10). `thm:locking` item 2 is
   neither validated nor invalidated by this package.
6. **The unlocked block is not treated.** For `G_int` larger than `SO(3,1)`, the extra
   Goldstones of `ch10` L120-L122 and `ass:locked-block` (ch05 L72) are outside the
   scope of the invariance condition I derived, which is the locked-block condition
   that `eq:diagonal` itself claims to state.
7. **No dynamics, spectrum, mass, torsion or `G_eff` statement follows.** `ch10` L164-L175
   and L219-L237 already say so and remain accurate.
8. **The provenance of the error is conjectural** (R7 last paragraph). I have no
   evidence about how the `v^{-1}` got there.
9. **The `v=1` question is not a defence.** If someone argues the printed equation is
   in `v=1` units, note that in those units `v^{-1}=1` and the factor would not be
   printed at all; the argument runs against the printed text.
10. **Two records outside my folder are stale or overstated and I could not fix
    them:** `reports/ledger.md` ordinal-250 item (4) ("tied to ... Problem D1 on the
    critical path"), and the dispatch brief's digest figures. Both are reported above
    rather than edited.