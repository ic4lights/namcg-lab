# Proposal 226-b-pstar-smooth-class-without-regularity, round 1

## Result

Within the recorded linear \(P_\ast\) framework (items 220-224, quotable record, not re-proved), on the
chart minus the rotation axis \(r^2=0\), with \(\bar\Theta\) invertible and the rotation-invariant ansatz:

1. **Bounded no-go (new, exact).** The angular profile \((A,C,B_3,B_4)=(p_0/r^2,0,0,0)\), i.e.
   \(\varpi=p_0\,\mathrm d\theta\) with \(\mathrm d\theta=(x^1\mathrm dx^2-x^2\mathrm dx^1)/r^2\), satisfies
   **all 81** \(P_\ast\) residuals identically on \(r^2>0\) (it is closed: \(\mathrm d\varpi=0\) forces
   \(\delta\Theta=0\), \(\delta\rho=0\)), yet \(A\) is non-constant and the profile lies outside
   \(\mathrm{span}\{r\}\oplus G\). Hence the **unqualified smooth-class direct sum is false** on the class
   without regularity at \(r^2=0\). The failure is exactly the one-dimensional angular cohomology residue:
   \(\mathrm d\theta\) is closed on \(r^2>0\) and not exact (loop integral \(2\pi\)).
2. **Classification (new, exact).** For \(A=p(x^3,x^4)/r^2\), \(C=B_3=B_4=0\), \(p\) smooth, the four metric
   residuals are exact nonzero multiples of \(x^2\partial_4p/r^2\), \(x^2\partial_3p/r^2\), \(x^1\partial_4p/r^2\),
   \(x^1\partial_3p/r^2\); the metric conditions therefore force \(\partial_3p=\partial_4p=0\) pointwise, so
   \(p\) is constant. In this family the only \(1/r^2\)-pole solutions of the **full** system are exactly the
   angular class (pointwise classification, not a degree-truncation artifact; confirmed at the coefficient
   level for \(\deg p\le 2\): nullity 1, null direction \(p=\mathrm{const}\)).
3. **Record sharpening (new).** The recorded teeth \(A=x^3/r^2\) are **not** full-system solutions: they
   violate the metric conditions (a genuine \(x^2\)-parity obstruction; \(\mathrm dG[0,3]\) has odd part
   \(-\theta_1^2\theta_2 x^2/r^2\neq0\) while the \((0,3)\) condition requires even). The full-system failure
   is the cohomology class of (1), not the analytic teeth. The item-223 teeth clause (coupling-level, scoped)
   stays true and is not overturned.
4. **Replacement hypothesis (the derivation-first prize; conditional).** The hypothesis \((\ast)\):
   "\(r^2A\) extends continuously to the axis with value \(0\)" is **strictly weaker** than regularity at
   \(r^2=0\) as a class hypothesis (e.g. \(A=x^3/\sqrt{r^2}\) satisfies \((\ast)\) but is unbounded), and
   under it the item-224 structural chain runs verbatim with the regularity step replaced by the limit step
   \(r^2A\to0\): the coupling and \(\delta\rho=0\) force \(r^2A\) affine in \(r^2\), the coupling mechanism
   forces the slope constant, \((\ast)\) forces the intercept zero, \(A\) is constant, \(\delta\rho=0\) fixes
   the closed-gauge weight, and the difference from the corresponding multiple of \(r\) is closed. Hence on
   the chart minus the axis \(\mathrm{null}(P_\ast)=\mathrm{span}\{r\}\oplus G\) with \(G\) the closed-gauge
   modes there.

**Not closure.** Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL; the Missing step
(\(\delta S_D=0\)) is untouched. Items (1)-(3) are exact derivations within the linear framework; item (4) is
a conditional result whose hypothesis \((\ast)\) is itself not derived here. Input (I) (the
Osterwalder-Schrader reconstruction selecting \(P_\ast\)) stays a hypothesis; the item-225 OS-vs-Krein/BRST
fork is neither resolved, presumed, nor leaned on.

## Target and status

- **Problem:** B (reduced-density-matrix stationarity / the linear \(P_\ast\) system), chain-3 edge
  `B.nonblock-h2-pstar-smooth-class-without-regularity-hypothesis` (frontier.yaml sha1
  `3b9bdc558a0292a76aed7b1fe1de75691b3c864d`, 2,903,258 B; edge record read in full).
- **Current status (problem-ledger appendix, `chapters/appH-microscopic-proofs.tex` L2202-2205, verified
  live):** "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL." Unchanged by this
  package; no label edit proposed or made.
- **Original target (edge record):** the smooth-class null-space direct sum of item 224 - for smooth profiles,
  \(\mathrm{null}(P_*)=\mathrm{span}\{r\}\,(+)G_d\), \(r=(-\theta_2/(2\theta_1),0,0,x^3)\), nullity
  \(C(d+4,3)\) - currently CONDITIONAL on regularity at \(r^2=0\) (hypothesis at appH L2768): prove the
  direct sum **without** the regularity hypothesis, **or derive a replacement** for it, **or record a precise
  bounded no-go** showing exactly which profile classes break the decomposition. The edge was marked
  closable_now UNCONDITIONAL "as a scoped derivation package"; route shape review-named (review-223-r1 item 5:
  classify axis-singular profiles, leading-singularity classification).
- **Dependencies (do-not-re-prove, used as record):** item 220 (the \(P_\ast\) system: 81 residuals =
  1 \(\delta\rho\) + 16 metric + 64 coupling, linear in jets), item 221 (linear solution space; the chain:
  coupling mechanism, \(\delta\rho\)-differentiation \(\Rightarrow\partial_{r^2}^2(r^2A)=0\), \(R_3=R_4=0\)
  slice evaluation), item 222 (formal profiles), item 223 (smooth-class Claim 8, conditional on regularity;
  teeth), item 224 (null-space decomposition; conditional smooth analogue L2768), item 217 class (P), item 218
  Lemma O, TIE-3, LINEAR framing permanent.
- **Classification of this package's headline:** PROGRAMME-CONDITIONAL (item 4 is conditional on \((\ast)\);
  items 1-3 are exact but are a bounded no-go and a classification, not the closure of the original target).

## Source reading

**Digest + targeted reads.** Digest status: the tree is permanently dirty, so `make_digest --check` is not
relied on (recorded memory); pins were re-hashed live before anchor-critical work. Read in full this session:

- `reports/graph/frontier.yaml` (sha1 `3b9bdc558a0292a76aed7b1fe1de75691b3c864d`, 2,903,258 B) - the target
  edge record and the `recommended_next_target_post225` block.
- `chapters/appH-microscopic-proofs.tex` (sha1 `d39752ea2e28b887f800e1f73129dc4c80562bcf`, 1,350,461 B,
  6,769 CRLF lines, status-sentence count 21) - L2688-2817 (the chain-3 record: item-221 paragraph
  L2732-2741, item-222 L2742-2751, item-223 L2752-2762 with teeth L2757 and mechanism L2755-2756, item-224
  L2763-2772 with the conditional smooth analogue L2768), the Problem-B ledger label L2202-2205, the
  Missing-step paragraph L2225-2234, and the anchor paragraph L2773.
- `chapters/ch17-agenda.tex` L118-137 (Problem B criterion) and L665-686 (the `ass:dictionary` gating
  L671-676: a derivation of B or F invoking `ass:dictionary` is DERIVED only after Problem A is).
- `reports/ledger.md` (sha1 `86370637c5f5a523427319fc6eac2e4554adfa04`) - `## 221` (L6409-6471), `## 223`
  (L6540-6647), `## 224` (L6648-6763) read in full; `## 225` noted for context only (fork live).
- `proposals/223-.../verify_smooth.py` (residual machinery), `proposals/221-.../pstar_nullspace.py`
  (`buildA`/`residualsA`: the 81 residuals; Method A/B conventions), `proposals/224-.../review-r3.md`
  (avenue 3, L70; recommended-disposition pins), `proposals/223-.../review-r1.md` item 5 (L98),
  `proposals/224-.../splice224_r3.py` and `cert224_r3.py` (the splice/cert pattern this package follows).

No file was unreadable. No full scan is claimed.

## Research and reasoning

**Framework (record).** 0-based chart indices \(X=[x^1,x^2,x^3,x^4]\), \(S:=r^2=(x^1)^2+(x^2)^2\). Constant
block \(\bar\Theta\) (\(\bar\Theta^{01}=\theta_1\), \(\bar\Theta^{23}=\theta_2\)), invertible
(\(\theta_1\theta_2\neq0\)). Rotation-invariant ansatz
\(\varpi=A(x^1\mathrm dx^2-x^2\mathrm dx^1)+C(x^1\mathrm dx^1+x^2\mathrm dx^2)+B_3\mathrm dx^3+B_4\mathrm dx^4\),
\(A,C,B_3,B_4\) functions of \((S,x^3,x^4)\), first order in \(\varepsilon\). The \(P_\ast\) system is the
conjunction of \(\delta\rho=0\), the 16 metric reflection residuals
\(\mathrm dG[a,b]=P_aP_b\,\mathrm dG[a,b](\sigma x)\), and the 64 coupling residuals, total 81, linear in the
jets (item-220/221 record; `pstar_nullspace.py` `buildA`/`residualsA`, Method A: \(S\) substituted, plain
partials). \(\delta\Theta=-\bar\Theta(\mathrm d\varpi)\bar\Theta\), so the **entire system is linear in
\(\mathrm d\varpi\)**: every closed profile (\(\mathrm d\varpi=0\)) is a full-system solution.

**The no-go witness (1).** On the chart minus the axis, \(\mathrm d\theta=(x^1\mathrm dx^2-x^2\mathrm
dx^1)/S\) is the closed non-exact angular 1-form (in the ansatz: the profile \((1/S,0,0,0)\)). The profile
\((p_0/S,0,0,0)=p_0\,\mathrm d\theta\) has \(\mathrm d\varpi=0\), hence \(\delta\Theta=0\), \(\delta\rho=0\),
\(\mathrm dG=0\), \(N=0\): all 81 residuals vanish identically on \(S>0\) (verified symbolically, exact). But
\(A=p_0/S\) is non-constant (\(\partial_S A=-p_0/S^2\neq0\)) while every element of \(\mathrm{span}\{r\}\oplus
G\) has \(A\) constant (\(G\) requires \(A=0\) by definition; \(r\) has \(A=-\theta_2/(2\theta_1)\)). So the
unqualified direct sum fails. The failure is cohomological, not analytic: \(\oint_{\text{axis}}\mathrm
d\theta=2\pi\neq0\) while any exact form integrates to 0 (both verified). The angular class is a genuine
one-dimensional residue (\(H^1\) of the chart minus the axis in the ansatz). **This class is not in the
record** (grep: no "angular"/"cohomolog"/"non-exact" in the \(P_\ast\) context in `ledger.md` or appH) - new
content.

**The classification (2).** For \(A=p(x^3,x^4)/S\), \(C=B_3=B_4=0\), the four metric residuals compute
exactly (verified for general smooth \(p\)):
\[\mathrm{met}_{02}=+2\theta_1^2\theta_2 x^2\partial_4p/S,\quad \mathrm{met}_{03}=-2\theta_1^2\theta_2
x^2\partial_3p/S,\quad \mathrm{met}_{12}=-2\theta_1^2\theta_2 x^1\partial_4p/S,\quad \mathrm{met}_{13}=+2
\theta_1^2\theta_2 x^1\partial_3p/S.\]
The coefficients \(2\theta_1^2\theta_2 x^2/S\), \(2\theta_1^2\theta_2 x^1/S\) are nonzero off the slices
\(x^2=0\), \(x^1=0\) (and \(\theta_1\theta_2\neq0\)), so the metric conditions force \(\partial_3p=\partial_4
p=0\), hence \(p=\mathrm{const}\) on each connected component. Confirmed at the coefficient level for
\(\deg p\le2\): the 81-residual system has nullity 1 with null direction exactly \(p=\mathrm{const}\). So the
A-channel full-system \(1/S\)-pole solutions are exactly the angular class.

**The teeth sharpening (3).** The teeth \(A=x^3/S\) satisfy all 64 coupling residuals and \(\delta\rho\) (the
recorded teeth, confirmed) but violate the metric conditions (\(\mathrm{met}_{03},\mathrm{met}_{13}\) and
transposes; parity obstruction). So they are not full-system solutions; the recorded teeth witness the
necessity of an axis condition at the coupling level, while the full-system failure is the cohomology class
of (1). The item-223 teeth clause is scoped to the coupling step and stays true.

**The replacement hypothesis (4).** The item-221 chain, run without regularity, is exact up to its final
step: coupling \(\Rightarrow\partial_S(SR_1)=0\) (from \(\mathrm{Res}(3,0,1)=4\theta_1^2\theta_2[R_1+
S\partial_SR_1]\), item-223 record) and \(R_3=R_4=0\) (slice evaluation, no regularity); \(R_3=R_4=0\)
\(\Rightarrow\partial_S\delta\omega_{34}=0\) (cross-derivative, item-221 record); \(\delta\rho\)
differentiated \(\Rightarrow\partial_S^2(SA)=0\) (item-221 licensing record) \(\Rightarrow SA=p(x^3,x^4)+
Sq(x^3,x^4)\); the coupling mechanism \(\Rightarrow SR_1=\partial_3p+S\partial_3q\) is \(S\)-independent
\(\Rightarrow\partial_3q=\partial_4q=0\Rightarrow q=q_0\) constant. The **only** step that consumed
regularity was \(p=0\). Replacing it by \((\ast)\) (\(SA\to0\) continuously on the axis) gives \(p=0\),
\(A=q_0\) constant; \(\delta\rho=0\) then fixes \(\delta\omega_{34}=-2\theta_1q_0/\theta_2\), and the
difference from the corresponding multiple of \(r\) (weight \(\lambda=\delta\omega_{34}\)) has
\(\mathrm d\varpi=0\) and zero A-component under the solution-set constraints (verified, Method B
S-aware partials): a closed-gauge mode. Hence \(\mathrm{null}(P_\ast)=\mathrm{span}\{r\}\oplus G\) on the
chart minus the axis. \((\ast)\) is strictly weaker than regularity as a class hypothesis
(\(A=x^3/\sqrt S\) satisfies it, unbounded) and forces \(A\) constant on the solution set exactly as
regularity does.

**Assumptions.** (i) The recorded linear framework and the item-221 chain steps are used as record, not
re-proved. (ii) \(\bar\Theta\) invertible (\(\theta_1\theta_2\neq0\)). (iii) The domain is the chart minus
the axis (\(S>0\)); the axis itself is excluded. (iv) \((\ast)\) is a hypothesis in (4), not derived.
(v) Input (I) is a hypothesis; no reading of the item-225 fork is assumed.

**Literature.** None required: the result is within-core mathematics. The route shape (classify
axis-singular profiles, leading-singularity classification) is the review-named route of review-223-r1 item
5; no external source is cited or relied on.

**Comparison with the original target.** The original target (prove the direct sum without regularity, or
derive a replacement, or record a bounded no-go) is addressed on all three fronts simultaneously: the
unqualified direct sum is proved FALSE (bounded no-go, (1)); a replacement hypothesis is derived and shown
strictly weaker with a working proof ((4)); and the failure is classified exactly ((2),(3)). The original
target as an UNQUALIFIED statement is therefore not merely open but false; the reachable positive statement
is the \((\ast)\)-conditional direct sum, recorded as conditional.

## Claim classification

- (1) Angular profile solves all 81 residuals on \(S>0\): **established** (exact symbolic verification).
- (1) Angular profile outside \(\mathrm{span}\{r\}\oplus G\): **established** (A non-constant; G requires A=0).
- (1) Unqualified direct sum false on the no-regularity class: **established** (consequence of the two above,
  within the recorded framework).
- (2) \(\mathrm d\theta\) closed, loop integral \(2\pi\), non-exact: **established** (exact).
- (2) Metric classification forces \(p=\mathrm{const}\): **established** (exact identities + nonzero
  coefficients); the coefficient-level nullity-1 confirmation for \(\deg p\le2\): **established**.
- (3) Teeth violate the metric conditions, not full-system solutions: **established** (exact; parity
  obstruction).
- (4) \((\ast)\) strictly weaker than regularity as a class hypothesis: **established** (witness
  \(A=x^3/\sqrt S\), exact limits).
- (4) Under \((\ast)\) the chain runs and \(\mathrm{null}(P_\ast)=\mathrm{span}\{r\}\oplus G\) on the chart
  minus the axis: **conditional result** (hypothesis \((\ast)\); the item-221 chain steps are record).
- Input (I) (OS reconstruction selects \(P_\ast\)): **input/hypothesis** (unchanged; fork not resolved).
- The item-221 chain steps used in (4): **record** (items 221/223 as stated; not re-proved).

## Proposed changes

**One insert-only conditional paragraph** into `chapters/appH-microscopic-proofs.tex`, immediately before the
unique anchor paragraph (Order-\(\LUV^2\), "locality of the coupling on the replica cover", L2773), i.e. after
the item-224 paragraph (L2763-2772). No existing sentence is removed or replaced; no coherence fix is needed
(see "Decisions Taken").

- **Anchor (quoted, occurs exactly once, verified):** the line beginning
  `\paragraph{Order \(\LUV^2\): locality of the coupling on the replica cover and the Gauss-law edge sector`
  (L2773). The payload is inserted before it; the anchor line and everything after it stay byte-identical.
- **Boundary kept:** the item-224 paragraph's closing status sentence `Problem~B remains open and PROGRAMME
  CONDITIONAL.` (L2771) and the following blank line (L2772) stay; the payload supplies its own closer and
  blank line, so the blank-line join is preserved (the kit's canonical splice adds exactly the payload bytes).
- **Status sentence:** the payload contains exactly one scoped status sentence, verbatim
  `Problem~B remains open and PROGRAMME CONDITIONAL.` (file count 21 -> 22 after insertion).
- **Stale passages elsewhere:** none. The item-223 teeth clause (L2757) and the item-224 conditional smooth
  analogue (L2768) stay true under this result and are quoted unchanged (see "Decisions Taken" and "Special
  instructions").

The payload (ASCII-only, CRLF after normalization, no new `\label`/`\cite`, title carries "(conditional; not
closure)"):

```latex
\paragraph{The angular cohomology residue of the \(P_\ast\) null space on the chart minus the axis and the replacement for the regularity hypothesis (conditional; not closure).}
Keep the setting of the preceding paragraph: the Poisson limit, the Gaussian order, \(n_D=0\), \(\alpha=1\), first order in \(\varepsilon\) about the constant block \(\bar\Theta\), the rotation-invariant \(\varpi\) with \(A\), \(C\), \(B_3\), \(B_4\) functions of \((r^2,x^3,x^4)\), and \(\bar\Theta\) invertible, \(\det\bar\Theta=\theta_1^2\theta_2^2\), so that \(\theta_1\theta_2\neq0\). The \(P_\ast\) system is the conjunction of \(\delta\rho=0\), the two metric conditions and the \(P_\ast\) coupling conditions, linear in the jets of \(A\), \(C\), \(B_\beta\).
On the chart minus the rotation axis \(r^2=0\) the \(1\)-form \(\mathrm d\theta=(x^1\mathrm dx^2-x^2\mathrm dx^1)/r^2\) is closed and not exact (its loop integral around the axis is \(2\pi\)); in the ansatz it is the profile \((A,C,B_3,B_4)=(1/r^2,0,0,0)\). The profile \((p_0/r^2,0,0,0)\), \(p_0\) constant, therefore gives \(\varpi=p_0\,\mathrm d\theta\), satisfies every residual of the \(P_\ast\) system pointwise on \(r^2>0\) (exact: \(\mathrm d\varpi=0\) forces \(\delta\Theta=0\) and \(\delta\rho=0\)), yet \(A\) is non-constant and the profile lies outside the direct sum \(\mathrm{span}\{r\}\oplus G\): the unqualified smooth-class direct sum is false on the class without regularity at \(r^2=0\).
The failure is exactly one-dimensional. For \(A=p(x^3,x^4)/r^2\) with \(p\) smooth and \(C=B_3=B_4=0\), four of the metric residuals are exact nonzero multiples of \(x^2\partial_4p/r^2\), \(x^2\partial_3p/r^2\), \(x^1\partial_4p/r^2\) and \(x^1\partial_3p/r^2\), so the metric conditions force \(\partial_3p=\partial_4p=0\) and \(p\) is constant: in this family the only \(1/r^2\)-pole solutions of the full system are the angular class. The recorded teeth \(A=x^3/r^2\) also violate these metric residuals, so they are not full-system solutions.
The regularity hypothesis can be replaced by the weaker hypothesis \((\ast)\): \(r^2A\) extends continuously to the axis with value \(0\). Under \((\ast)\) the structural chain of the preceding paragraphs runs with the regularity step replaced by the limit step \(r^2A\to0\): the coupling and \(\delta\rho=0\) force \(r^2A\) to be affine in \(r^2\) with coefficients \(p(x^3,x^4)\), \(q(x^3,x^4)\), the coupling mechanism forces \(q\) constant, \((\ast)\) forces \(p=0\), so \(A\) is constant and \(\delta\rho=0\) fixes the closed-gauge weight, and the difference from the corresponding multiple of \(r\) has \(\mathrm d\varpi=0\). Hence on the chart minus the axis the null space is the direct sum \(\mathrm{span}\{r\}\oplus G\) with \(G\) the closed-gauge modes there; \((\ast)\) is strictly weaker than regularity at \(r^2=0\) as a class hypothesis (for example \(A=x^3/\sqrt{r^2}\) satisfies it but is unbounded) and forces \(A\) constant on the solution set exactly as regularity does.
These computations are input-free mathematics; their reading as a statement about the reduced density matrix takes as hypothesis the selection of \(P_\ast\) by the Osterwalder-Schrader reconstruction, as in the preceding paragraphs.
They do not treat second order, Dirac fields, edge modes or the measure of the matrix integral, and do not derive Assumption~\ref{ass:EE}.
Problem~B remains open and PROGRAMME CONDITIONAL.
```

Scope of the paragraph (what is not claimed): it does not claim the unqualified direct sum; it does not
derive \((\ast)\); it does not treat second order, Dirac fields, edge modes or the measure; it does not
resolve the item-225 fork; it does not change any status label; it does not derive `ass:EE`.

## Verification scripts

All scripts live in `proposals/226-b-pstar-smooth-class-without-regularity/` and run with `python -I` from
the repository root (exact sympy arithmetic; no command-line arguments except the cert's scratch dir).

| script | checks | expected invariant output |
|---|---|---|
| `explore_axis_singular.py` | 23 (E1-E6, broad exploration) | `ALL PASS`; saved in `explore_run_r1.txt` |
| `verify_direct_sum.py` | 25 (16 predicates + 9 fault-injection controls, V1-V7) | `ALL PASS`; saved in `verify_run_r1.txt` |
| `splice226_r1.py` | payload guards + 23 kit controls + 5 manual teeth; PRE pin; byte accounting | `payload guards: CLEAN`; every `CTRL-* FIRED`; `SPLICE226_r1 OK` |
| `cert226_r1.py` | out-of-repo pdflatex certificate + probes | `CERT226R1 PASS` |

**Reproduction pack.**

1. `python -I proposals/226-b-pstar-smooth-class-without-regularity/verify_direct_sum.py`
   - expected: 25 `PASS` lines, final line `ALL PASS`. Invariants: V1 `0 nonzero of 81`; V1-ctl
     `drho = -2/t2`; V4-b nonzero metric residuals `['met03','met13','met30','met31']`; V5-b coefficients
     nonzero; V5b null vector `[1,0,0,0,0,0]`; V6-ctl `Ap = q0`, `dal[0,1] = 2*q0`; V6b-a `7 nonzero
     residuals of 81`; V7-b limit `oo`; V7-ctl limit `x3`.
2. `python -I proposals/226-b-pstar-smooth-class-without-regularity/explore_axis_singular.py`
   - expected: 23 `PASS`, final line `ALL PASS` (the exploration behind the proposal; `explore_run_r1.txt`).
3. `python -I proposals/226-b-pstar-smooth-class-without-regularity/splice226_r1.py`
   - expected: `payload guards: CLEAN`; 23 `CTRL-* FIRED` (kit) + `CTRL-token FIRED chart minus the axis`,
     `CTRL-token FIRED regularity hypothesis`, `CTRL-overclaim-holds-without FIRED`,
     `CTRL-overclaim-arbitrary-profiles FIRED`, `CTRL-overclaim-unconditional FIRED`;
     `PRE sha1 d39752ea2e28b887f800e1f73129dc4c80562bcf 1350461 B`;
     `INS sha1 a547e7423527f5392165cc7d047aaace5a9c929b 3422 B`;
     `POST sha1 969868f3808857c3351b1ffa0e6d761311bc0b44 1353883 B`;
     `status exact-sentence count PRE 21 -> POST 22`;
     `byte accounting: POST 1353883 = PRE 1350461 + INS 3422`; `SPLICE226_r1 OK`.
     Writes `appH-spliced-r1.tex` (for the cert only; the manuscript is not touched).
4. `python -I proposals/226-b-pstar-smooth-class-without-regularity/cert226_r1.py <scratch-dir-outside-repo>`
   - expected: `CERT226R1 PASS`; `sequence: pdflatex; bibtex; pdflatex; pdflatex rc=[0, 0, 0, 0]`;
     `undefined citations: 0, undefined references: 0, multiply defined: 0`;
     `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt` (right-margin discipline: no box above 2pt);
     `Output written: 575 pages`; all 10 NEW probes `: 1`; all 4 present-controls `>= 1`; all 9
     absent-probes `: 0`; bytes-level injection teeth `True`; `git diff --check rc=0` with the injected
     trailing-space control `FIRED` (`rc=2`).
   - Probe note: `strictly weaker than regularity` was replaced by `weaker than regularity at` because
     pdftotext extracts the `st` ligature of `strictly` as `s<sqrt>strictly` in this build's fonts (a
     pdftotext artifact, not a manuscript problem; evidence in `probe-diag2.txt`). `unconditionally` (1 hit)
     and `arbitrary profiles` (2 hits) occur in pre-existing unrelated text, so they are payload-level
     guards only (as recorded for `for arbitrary profiles` in `cert224_r3.py`).

The kit's `payload guards` / `CTRL-*` / `PRE` / `INS` / `POST` lines are pasted above per the shared-tooling
convention. Tool output is a check, not a proof; the reasoning is in "Research and reasoning".

## Decisions Taken

- **Payload earned (yes).** The package derives a replacement hypothesis with a working proof (the
  derivation-first (a)-class prize) plus a precise bounded no-go/classification - not a routine restatement
  or a pure negative. An insert-only conditional paragraph is the minimal accurate record.
- **Insert-only, no coherence fixes.** The item-223 teeth clause (L2757, coupling-scoped) and the item-224
  conditional smooth analogue (L2768) stay TRUE under this result: the teeth clause is about the coupling
  step (the teeth do violate \(\partial_3A=0\) there) and the conditional analogue is confirmed and its
  hypothesis weakened. The payload records the sharpening (teeth are not full-system solutions) and the
  replacement (\((\ast)\) weaker) adjacently, so no rewrite of correct text is needed (minimal-text rule).
  Flagged for the gatekeeper in "Special instructions" (the "essential"-vs-"weakenable" reading).
- **\((\ast)\) chosen as the replacement** over alternatives: (i) boundedness of \(A\) (too strong - the
  angular class \(A=p_0/S\) is unbounded yet a solution, so boundedness would wrongly exclude it); (ii)
  \(r^2A\) bounded (too weak - it allows \(p=\mathrm{const}\neq0\), i.e. the angular class, which is exactly
  the no-go); (iii) \(r^2A\to0\) continuously (= \((\ast)\), exactly the limit step that replaces the
  regularity step and forces \(p=0\)). \((\ast)\) is the weakest of the three that kills the residue.
- **Classification scoped to the A-channel family honestly** (\(C=B_3=B_4=0\)): the B/C channel is handled by
  the exact \(R_3=R_4=0\) slice step and the closed-gauge definition (no regularity step needed there, per
  the record); a full no-regularity classification of the B/C channel is not claimed (recorded as a remaining
  open step).
- **The no-go is recorded as bounded, not as closing the direction** (author directive 2026-11-20): it rules
  out only the UNQUALIFIED direct sum on the no-regularity class; the \((\ast)\)-conditional direct sum is
  derived and kept alive.
- **Escape-survival guard corrected before the run:** the first draft of `splice226_r1.py` compared the
  payload to itself (vacuous); fixed to compare the source file to the normalized payload (the item-144
  lesson). The run above uses the corrected version.
- **Cert probe corrected after a diagnosed pdftotext artifact** (ligature), not after a manuscript problem;
  the compile was clean on the first run.

## Milestone assessment

**Routine** - no MILESTONE.md trigger clearly applies; the gatekeeper decides. Reasoning: (1) no step
required by the current Chapter 17 completion criterion is derived (Problem B's Missing step \(\delta S_D=0\)
is untouched; the \(P_\ast\) null-space direct sum is a chain-3 sub-result, not the Ch.17 step); (2) the
closest candidate is trigger 2 (a new no-go), but in a bounded form: it rules out only the UNQUALIFIED
direct sum, a statement the manuscript always presented as conditional on regularity (item-224 L2768), and
the package simultaneously derives a replacement hypothesis that keeps the route alive in weakened form - so
it does not "rule out a class of routes the manuscript currently keeps open" in the trigger's sense; (3) no
merged claim is wrong (the teeth clause and the conditional analogue stay true; the result sharpens, does
not overturn); (4) no status/priority/completion change is proposed; (5) no structural core change or
scope change making a dependency optional (\((\ast)\) enters only as a labelled conditional hypothesis). I
do not inflate the result to reach a trigger bar.

## Status-label recommendation

The current critical-path list, re-derived from the agenda and the problem-ledger appendix at the stated
full-GR / matrix-derived scope: Chapter 17 requires A, B, C, D1, E, F, G-derived and N; H, I, J remain
optional within their stated scopes. **Affected labels: none.** Problem B stays
OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL (appH L2203-2204, verified live); the Missing step
(\(\delta S_D=0\), L2225-2234) is untouched. This package adds a conditional sub-result and a bounded no-go
within B's linear system; it does not close, narrow or re-scope B. No label edit is proposed or made.

## Author decision needed

**None.** \((\ast)\) is recorded only as a labelled conditional hypothesis inside a conditional paragraph
(the standard vehicle for a weakened sufficient condition); it is not a core definition/assumption change,
not a scope change, and not a status change. The item-225 fork is untouched.

## Remaining open step

To close the original target (the smooth-class direct sum) one of the following is still required:

1. **Derive \((\ast)\) (or an equivalent axis condition) from the programme's own structure** - e.g. from the
   matrix integral's measure or the OS reconstruction's selection of \(P_\ast\). This touches input (I),
   which stays a hypothesis (item-225 fork live), so it is gated on that fork and is not attempted here.
2. **A full no-regularity classification of the B/C channel** (the package classifies the A-channel family
   \(C=B_3=B_4=0\); the B/C channel is handled by the exact \(R_3=R_4=0\) step and the closed-gauge
   definition, but a standalone no-regularity classification of \(C,B_3,B_4\) is not proved).
3. **The Missing step itself** (\(\delta S_D=0\) from the microscopic dynamics, appH L2225-2234) - unchanged
   by this package and the actual gate on Problem B's completion.

The unqualified direct sum is proved false, so it is not an open step: any closure must be conditional on
\((\ast)\) (or regularity) or must re-scope the target.

## Special instructions for the gatekeeper

- **Scope limits.** The no-go and classification are on the chart minus the axis (\(S>0\)) within the
  recorded rotation-invariant ansatz; the classification is to the A-channel family \(C=B_3=B_4=0\); the
  direct sum in (4) is conditional on \((\ast)\). Do not read any of these as the unqualified direct sum, as
  a closure of B, or as a full no-regularity classification of all channels.
- **What must not be asserted.** That the direct sum holds without any axis condition (FALSE - (1)); that
  \((\ast)\) is derived (it is a hypothesis); that the item-225 fork is resolved (it is not); that any status
  label changed (none did); that `ass:EE` is derived (it is not).
- **Coherence point to re-check.** L2757 says "The regularity hypothesis is essential". My payload says it
  "can be replaced by the weaker hypothesis \((\ast)\)". These are compatible under the natural reading
  (some axis condition is essential - witnessed by the teeth at the coupling level and by the angular class
  at the full-system level - and the specific hypothesis is weakenable), and the payload's replacement
  sentence explicitly corrects the "unweakenable" reading. Please confirm you read L2757 as staying true
  (it is coupling-scoped and the teeth do violate \(\partial_3A=0\) there). If you read "essential" as
  "cannot be weakened", a one-clause coherence fix to L2757 would be preferred over insert-only; I assess
  insert-only as correct and have made no edit to L2757.
- **What to re-derive.** The four metric-residual identities (V5-a) and their signs; the loop integral
  \(2\pi\) (V3-b); the teeth parity obstruction (V4-b); the chain steps used as record (the item-221/223
  mechanism and licensing identities); the decomposition algebra under \((\ast)\) (V6-b/c). The item-220/221
  81-residual code path is the recorded `pstar_nullspace.py` convention (Method A), copied unchanged.
- **Re-run order.** `verify_direct_sum.py` and `explore_axis_singular.py` (mathematics), then
  `splice226_r1.py` (mechanics; writes only `appH-spliced-r1.tex` in the proposal folder), then
  `cert226_r1.py <scratch-outside-repo>` (compile certificate). All four are in the reproduction pack above.