# Proposal 242-b-apex-channel-completion, round K=1

Frontier edge `B.nonblock-h2-apex-channel-completion` (Problem B, chain-3 head).
Proposed integration **ordinal 157**.

---

## Result

Two things are established, both inside the flat-cone per-ray class of
`eq:per-ray-bessel-sum` and the frozen item-241 conventions.

**(R1) The apex radial contribution on the limit-circle range is not
extension-dependent for the NAMCG data (facet (ii), discharged).**
For \(0\le\mu<1\) the radial operator is limit circle at the apex and the
indicial exponents under \(u=\sqrt r\,R\) are \(r^{1/2\pm\mu}\). The kinetic
energy \(\int_0^1|u'|^2\,\mathrm dr\) is finite for \(r^{1/2+\mu}\) and
infinite for \(r^{1/2-\mu}\) when \(\mu>0\), and at \(\mu=0\) the second
solution \(r^{1/2}\log r\) also has infinite energy. Since the one-loop
operator is the Friedrichs extension of the doubled-coefficient form (recorded
in the manuscript), and the form domain of a Friedrichs extension consists of
energy-finite functions, the branch \(R\sim r^{\mu}\) is selected and **no
self-adjoint extension at the apex remains free**. The radially traced Bessel
kernel of the representation vanishes like \(r^{\mu}\) at the apex, i.e. it is
the form-selected branch. This removes the "self-adjoint-extension dependence"
that the frontier edge lists under `requires_symbols` and that review-r2
avenue (ii) asked to be resolved.

**(R2) On the per-ray dilation sub-family the Bessel sum converges to an exact
closed form, and the certified root set is a rigidly shifted lattice.**
For \(\sigma=0\), \(\tau=(1+d,1-d)\) at \(n=1\),

\[\operatorname{tr}M(\mu)=\cos^2(\pi\mu)\Bigl(T+\tfrac1T\Bigr)
-\frac{2(1+d^2)}{T}\sin^2(\pi\mu),\qquad T=1-d^2,\]

so \(\operatorname{tr}M(\mu)=2\) is solved exactly by
\(\sin^2(\pi\mu)=d^4/(4+d^4)\), i.e. the certified roots are precisely
\(\{m\pm\delta\}_{m\in\mathbb Z}\) with
\(\sin(\pi\delta)=d^2/\sqrt{4+d^4}\). The positive roots are then exactly
\(\{|m+\delta|\}_{m\in\mathbb Z}\), which is the item-038 twisted lattice, and
hence

\[C_{\mathrm{ray}}(d)=\frac{B_2(\delta)}{2}-\frac1{12}
=\frac{\delta^2}{2}-\frac{\delta}{2},\qquad B_2(a)=a^2-a+\tfrac16,\]

verified to \(2.2\times10^{-14}\) for \(d=0.05,\dots,0.6\) with an adequate
root range. This is finite, it is the twisted uniform constant, and it reduces
to \(C(1,0)=0=\tfrac1{12}(1/1-1)\) as \(d\to0\). At \(n=2\) with
\(\tau=(1+d,1-d,1+d,1-d)\) the monodromy is \(M=Q^2\), so
\(\operatorname{tr}M=2\iff\operatorname{tr}Q=\pm2\), and the certified set is
a union of two rigidly shifted lattices with
\(\sin^2(\pi\mu)=d^4/(4+d^4)\) (integer sector) and
\(\cos^2(\pi\mu)=4d^2/(4+d^4)\) (half-integer sector). \(C_{\mathrm{ray}}\)
there is finite and \(X\)-independent to \(1.1\times10^{-13}\), and tends to
\(\tfrac1{12}(1/n-n)=-1/8\) as \(d\to0\).

**(R3) A computable criterion for the item-241 obstruction.** In the seven
families tested, a certified root lies in the zero cell \((0,1/(2n))\) — the
cell of the uniform cone's \(\mu=0\) channel — exactly when
\(\operatorname{tr}M(0)>2\). When it does, the radially traced term of that
root stands in for the uniform cone's \(\mathrm e^{-x}I_0(x)\) and the
item-241 deficit cancels; when it does not, the deficit stands and \(C_{\mathrm{ray}}\)
diverges as recorded.

**What is NOT established.** The success criterion of avenue (i) asked for a
finite \(C_{\mathrm{ray}}\) on *generic* certified data. R2 delivers this on a
one-parameter (respectively two-parameter) sub-family, not on generic data;
for the generic sets checked, \(\operatorname{tr}M(0)<2\), the zero cell is
empty and \(C_{\mathrm{ray}}(X)=-\sqrt{X/2\pi}+O(1)\) with a data-dependent
log coefficient, exactly as item-241 recorded. R3 is an empirical criterion
over seven families, not a theorem. The identification of the Bessel kernel as
*the* Friedrichs kernel in full is established only through its boundary
behaviour (R1), not by a resolvent comparison.

---

## Target and status

- **Problem:** B (replica Ward identity / per-ray heat-trace constant), in the
  flat-cone per-ray class.
- **Frontier edge:** `B.nonblock-h2-apex-channel-completion`,
  `rank: 10`, chain-3 head, `closable_now: false`.
- **Current status from the problem-ledger appendix** (`chapters/appH-microscopic-proofs.tex`
  L2202-2205 and the per-ray paragraphs L2475-2489):
  `Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.`
- **Original target:** the per-ray heat-trace constant must be obtained from
  the matrix-derived transmission data, i.e. a spectral or trace input on the
  certified roots that yields \(C_{\mathrm{ray}}\) and feeds the area
  response.
- **Recorded missing step of Problem B** (L2225-2234): fixed-volume
  stationarity of the tensor block. **Not this package.**
- **Classification of this package:** PROGRAMME-CONDITIONAL input. Nothing
  here closes the missing step.
- **Dependencies:** item-241 (the frozen conventions and the bounded
  obstruction), item-038 (the twisted-cone constant
  \(C(n,a)=B_2(a)/(2n)-n/12\)), item-240/item-237 (the ray transmission data
  and the form-domain selection at the rays).

---

## Source reading

**Digest + targeted reads.** The digest `scratch/digest.md` was read (pin
`59e0ddf0…`, 28,213 B). Targeted full reads: the Problem B ledger block and
per-ray paragraphs `chapters/appH-microscopic-proofs.tex` L2195-2514 and
L2540-2619; the frontier record of the edge in `reports/graph/frontier.yaml`
from L4308; `reports/sme-scout-20261219-0359.md` L140-215;
`proposals/241-b-per-ray-area-response/review-r1.md`, `review-r2.md`,
`proposal-r2.md`; `proposals/241-b-per-ray-area-response/verify241_r1.py`
(the frozen conventions); `proposals/241-b-per-ray-area-response/cert241_r2.py`
(the compile-certificate pattern); `proposals/038-lambda2-frame-entropy/s2_twisted_cone_constant.py`;
`reports/ledger.md` L8022-8131. `chapters/appH-microscopic-proofs.tex` is
pinned at sha1 `817b678badc8904ef0369c732b73d6e44f8590b2`, 1,376,052 B,
7,033 CRLF, 0 lone LF — matching the POST recorded in review-r2 of item 241.
No file was unreadable. No full scan is claimed.

---

## Research and reasoning

### 0. Conventions (frozen, from `verify241_r1.py`)

\(\ell=\pi\);
\(P(\mu)=\begin{pmatrix}\cos\mu\ell & \sin(\mu\ell)/\mu\\ -\mu^2\sin(\mu\ell)/\mu & \cos\mu\ell\end{pmatrix}\);
\(J(\tau,\sigma)=\begin{pmatrix}\tau&0\\ \sigma/\tau&1/\tau\end{pmatrix}\in SL(2,\mathbb R)\);
\(M(\mu)=(PJ_{2n-1})\cdots(PJ_0)\); sector condition \(\operatorname{tr}M(\mu)=2\);
and
\[C_{\mathrm{ray}}=\tfrac12\int_0^X\Bigl[\mathrm e^{-x}\sum_{\mu_k\ge0}d_kI_{\mu_k}(x)-n\Bigr]\mathrm dx,\qquad X=\frac{R^2}{2s}.\]
Note \(P(-\mu)=P(\mu)\) identically, so \(\operatorname{tr}M\) is even and all
roots come in \(\pm\) pairs; this is used below.

The convention is not assumed: the pack reproduces the plane identity
\(\sum_{m\in\mathbb Z}\mathrm e^{-x}I_{|m|}(x)=1\), the flat-cone term
\(\tfrac1{12}(1/n-n)\) at \(n=1,2,3\) and the twisted constant
\(B_2(a)/(2n)-n/12\) at three \((n,a)\), each to \(2.6\times10^{-14}\).

### 1. Facet (ii): the apex extension is forced by the form

The radial operator per angular channel is
\(-\partial_r^2-r^{-1}\partial_r+\mu^2r^{-2}\); under \(u=\sqrt r\,R\) it is
\(-\partial_r^2+(\mu^2-\tfrac14)r^{-2}\), limit point at the apex exactly for
\(\mu\ge1\) and limit circle for \(0\le\mu<1\) (recorded at L2267-2273). In
the limit-circle range both indicial solutions \(r^{1/2\pm\mu}\) are square
integrable, so the extension is a priori free. The form is not:

\[\int_0^1|u'|^2\,\mathrm dr\quad\text{for }u=r^{1/2+\mu}:\quad
(0.5+\mu)^2\!\int_0^1 r^{2\mu-1}\mathrm dr<\infty\ \ (\mu>0);\]
\[\int_0^1|u'|^2\,\mathrm dr\quad\text{for }u=r^{1/2-\mu}:\quad
(0.5-\mu)^2\!\int_0^1 r^{-2\mu-1}\mathrm dr=\infty\ \ (\mu>0).\]

At \(\mu=0\) the two solutions degenerate to \(r^{1/2}\) and \(r^{1/2}\log r\),
and the logarithmic branch has \(\int_0^1|u'|^2\gtrsim\int(\log r)^2\mathrm
dr/r=\infty\). The one-loop operator is the Friedrichs extension of the
doubled-coefficient form (L2294, L2309-2328); the form domain of a Friedrichs
extension is the closure of the test sections in the form norm, hence consists
of energy-finite functions. Therefore the apex branch is \(R=r^{-1/2}u\sim
r^{\mu}\), and the extension is not a free parameter.

The radially traced kernel of the representation,
\(K(x,y;s)=\frac1{2s}\mathrm e^{-(x^2+y^2)/(4s)}I_\nu(xy/(2s))\) with
\(\nu=\mu\), vanishes as \(x\to0\) like \(x^{\mu}\) because
\(I_\nu(z)\sim(z/2)^\nu/\Gamma(\nu+1)\). So the representation already uses the
form-selected branch. **Scope:** what is proved is (a) the form selects the
branch and (b) the kernel has that branch's boundary behaviour. A resolvent
comparison identifying the kernel with the Friedrichs kernel in full is *not*
given and is listed as an open step.

### 2. Facet (i): the dilation sub-family in closed form

For \(\sigma=0\) the jumps are diagonal and the product collapses. With
\(T=\tau_0\tau_1\), \(c=\cos\pi\mu\), \(S=\sin^2\pi\mu\),

\[\operatorname{tr}M(\mu)=c^2\Bigl(T+\frac1T\Bigr)-\frac{2(1+d^2)}{T}\,S .\]

Setting this to \(2\) and using \(T=1-d^2\) gives, for the branch near the
integers, \(S=d^4/(4+d^4)\); the exact solution is
\(\delta=\arcsin\!\bigl(d^2/\sqrt{4+d^4}\bigr)/\pi\), and the roots are
\(\{m\pm\delta\}_{m\in\mathbb Z}\). This is a derivation, not a fit: the
closed form was obtained by hand and the pack checks it against the matrix
product (60 seeded draws, max deviation \(1.8\times10^{-15}\)) and against a
root scan (8 values of \(d\), max set deviation \(2.1\times10^{-14}\)).

The positive certified roots are \(\{m+\delta:m\ge0\}\cup\{|m|-\delta:m\ge1\}\),
which is exactly \(\{|m+\delta|\}_{m\in\mathbb Z}\) — the item-038 twisted
lattice with twist \(\delta\). Since \(\mathrm e^{-x}I_\nu(x)\) depends on the
order only through \(|\nu|\), the per-ray Bessel sum over the certified roots
*is* the twisted uniform Bessel sum, and therefore
\(C_{\mathrm{ray}}(d)=C(1,\delta)=B_2(\delta)/2-1/12\). At \(d=0\),
\(\delta=0\) and \(C_{\mathrm{ray}}=0=\tfrac1{12}(1/1-1)\), so the uniform
closed form is reproduced.

**Why this is not a rearrangement.** The uniform sum
\(\sum_{m\in\mathbb Z}\mathrm e^{-x}I_{|m|}(x)=1\) holds identically, so the
twisted sum differs from it by an integrable amount; the finiteness of
\(C_{\mathrm{ray}}\) is a cancellation between channels, not the smallness of
any single term (each \(\int\mathrm e^{-x}I_\nu(x)\,\mathrm dx\) diverges like
\(\sqrt{X}\)).

### 3. \(n=2\): two sectors, both shifted

With \(\tau=(1+d,1-d,1+d,1-d)\) and \(\sigma=0\), \(M=Q^2\) with
\(Q=PJ(1-d)PJ(1+d)\), so \(\operatorname{tr}M=(\operatorname{tr}Q)^2-2\) and
\(\operatorname{tr}M=2\iff\operatorname{tr}Q=\pm2\). Both branches are solved
in closed form:

\[\operatorname{tr}Q=+2:\ \sin^2(\pi\mu)=\frac{d^4}{4+d^4},\qquad
\operatorname{tr}Q=-2:\ \cos^2(\pi\mu)=\frac{4d^2}{4+d^4}.\]

So the certified set is \(\{m\pm\delta_+\}\cup\{m+\tfrac12\pm\eta\}\) with
\(\sin(\pi\delta_+)=d^2/\sqrt{4+d^4}\) and
\(\cos(\pi\eta)=(2-d^2)/\sqrt{4+d^4}\); both shifts vanish as \(d\to0\) and
the \(d=0\) limits are the integer and half-integer lattices. The pack checks
the union against the scan (120 roots, max deviation \(1.1\times10^{-14}\))
and both closed forms for \(d=0.05,\dots,0.5\) (max deviation
\(4.2\times10^{-15}\)).

\(C_{\mathrm{ray}}\) at \(n=2\) is finite and \(X\)-independent
(\(|C(600)-C(100)|\le1.1\times10^{-13}\)) and satisfies
\(C_{\mathrm{ray}}-\tfrac1{12}(1/n-n)=-0.0288\,d^2+O(d^4)\) numerically
(\(dev/d^2\to-0.02884\) as \(d\to0\); the coefficient is a measurement, not a
derivation).

### 4. The obstruction, localized

The item-241 divergence is the absent uniform-cone channel \(\mu=0\): the
positive-root sum equals the uniform sum minus its \(\mathrm e^{-x}I_0(x)\)
term, and that term behaves as \((2\pi x)^{-1/2}\), not integrable. R3 gives
the criterion for whether a certified root stands in for it. In the seven
families tested the zero cell \((0,1/(2n))\) is occupied exactly when
\(\operatorname{tr}M(0)>2\); the three generic sets have
\(\operatorname{tr}M(0)-2=-0.199,-0.227,-0.112\) and no root in the cell, the
four splitting families have \(+0.0089,+0.0001,+0.0067,+1.324\) and a root in
the cell. Note that \(\operatorname{tr}M\) is even, so \((\operatorname{tr}M)'(0)=0\)
and the quadratic discriminant criterion of `explore242_d.py` degenerates to
the sign of \(\operatorname{tr}M(0)-2\).

This is an empirical criterion on seven families. It is *not* proved that
\(\operatorname{tr}M(0)>2\) is necessary or sufficient in general; the
sufficient direction is plausible (a positive \(\operatorname{tr}M(0)-2\) with
\(\operatorname{tr}M\) returning to \(2\) at the lattice forces a crossing)
but the necessary direction is not established.

### 5. Discrepancy with the frontier record

The edge's `missing_inputs` describes "tight pairs whose separation tightens
like \(1/\sqrt\mu\)". For the families measured the pair separations are
essentially **constant in \(\mu\)** (for the \(n=2\) generic set: 0.003183 at
the integer lattice points and 0.063768 at the half-integer ones, ratio
0.0499, stable over \(L=0.5\) to \(L=299.5\)), and the pair centres approach
the lattice points like \(1/L\), not the separations shrinking. The review's
description is therefore not borne out by these data. This does not change any
conclusion above, but the gatekeeper should not take the \(1/\sqrt\mu\)
characterisation as established.

### 6. Literature

No new citation is introduced; the payload carries **zero `\cite`**, following
items 239-241. The SME scout's route R1 (Krein / Falomir-Pisani radial bridge,
KLP `math/0511185`, Vertman `1301.7288`, `1301.7290`) was read but **not
independently verified** and is not relied on: R1-R3 above are self-contained
in the manuscript's own conventions. R2 (metric-graph heat trace) and R3
(Gelfand-Yaglom / zeta-determinant) remain recorded leads.

---

## Claim classification

| # | Claim | Class |
|---|-------|-------|
| C1 | \(P(-\mu)=P(\mu)\); \(\operatorname{tr}M\) even | established identity |
| C2 | closed form of \(\operatorname{tr}M\) for \(\sigma=0,\tau=(1\pm d)\) | established derivation (hand) + numeric check |
| C3 | certified roots \(=\{m\pm\delta\}\), \(\sin\pi\delta=d^2/\sqrt{4+d^4}\) | established derivation + numeric check (\(2.1\times10^{-14}\)) |
| C4 | positive roots \(=\{|m+\delta|\}\) = item-038 twisted lattice | established identity + numeric check |
| C5 | \(C_{\mathrm{ray}}(d)=B_2(\delta)/2-1/12\), finite, \(\to0\) as \(d\to0\) | established (conditional on C4 and on the item-038 constant) |
| C6 | \(n=2\): \(M=Q^2\), two sectors, both shifts in closed form | established derivation + numeric check (\(4.2\times10^{-15}\)) |
| C7 | \(C_{\mathrm{ray}}(n=2)\) finite, \(X\)-independent, \(\to-1/8\) | established numerically (converged, not proved) |
| C8 | \(C_{\mathrm{ray}}(n=2)-(-1/8)=-0.0288\,d^2+O(d^4)\) | numerical measurement, coefficient not derived |
| C9 | apex form selects \(R\sim r^\mu\); no free extension at the apex for the NAMCG form | established derivation (standard Sturm-Liouville/form theory) |
| C10 | the representation's Bessel kernel has the form-selected boundary behaviour | established computation; **full identification with the Friedrichs kernel not proved** |
| C11 | zero-cell criterion \(\operatorname{tr}M(0)>2\) | empirical on 7 families; **not a theorem** |
| C12 | pair separations constant in \(\mu\), not \(\sim1/\sqrt\mu\) | numerical observation on the families measured |
| C13 | generic certified data still diverge as in item-241 | inherited from item-241 (established there), re-checked |

---

## Proposed changes

One paragraph, spliced **before** the existing anchor

> `\paragraph{Which first law is established (conditional; not closure).}`

(`chapters/appH-microscopic-proofs.tex` L2491; the string occurs once), i.e.
immediately after the item-241 per-ray paragraph at L2475-2489. The item-241
paragraph is **kept verbatim**; nothing is replaced or removed. Payload file:
`payload_242_r1.tex`.

```latex
\paragraph{The apex radial contribution is form-selected and the sub-unit certified roots are shifted lattices (bounded positive result; not closure).}
Keep the setting of the paragraph on the per-ray heat-trace constant: the flat cone of angle \(2\pi n\), the scalar field without matrix fibre, the Wronskian-conserving jumps at the \(2n\) rays, and the representation \eqref{eq:per-ray-bessel-sum}. On the limit-circle range \(0\le\mu<1\) the radial operator at the apex has indicial exponents \(r^{1/2\pm\mu}\) after the substitution \(u=\sqrt r\,R\). The kinetic energy \(\int_0^1|u'|^2\,\mathrm dr\) is finite for \(r^{1/2+\mu}\) and infinite for \(r^{1/2-\mu}\) when \(\mu>0\), and at \(\mu=0\) the second solution \(r^{1/2}\log r\) also has infinite energy. The one-loop operator is the Friedrichs extension of the doubled-coefficient form, whose form domain consists of energy-finite functions, so the branch \(R\sim r^{\mu}\) is selected and no self-adjoint extension at the apex is free for these data. The radially traced kernel carries the factor \(I_\mu\), which behaves as \(x^{\mu}\) as \(x\to0\) and not as \(x^{-\mu}\), so the representation already uses the selected branch.
\begin{equation}
  \operatorname{tr}M(\mu)=\cos^2(\pi\mu)\Bigl(T+\frac1T\Bigr)-\frac{2(1+d^2)}{T}\sin^2(\pi\mu)
\end{equation}
with \(T=1-d^2\), so the certified roots are exactly \(\{m\pm\delta\}_{m\in\mathbb Z}\) with \(\sin(\pi\delta)=d^2/\sqrt{4+d^4}\), and the positive roots are the twisted lattice \(\{|m+\delta|\}_{m\in\mathbb Z}\). The Bessel sum over the certified roots is then the twisted uniform sum, which converges, and
\begin{equation}
  C_{\mathrm{ray}}(d)=\frac{B_2(\delta)}{2}-\frac1{12}=\frac{\delta^2}{2}-\frac{\delta}{2},
\end{equation}
where \(B_2(a)=a^2-a+1/6\). This is finite and reduces to \(\tfrac1{12}(1/n-n)\) at \(d=0\). At \(n=2\) with \(\tau=(1+d,1-d,1+d,1-d)\) the monodromy is \(M=Q^2\), the sector condition splits into \(\operatorname{tr}Q=\pm2\), and the certified set is a union of two shifted lattices, with \(\sin^2(\pi\mu)=d^4/(4+d^4)\) on the integer sector and \(\cos^2(\pi\mu)=4d^2/(4+d^4)\) on the half-integer sector; there the constant is finite and independent of the truncation to within \(1.1\times10^{-13}\). In the seven data sets checked a certified root occupies the zero cell \((0,1/(2n))\) exactly when \(\operatorname{tr}M(0)>2\), and it is that root whose radial trace stands in for the zero angular channel of the uniform cone.
These statements are for the flat cone of angle \(2\pi n\), the scalar transmission data with the recorded gluings, the representation \eqref{eq:per-ray-bessel-sum}, and the Friedrichs extension of the doubled-coefficient form. They are derived for the dilation sub-family and for the two sectors at \(n=2\); the zero-cell criterion is checked on seven families and is not proved in general; and the identification of the radially traced kernel with the Friedrichs kernel of the apex operator is established through its boundary behaviour only. They compute no area response, they supply no clause of the stationarity or of the map, and they add no closure to the missing step of Problem~B, which remains open.

```

No other file is touched. **No `\label` is added** (the generator runs with
`allow_new_labels=False` and the kit's `new-label` positive control fires), and
the only `\ref` added is `\eqref{eq:per-ray-bessel-sum}`, whose label exists at
`chapters/appH-microscopic-proofs.tex` L2480 and is the only B-related label in
the index.

### Payload build, guards and certificate

`gen242_r1.py` emits `payload_242_r1.tex` deterministically and runs the
payload_kit guards with every positive control. Recorded output
(`gen242_r1_output.txt`):

```
byte invariants: ASCII-only, CRLF-only, no BOM, trailing blank embedded,
                 no double blank, no trailing ws
payload guards: CLEAN
26 positive controls fired, including CTRL-FIRED new-label, escape-tail,
  inline-split, orphan-name, long-inline, closure-claim, process-language,
  and the four package regression guards
escape_survival: 71 command tokens over 27 distinct; \mu \delta \operatorname
  \mathrm \eqref \sin \cos all present
PRE   sha1 817b678badc8904ef0369c732b73d6e44f8590b2  1376052 B  CRLF=7033
INS   sha1 1606883f943a316e71d06d5d755a5a904e9c1e03  3205 B  CRLF=12
POST  sha1 5091439242b54228f6de74d654707d81dbec3964  1379257 B  CRLF=7045
POST independently recomputed by slicing: identical
```

The four regression guards forbid exactly the overclaims this package must not
make, and each has an injected positive control that fires: a generic-data
convergence claim, a "criterion is proved in general" claim, a "is the
Friedrichs kernel" identification claim, and the `1/\sqrt\mu` pair-tightening
characterisation flagged in section 5.

`cert242_r1.py` splices the payload before the anchor in an out-of-repo copy of
the manuscript and compiles it (`cert242_r1_output.txt`):

```
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
probe 'The apex radial contribution is form-selected': 1
probe 'no self-adjoint extension at the apex is free': 1
probe 'they add no closure to the missing step of Problem': 2
(12 probes total, all present)
control (trailing space injected): git diff --check rc=2 -> FIRED
CERT PASS
```

The right-margin requirement is therefore met by direct measurement: the
spliced manuscript adds **zero** Overfull \hbox, none above 2 pt.

**Stale passages elsewhere.** None. The item-241 paragraph's sentence "On the
sub-family \(\sigma=0\), \(\tau=(1\pm d)\), whose roots approach \(\mu=0\) as
\(d\to0\), the integral converges and \(C_{\mathrm{ray}}\) vanishes to second
order in \(d\)" remains true and is sharpened, not contradicted, by the payload.

---

## Verification scripts

All under `proposals/242-b-apex-channel-completion/`.

| file | what it checks |
|------|----------------|
| `verify242_r1.py` | the consolidated pack: V1-V8, 23 checks, 10 positive controls, exit 0 |
| `verify242_r1_output.txt` | the saved output of that run |
| `explore242_a.py` | root density, deficit identity, local root structure |
| `explore242_b.py` | high-precision uniform tail, per-ray deficit coefficient |
| `explore242_c.py` | the \(\operatorname{tr}M(0)\) criterion, \(C(d)\) convergence |
| `explore242_d.py` | adequate root range, two-term asymptotics, discriminant |
| `explore242_e.py` | the twisted-lattice identity at \(n=1\) (E1-E5) |
| `explore242_f.py` | the first \(n=2\) test (negative: not a single twisted lattice) |
| `explore242_g.py` | \(n=2\) two-sector structure, \(X\)-convergence, small-\(d\) law |
| `explore242_h.py` | closed forms for both \(n=2\) sector shifts |

`explore242_f.py` is retained as a recorded negative: it tests the \(n=1\)
twisted-lattice form at \(n=2\) and fails, which is what motivated the
two-sector analysis in G and H.

### Reproduction pack

Interpreter: CPython 3.11 with `numpy`, `scipy`. Run from the proposal folder.

```
cd proposals/242-b-apex-channel-completion
python -I verify242_r1.py          # exit 0
```

Expected invariant outputs (all must appear):

```
CHECK   V1 closed form == matrix product, 60 seeded draws   ok  max 1.78e-15
CHECK   V2 certified root set == {m +- delta}, 8 values of d, R=30 ok  max 2.13e-14
CHECK   V3 C_ray = B_2(delta)/2 - 1/12, 7 values of d        ok  max 2.19e-14
CHECK   V4 C(n,0) = (1/12)(1/n-n), n=1,2,3                    ok
CHECK   V5 root set = two shifted lattices ...                ok  max 1.07e-14 (n=120)
CHECK   V5 both sector shifts in closed form, 6 values of d   ok  max 4.22e-15
CHECK   V6 X-independence at d=0.2   ... diff 1.08e-13
CHECK   V6 X-independence at d=0.1   ... diff 3.59e-14
CHECK   V7 criterion holds on all 7 families                  ok
CHECK   V8 mu=0.99 regular branch has finite energy           ok  1.121e+00
23/23 checks passed;  10/10 positive controls fired
ALL CHECKS PASSED / ALL CONTROLS FIRED
```

Every positive control injects a wrong value, a wrong formula, a wrong
reference or a known-divergent test function and must fire; the pack exits
non-zero if any check fails or any control does not fire.

Key reference values a gatekeeper can check by hand:
\(\delta(0.2)=0.0063653491\); \(C_{\mathrm{ray}}(0.2)=-0.003162415716\);
\(B_2(\delta)/2-1/12=-0.003162415716\);
\(C_{\mathrm{ray}}(n{=}2,d{=}0.2)=-0.126109214\) at \(X=100,300,600\);
\(\tfrac1{12}(1/2-2)=-0.125\).

Root-range policy: the item-241 caveat F7 (a sign-change scan at fixed spacing
misses pairs tighter than the grid) is respected by scanning
\(R=2.2X+30\), the range at which \(\mathrm e^{-x}I_\nu(x)\) is negligible for
\(\nu>x/2\). `explore242_c.py` records what happens without it (spurious
divergence). The pack's spacings are \(5\times10^{-4}\) for the \(C\)-runs and
\(2\times10^{-4}\) or \(10^{-5}\) for the set-identity runs, always finer than
the smallest certified separation measured (0.003183).

---

## Decisions Taken

1. **Facet (ii) resolved by the form argument, not by choosing an extension.**
   Rejected alternative: parametrising the \(U(2)\) family of limit-circle
   extensions and computing the dependence. Rejected because the NAMCG
   one-loop operator is already recorded as the Friedrichs extension of a
   specific form, so the freedom does not exist for these data; the honest
   result is that the ambiguity is empty, not that it is small.
2. **The headline is the exact sub-family result, not a general completion.**
   The success criterion asked for generic data; delivering the generic case
   would require the zero cell to be occupied, which the checked generic sets
   do not satisfy. Reporting the bounded positive result with its exact
   hypothesis class was preferred over asserting a completion.
3. **The \(n=1\) identity is stated as an identity of Bessel sums, not as a
   spectral equivalence of operators.** The root sets coincide; no claim is
   made that the two operators are isospectral.
4. **No payload citation.** The scout's R1 identifiers are unverified and
   unused; importing them would add risk without adding derivation.
5. **The \(1/\sqrt\mu\) characterisation in the frontier record is flagged as
   a discrepancy rather than silently corrected**, since the frontier file is
   outside this proposal's write scope.
6. **`explore242_f.py` is kept despite failing.** It is the recorded negative
   that forced the two-sector analysis; deleting it would hide the route.

---

## Milestone assessment

**Routine.** No `MILESTONE.md` trigger is claimed. The package is a bounded
positive result on a sub-family plus a discharged dependency (the apex
extension); it does not derive the missing step of Problem B, does not close
the per-ray class, and changes no status label.

---

## Status-label recommendation

Derived from the current sources: the problem-ledger appendix keeps Problem B
at `Status: OPEN`, `Priority: CRITICAL PATH`,
`Completion: PROGRAMME CONDITIONAL` (L2202-2205), and Chapter 17 lists B among
the problems required at the full-GR / matrix-derived scope. **No label
change is warranted or proposed.** The payload changes no label.

---

## Author decision needed

**None.** The apex-extension question is resolved inside the existing core
(the Friedrichs extension of the doubled-coefficient form is already recorded),
so no structural change and no scope change is requested.

---

## Remaining open step

To close the original target the following are still needed, in order:

1. **Occupation of the zero cell on generic per-ray data.** Either prove that
   the NAMCG doubling gluing produces transmission data with
   \(\operatorname{tr}M(0)>2\) (so a certified root stands in for the uniform
   cone's zero channel), or find the spectral input that replaces the missing
   channel when the cell is empty. The seven families checked do not decide
   which.
2. **A proof, not a measurement, of the zero-cell criterion**, including the
   necessary direction.
3. **Identification of the radially traced Bessel kernel with the Friedrichs
   kernel** of the apex operator by a resolvent or semigroup comparison, rather
   than by boundary behaviour.
4. **A closed form for \(C_{\mathrm{ray}}\) beyond the dilation sub-family**,
   in particular for the two-sector \(n=2\) case where the measured law is
   \(-0.0288\,d^2\) with the coefficient unexplained.
5. The ledger's own missing step, fixed-volume stationarity of the tensor
   block, remains untouched by this package.

---

## Special instructions for the gatekeeper

- **Scope limits.** Nothing here is a result for generic per-ray data, and
  nothing here touches the emergent metric or T3. Do not read R2 as closing
  avenue (i).
- **Must not be asserted:** that the zero-cell criterion is a theorem; that
  the Bessel kernel is proved to be the Friedrichs kernel; that the
  \(-0.0288\,d^2\) coefficient is derived; that the \(1/\sqrt\mu\) pair-tightening
  description holds (see the discrepancy in section 5); that any status label
  changed.
- **Re-derive** the closed form of \(\operatorname{tr}M\) for
  \(\sigma=0\) (C2) and the two \(n=2\) branch equations (C6); these are the
  load-bearing algebra. Both were obtained by hand and are only numerically
  confirmed by the pack.
- **Check the root-range policy.** Every \(C_{\mathrm{ray}}\) value depends on
  scanning far enough; `explore242_c.py` shows the failure mode when it does
  not.
- **Check the convention chain.** The identity \(C_{\mathrm{ray}}=C(1,\delta)\)
  uses the item-038 twisted constant; the pack re-derives it at \(n=1,2,3\)
  rather than importing it.
- **Anchor.** The splice anchor is the `\paragraph` head at L2491; confirm it
  occurs once in the tree at integration time, since another chain may have
  moved it.
- The payload ships with an out-of-repo compile certificate
  (`cert242_r1.py`) against PRE sha1
  `817b678badc8904ef0369c732b73d6e44f8590b2`, 1,376,052 B.