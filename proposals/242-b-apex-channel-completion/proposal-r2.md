# Proposal 242-b-apex-channel-completion, round K=2

Frontier edge `B.nonblock-h2-apex-channel-completion` (Problem B, chain-3 head).
Proposed integration **ordinal 157** (unchanged from r1).

This is the revision round for `review-r1.md`
(sha1 `1243eaaa694b110f9817309e6191bb339e43f1be`, 19,399 B, frozen verbatim;
verdict `ACCEPT WITH REQUIRED REVISIONS`, open 0/1). The r1 artifact set is
byte-frozen and was **not** edited; every r2 artifact is a new file.

---

## Result

**One required revision applied, two optional tightenings adopted, no new
mathematics and no new assumptions.** The payload's apex branch-selection test
is replaced by the gatekeeper's corrected snippet, copied byte-for-byte out of
`review-r1.md` §"Corrected snippet" (419 B, sha1 `636e914b648c2c1fb71d50a98cf9b6fa66ae350c`,
re-extracted programmatically from the review fence and asserted equal to
`snippet_242_r2.txt`). The selection statement is now made in the form the
manuscript already records at `chapters/appH-microscopic-proofs.tex` L2271-2273
(the trial-family form \(\int(|g'|^2+(1/4-\lambda)|g|^2)\,\mathrm dx\) with
\(\lambda=-c=1/4-\mu^2\), i.e. the coefficient \(\mu^2\)), equivalently the
cone form

\[G[R]=\int_\varepsilon^1\Bigl(|R'|^2r+\mu^2\frac{R^2}{r}\Bigr)\,\mathrm dr,\]

in the limit-circle range \(0\le\mu<1\). The three branch values are derived by
hand in closed form and matched numerically over the **full** range
\(\mu\in\{0,0.05,0.1,0.2,0.3,0.4,0.49,\mathbf{0.5},0.51,0.6,0.7,0.8,0.9,0.99\}\):

| branch | form value on \([\varepsilon,1]\) | limit \(\varepsilon\to0\) |
|---|---|---|
| regular \(R=r^{\mu}\) (\(g=e^{\mu x}\)) | \(\mu\,(1-\varepsilon^{2\mu})\) | \(\mu\) for \(\mu>0\); exactly \(0\) at \(\mu=0\) |
| singular \(R=r^{-\mu}\) (\(g=e^{-\mu x}\)) | \(\mu\,(\varepsilon^{-2\mu}-1)\) | \(+\infty\) for **every** \(\mu\in(0,1)\), including \(\mu=1/2\) |
| logarithmic \(R=\log r\) (\(g=x\)) at \(\mu=0\) | \(\ln(1/\varepsilon)\) | \(+\infty\) |

The r1 wording failed in exactly two places, and both are now explicit teeth in
the new pack rather than gaps in a grid:

- **\(\mu=1/2\) (false).** There the "singular" branch is \(u=r^{1/2-\mu}=r^0=1\),
  a constant, so the r1 kinetic-only test gives \(K=\int|u'|^2\,\mathrm dr=0\)
  **exactly** (check W4: `0.000000e+00`). The corrected form nevertheless
  diverges there, \(G=5.000000\times10^{9}\) at \(\varepsilon=10^{-10}\)
  (check W4b), because the \(\mu^2 R^2/r\) term survives.
- **\(\mu=0\) (incomplete).** There the regular branch \(u=r^{1/2}\) has
  kinetic-only energy \(K=\tfrac14\ln(1/\varepsilon)\to\infty\) (check W5:
  `5.7564` at \(\varepsilon=10^{-10}\), `57.56` at \(10^{-100}\)), so kinetic
  energy alone cannot select; the corrected form gives exactly \(0\) for the
  regular branch (W5b) and \(\ln(1/\varepsilon)\) for the log branch (W3, W5c).

The r1 verification grid was \(\{0.2,0.4,0.6,0.8,0.99\}\) and skipped \(0.5\);
that is now recorded as a fired positive control (W4-ctrl), so the blind spot is
mechanically visible rather than remembered.

**Unchanged from r1 (and not re-derived here):** the certified-root algebra for
the dilation sub-family, \(C_{\mathrm{ray}}(d)=B_2(\delta)/2-1/12=\delta^2/2-\delta/2\),
the \(n=2\) two-sector split, the seven-family zero-cell criterion, and the
bounded obstruction on generic certified data. **Facet (ii) of the edge remains
discharged; facet (i) (a finite \(C_{\mathrm{ray}}\) on generic certified data)
remains NOT closed** — the item-241 \(-\sqrt{X/2\pi}+O(1)\) divergence stands.

Recomputed integration prediction (must be recomputed live by the integrator):
POST sha1 `f0d6b98e7e0618f5b42179f0f29d88ea112405c5`, 1,379,493 B, 7,045 CRLF.
The r1 prediction `50914392…`/1,379,257 B is **superseded and must not be
carried forward**.

---

## Target and status

- **Problem:** B (replica Ward identity / per-ray heat-trace constant), in the
  flat-cone per-ray class.
- **Frontier edge:** `B.nonblock-h2-apex-channel-completion`, `rank: 10`,
  chain-3 head, `closable_now: false`.
- **Status from the problem-ledger appendix**, re-read live this round at
  `chapters/appH-microscopic-proofs.tex` L2203-2205:
  `Status: OPEN. Priority: CRITICAL PATH. Completion:` /
  `PROGRAMME CONDITIONAL.` — verbatim, unchanged by this package.
- **Original target of the edge:** (i) a finite \(C_{\mathrm{ray}}\) on generic
  certified data reproducing \(\tfrac1{12}(1/n-n)\) at uniform data; (ii) the
  apex radial contribution on \(0\le\mu<1\) including any
  self-adjoint-extension dependence.
- **Dependencies:** item-241 (frozen conventions `verify241_r1.py`, the bounded
  obstruction), item-038 (twisted-cone constant \(C(n,a)=B_2(a)/(2n)-n/12\)),
  item-240 / item-237 (ray transmission data; the Friedrichs/resolvent
  identification, `PROGRAMME-CONDITIONAL`, upstream of any closure claim).
- **Classification:** PROGRAMME-CONDITIONAL input. r2 closes nothing, derives no
  new step, and changes no label.

---

## Source reading

**Digest + targeted reads.** No full scan is claimed and none is due (this
package changes no definition, assumption, scope statement or status passage).

Re-read **in full** this round: `review-r1.md` (19,399 B, pin
`1243eaaa…`, read end to end including §Findings, §Scope of what is
established, §Recommended disposition and §Corrected snippet);
`proposal-r1.md` (30,116 B, pin `74134692…`); `verify242_r1.py` and its output;
`gen242_r1_output.txt`; `cert242_r2.py`/`cert242_r1.py` (the certificate
pattern); `scripts/payload_kit.py` L100-219.

Targeted reads: `chapters/appH-microscopic-proofs.tex` L2196-2210 (Problem B
ledger label), L2265-2276 (the limit-point/limit-circle record and the
trial-family form the corrected sentence now cites), L2309-2320 (the Friedrichs
paragraph and the closure phrasing MINOR 1 aligns to), L2474-2491 (the item-241
payload and the splice anchor); `reports/ledger.md` tail (latest entry `## 241`,
post-241 line repin); the frontier record of the edge.

`chapters/appH-microscopic-proofs.tex` was **re-pinned live at the start of this
round and again inside the certificate**: sha1
`817b678badc8904ef0369c732b73d6e44f8590b2`, 1,376,052 B, 7,033 CRLF, 0 lone LF;
the anchor occurs exactly once, at byte offset 356,531, line 2,491. Identical to
the r1 pin, so no intervening integration moved the anchor. No file was
unreadable. The digest was not regenerated (orchestrator-exclusive script); per
the standing caveat, `DIGEST CURRENT` is not treated as evidence of freshness on
this tree — the pins above are the evidence.

---

## Research and reasoning

### 0. What MAJOR 1 actually obstructs

The r1 sentence tested branch selection with the **kinetic-only** Liouville
functional \(K[u]=\int_0^1|u'|^2\,\mathrm dr\) applied to \(u=r^{1/2\pm\mu}\).
Two independent defects, both now measured:

1. At \(\mu=1/2\) the two indicial exponents \(1/2\pm\mu\) collide with the
   constant solution: \(r^{1/2-\mu}=r^0=1\). Then \(u'=0\) identically and
   \(K=0\). The full Liouville form also vanishes there, since
   \(c=\mu^2-1/4=0\). So the kinetic-only dichotomy is **false** at \(\mu=1/2\):
   it would classify the singular branch as finite.
2. At \(\mu=0\) the indicial roots collide as \(r^{1/2}\) and \(r^{1/2}\log r\).
   The regular branch has \(K=\int_\varepsilon^1\tfrac14 r^{-1}\,\mathrm dr=
   \tfrac14\ln(1/\varepsilon)\), which diverges. Kinetic energy therefore
   **cannot distinguish** the two solutions at \(\mu=0\); the r1 sentence was
   **incomplete** there.

Neither defect touches the conclusion. Both are defects of the *stated test*.

### 1. The corrected dichotomy, derived

Work in \(x=\log r\) on \([\log\varepsilon,0]\) with \(u=r^{1/2}g(x)\), the
recorded substitution. The manuscript records (appH L2271-2273) that the trial
family \(u=r^{1/2}g(\log r)\) carries the radial form to
\(\int(|g'|^2+(1/4-\lambda)|g|^2)\,\mathrm dx\) with \(\lambda=-c\) and
\(c=\mu^2-1/4\); hence \(1/4-\lambda=\mu^2\) and the form is
\(F[g]=\int(|g'|^2+\mu^2|g|^2)\,\mathrm dx\). In radial variables, with
\(R=r^{-1/2}u\) the same statement is the cone form
\(G[R]=\int(|R'|^2r+\mu^2R^2/r)\,\mathrm dr\). The two are the same integral
under the change of variables (check W6 verifies the integrand identity
\(2\mu^2e^{2\mu x}\,\mathrm dx\) on both sides; W6 is an **identity check**, not
two independent computations, and the independent evidence is the closed-form
comparison below).

Regular branch \(g=e^{\mu x}\), i.e. \(R=r^{\mu}\):

\[|R'|^2r\,\mathrm dr=\mu^2 r^{2\mu-1}\,\mathrm dr=\mu^2e^{2\mu x}\,\mathrm dx,
\qquad \mu^2\frac{R^2}{r}\,\mathrm dr=\mu^2e^{2\mu x}\,\mathrm dx,\]

so \(G=2\mu^2\int_{\log\varepsilon}^{0}e^{2\mu x}\,\mathrm dx=\mu(1-\varepsilon^{2\mu})\),
which tends to \(\mu\) for \(\mu>0\) and is exactly \(0\) at \(\mu=0\) (where
\(g\equiv1\), so both terms vanish). Measured max\(|\)diff\()\) against the
closed form: \(4.29\times10^{-11}\) truncated at \(\varepsilon=10^{-10}\) and
\(3.86\times10^{-8}\) at \(\varepsilon=10^{-300}\) (W1, 14 values including
\(\mu=0.5\)).

Singular branch \(g=e^{-\mu x}\), i.e. \(R=r^{-\mu}\): both terms give
\(\mu^2e^{-2\mu x}\,\mathrm dx\), so \(G=\mu(\varepsilon^{-2\mu}-1)\to\infty\)
for **every** \(\mu\in(0,1)\), including \(\mu=1/2\) where
\(G=\tfrac12(\varepsilon^{-1}-1)=5.0\times10^{9}\) at \(\varepsilon=10^{-10}\)
(W2: max relative error \(4.33\times10^{-11}\) over 13 values; growth trend
shown at \(\mu=0.05,0.5,0.99\)).

Logarithmic branch at \(\mu=0\): \(R=\log r=x\), \(R'=1/r\), so
\(|R'|^2r\,\mathrm dr=\mathrm dx\) and \(G=\ln(1/\varepsilon)\) exactly
(W3: max\(|\)diff\()\(1.78\times10^{-15}\); \(G=230.26\) at
\(\varepsilon=10^{-100}\)).

At \(\mu=0\) the vanishing of the regular-branch value is the \(\lambda=1/4\)
endpoint of the Hardy balance recorded at appH L2273-2274: in Liouville
variables \(|u'|^2=\tfrac14 r^{-1}\) for \(u=r^{1/2}\) cancels
\((\mu^2-1/4)|u|^2/r^2=-\tfrac14 r^{-1}\) pointwise, while the kinetic-only
functional keeps only the divergent half. That is exactly why the corrected
form, not the kinetic energy, is the selection test.

### 2. Why the corrected sentence licenses the same conclusion

A section in the form domain of a closed semi-bounded form has finite form
value. The Friedrichs extension is the operator associated with that form by the
representation theorem (appH L2309-2314), and its form domain is the closure of
the smooth sections under the form norm (appH L2315-2316). On
\(0\le\mu<1\) the singular and logarithmic branches have infinite form value for
every \(\varepsilon\), growing without bound as \(\varepsilon\to0\); they are
therefore not in the form domain at any stage of the closure. The regular branch
is. So within the limit-circle range the form selects \(R\sim r^{\mu}\), and the
one-loop operator — recorded as the Friedrichs extension of this very form —
leaves no free self-adjoint extension at the apex for these data. This is the
manuscript's own recorded argument applied to the corrected test; **no new
physics and no new assumption enters**.

The payload's further statement that the radially traced Bessel kernel carries
\(I_\mu\), which behaves as \(x^{\mu}\) as \(x\to0\) and not as \(x^{-\mu}\), is
unchanged and is the reason the representation already uses the selected branch.
It is a boundary-behaviour identification only, as the payload's closer says.

### 3. Dispositions of the r1 findings

| # | Finding | Disposition | Where |
|---|---|---|---|
| MAJOR 1 | apex sentence states the test in the kinetic-only form; false at \(\mu=1/2\), incomplete at \(\mu=0\) | **FIXED** — gatekeeper's snippet adopted byte-for-byte | payload edit E1, +210 B; verified W1-W6 |
| MINOR 1 (tail, optional) | "energy-finite functions" → closure phrasing | **ADOPTED** (researcher decision, see Decisions Taken 1) | payload edit E2, +18 B; W7 |
| MINOR 2 | proposal-r1 "Mechanics" quotes escape_survival as 71/27; recorded output says 70/26 | **RECORDED** (record-only; r1 file frozen) | §Record corrections below |
| MINOR 3 | `explore242_b.py` L124 lambda-index crash | **RECORDED** (records, not gates; numbers reproduce from `explore242_d.py` D4) | §Record corrections |
| MINOR 4 | "smallest certified separation (0.003183)" is not the binding one | **RECORDED + refined** (see below) | §Record corrections |
| MINOR 5 | verify V7 reuses item-241's "G1" tag on different data | **RECORDED**; rename deferred (frozen file) | §Record corrections |
| MINOR 6 (optional) | "derived for … the two sectors at \(n=2\)" over-claims | **ADOPTED** (researcher decision, see Decisions Taken 2) | payload edit E3, +8 B; W7c/d |

### 4. Record corrections (record-only; no frozen file is edited)

**MINOR 2 — confirmed, with the r2 value.** `gen242_r1_output.txt` L32 records
`escape_survival (empty source vs payload): 70 command tokens over 26 distinct`;
`proposal-r1.md` L331 says "71 command tokens over 27 distinct". The recorded
output is authoritative and the proposal quote is wrong. For r2 the value is
**76 command tokens over 27 distinct** (`gen242_r2_output.txt` L45), and the
r1→r2 delta is exactly \(\{\texttt{\textbackslash lambda}: 1,
\texttt{\textbackslash mu}: 5\}\), which is what the three raw-byte edits inject
and nothing else — the escape-survival guard therefore confirms that no other
control sequence was touched. If the ledger entry quotes a token count, use
76/27 for r2 and 70/26 for r1.

**MINOR 4 — confirmed, and the cited number is mislabelled.** Re-derived this
round: \(\sin(\pi\delta)=d^2/\sqrt{4+d^4}\) gives \(2\delta=7.9577\times10^{-4}\)
at \(d=0.05\) and \(2\delta=3.1831\times10^{-3}\) at \(d=0.1\). So the value
0.003183 quoted at `proposal-r1.md` L433 is the dilation-pair separation at
\(d=0.1\), not the smallest separation among the \(C\)-run data; the binding one
is \(2\delta(d=0.05)=7.9577\times10^{-4}\). The **policy still holds**: the
\(C\)-run spacing \(5\times10^{-4}\) is finer than \(7.9577\times10^{-4}\), and
any interval wider than the grid contains a grid point. The review's
characterisation of 0.003183 as "the G1 integer-point separation" is also not
what the number is; the substance of MINOR 4 (the cited number is not the
binding one) is correct either way.

**MINOR 3 — confirmed as recorded.** `explore242_b.py` L124 contains
`scan_roots(...)[lambda m: m > 1e-9]`, which cannot run. Exploration scripts are
records, not gates; the discrepancy numbers it was written to produce reproduce
from `explore242_d.py` D4 and from the gatekeeper's independent
re-measurement. No action, and the file is frozen.

**MINOR 5 — confirmed.** `verify242_r1.py` V7 tags a two-parameter data set
\(([1.05,0.95,1.1,0.9],[0.05,-0.03,0.02,-0.04])\) as "n=2 generic G1", reusing
item-241's tag for different data. Self-contained pack, harmless; the r1 file is
frozen, so the rename is deferred to any future re-run and is recorded here.

### 5. New discrepancy found this round (recorded, not disputed)

`review-r1.md` MAJOR 1 quotes the \(\mu=0\) regular-branch kinetic energy as
"measured 628.8 at \(\varepsilon=10^{-10}\)". The analytic value is
\(\tfrac14\ln(1/\varepsilon)=5.7565\) at \(\varepsilon=10^{-10}\), confirmed by
check W5 at four truncations (\(2.3026,\ 5.7565,\ 23.0258,\ 57.5646\) for
\(\varepsilon=10^{-4},10^{-10},10^{-40},10^{-100}\)). 628.8 is a
uniform-grid discretization artifact of the quoted measurement, not the value of
the functional. **The qualitative claim is unaffected and is exactly what the
revision turns on**: kinetic energy alone diverges at \(\mu=0\) and therefore
cannot select the regular branch. Recorded so that no later package quotes 628.8
as a measured value.

### 6. What r2 does not change

No equation of the result changes: the two displayed equations
(\(\operatorname{tr}M(\mu)\) and \(C_{\mathrm{ray}}(d)\)), the root sets, the
\(n=2\) sector equations, the zero-cell statement and the closer are byte-identical
to r1 apart from the single word "derived"→"checked" in the closer. No label,
status, priority or completion classification is added, removed or altered
anywhere. The payload carries no `\cite` and adds no `\label`; its only `\ref`
is `\eqref{eq:per-ray-bessel-sum}`, whose label exists at
`chapters/appH-microscopic-proofs.tex` L2480.

---

## Claim classification

| Claim | Class |
|---|---|
| The cone form and the trial-family form are the same integral under \(x=\log r\) | established identity (derived §1; W6 identity check) |
| \(G=r^\mu\) branch \(=\mu(1-\varepsilon^{2\mu})\to\mu\); \(=0\) at \(\mu=0\) | established derivation, numerically confirmed to \(4.3\times10^{-11}\) (W1) |
| \(G=r^{-\mu}\) branch \(=\mu(\varepsilon^{-2\mu}-1)\to\infty\) for every \(\mu\in(0,1)\) | established derivation, numerically confirmed to \(4.3\times10^{-11}\) rel. (W2) |
| \(G=\log r\) branch at \(\mu=0\) \(=\ln(1/\varepsilon)\to\infty\) | established derivation, numerically confirmed to \(1.8\times10^{-15}\) (W3) |
| The r1 kinetic-only test gives exactly 0 at \(\mu=1/2\) and \(\tfrac14\ln(1/\varepsilon)\) at \(\mu=0\) | established (W4, W5); the 0 at \(\mu=1/2\) is exact because \(u\) is constant |
| The one-loop operator is the Friedrichs extension of the doubled-coefficient form | manuscript record (appH L2309-2314), **not** re-derived here |
| The form domain is the closure of smooth sections under the form norm | manuscript record (appH L2315-2316), **not** re-derived here |
| The form selects \(R\sim r^{\mu}\) on \(0\le\mu<1\), so no free extension remains for these data | conditional on the two records above; the form-value argument itself is established |
| The radially traced kernel is the Friedrichs kernel | boundary-behaviour identification only; full identification is item-237, `PROGRAMME-CONDITIONAL`, unresolved |
| Certified roots \(\{m\pm\delta\}\), \(C_{\mathrm{ray}}(d)=\delta^2/2-\delta/2\) | established within the exact item-240/241 hypotheses (r1; unchanged) |
| \(n=2\) two-sector finiteness and \(X\)-independence to \(1.1\times10^{-13}\) | numerical (two \(d\) values); **this is why MINOR 6 was adopted** |
| Zero-cell criterion \(\operatorname{tr}M(0)>2\) | checked on seven families; **not** a theorem |
| Generic certified data give a finite \(C_{\mathrm{ray}}\) | **NOT established**; the item-241 divergence stands |
| The \(\sim1/\sqrt\mu\) tightening in the frontier record | contradicted by measurement (r1 §5); correction belongs in the next frontier diff-update, outside this folder |

---

## Proposed changes

One paragraph, spliced **before** the existing anchor

> `\paragraph{Which first law is established (conditional; not closure).}`

(`chapters/appH-microscopic-proofs.tex` L2491 at PRE; the string occurs exactly
once, at byte offset 356,531), i.e. immediately after the item-241 per-ray
paragraph at L2475-2489. The item-241 paragraph is **kept verbatim**; nothing is
replaced or removed. Payload file: `payload_242_r2_canonical.tex`
(3,441 B, sha1 `918acc9a77857d4805090adc4e286ef8f680a193`, 12 CRLF, 13 lines).
The fence below is spliced byte-for-byte from that file by `fence242_r2.py` and
is asserted equal to it (see Verification scripts).

```latex
\paragraph{The apex radial contribution is form-selected and the sub-unit certified roots are shifted lattices (bounded positive result; not closure).}
Keep the setting of the paragraph on the per-ray heat-trace constant: the flat cone of angle \(2\pi n\), the scalar field without matrix fibre, the Wronskian-conserving jumps at the \(2n\) rays, and the representation \eqref{eq:per-ray-bessel-sum}. On the limit-circle range \(0\le\mu<1\) the radial operator at the apex has indicial exponents \(r^{1/2\pm\mu}\) after the substitution \(u=\sqrt r\,R\). In the recorded variables \(x=\log r\) with \(u=r^{1/2}g\), the doubled-coefficient form is \(\int(|g'|^2+\mu^2|g|^2)\,\mathrm dx\) (the form recorded above, \(1/4-\lambda=\mu^2\)): it is finite for the regular branch \(g=e^{\mu x}\), with value \(\mu\) for \(\mu>0\) and \(0\) at \(\mu=0\), and infinite for the singular branch \(g=e^{-\mu x}\) at every \(0<\mu<1\) and for the logarithmic branch \(g=x\) at \(\mu=0\). The one-loop operator is the Friedrichs extension of the doubled-coefficient form, whose form domain is the closure of smooth sections under the form norm, so the branch \(R\sim r^{\mu}\) is selected and no self-adjoint extension at the apex is free for these data. The radially traced kernel carries the factor \(I_\mu\), which behaves as \(x^{\mu}\) as \(x\to0\) and not as \(x^{-\mu}\), so the representation already uses the selected branch.
\begin{equation}
  \operatorname{tr}M(\mu)=\cos^2(\pi\mu)\Bigl(T+\frac1T\Bigr)-\frac{2(1+d^2)}{T}\sin^2(\pi\mu)
\end{equation}
with \(T=1-d^2\), so the certified roots are exactly \(\{m\pm\delta\}_{m\in\mathbb Z}\) with \(\sin(\pi\delta)=d^2/\sqrt{4+d^4}\), and the positive roots are the twisted lattice \(\{|m+\delta|\}_{m\in\mathbb Z}\). The Bessel sum over the certified roots is then the twisted uniform sum, which converges, and
\begin{equation}
  C_{\mathrm{ray}}(d)=\frac{B_2(\delta)}{2}-\frac1{12}=\frac{\delta^2}{2}-\frac{\delta}{2},
\end{equation}
where \(B_2(a)=a^2-a+1/6\). This is finite and reduces to \(\tfrac1{12}(1/n-n)\) at \(d=0\). At \(n=2\) with \(\tau=(1+d,1-d,1+d,1-d)\) the monodromy is \(M=Q^2\), the sector condition splits into \(\operatorname{tr}Q=\pm2\), and the certified set is a union of two shifted lattices, with \(\sin^2(\pi\mu)=d^4/(4+d^4)\) on the integer sector and \(\cos^2(\pi\mu)=4d^2/(4+d^4)\) on the half-integer sector; there the constant is finite and independent of the truncation to within \(1.1\times10^{-13}\). In the seven data sets checked a certified root occupies the zero cell \((0,1/(2n))\) exactly when \(\operatorname{tr}M(0)>2\), and it is that root whose radial trace stands in for the zero angular channel of the uniform cone.
These statements are for the flat cone of angle \(2\pi n\), the scalar transmission data with the recorded gluings, the representation \eqref{eq:per-ray-bessel-sum}, and the Friedrichs extension of the doubled-coefficient form. They are derived for the dilation sub-family and checked for the two sectors at \(n=2\); the zero-cell criterion is checked on seven families and is not proved in general; and the identification of the radially traced kernel with the Friedrichs kernel of the apex operator is established through its boundary behaviour only. They compute no area response, they supply no clause of the stationarity or of the map, and they add no closure to the missing step of Problem~B, which remains open.

```


No other file is touched. **No `\label` is added** (`gen242_r2.py` runs with
`allow_new_labels=False` and the kit's `new-label` positive control fires), and
the only `\ref` is `\eqref{eq:per-ray-bessel-sum}`.

### The three edits, exactly

Each is a raw-byte replacement on the r1 payload with a before-count-1 and
after-absent assertion; `gen242_r2.py` refuses to run otherwise.

**E1 / MAJOR 1** (+210 B) — payload line 1, replacing the r1 sentence

> The kinetic energy \(\int_0^1|u'|^2\,\mathrm dr\) is finite for
> \(r^{1/2+\mu}\) and infinite for \(r^{1/2-\mu}\) when \(\mu>0\), and at
> \(\mu=0\) the second solution \(r^{1/2}\log r\) also has infinite energy.

with the gatekeeper's snippet verbatim (419 B), which reads

> In the recorded variables \(x=\log r\) with \(u=r^{1/2}g\), the
> doubled-coefficient form is \(\int(|g'|^2+\mu^2|g|^2)\,\mathrm dx\) (the form
> recorded above, \(1/4-\lambda=\mu^2\)): it is finite for the regular branch
> \(g=e^{\mu x}\), with value \(\mu\) for \(\mu>0\) and \(0\) at \(\mu=0\), and
> infinite for the singular branch \(g=e^{-\mu x}\) at every \(0<\mu<1\) and for
> the logarithmic branch \(g=x\) at \(\mu=0\).

Everything else in that sentence pair — the preceding indicial-exponent clause
and the following Friedrichs clause — is byte-identical to r1.

**E2 / MINOR 1 tail** (+18 B) — payload line 1

> whose form domain consists of energy-finite functions

→

> whose form domain is the closure of smooth sections under the form norm

(matches appH L2315-2316).

**E3 / MINOR 6** (+8 B) — payload line 10 (the closer)

> and for the two sectors at \(n=2\)

→

> and checked for the two sectors at \(n=2\)

Net: 3 edits, +236 B, 3,205 B → 3,441 B.

### Stale passages elsewhere

None require replacement. The item-241 sentence at appH L2488 ("the integral
converges and \(C_{\mathrm{ray}}\) vanishes to second order in \(d\)") remains
true and is *sharpened* by \(C_{\mathrm{ray}}\sim-d^2/(4\pi)\) on the dilation
sub-family; the review's claim-class audit records this and no edit is proposed.
The frontier record's "\(\sim1/\sqrt\mu\)" parenthetical is contradicted by
measurement, but `reports/graph/frontier.yaml` is outside this folder's write
scope; the correction belongs to the next frontier diff-update, as the review
recommends.

### Payload build, guards and certificate

`gen242_r2.py` (10,500 B, sha1 `4a65eb8c9933f5d7b9c5c6614ef88b9f731e358b`)
rebuilds the payload deterministically from the **frozen r1 file** and runs the
payload_kit guards with every positive control. Recorded output
(`gen242_r2_output.txt`, 2,748 B, sha1 `df5928911dc877c2d3cc71df54b2dc776b875dc9`):

```
R1 payload (frozen source)  sha1 1606883f943a316e71d06d5d755a5a904e9c1e03  3205 B  CRLF=12
corrected snippet  419 B  sha1 636e914b648c2c1fb71d50a98cf9b6fa66ae350c  (re-extracted from review-r1.md)
snippet encoding: pure ASCII, no CR, no trailing newline -> NO conversion needed
  applied E1/MAJOR1-apex-dichotomy         +210 B  (cumulative +210 B)
  applied E2/MINOR1-form-domain             +18 B  (cumulative +228 B)
  applied E3/MINOR6-n2-honesty               +8 B  (cumulative +236 B)
edits: 3 applied, net +236 B, expected 3441 B, got 3441 B
byte invariants: ASCII-only, CRLF-only, no BOM, trailing blank embedded, no double blank, no trailing ws
payload guards: CLEAN
CTRL-FIRED  (20 kit controls)  bom, bare-lf, bare-cr, control-byte, double-blank, trailing-ws,
              label:no-such-label-kit, display-balance, inline-balance, brace-balance,
              long-inline, non-ascii, start, closer, closer-count, closure-claim,
              process-language, new-label, escape-tail, inline-split, double-backslash-cmd, orphan-name
CTRL-FIRED  (6 project regression guards)
              no-generic-completion, no-theorem-criterion, no-friedrichs-identification,
              no-sqrt-mu-tightening, no-kinetic-only-test, no-derived-for-n2
escape_survival r1 -> r2: \lambda (0,1,1)  \mu (15,20,5)
expected deltas from the 3 raw-byte edits: {'\lambda': 1, '\mu': 5}
escape_survival total: 76 command tokens over 27 distinct
PRE appH sha1 817b678badc8904ef0369c732b73d6e44f8590b2  1376052 B  CRLF=7033
anchor: count 1, byte offset 356531, appH line 2491
PRE   sha1 817b678badc8904ef0369c732b73d6e44f8590b2  1376052 B
INS   sha1 918acc9a77857d4805090adc4e286ef8f680a193  3441 B  CRLF=12
POST  sha1 f0d6b98e7e0618f5b42179f0f29d88ea112405c5  1379493 B
anchor PRE line 2491, POST line 2503
payload POST lines 2491-2502
POST independently recomputed by slicing: identical
POST prediction for integration: sha1 f0d6b98e7e0618f5b42179f0f29d88ea112405c5  1379493 B  CRLF=7045  (= PRE 1376052 B + payload 3441 B)
```

The six project regression guards each carry an **injected** positive control
whose injection is a plain-bytes mutation of the payload, so each is proved to
fire; `no-kinetic-only-test` searches for the literal `|u'|^2`, which is now
absent from the payload and would have been present in r1.

`cert242_r2.py` (3,029 B, sha1
`3109d57d694c6c1603fbc9dfc38c579ffcb6c932`) builds an out-of-repo copy of the
manuscript with the payload spliced and compiles it
(pdflatex; bibtex; pdflatex; pdflatex). Recorded output
(`cert242_r2_output.txt`, 1,636 B, sha1
`5484c5114d9851f8b97ce1df49e072f7d8f06a98`):

```
PRE  817b678badc8904ef0369c732b73d6e44f8590b2  1376052 B  (re-verified live)
PAY  918acc9a77857d4805090adc4e286ef8f680a193  3441 B
POST f0d6b98e7e0618f5b42179f0f29d88ea112405c5  1379493 B  CRLF=7045
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
bibtex Warning--: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
Output written: 583 pages, 4144944 bytes
probe 'In the recorded variables': 1        probe 'the doubled-coefficient form is': 1
probe 'it is finite for the regular branch': 1   probe 'and infinite for the singular branch': 1
probe 'and for the logarithmic branch': 1   probe 'whose form domain is the closure of smooth sections under the form norm': 1
probe 'and checked for the two sectors at': 1     probe 'The apex radial contribution is form-selected': 1
probe 'the certified roots are exactly': 1  probe 'the twisted lattice': 1
probe 'integer sector': 2                  probe 'the constant is finite': 1
probe 'occupies the zero cell': 1          probe 'they add no closure to the missing step of Problem': 2
throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines
control (trailing space injected): git diff --check rc=2 -> FIRED
scratch trees removed: True
CERT PASS
```

**0 Overfull \hbox above 2 pt in the full-manuscript build** (total 0, max
0.000 pt), 17/17 presence probes, `git diff --check` clean with a fired
trailing-space control. The r1 certificate's absence probe "The kinetic energy"
was dropped in r2 because `compile_cert` requires every listed probe to be
present; the absence of that sentence is instead checked at byte level in
`verify242_r2.py` W7a, with a fired control W7f.

---

## Verification scripts

All under `proposals/242-b-apex-channel-completion/`. Run with `python -I <script>`.

| Script | What it checks | Result |
|---|---|---|
| `verify242_r2.py` (12,067 B, `4d33b16175dda0ccdf997cb4861c0918cabaf257`) | the corrected dichotomy: W1 regular branch vs \(\mu(1-\varepsilon^{2\mu})\) and \(\to\mu\) at \(\varepsilon=10^{-300}\); W2 singular-branch growth law + \(\varepsilon\)-trend at \(\mu=0.05,0.5,0.99\); W3 log branch \(=\ln(1/\varepsilon)\) at \(\varepsilon=10^{-4}\dots10^{-100}\); **W4 teeth: kinetic-only \(=0\) exactly at \(\mu=0.5\)**; **W5 teeth: kinetic-only \(=\tfrac14\ln(1/\varepsilon)\) diverging while the corrected form gives 0**; W6 form identity; W7 payload byte guards | **16/16 checks passed; 9/9 controls fired; exit 0** |
| `verify242_r1.py` (frozen, `4fa37d7f…`) | the r1 pack, re-run unmodified | **byte-identical** to `verify242_r1_output.txt` (both sha1 `8f82305cd0e517898f771914243e7d6c8c52c888`, 6,921 B); 23/23 checks, 10/10 controls |
| `gen242_r2.py` (`4a65eb8c…`) | deterministic rebuild from the frozen r1 payload; snippet re-extraction from `review-r1.md`; 3 edits with before/after assertions; byte invariants; kit guards + 6 project guards with injected teeth; escape-survival delta; anchor count; POST double-computed by slicing | exit 0; all controls fired |
| `cert242_r2.py` (`3109d57d…`) | out-of-repo splice + 4-pass compile + citation/reference/overfull scan + 17 presence probes + `git diff --check` with control | **CERT PASS** |
| `marginscan242_r2.py` (`7c9caa53…`, see below) | minimal-document margin scan of both payloads at the manuscript's line-breaking parameters | **MARGIN SCAN PASS**, 0 overfull |
| `fence242_r2.py` (`8539f1da…`) | the ```latex fence in this file equals `payload_242_r2_canonical.tex` byte-for-byte after EOL normalization; the payload sentence equals the `review-r1.md` fence byte-for-byte; the r1 kinetic-only sentence is absent | **14 passed, 0 failed; FENCE IDENTITY PASS**; idempotent on re-run (`fence242_r2_rerun.txt`) |
| `snippet_242_r2.txt` (419 B, `636e914b…`) | the corrected sentence, re-extracted from the review fence; pure ASCII, no CR, no trailing newline | no conversion needed |

Margin scan detail (`marginscan242_r2_output.txt`): the minimal document is built from the
item-241 r1 preamble reused read-only from
`C:\Users\redgi\AppData\Local\Temp\margin241r1\margin241.tex` (2,824 B up to
`\begin{document}`; 7in x 10in geometry, lmodern, T1, microtype, amsmath/amssymb/amsthm/
mathtools, `\setstretch{1.12}`, `\emergencystretch=2em`, hyperref hidelinks, natbib), which
are the manuscript's line-breaking parameters. Scratch directory for the passing run:
`C:\Users\redgi\AppData\Local\Temp\margin242r2_81otzhcg`, removed by the script at the end
(the failing attempt used `...\margin242r2__sy18xtp`). Both payloads scan clean:
`r1 Overfull: total 0, > 2.0 pt: 0, max 0.000 pt` and
`r2 Overfull: total 0, > 2.0 pt: 0, max 0.000 pt`, with `CTRL-r1` and `CTRL-r2` both FIRED
(an injected unbreakable inline block is seen at 272.625 pt, so the scanner is not vacuous),
and `MARGIN SCAN PASS`. This is a cross-check only: the binding margin evidence is the
full-manuscript certificate, which also reports 0 overfull boxes.

Two record-keeping notes. (i) `fence242_r2.py` writes this file's payload fence from
`payload_242_r2_canonical.tex` rather than transcribing it, and its splice log line reports
*character* counts (40,930 -> 44,363 chars); the file is UTF-8 at 44,496 bytes, the extra
133 bytes being the multi-byte characters outside the fence (the payload itself is pure
ASCII, so its fence is 3,441 chars = 3,441 bytes). (ii) The script is idempotent: with the
marker consumed it verifies only, and a second run reproduces `14 passed, 0 failed` /
`FENCE IDENTITY PASS` without touching the file.

Note on the r1 grid: `verify242_r1.py` V8 uses
\(\mu\in\{0.2,0.4,0.6,0.8,0.99\}\). That grid is **not** evidence for
\(\mu=1/2\); the r2 control `W4-ctrl` asserts the omission explicitly so the
blind spot cannot be re-introduced silently.

### Reproduction pack

```
cd proposals/242-b-apex-channel-completion

python -I verify242_r2.py            > verify242_r2_rerun.txt 2>&1
  expect: "16/16 checks passed;  9/9 positive controls fired" and "ALL CHECKS PASSED / ALL CONTROLS FIRED"; exit 0.
  Invariants that must appear:
    W4  kinetic-only K for u = r^(1/2-mu) = r^0 = 1 at mu=0.5 : 0.000000e+00
    W4b G = 5.000000e+09  (mu=0.5, eps=1e-10)
    W1  max|diff| truncated = 4.29e-11, limit = 3.86e-08
    W2  max rel = 4.33e-11
    W3  G(1e-100) = 230.3
    W5  K(1e-100) = 57.56 ; G = 0.00e+00 at mu=0
    W7b the corrected snippet is present byte-for-byte   ok  419 B

python -I verify242_r1.py            > verify242_r1_rerun2.txt 2>&1
  expect: byte-identical to verify242_r1_output.txt (sha1 8f82305cd0e517898f771914243e7d6c8c52c888, 6921 B);
          "23/23 checks passed;  10/10 positive controls fired"; exit 0.

python -I gen242_r2.py               > gen242_r2_rerun.txt 2>&1
  expect: "edits: 3 applied, net +236 B, expected 3441 B, got 3441 B"; "payload guards: CLEAN";
          26 CTRL-FIRED lines; "POST prediction ... f0d6b98e7e0618f5b42179f0f29d88ea112405c5  1379493 B  CRLF=7045"; exit 0.

python -I cert242_r2.py              > cert242_r2_rerun.txt 2>&1
  expect: "rc=[0, 0, 0, 0]"; "Overfull hbox: total 0, > 2.0pt 0, max 0.000pt"; 17 probes; "CERT PASS"; exit 0.

python -I marginscan242_r2.py        > marginscan242_r2_rerun.txt 2>&1
  expect: "MARGIN SCAN PASS (no Overfull \hbox above 2.0 pt; worst observed 0.000 pt)";
          CTRL-r1 and CTRL-r2 both FIRED; exit 0.

python -I fence242_r2.py             > fence242_r2_rerun.txt 2>&1
  expect: "FENCE IDENTITY PASS"; all controls FIRED; exit 0.
```

Every script is deterministic and writes only inside this folder or under
`%TEMP%` (scratch trees are removed by the scripts themselves). No script writes
to `chapters/`, `reports/`, `bib/`, `figs/` or `scratch/`.

---

## Decisions Taken

1. **MINOR 1 tail ADOPTED** (the optional closure-phrasing tightening).
   Reason: after MAJOR 1, the phrase "energy-finite functions" is actively
   misleading — the natural reading is kinetic-energy finiteness, which is
   precisely the wrong test. "The closure of smooth sections under the form
   norm" is the manuscript's own phrasing at appH L2315-2316, so it adds no new
   content and removes an ambiguity. Rejected alternatives: (i) leave as is —
   keeps a phrase that invites the false test; (ii) a longer paraphrase — more
   bytes, no content.
2. **MINOR 6 ADOPTED** (the optional closer tightening, "derived" → "checked").
   Reason: the \(n=2\) two-sector finiteness is numerical (X-convergence at two
   \(d\) values, \(1.1\times10^{-13}\)), not a closed-form statement for all
   \(d\), so "derived" over-claims relative to the payload's own standard for
   the dilation sub-family, which *does* have a closed form. "Checked" is also
   the register the same sentence already uses for the zero-cell criterion
   ("is checked on seven families"). Rejected alternatives: (i) keep "derived" —
   an over-claim the review correctly flagged; (ii) "numerically checked for the
   two sectors" — redundant with "checked" and +11 B for no content.
3. **Supersession by copy, never by edit.** The r1 payload, generator,
   certificate, verification pack, exploration scripts and `proposal-r1.md`
   remain byte-frozen; r2 artifacts are new files. The r1 pins are restated in
   the table below so the superseded values stay visible.
4. **The gatekeeper's snippet is taken from the file, not from any message.**
   `gen242_r2.py` re-extracts it from the `review-r1.md` fence, asserts equality
   with `snippet_242_r2.txt`, and asserts pure-ASCII/no-CR/no-trailing-newline
   before use, so no EOL or entity conversion can enter silently.
5. **The margin scan is kept as a redundant cross-check** even though the
   full-manuscript certificate already reports 0 overfull boxes. Its first
   attempt failed for a script defect (it re-wrote the assembled document with
   the bare payload, so pdflatex saw no `\documentclass` and died on the first
   `\paragraph`); the failing script and output are preserved as
   `marginscan242_r2_attempt1_FAIL.py` / `..._output_attempt1_FAIL.txt`, and the
   fix is recorded in the script docstring. The scan now asserts on disk that
   the assembled document is what it wrote, and carries a per-payload injected
   overfull-box control proving the scanner is not vacuous.
6. **The 628.8 figure is recorded as a discretization artifact, not disputed as
   a claim.** The review's qualitative point stands and is the basis of the
   revision; only the quoted number is wrong, and it is quarantined here so no
   later package propagates it.
7. **No new derivation is added in r2.** The dispatch asked for a revision, and
   adding mathematics to a revision round would widen the diff the gatekeeper
   must re-derive. The remaining open steps are listed, not attacked.

---

## Milestone assessment

**Routine.** No `MILESTONE.md` trigger is claimed. r2 changes wording only: it
corrects a false statement of a test, adopts two tightenings, and adds
verification of the corrected statement. No critical-path step is derived, no
missing link is closed, and no status, priority or completion classification
changes. The r1 verdict already recorded `MILESTONE: none`; nothing in r2 moves
that.

---

## Status-label recommendation

Re-derived from the current sources this round: the problem-ledger appendix
keeps Problem B at `Status: OPEN. Priority: CRITICAL PATH. Completion:
PROGRAMME CONDITIONAL.` (appH L2203-2205, quoted verbatim above), and Chapter 17
lists B among the problems required at the full-GR / matrix-derived scope. The
critical-path set at this scope is A, B, C, D1, E, F, G-derived and N; this
package touches only B. **No label change is warranted or proposed**, and the
payload changes none. The r1 status-label recommendation stands unchanged.

---

## Author decision needed

**None.** r2 introduces no object, no definition, no assumption and no scope
statement. Spacetime remains emergent throughout; nothing here proposes a
fundamental metric.

---

## Remaining open step

Unchanged from r1, and not advanced by this round. To close the original target:

1. **Occupation of the zero cell on generic per-ray data** — either prove that
   the NAMCG doubling gluing produces data with \(\operatorname{tr}M(0)>2\), or
   find the spectral input that replaces the missing channel when the cell is
   empty. Seven families do not decide which. *This is the highest-value open
   avenue and the one whose success would be derivation-grade for avenue (i).*
2. **A proof, not a measurement, of the zero-cell criterion**, including the
   necessary direction.
3. **Identification of the radially traced Bessel kernel with the Friedrichs
   kernel** by a resolvent or semigroup comparison rather than boundary
   behaviour — gated upstream on item-237 (`PROGRAMME-CONDITIONAL`).
4. **A closed form for \(C_{\mathrm{ray}}\) beyond the dilation sub-family**, in
   particular the two-sector \(n=2\) case where the measured law is
   \(-0.0288\,d^2\) with the coefficient unexplained.
5. The ledger's own missing step — fixed-volume stationarity of the tensor block
   (appH L2225-2234) — remains untouched by this package and by item 242.

---

## Special instructions for the gatekeeper

**Scope limits.** This is a revision round. The mathematics to be re-derived is
the corrected apex dichotomy (§1 above) and the three raw-byte edits; the r1
monodromy algebra is unchanged and was already re-derived by you in `review-r1.md`.
Please do **not** re-adjudicate r1 findings that the r2 diff does not touch.

**What must not be asserted.** Not that avenue (i) is closed (generic certified
data still diverge — item-241 stands); not that the zero-cell criterion is a
theorem; not that the radially traced kernel *is* the Friedrichs kernel (boundary
behaviour only; item-237 is open); not that any label changed; not that the
\(\sim1/\sqrt\mu\) characterisation is supported.

**Re-check, in this order.**

1. The snippet identity: `snippet_242_r2.txt` against the `review-r1.md` fence,
   and the payload line-1 sentence against it (`fence242_r2.py`, `verify242_r2.py` W7b).
2. That the three edits are the *only* differences between
   `payload_242_r1.tex` and `payload_242_r2_canonical.tex` (+236 B, and the
   escape-survival delta exactly \(\{\lambda:1,\mu:5\}\)).
3. The two teeth: kinetic-only \(=0\) at \(\mu=1/2\) (exact, since \(u\equiv1\))
   and \(=\tfrac14\ln(1/\varepsilon)\) at \(\mu=0\). Off-default \(\mu\) values
   are welcome; the pack already runs 14 of them including 0.49/0.5/0.51.
4. The closed forms \(\mu(1-\varepsilon^{2\mu})\), \(\mu(\varepsilon^{-2\mu}-1)\),
   \(\ln(1/\varepsilon)\) — these are hand derivations in §1 and the numerics
   only confirm them.
5. That W6 is an identity check and is **not** offered as independent evidence.
6. The POST pins: recompute live at splice time. The r1 prediction
   `50914392…`/1,379,257 B/7,045 CRLF is superseded; the r2 prediction is
   `f0d6b98e…`/1,379,493 B/7,045 CRLF. **Do not carry the r1 POST forward.**
7. The frozen r1 pack must still re-run byte-identical
   (`verify242_r1_rerun_r2_output.txt`, sha1 `8f82305c…`, 6,921 B).
8. The margin scan is a redundant cross-check only; the binding margin evidence
   is the full-manuscript certificate (0 overfull, max 0.000 pt, 583 pages).

**Known imperfections, declared.** (a) The 628.8 figure in `review-r1.md` is a
discretization artifact (§5); the revision does not depend on it. (b) The
0.003183 in `proposal-r1.md` L433 is \(2\delta\) at \(d=0.1\), not the binding
separation (§4). (c) `explore242_b.py` L124 does not run as written (§4).
(d) `marginscan242_r2.py` attempt 1 failed on a script defect and is preserved
as a record (§Decisions Taken 5). None of these changes any payload byte.

---

## Artifact pins

**Frozen r1 set (untouched; superseded values stay visible here).**

| File | sha1 | Bytes |
|---|---|---|
| `proposal-r1.md` | `7413469256a310e92dea21844b78ac3a4d9ded04` | 30,116 |
| `payload_242_r1.tex` | `1606883f943a316e71d06d5d755a5a904e9c1e03` | 3,205 |
| `gen242_r1.py` | `e7c8486a75e4c080bfbeda8bcc4520b37c4a6252` | 9,403 |
| `gen242_r1_output.txt` | `f569efc2d0f17abc3ea7ae29637c0d65cf966dfa` | 1,893 |
| `cert242_r1.py` | `9c5130d618477cd098fe3a47adda17d4cfdaad41` | 2,394 |
| `cert242_r1_output.txt` | `915119fbfff6b0782f242a0622feeedd83c08b54` | 1,462 |
| `verify242_r1.py` | `4fa37d7f3106ffdb2227aebd58e2f3445dc48639` | 14,110 |
| `verify242_r1_output.txt` | `8f82305cd0e517898f771914243e7d6c8c52c888` | 6,921 |
| `explore242_a.py` … `explore242_h.py` | `2da8bfef…`, `2b7767cc…`, `a969bbf3…`, `fa2c9896…`, `f246ae7d…`, `41553b2c…`, `ff45e78f…`, `11579285…` | 4,422 / 5,224 / 5,841 / 6,740 / 9,768 / 4,305 / 6,287 / 3,721 |
| `review-r1.md` (gatekeeper, frozen) | `1243eaaa694b110f9817309e6191bb339e43f1be` | 19,399 |

**Superseded r1 integration prediction — do not carry forward:**
POST `5091439242b54228f6de74d654707d81dbec3964` / 1,379,257 B / 7,045 CRLF.

**r2 set (new).**

| File | sha1 | Bytes |
|---|---|---|
| `snippet_242_r2.txt` | `636e914b648c2c1fb71d50a98cf9b6fa66ae350c` | 419 |
| `payload_242_r2_canonical.tex` | `918acc9a77857d4805090adc4e286ef8f680a193` | 3,441 |
| `gen242_r2.py` | `4a65eb8c9933f5d7b9c5c6614ef88b9f731e358b` | 10,500 |
| `gen242_r2_output.txt` | `df5928911dc877c2d3cc71df54b2dc776b875dc9` | 2,748 |
| `verify242_r2.py` | `4d33b16175dda0ccdf997cb4861c0918cabaf257` | 12,067 |
| `verify242_r2_output.txt` | `db409c6f5e03f94805d1f53f6b1b90607dc17bba` | 7,669 |
| `verify242_r1_rerun_r2_output.txt` | `8f82305cd0e517898f771914243e7d6c8c52c888` | 6,921 |
| `cert242_r2.py` | `3109d57d694c6c1603fbc9dfc38c579ffcb6c932` | 3,029 |
| `cert242_r2_output.txt` | `5484c5114d9851f8b97ce1df49e072f7d8f06a98` | 1,636 |
| `marginscan242_r2.py` | `c95c8dd3d303981cce46463b8a9e66178c13bcec` | 6,353 |
| `marginscan242_r2_output.txt` | `98c623ed1cd4c55a6685ed9d3e6ee38f4a043c44` | 962 |
| `marginscan242_r2_attempt1_FAIL.py` | `7c9caa53097994e1cf2aa1ef6e679556a296b849` | 3,443 (superseded copy, kept for audit) |
| `marginscan242_r2_output_attempt1_FAIL.txt` | `2994861bc26eed233df3796eb26e5e9ea496c932` | 974 (the failed attempt) |
| `fence242_r2.py` | `8539f1dabe1cc017c43fcfa71abca8559c92912f` | 7,078 |
| `fence242_r2_output.txt` | `2a787bfbcdc2a713de1969b65143a044c0f17061` | 1,279 |
| `fence242_r2_rerun.txt` | `f513726f677ca5dcd15a9925d7743176b292afc1` | 1,202 (idempotence re-run) |
| `JOURNAL_r2_backup.md` | `e9ee67ab53ab46a4a1d160ade9c0c71888d30347` | 3,408 (pre-append journal) |

**r2 integration prediction:** POST sha1
`f0d6b98e7e0618f5b42179f0f29d88ea112405c5`, 1,379,493 B, 7,045 CRLF
(= PRE 1,376,052 B + payload 3,441 B), payload landing at POST lines
2491-2502 with the anchor moving 2491 → 2503. The integrator must recompute
these live against the current tree and re-verify the anchor before splicing.

**Journal.** `JOURNAL.md` is append-only. Its pre-append state
(3,408 B, sha1 `e9ee67ab53ab46a4a1d160ade9c0c71888d30347`) is preserved as
`JOURNAL_r2_backup.md` before the r2 entry is appended; the r1 entry above it is not edited.
