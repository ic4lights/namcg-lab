# Proposal 253-b-trace-bgp-on-shell, round 3

## r2 -> r3 diff summary

| Finding (review-r2) | Change | Where |
|---|---|---|
| N1 (blocking, record only) | Every quoted R2 invariant replaced by the values in the actual stdout of `verify253_r2.py`. I re-ran the script this round: rc 0, output byte-identical (EOL-normalised) to the stored `verify253_r2_output.txt`, sha1 dbc2bec25dd2b668dc757d289ad5e5e2b9f520f6. New script `check_quoted_r3.py` parses the stored outputs and asserts that every invariant quoted in this file equals the stored value to the quoted precision; it also asserts that the superseded r2 figures are absent and that the quoted file hashes match the files. Positive controls: a perturbed quote fires, an injected stale r2 figure fires, a wrong hash fires. | §Research F4; §Verification scripts (reproduction pack); new script |
| N2 (minor, optional) | **Adopted verbatim.** After "these symmetries" the payload now reads "(global rotations of the index \(\mu\) that preserve the action act within this class and give \(S_D=0\))". This required a regenerated payload under new r3 filenames; r2 files are untouched. New `verify253_r3.py` checks the claim at N = 2, 3, 4 (see R3). | payload para 1; new files |

Payload: INS 5,307 B / 70 CRLF -> **5,414 B / 71 CRLF**, sha1 6125e7caa1088b94cba0eed78e48172d5894b2de. The splice uses the same anchor and the same PRE. POST 314995f2... / 1,415,497 B -> **7aaf68cbafba727cf8f28688b60cfb18a9e159e7 / 1,415,604 B**. Apart from the parenthetical, the payload is identical to r2 after whitespace normalisation (a generator guard asserts this). The certificate was re-run: CERT PASS, 0 undefined, 0 Overfull, max 0.000pt.

Nothing else changes. The claims, the classification, the scope, the ranking of open avenues and the status line are the same as in r2.

## Result

The substance is unchanged from r2. In the normalised Gaussian conical-contact class at finite N, the setting is a configuration of the Yang--Mills and cubic terms of eq:Smatrix with background gauge fixing. The tip is carried by a fixed background displacement u, so P = DA(X)[u]. In this setting:

- (E2) S_D = -2 DGamma1(X)[u].
- (E3) d_eps S_D = Tr(G1 B G1 P) - Tr(G1 D2A[dX,u]) = -2 D2Gamma1(X)[dX,u]. This holds exactly, for any invertible A.
- (E4) On the linearised one-loop shell, d_eps S_D = 2 D2S[dX,u] - 2<dJ,u>.
  - For dJ = 0 this vanishes whenever u is a tree-Hessian zero mode.
  - Symmetry zero modes give S_D = 0. This covers translations, gauge modes at tree solutions and, new in r3, global rotations of mu that preserve the action.
  - Non-symmetry zero modes with S_D != 0 exist: the traceless common-diagonal deformations at commuting configurations.
  - On the physical one-loop shell, the statement holds for a ghost-weighted S_D. That quantity is not treated as an entropy.
- (E5, bounded companion with P fixed) The Fisher sign holds on the Euclidean section when A(X) is positive definite, for one sector or positive weights. It fails for indefinite A(X).

**Classification:** a conditional, correctly scoped sub-lemma (PROGRAMME-CONDITIONAL). It closes nothing.

## Target and status

- **Problem B** (appH `sec:status-B`). The generator checks that the status passage is byte-intact. It reads: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **Original target:** derive dS_D = 0 from the microscopic dynamics for the allowed fixed-volume variations, together with the area term. The derivation must not presuppose the emergent metric or use ass:dictionary. This target is unchanged from r2.
- **Dependencies and frontier mapping:** as r2 (F6 wording). The package relaxes review-252-r3 relaxation 2 (drop H2) jointly with relaxation 1 (H4).
- **Discrepancies:** none.

## Source reading

Digest + targeted reads.
- Live appH sha1 0dc6d437120c7cfbb92c6105a7d52646d00b4443 / 1,410,190 B equals PRE. The generator pins both.
- Read this round: review-r2.md, proposal-r2.md, JOURNAL.md, verify253_r2.py, the r2 generator and its output, and the payload source line 38 region.
- The r1/r2 targeted reads are relied on unchanged.
- No definition, assumption, scope or status passage is changed, so no full scan is needed. No unreadable files.

## Research and reasoning

r1 E1-E5 and the r2 sections F1-F6 stand; review-r2 re-derived them. Round-3 content follows.

### N1. Corrected R2 invariants (from the actual output)

`verify253_r2.py` R2, seed 2532, read from its stdout (identical to the stored file):

- **Non-symmetry commuting traceless diagonal zero mode.** S_D = -5.5007 (N=2 scalar), -22.649 (N=2 conn), -3.6191 (N=3 scalar), -14.214 (N=3 conn).
- **Teeth.** A generic u at the commuting solution gives |S_D| in the range 0.349-14.43 over the six sector/N cases. The six values are -0.8391, 14.43, -1.173 (N=2 scalar/conn/ghost) and 2.430, -11.50, 0.3491 (N=3).
- **Non-solution tooth.** At a non-solution the gauge mode is not a tree zero mode: |HS u|/|u| = 9.78 (N=2) and 10.3 (N=3).
- **Non-symmetry check.** The relative residual against span(translations, gauge) is 1.000 at both N.
- **R1 invariants** (unchanged, matching the review): form minimum eigenvalue -2.490 (N=2) and -175.8 (N=3) for the indefinite Euclidean connection operator, and -1.146 (N=2) and -4.868 (N=3) for the Lorentzian scalar operator.

Cause of the r2 mismatch: the quoted figures came from an earlier run, before R1 was switched from sampling to the exact quadratic-form test. That switch changed the RNG stream (JOURNAL round 2). The qualitative claims were not affected: all are sign/non-vanishing statements, and they pass in both runs.

### N2. Global rotations of mu act within the commuting class and give S_D = 0

**Derivation.** Let X be commuting, with diagonal X^a, and let R = exp(t omega) be a global linear map of the index, (RX)^a = R_ab X^b.

1. **The rotated configuration stays in the class.** RX is again diagonal in the same eigenbasis. So u = omega X is a common-diagonal deformation. Its trace part is a translation, which gives S_D = 0 (r2 F4). Its traceless part u0 therefore lies in the class of the payload sentence and has the same S_D.
2. **The operators are invariant when R preserves the action.** The Yang--Mills term and its connection operator with background gauge fixing are invariant under R in SO(4) (Euclidean) or SO(3,1) (eta-contraction). The same holds for the ghost operator and for the scalar operator sum_a eta_a ad(X^a)^2. Precisely:
   - A_scalar(RX) = A_scalar(X).
   - A_conn(RX) = (R (x) 1) A_conn(X) (R (x) 1)^T.

   The cubic term C_{abc}[X^a,X^b]X^c is invariant only if R preserves C. For a generic totally antisymmetric C, a generic rotation does not.
3. **S_D vanishes.** When R preserves the action, ln det A(e^{t omega} X) is independent of t. Hence S_D = -Tr(G DA[omega X]) = -d/dt ln det A(e^{t omega}X)|_0 = 0.
4. **These modes are tree zero modes.** They are diagonal deformations at a commuting solution (r2 F4). This is consistent: at a tree solution, the generators of action symmetries are zero modes of the tree Hessian.

So the class "traceless common-diagonal deformations" contains symmetry directions with S_D = 0. It is not exhausted by them. The class contains the traceless part of X itself (a dilation, not a rotation). By the r2 closed scalar formula, that direction gives S_D = -sum_{i != j} 2 sum_a (x_i^a - x_j^a)^2 / (sum_b (x_i^b - x_j^b)^2 + m^2) < 0 for any non-degenerate eigenvalues. Generic class elements likewise give S_D != 0 (teeth i, iii). At N = 2 the rotation directions span 3 of the 4 class dimensions (the complement of x-tilde in R^4), and the remaining direction is the dilation. "In general" in the payload refers to these directions. The parenthetical records this.

**Numerics.** `verify253_r3.py` (seed 2533) runs N = 2, 3, 4 at random commuting solutions.

- **kappa = 0.**
  - The rotation mode is diagonal, traceless and a tree zero mode, with |HS u| = 0.0.
  - S_D = 0 in the scalar, connection and ghost sectors; |S_D| <= 5.9e-15.
  - Tooth (i): a generic traceless diagonal u gives S_D = 1.3396, 1.9937, -5.6022.
  - Tooth (iii): a symmetric omega, which is not a rotation, gives S_D = 1.8587, -2.7247, -9.9234.
- **Generic cubic term.**
  - The rotation mode is still a tree zero mode at the commuting solution.
  - The scalar sector, which does not see C, gives S_D = 0.
  - Tooth (ii): the rotation does not preserve the action, and the connection-sector S_D is nonzero: 5.1382e-02, 4.1609e-01, -2.0299e-01.
  - This confirms the qualifier "that preserve the action".
- **Lorentzian scalar operator** (eta = diag(-1,1,1,1)).
  - A boost in the (0,1) plane gives S_D = 0 (|S_D| <= 1.4e-15).
  - Tooth: the Euclidean (0,1) rotation is not a symmetry of this operator and gives S_D = -1.9604e-01, -1.5949e+01, 7.5700e+00.
- **Summary line:** ALL R3 CHECKS PASSED (21 checks, 12 controls fired).

The gatekeeper's independent run (kappa = 0, Euclidean, N = 3) found the same: |Hu| = 0 and S_D of order 1e-13.

### Hypotheses and avenues

As r2, with one row updated:

| Hypothesis | Relaxation | Explored? | Outcome |
|---|---|---|---|
| u a symmetry zero mode | non-symmetry zero modes | yes (r2, r3) | Commuting moduli give S_D != 0 and a vanishing response for dJ = 0. The action-preserving rotations inside that class give S_D = 0 (r3). |

## Claim classification

As r2, plus one new claim. That a global rotation of mu which preserves the action gives a common-diagonal tree zero mode with S_D = 0 is **established**: the invariance argument above is exact, and the numerics at N = 2, 3, 4 agree. That a generic cubic term breaks this is **established** numerically for random C (tooth ii). The cubic term is left as an unspecified coefficient, and no claim is made about any particular C.

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`. This is a pure insertion; no existing text is replaced.

- **Anchor:** `\paragraph{The interface-deformed cone operator (model classification; not closure).}`. It is unique (count 1) at PRE L2448 and is preceded by a CRLF blank line.
- **Placement:** the payload goes immediately before the anchor, after the item-252 paragraph closing "...Problem~B remains open and PROGRAMME CONDITIONAL.".
- **POST:** the payload occupies L2448-2518 and the anchor moves to L2519.
- **Labels and citations:** `eq:Smatrix` (ch03) and `ass:EE` (ch06) exist once each. No new \label, \cite or bib change.

The r2 deviations from the gatekeeper snippets (i)-(iv) are kept; review-r2 found them accuracy-preserving. The only r3 change is the N2 parenthetical, verbatim.

```latex
\paragraph{The response with the tip carried by a displacement of the background, and its vanishing on the one-loop shell (derivation within the class; not closure).}
Keep the normalised class of the preceding paragraph at finite \(N\), with the Gaussian order taken
about a configuration \(X=(\hat X^\mu)\) of the Yang--Mills and cubic terms of
Equation~\eqref{eq:Smatrix}, background gauge fixing, and a constant regulator where one is needed
for each fluctuation operator \(A(X)\) to be invertible. These terms are polynomials of degree four
and three in the matrices, so the connection operator, the ghost operator and the operator
\(\sum_\mu[\hat X^\mu,[\hat X^\mu,\cdot\,]]\) of a scalar that enters only through commutators are
polynomials of degree at most two in \(X\), the cubic term contributing a part linear in \(X\); the
matter term of Equation~\eqref{eq:Smatrix} is not specified and is not covered. Write \(S\) for the
sum of these terms, \(\Gamma_1(X)=\tfrac12\ln\det A(X)\) for one sector and \(D\) for the derivative
along a displacement of \(X\), and let the tip operator be carried by a fixed displacement \(u\) of
the background,
\[
  P(X)=DA(X)[u] ,
\]
so that \(P\) changes with the background. This relaxes the hypothesis of the preceding paragraph that
\(P\) is independent of \(\varepsilon\). Then \(S_D=-\operatorname{Tr}(G_1P)=-2\,D\Gamma_1(X)[u]\), and for
\(X\mapsto X+\varepsilon\,\delta X\), with \(B=DA(X)[\delta X]\),
\[
  \partial_\varepsilon S_D
  =\operatorname{Tr}(G_1BG_1P)-\operatorname{Tr}\bigl(G_1\,D^2A[\delta X,u]\bigr)
  =-2\,D^2\Gamma_1(X)[\delta X,u]
\]
exactly, where \(D^2A\) does not depend on \(X\). The response is therefore minus twice the
linearisation at \(\delta X\) of the one-loop term \(D\Gamma_1\) of the field equation, paired with
the displacement that carries the tip.
It vanishes for every such \(u\) if and only if \(\delta X\) lies in the kernel of the Hessian of
\(\Gamma_1\). Every \(X\) solves the one-loop equation \(D(S+\Gamma_1)(X)=J\) for one source \(J\);
if \(\delta X\) solves the linearised equation with source \(\delta J\), then
\[
  \partial_\varepsilon S_D=2\,D^2S(X)[\delta X,u]-2\langle\delta J,u\rangle .
\]
For \(\delta J=0\) the response is \(2\langle\delta X,D^2S(X)\,u\rangle\), which vanishes for
every such \(\delta X\) whenever \(u\) is a zero mode of the tree-level Hessian; zero modes generated
by translations, and at tree-level solutions by gauge transformations, give
\(\operatorname{Tr}(G_1P)=0\) and hence \(S_D=0\). At a configuration of commuting matrices, which
solves the tree-level equation, the traceless deformations diagonal in a common eigenbasis are zero
modes of the tree-level Hessian that are not generated by these symmetries (global rotations of the
index \(\mu\) that preserve the action act within this class and give \(S_D=0\)), and they give
\(S_D\neq0\) in general. For the one-loop equation of the gauge-fixed action \(\Gamma_1\) contains
the ghost sector with weight \(-2\), and these statements then hold for \(S_D\) weighted alike,
which is not treated here as an entropy. The term in \(D^2S\) is absent for a cover whose action
also carries \(u\) at order \(\tfrac1n-n\), that is \(nS(X)+(\tfrac1n-n)\,DS(X)[u]\). There
\(\partial_\varepsilon S_D=-2\langle\delta J,u\rangle\), but also \(S_D=-2\langle J,u\rangle\), which
vanishes at every sourceless solution, so at finite \(N\) that cover carries no entropy there.

With \(P\) held fixed at its value at \(\varepsilon=0\), the response is
\[
  \operatorname{Tr}(G_1BG_1P)=-2\,D^2\Gamma_1(X)[\delta X,u]+\operatorname{Tr}\bigl(G_1\,D^2A[\delta X,u]\bigr).
\]
In the variables \(\xi=(X,X\otimes X)\), in which \(A\) is affine, it is \(-2\) times the mixed Hessian
of \(\Gamma_1\) in \(\xi\), and, on the Euclidean section \(\eta=\delta\) with \(A(X)\) positive
definite and for one sector or positive weights, that Hessian takes the value
\(-\tfrac12\operatorname{Tr}(G_1BG_1B)<0\) on the direction of every deformation with \(B\neq0\), so
that it has no null direction with \(B\neq0\); the sign fails for an indefinite \(A(X)\). With \(P\)
fixed, on the shell in \(X\) the response is the expression above for \(\partial_\varepsilon S_D\) plus
the term \(\operatorname{Tr}(G_1\,D^2A[\delta X,u])\), which the tip that moves with the background
removes. The identities were checked numerically at \(N=2,3,4\) for the scalar and connection
sectors with the cubic term, on the one-loop shell at \(N=2,3\), with a tree mass term added for
the instance with \(\delta J=0\), and the sign and zero-mode statements at \(N=2,3\).

These statements are for finite \(N\), the Gaussian order of the Yang--Mills and cubic terms with
background gauge fixing, first order in \(\varepsilon\), one sector or a sum of sectors with
\(\Gamma_1\) and \(S_D\) weighted alike, a tip of the stated form and the continuation in \(n\) of the
paragraph on the replica insertion identity. They do not show that the cover of
\(\operatorname{Tr}\rho_D^n\) has a tip of this form, do not identify \(u\) for that cover or show
that it is a zero mode of the tree-level Hessian, and do not use or identify the fixed-volume class. They do not treat
ghost-weighted sums as entropies or the Poisson limit, and they do not derive
Assumption~\ref{ass:EE}. Problem~B remains open and PROGRAMME
CONDITIONAL.

```

The numerical sentence ("the sign and zero-mode statements at \(N=2,3\)") is still accurate. R3 adds N = 4 for the rotation statement, which goes beyond that sentence and does not contradict it. I left the sentence unchanged to keep the diff minimal.

**Stale passages elsewhere:** none.

## Verification scripts

All files are in `proposals/253-b-trace-bgp-on-shell/`. The r1 and r2 files are unchanged.

| File | sha1 | Size | Content |
|---|---|---|---|
| `verify253.py` (r1) | d383f438a84a05a7dd8c4b2e09f1cc18d35e3921 | 22,796 B | T1-T6 |
| `verify253_r2.py` (r2) | 30e9ecf79761c34fa7088c8123bb8e23a41d1d8a | 11,427 B | R1, R2 |
| `verify253_r2_output.txt` (r2, stored) | dbc2bec25dd2b668dc757d289ad5e5e2b9f520f6 | 5,206 B | output; re-run identical |
| `verify253_r3.py` (new) | e36dde78da369b6aaaffe9b08634e4b9675e68c7 | 5,940 B | R3 (N2) |
| `verify253_r3_output.txt` | d3b68beafb0317a6440a0c6acd6f8b135755af86 | 3,244 B | its output |
| `gen_payload_253_r3.py` (new) | fcb9706969f081cd0c748d44b68bc32d7a5d0359 | 8,292 B | kit generator r3 |
| `gen_output_r3.txt` | beb365210abbf322626b2e42a65c5da01391078c | 1,780 B | generator output |
| `payload_src_r3.tex` | 1ff0ab0e07ce813c7d3c3446297ac91107c1e8a1 | 5,343 B | LF source |
| `payload_r3_crlf.tex` | 6125e7caa1088b94cba0eed78e48172d5894b2de | 5,414 B, 71 CRLF | CRLF payload |
| `appH-spliced-r3.tex` | 7aaf68cbafba727cf8f28688b60cfb18a9e159e7 | 1,415,604 B | spliced file |
| `cert_253_r3_output.txt` | 19460f2c6036eeb50dd35f9c3e004691227e177d | 764 B | compile certificate |
| `check_quoted_r3.py` (new) | 585c0433c94db4feebd66496756dda440c445798 | 5,700 B | N1 quote consistency (output: `check_quoted_r3_output.txt`) |

**r3 generator guards.** The r3 generator is the r2 generator with new filenames plus the following changes:
- The NEED list gains `\(\mu\)` and `\(S_D=0\)`.
- New guard (g), "N2-parenthetical":
  - The parenthetical must be present exactly once, directly after "these symmetries".
  - Its control fires on the r2 payload.
  - Assert: r3 equals r2 plus the parenthetical, whitespace-normalised. A control fires on an injected byte.
- All kit guards are retained (22 kit controls FIRED). So are the r2 extra guards, including backslash survival (\rho -> CR and \langle -> TAB controls), label words, single PROGRAMME, no label/cite, display balance (4) and the source line-length limit of 118 (<= 120).

Reproduction pack (repo root):

```
python proposals/253-b-trace-bgp-on-shell/verify253_r2.py
  -> ALL R2 CHECKS PASSED (42 checks, 12 controls fired)     [rc 0; stdout == verify253_r2_output.txt mod EOL]
     R1 indefinite Euclidean conn (m2=0.3): form min eig -2.490e+00 (N=2), -1.758e+02 (N=3)  CTRL-FIRED
     R1 indefinite Lorentzian scalar:       form min eig -1.146e+00 (N=2), -4.868e+00 (N=3)  CTRL-FIRED
     R2 commuting traceless diagonal zero mode: S_D = -5.5007, -22.649 (N=2), -3.6191, -14.214 (N=3)
     R2 generic-u teeth |S_D| 0.349-14.43; non-solution |HS u|/|u| = 9.78, 10.3
python proposals/253-b-trace-bgp-on-shell/verify253_r3.py
  -> ALL R3 CHECKS PASSED (21 checks, 12 controls fired)     [rc 0]
     R3 rotation mode S_D = 0 at kappa=0 (scalar, conn, ghost; N=2,3,4), |S_D| <= 5.9e-15
     R3 generic cubic: conn S_D of the rotation mode = 5.1382e-02, 4.1609e-01, -2.0299e-01  CTRL-FIRED
     R3 Lorentzian boost S_D = 0; Euclidean (0,1) rotation tooth CTRL-FIRED
python proposals/253-b-trace-bgp-on-shell/check_quoted_r3.py
  -> checked 30 quotes, 2 bounds, 10 stale tokens, 2 summary lines, 12 hashed files
     5 CTRL-FIRED (perturbed quote, stale r2 figure, wrong hash, r2 value swapped in, value comparison)
     ALL QUOTES MATCH STORED OUTPUT; controls fired (perturbed quote, stale r2 figure, wrong hash)
python proposals/253-b-trace-bgp-on-shell/verify253.py      (r1, unchanged)
  -> ALL CHECKS PASSED (97 checks, 27 controls fired)
python proposals/253-b-trace-bgp-on-shell/gen_payload_253_r3.py
  -> payload guards: CLEAN; 22 kit CTRL-FIRED; extra CTRL FIRED incl. review-wording and N2-parenthetical
     PRE   sha1 0dc6d437120c7cfbb92c6105a7d52646d00b4443  1410190 B
     INS   sha1 6125e7caa1088b94cba0eed78e48172d5894b2de  5414 B  CRLF=71
     POST  sha1 7aaf68cbafba727cf8f28688b60cfb18a9e159e7  1415604 B
     anchor PRE line 2448, POST line 2519; payload POST lines 2448-2518
     POST independently recomputed by slicing: MATCH
python scripts/payload_kit.py cert <scratch-outside-repo> \
   chapters/appH-microscopic-proofs.tex=proposals/253-b-trace-bgp-on-shell/appH-spliced-r3.tex \
   --probe "tip carried by a displacement" --probe "global rotations of the" --probe "commuting matrices"
  -> rc=[0, 0, 0, 0]; undefined citations 0, undefined references 0, multiply defined 0
     Overfull hbox: total 0, > 2.0pt 0, max 0.000pt; 593 pages; probes 1, 1, 10
     git diff --check rc=0; trailing-space control FIRED; CERT PASS
```

**Independent POST, computed outside the generator.**
- `pre[:i] + payload + pre[i:]` gives sha1 7aaf68cb... / 1,415,604 B, byte-equal to `appH-spliced-r3.tex`.
- The payload has CR 71 / LF 71 / CRLF 71, no BOM, is ASCII only and ends CRLF CRLF.
- The source equals the payload modulo EOL.

## Decisions Taken

1. **N2 adopted verbatim.** It makes the "not generated by these symmetries" sentence accurate about the symmetry content of the class, and it costs one source line. The right margin is clean: 0 Overfull boxes, max 0.000pt. The rejected alternative was to keep the r2 payload byte-identical, which would have been literally true but less precise.
2. **I did not change the numerical sentence** to mention N = 4 for the rotation check. This keeps the diff to the reviewed parenthetical only, and the existing sentence is accurate.
3. **Quote discipline.** `check_quoted_r3.py` makes the reproduction pack's numbers machine-checked against the stored outputs from now on.

## Milestone assessment

Routine.

## Status-label recommendation

The critical-path set is A, B, C, D1, E, F, G-derived, N (ch17 and the ledger). Problem B is unchanged: OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change.

## Author decision needed

None.

## Remaining open step

As r2, ranked derivation-first:

1. **Derive the tip form P = DA(X)[u] for an actual Tr rho_D^n cover**, with the candidate being the algebra replica.
   - What transfers: if the derived u is a non-symmetry tree zero mode, E4 gives dS_D = 0 on the dJ = 0 shell with S_D != 0.
   - r3 sharpens this: action-preserving rotations inside the commuting class do not qualify.
2. **Ghost/entropy weighting.** Find a gauge-invariant entropy assignment for the ghost sector.
3. **Singular (continuum) u.** Gated on F.
4. **Residual 2<dX, D2S u>** for the Poisson-structure cone u on the TT class.
5. **Fixed-volume class in fluctuation space.**
6. Record only: second order in eps; H1; the ghost-weighted Fisher sign.

## Special instructions for the gatekeeper

- **Do not assert** any of the following:
  - that dS_D = 0 is derived for the Tr rho_D^n cover;
  - that the replica u is a commuting modulus;
  - that commuting backgrounds carry geometry.
- **Re-run** `check_quoted_r3.py`, `verify253_r2.py` and `verify253_r3.py`. The quoted numbers above should be checked mechanically.
- **Confirm** that the r3 payload differs from the r2 payload only by the N2 parenthetical (guard g), and check the POST and the certificate.
