# Proposal 268-ch07-deltaA-G-normalisation, round 3

## Result

This is the M3 PRIOR-CLAIM-ERROR correction of ch07 eq:deltaA-G, routed from review-267-r1 F3.

**Round 3 is a packaging round only.** review-r2 is ACCEPT | M3 | PRIOR-CLAIM-ERROR (outside items only) | improving | OPEN 0/0. It accepted the r2 ch07 payload *together with* one ch06 edit, E9 (finding F11), given verbatim in review-r2 "Corrected snippet". r3 is r2 plus E9, so that the integrated text is exactly a proposal's text:
- **ch07 E1-E8:** unchanged from r2, byte for byte. The generator asserts this. POST e7f71f3156641e3b8f7573992653303fc8915962 / 23116 B.
- **ch06 E9:** copied byte-for-byte from review-r2. The generator extracts both fences from review-r2.md and asserts equality. PRE 54ae3e868f0e306d37d03c777919cbb486857435 / 22842 B, POST d56f4bf75de4cf42c4ac94b77ee205cf2f5f679d / 23022 B (+180 B).
- **Unchanged from r2:** the mathematics, the routed items and every other section. The text below is r2 with only the E9/F11 additions.

Round 2 addressed review-r1, F1-F10. The r2 result follows unchanged.

1. **Unchanged from r1; the gatekeeper re-derived it independently.**
   - About Minkowski spacetime, at first order and with h_{μν} = cT_{μν}, the corrected identity is
     κδA|_V/(8πG_eff) = **+(c/16πG_eff)** ∫dΣ^μ ξ^ν E_{μν}[T] + O(ℓ⁶).
   - The printed coefficient −1 is wrong in sign, normalisation and dimension.
   - Write the bulk stress response in eq:ward as λ(E − m_T²T). The Einstein-operator terms cancel if and only if λ = −c/(16πG_eff). This condition is the new display eq:Top-norm.
2. **Payload (F1, F2).** Hypothesis 6 of thm:mT now says explicitly that the posited normalisation eq:Top-norm is used *in place of* the rule eq:T-def for the stress response. Without that, Hypotheses 4 and 6 were jointly inconsistent (F1).
   - The Remark states that Hypothesis 6 replaces that rule in prop:ward and sec:ch7-stress.
   - The Strategy paragraph no longer says, unconditionally, that the metric stress forces m_T² = 0 (F2, new edit E7).
   - Minor findings F4 and F5 are applied, and F6 is applied as new edit E8.
3. **Corrected record (F3), for the author.** Whether thm:mT's conclusion survives without eq:Top-norm depends on the reading:
   - **Off-shell (identity) reading.** This is lem:arbitrary: arbitrary off-shell T, with T^op from eq:T-def. Here the hypotheses are jointly **inconsistent**, so m_T = 0 does not follow without the posit. This is the bounded no-go.
   - **Ward condition *replacing* the Fierz–Pauli equation, with λ = 2/c.** The result is E[T] = m_T²/(1 + c²/32πG_eff)·T, a renormalised mass. Only in this reading does "m_T = 0 does not follow" mean that a massive mode survives.
   - **On-shell reading.** Allowed tensor variations solve eq:FP-eom, E = m_T²T. The stress response λ(E − m_T²T) then vanishes for **every** λ, including λ = 0 (the background-metric reading) and λ = 2/c. The Ward identity gives (c/16πG_eff)(4πκ/15)ℓ⁴E_uu(p) = O(ℓ⁶). Hence E = 0 pointwise, so m_T²T = 0, and **m_T = 0 follows with no posit** on any nonzero on-shell variation.

   r1 stated "without the posit, m_T = 0 does not follow" unconditionally. That was wrong for the on-shell reading and is withdrawn. The next routed item is the on-shell reformulation of thm:mT.
4. **Labels and scope.** No label change. The only new label is eq:Top-norm. Problem B stays OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL.

## Target and status

- **Target.** This is an M3 correction of merged ch07 text, not a ledger problem. It was routed from review-267-r1 F3, avenue 1.
- **Context problem B.** appH L2203–2205, verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL." ch17 L124 reads "CRITICAL PATH; OPEN". The two sources agree.
- **Theorem role.** thm:mT is listed at ch17 L34–35 among results "closed as arguments from named hypotheses".
- **Current critical-path set** (ch17 L19–40 and appH): A, B, C, D1, E, F, G-derived, N.
- **Files edited (r3).** ch07 (E1-E8) and ch06 sec:ch6-bridge (E9, review-r2 F11).
- **Dependencies.** ch06 eq:ball-moment and the fixed-volume display (item 267); ch02 eq:T-def; ch07 eq:h-is-T, eq:einstein-op, eq:FP, eq:FP-eom, eq:Top-improved, lem:arbitrary; ch06 def:allowed, prop:ward; appH L4196.
- **Classification.**
  - DERIVED: the geometry and the algebra.
  - PROGRAMME-CONDITIONAL: the thm:mT cancellation, which is an explicit posit (off-shell formulation).

## Source reading

Digest plus targeted reads; this is not a full scan.
- **r3:** I re-hashed both target files live on 2026-12-22. ch07 95524cc09f1e3ccd825f20e5e24a48c77030f3f2 / 20739 B and ch06 54ae3e868f0e306d37d03c777919cbb486857435 / 22842 B both equal review-r2's PREs. I read all of review-r2. E9's ch06 context (sec:ch6-bridge, L496-510) was read in r2. r3 adds no new mathematics, so there were no other reads.

**r2 reading (unchanged):**
- I re-hashed ch07 live: 95524cc09f1e3ccd825f20e5e24a48c77030f3f2, 20739 B. This equals the r1 PRE and the item-267 POST.
- In r2 I read:
  - all of review-r1;
  - my proposal-r1, edits_r1, make_payload_r1 and JOURNAL;
  - ch07 L20–50 (Strategy), L228–262 (lem:arbitrary, lem:point) and L325–345 (Remark);
  - ch06 L312–330 (def:allowed) and L496–510 (sec:ch6-bridge);
  - appJ L26–31.
- The r1 reads are listed in proposal-r1 and were not repeated.
- No file was unreadable.
- Scan coverage under protocol 3(c) is as in r1. The gatekeeper accepted "literal full scan at 182 + full read of every file changed since" in review-r1. Nothing has changed since: the ch07 hash is identical.

## Research and reasoning

R1–R5 and R7 are unchanged from r1; the gatekeeper confirmed them in review-r1, checks 3–5. The changes are listed below.

**R6 (corrected per F3): consequence for thm:mT.** Insert the corrected eq:deltaA-G into eq:ward with a bulk response λ(E − m²T), and let k = c/(16πG_eff). The integrand of the residual is (λ + k)E − λm²T (F5 of `deltaA_norm_check.py`). There are four readings.

- **(a) With eq:Top-norm** (λ = −k). The residual is k·m²T. Dividing by −k gives eq:mass-identity, and lem:point gives m_T = 0. This is the theorem as restated. (`onshell_record_r2.py`, case c.)
- **(b) Off-shell, without eq:Top-norm** (lem:arbitrary; λ = 2/c, or 1, or 0).
  - Choose T with T(x₀) = 0 and E[T](x₀) ≠ 0 (script F7 of `deltaA_norm_check.py`). This forces λ + k = 0. That is impossible for λ = 2/c and real c, and for λ = 0. For λ = 1 it requires c = −16πG_eff.
  - So the hypothesis set is **inconsistent**: vacuous, not false. This is the bounded no-go of this item. Its hypothesis class is arbitrary off-shell, compactly supported T, with T^op given by eq:T-def.
- **(c) Ward condition replacing eq:FP-eom** (λ = 2/c). The condition (λ + k)E = λm²T gives E = m²_eff T with m²_eff = m²·32πG/(32πG + c²) (`onshell_record_r2.py`, case b). The result is a renormalised Fierz–Pauli mass, so here m_T = 0 does not follow.
- **(d) On-shell** (allowed variations solve eq:FP-eom, so E = m²T).
  - The residual is k·m²T for **every** λ (`onshell_record_r2.py`, case a, λ-free; control: off-shell the residual depends on λ).
  - At ℓ⁴ the Ward identity gives (c/16πG_eff)(4πκ/15)ℓ⁴E_uu(p) = O(ℓ⁶) for every p and every timelike u.
  - A symmetric tensor whose quadratic form vanishes on an open set of timelike vectors is zero. The script checks this with 10 timelike vectors; with 9 vectors a component stays free.
  - Hence E = 0, so m²T = 0, so m_T = 0 on any nonzero on-shell variation, with no posit.
  - **Unestablished obligations for this reading,** recorded so that the next item can discharge them:
    - (d1) lem:arbitrary speaks of spacetime-compactly supported T. A solution of the hyperbolic eq:FP-eom with compact spacetime support vanishes, by uniqueness of the Cauchy problem; this is standard and not scripted. So "allowed" has to be re-stated as on-shell variations with compactly supported Cauchy data on Σ∩D, or with support in a neighbourhood of D.
    - (d2) The Fierz–Pauli constraints (∂^μT_{μν} = 0, tracelessness) restrict the Cauchy data. Independence across blocks, def:allowed(3), has to be re-checked under them.
    - (d3) The constraint structure of the NAMCG block itself is not established (ch07 L109–124, as noted in review-r1).

  These obligations are why on-shell is not done in this package (see Decisions Taken).

**r1 R6 sentence withdrawn.** "So m_T = 0 rests on eq:Top-norm" is replaced by: *in the off-shell formulation of thm:mT, m_T = 0 rests on eq:Top-norm; in the on-shell formulation it does not, subject to (d1)–(d3).*

**F1 (consistency of the restated hypotheses).** Hypothesis 4 contains prop:ward, which defines T^op as the metric variation of the block's quadratic action. That is the eq:T-def rule, which gives λ = 2/c, or λ = 0 on the background metric. Neither equals −k. E4 and E5 (review-r1 snippets, verbatim) now say that Hypothesis 6 *replaces* that rule for the stress response in eq:ward, in prop:ward and in sec:ch7-stress. The restated Hypotheses 1–6 are therefore no longer contradictory by construction.
- eq:Top-norm is a posit about the response coefficient. Its consistency with the rest of the core is exactly the open question recorded in the Remark: the source-stress reading with c² = 32πG_eff.

**Does any r2 edit make an F7–F10 passage false in a new way?** I checked each passage.
- **ch07 L141–147 (F7).** E5 now says Hypothesis 6 replaces the eq:T-def rule "used … in Section~\ref{sec:ch7-stress}". That sentence is true whatever the outcome of F7. F7's defect, "holds for that full theory", is pre-existing and neither aggravated nor repaired.
- **appH L4196 (F8).** Untouched. E5's wording "the stress that the field equation of the block assigns to its sources" is the source-stress convention, under which "G_T = G_A" is correct.
- **F9.** Untouched; the edits keep a general c.
- **F10 passages.** *(r3: the ch06 bridge is now repaired by E9; see F11 below.)* None restates Hypothesis 6. The closest is the ch06 bridge, L504–507: "The stress-tensor term tracks m_T²T_{μν}. Compatibility of the two forces m_T = 0". It repeats, almost word for word, the Strategy sentence that E7 corrects. It was already overstated before this item, since the metric stress never cancelled, so it is not false in a new way. It is now inconsistent with ch07's own Strategy paragraph, though, so I rank it **first** in the routed F10 audit. Its natural repair is the same conditional E7 wording; in the on-shell formulation, by contrast, it would become accurate as written.

**F11 (review-r2; resolved by E9 in r3).** The gatekeeper pointed out that the ch06 bridge sentence ("The stress-tensor term tracks m_T²T_{μν}. Compatibility of the two forces m_T = 0") now contradicts ch07's corrected Strategy paragraph. This package creates the contradiction: E7 states "For the metric stress they do not cancel". E9 makes the bridge conditional, exactly as E7 does, and refers to the posit eq:Top-norm that this package already introduces.
- **Content check of E9.** It asserts that the stress side carries an Einstein-operator term. That is true for the general response λ(E − m_T²T) whenever λ ≠ 0. For λ = 0 the area term alone carries it, which is why the condition is phrased as "the Einstein-operator terms of the two sides cancel".
- **Conditional claim.** m_T = 0 follows given the cancellation. That is reading (a) of R6.
- E9 needs no new assumption, label or citation. It is the review's text, and I agree with it.

**Literature.** Unchanged from r1: Jacobson2016 is the only citation and its attribution is the same. No new bibliography entry.

## Claim classification

| Claim | Class |
|---|---|
| G⁽¹⁾[cT] = −(c/2)E[T]; corrected eq:deltaA-G with coefficient +c/(16πG_eff) (first order about Minkowski; area prefactor conditional on Problem F) | established derivation |
| Printed eq:deltaA-G wrong in sign, normalisation and dimension | established |
| Cancellation ⟺ eq:Top-norm; eq:T-def gives λ = 2/c (terms add); source-stress λ = −2/c cancels ⟺ c² = 32πG_eff ⟺ G_T = G_eff | established algebra |
| eq:Top-norm for the NAMCG tensor block, replacing eq:T-def in eq:ward | **posit** (Hypothesis 6, second part) |
| Off-shell without posit: hypotheses inconsistent | established conditional consequence (bounded no-go; class stated in R6(b)) |
| Ward replacing FP (λ = 2/c): renormalised mass m²/(1 + c²/32πG_eff) | established algebra |
| On-shell: m_T = 0 for every λ, no posit | conditional result, subject to unestablished obligations (d1)–(d3) |
| thm:mT conclusion m_T = 0 | conditional on restated Hypotheses 1–6 |
| ch06 bridge (E9): m_T = 0 follows if the Einstein-operator terms cancel, i.e. under the posit eq:Top-norm | conditional (restates reading (a); r3) |
| c = 1 (eq:h-is-T) vs c = 2/v (Repair II) | unresolved definitional discrepancy (F9, STRUCTURAL, routed) |

## Proposed changes

There are two files. They form one atomic change: ch07 must not be integrated without E9.

**File 1: `chapters/ch07-massless-tensor.tex` (unchanged from r2)**
- **PRE:** sha1 95524cc09f1e3ccd825f20e5e24a48c77030f3f2, 20739 B (live re-hash, 2026-12-22).
- **Edits:** 8 replace-once edits. Each OLD occurs exactly once in PRE (asserted), and no two edits overlap (asserted by `indep_post_r2.py`).
- **Source:** `edits_r3.txt`, blocks 1-8 (LF; applied as CRLF). These are byte-identical to `edits_r2.txt` (asserted).
- **POST:** sha1 e7f71f3156641e3b8f7573992653303fc8915962, 23116 B (INS +2377 B). The generator and the independent line-parser/positional splice agree, and the result is byte-equal to `ch07-massless-tensor-spliced-r2.tex` and to `ch07-massless-tensor-spliced-r3.tex`.
- **Labels:** the only new label is eq:Top-norm, absent in PRE and defined once in POST. All refs in POST resolve to a unique label. The refs added since r1 are eq:T-def (ch02 L177), prop:ward (ch06 L434), sec:ch7-stress (ch07 L139) and thm:mT.
- **Kept verbatim:** the label lines of eq:deltaA-G and eq:mass-identity; the eq:mass-identity display; the first two sentences of the Remark; the "It is not a derivation of Assumption~\ref{ass:EE} …" tail; the rest of the Strategy paragraph, including "The modular side … is the metric stress of the quadratic tensor action".

**File 2: `chapters/ch06-entanglement-equilibrium.tex` (new in r3: E9)**
- **PRE:** sha1 54ae3e868f0e306d37d03c777919cbb486857435, 22842 B (live re-hash, 2026-12-22).
- **Edit:** 1 replace-once edit. OLD occurs exactly once in PRE (asserted).
- **Source:** `edits_r3.txt`, block 9. It is byte-equal to the two ```latex fences of review-r2.md (asserted).
- **POST:** sha1 d56f4bf75de4cf42c4ac94b77ee205cf2f5f679d, 23022 B (+180 B). The generator and `indep_post_r3.py` agree, and the result is byte-equal to `ch06-entanglement-equilibrium-spliced-r3.tex`. It matches the POST stated in review-r2.
- **Labels:** none new. The refs eq:Top-norm (ch07, new in E3) and thm:mT each resolve to a unique label.
- **Kept:** the rest of sec:ch6-bridge verbatim, including "after which the surviving kinetic operator is", which is OLD's last line and is reproduced unchanged in NEW.

**r2 → r3 diff table**

| Edit | File | r2 | r3 | Δ bytes | Finding |
|---|---|---|---|---|---|
| E1-E8 | ch07 | as listed below | unchanged (byte-identical) | +2377 → +2377 | — |
| E9 | ch06 sec:ch6-bridge L506-507 | — | review-r2 "Corrected snippet", verbatim | new, +180 | F11 |
| total | | ch07 POST e7f71f31…/23116 B | ch07 POST e7f71f31…/23116 B; ch06 POST d56f4bf7…/23022 B | | |

**r1 → r2 diff table (unchanged)**

| Edit | Location | r1 | r2 | Δ bytes r1 → r2 | Finding |
|---|---|---|---|---|---|
| E1 | sec:ch7-area, eq:deltaA-G | as r1 | unchanged | +394 → +394 | — |
| E2 | hypotheses of eq:deltaA-G | "…are fixed by the geometry." | "…are fixed by the geometry once \(c\) is given." | +187 → +208 | F5 |
| E3 | sec:ch7-substitution | "The bulk stress~\eqref{eq:Top-improved} has the form …; \eqref{eq:Top-improved} displays λ=1. Inserted …, it gives the coefficient" | "Write the bulk stress response in~\eqref{eq:ward} as …; \eqref{eq:Top-improved} is the case λ=1. Inserted …, this response gives the coefficient" | +569 → +583 | F4 |
| E4 | thm:mT Hyp. 6 | "…and the normalisation~\eqref{eq:Top-norm} of the stress response." | review-r1 E4 verbatim ("…and, in place of the rule~\eqref{eq:T-def}, the normalisation … in~\eqref{eq:ward}.") | +77 → +147 | F1 |
| E5 | Remark | r1 E5 | review-r1 E5 verbatim (adds "Hypothesis~6 therefore replaces that rule, used for T^op in Proposition~\ref{prop:ward} and Section~\ref{sec:ch7-stress}, by the posited normalisation.") | +378 → +563 | F1 |
| E6 | Exercise 4 | as r1 | unchanged | +228 → +228 | — |
| E7 | Strategy, L44–45 | — | review-r1 E7 verbatim | new, +192 | F2 |
| E8 | Remark tail, L339–341 | — | "a Fierz--Pauli tensor block whose stress response is normalised by~\eqref{eq:Top-norm} cannot sit …" | new, +62 | F6 (optional; applied) |
| total | | +1833 B, POST 95e6a66a…/22572 B | +2377 B, POST e7f71f31…/23116 B | | |

The full text of every edit follows. Each is generated from `edits_r3.txt`, the authoritative source, so it is byte-identical apart from the CRLF conversion.

**E1. sec:ch7-area: eq:deltaA-G display and lead-in (as r1)**

OLD (occurs once in PRE):
```latex
Jacobson's geometric identity converts the same variation, after
integration against the conformal Killing vector and use of the
fixed-volume constraint, into
\begin{equation}
  \label{eq:deltaA-G}
  \frac{\kappa}{8\pi\Geff}\,\delta A
  =
  -\int_{\Sigma\cap D}
   \mathrm{d}\Sigma^\mu\,\xi^\nu
   \,\mathcal{E}_{\mu\nu}[T]
   +O(\ell^6).
\end{equation}
```
NEW:
```latex
At fixed volume the same variation is given by the display that
follows~\eqref{eq:ball-moment}, whose leading term is proportional to
\(\delta G_{\mu\nu}(p)u^\mu u^\nu\). For a variation supported on the
tensor block, \(\delta\psi=0\) and \(h_{\mu\nu}=c\,T_{\mu\nu}\), where
the constant \(c\) normalises \(T_{\mu\nu}\) relative to the metric
(\(c=1\) in~\eqref{eq:h-is-T}). On traceless tensors the linearized
Einstein tensor is
\(\delta G_{\mu\nu}=-\tfrac{c}{2}\,\mathcal{E}_{\mu\nu}[T]\), so
\eqref{eq:ball-moment} gives
\begin{equation}
  \label{eq:deltaA-G}
  \frac{\kappa}{8\pi\Geff}\,\delta A
  =
  \frac{c}{16\pi\Geff}
  \int_{\Sigma\cap D}
   \mathrm{d}\Sigma^\mu\,\xi^\nu
   \,\mathcal{E}_{\mu\nu}[T]
   +O(\ell^6).
\end{equation}
```

**E2. hypotheses of eq:deltaA-G (F5)**

OLD (occurs once in PRE):
```latex
Equation~\eqref{eq:deltaA-G} is imported from the geometry of small
diamonds, not re-derived here. Its hypotheses are: Riemann normal
coordinates of a smooth metric, with leading terms~\eqref{eq:RNC},
fixed volume, and
the identification of the area prefactor with \(\Geff\). The latter
remains conditional on the specified sector calculation in Problem~F;
Chapter~8 gives only the truncated heat-kernel identity.
```
NEW:
```latex
Equation~\eqref{eq:deltaA-G} is geometry of small diamonds, with the
leading term of~\cite{Jacobson2016}; it is derived here only for
first-order variations about Minkowski spacetime. Its hypotheses are:
Riemann normal coordinates of a smooth metric, with leading
terms~\eqref{eq:RNC}, fixed volume, the normalisation \(c\), and the
identification of the area prefactor with \(\Geff\). The latter
remains conditional on the specified sector calculation in Problem~F;
Chapter~8 gives only the truncated heat-kernel identity. The sign and
the coefficient \(c/(16\pi\Geff)\) are fixed by the geometry once
\(c\) is given.
```

**E3. sec:ch7-substitution (F4); eq:mass-identity display after it kept**

OLD (occurs once in PRE):
```latex
Insert~\eqref{eq:Top-improved} and~\eqref{eq:deltaA-G} into
\eqref{eq:ward}. The Einstein-operator terms cancel, and what
remains is
```
NEW:
```latex
Write the bulk stress response in~\eqref{eq:ward} as
\(\lambda(\mathcal{E}_{\mu\nu}[T]-m_T^2T_{\mu\nu})\), where the
constant \(\lambda\) depends on the definition of
\(T_{\mu\nu}^{\mathrm{op}}\) and on the normalisation of
\(T_{\mu\nu}\); \eqref{eq:Top-improved} is the case \(\lambda=1\).
Inserted with~\eqref{eq:deltaA-G} into~\eqref{eq:ward}, this response
gives the coefficient \(\lambda+c/(16\pi\Geff)\) of
\(\mathcal{E}_{\mu\nu}[T]\). The Einstein-operator terms therefore
cancel if and only if
\begin{equation}
  \label{eq:Top-norm}
  \lambda=-\frac{c}{16\pi\Geff}.
\end{equation}
For \(\lambda=1\) and \(c>0\) they add. With~\eqref{eq:Top-norm},
what remains, divided by \(-c/(16\pi\Geff)\), is
```

**E4. thm:mT Hypothesis 6 (F1; review snippet verbatim)**

OLD (occurs once in PRE):
```latex
    \item the geometric identity~\eqref{eq:deltaA-G} for small
          diamonds.
```
NEW:
```latex
    \item the geometric identity~\eqref{eq:deltaA-G} for small
          diamonds, and, in place of the rule~\eqref{eq:T-def}, the
          normalisation~\eqref{eq:Top-norm} of the stress response
          in~\eqref{eq:ward}.
```

**E5. Remark (F1; review snippet verbatim); first two sentences and the tail kept**

OLD (occurs once in PRE):
```latex
  quadratic terms; the latter return in Chapter~9. Hypothesis~6
  borrows a geometric identity used in Jacobson's argument. The cancellation of the Einstein-operator terms
in~\eqref{eq:mass-identity} also uses that the coefficient of
\(\mathcal E_{\mu\nu}\) in the stress response~\eqref{eq:Top-improved}
equals the coefficient of \(\mathcal E_{\mu\nu}\) in the area
term~\eqref{eq:deltaA-G}. This equality is part of the content of
Hypotheses~5 and~6 as written; it is not supplied by Hypothesis~4 or by the
identification of the area prefactor with \(\Geff\)
(Section~\ref{sec:status-B}). The
```
NEW:
```latex
  quadratic terms; the latter return in Chapter~9. Hypothesis~6
  has two parts. The identity~\eqref{eq:deltaA-G} is the geometry of
  Jacobson's argument. The normalisation~\eqref{eq:Top-norm}, on which
  the cancellation of the Einstein-operator terms
  before~\eqref{eq:mass-identity} rests, is posited. The
  rule~\eqref{eq:T-def}, applied to the block through
  \(h_{\mu\nu}=cT_{\mu\nu}\), gives \(\lambda=2/c\), for which the two
  terms add; Hypothesis~6 therefore replaces that rule, used for
  \(T_{\mu\nu}^{\mathrm{op}}\) in Proposition~\ref{prop:ward} and
  Section~\ref{sec:ch7-stress}, by the posited normalisation. The
  opposite sign, \(\lambda=-2/c\), is the stress that
  the field equation of the block assigns to its sources when its
  action is read as the gravitational action. It
  satisfies~\eqref{eq:Top-norm} if and only if \(c^2=32\pi\Geff\), that
  is, if the Newton constant \(c^2/32\pi\) of the linearized Einstein
  form of the block equals \(\Geff\) (Section~\ref{sec:status-B}).
  Neither this sign nor this coefficient is supplied by Hypothesis~4 or
  by the identification of the area prefactor with \(\Geff\). The
```

**E6. Exercise 4 (as r1)**

OLD (occurs once in PRE):
```latex
  \item \textbf{Sign in the Ward identity.}
    Track the sign from~\eqref{eq:Top-improved} through
    \eqref{eq:deltaA-G} to~\eqref{eq:mass-identity}. A sign error
    here would force \(m_T^2=0\) by the same logic but would
    mismatch the Einstein equation in Chapter~11. Fix the sign
    against Jacobson's first law for ordinary matter.
```
NEW:
```latex
  \item \textbf{Sign in the Ward identity.}
    Derive~\eqref{eq:deltaA-G} from the fixed-volume area variation of
    Section~\ref{sec:ch6-first-law} and~\eqref{eq:ball-moment}. Check
    that for ordinary matter the same signs in~\eqref{eq:ward} give
    \(\delta G_{\mu\nu}=8\pi\Geff\,\delta\langle T_{\mu\nu}\rangle\).
    Show that the rule~\eqref{eq:T-def} applied through
    \(h_{\mu\nu}=cT_{\mu\nu}\) gives \(\lambda=2/c\), for which the
    Einstein-operator terms add, and that \(\lambda=-2/c\)
    satisfies~\eqref{eq:Top-norm} only for \(c^2=32\pi\Geff\).
```

**E7. Strategy, ch07 L44-45 (F2; review snippet verbatim)**

OLD (occurs once in PRE):
```latex
\(m_T^2 T_{\mu\nu}\). The geometric side does not. Compatibility for
arbitrary compactly supported \(T_{\mu\nu}\) forces \(m_T^2=0\).
```
NEW:
```latex
\(m_T^2 T_{\mu\nu}\). The geometric side does not. If the
Einstein-operator terms of the two sides cancel, compatibility for
arbitrary compactly supported \(T_{\mu\nu}\) forces \(m_T^2=0\). For
the metric stress they do not cancel; the cancellation is the
normalisation~\eqref{eq:Top-norm} posited in Theorem~\ref{thm:mT}.
```

**E8. Remark tail (F6)**

OLD (occurs once in PRE):
```latex
  theorem is therefore a compatibility statement: a Fierz--Pauli
  tensor block cannot sit in an entanglement-stationary condensate
  unless it is massless.
```
NEW:
```latex
  theorem is therefore a compatibility statement: a Fierz--Pauli
  tensor block whose stress response is normalised
  by~\eqref{eq:Top-norm} cannot sit in an entanglement-stationary
  condensate unless it is massless.
```

**E9. ch06 sec:ch6-bridge (F11; review-r2 snippet verbatim)**

File `chapters/ch06-entanglement-equilibrium.tex`. OLD (L506-507; occurs once in PRE):
```latex
stress-tensor term tracks \(m_T^2 T_{\mu\nu}\). Compatibility of the
two forces \(m_T=0\), after which the surviving kinetic operator is
```
NEW:
```latex
stress-tensor term tracks \(m_T^2 T_{\mu\nu}\), together with an
Einstein-operator term. If the Einstein-operator terms of the two
sides cancel, which is the normalisation~\eqref{eq:Top-norm} posited
in Theorem~\ref{thm:mT}, compatibility of the two forces \(m_T=0\),
after which the surviving kinetic operator is
```


## Verification scripts

All paths are under `proposals/268-ch07-deltaA-G-normalisation/`. Run every command from the repository root.

**Mathematics (unchanged from r1)**
- **Re-run:** `python proposals/268-ch07-deltaA-G-normalisation/deltaA_norm_check.py` (sha1 1224468a30651ff8f1ee95cacd2947608e1e19d5).
- **Expected:** 18 PASS, 8 CTRL-FIRED, `ALL PASS`, and the invariant `ratio … = c/(16*pi*G)`.
- **Gatekeeper runs:** the default seed and seed 777123 both passed (review-r1, checks 1–2).

**F3 record check (new)**
- **Re-run:** `python proposals/268-ch07-deltaA-G-normalisation/onshell_record_r2.py`. Output: `onshell_record_r2.out`.
- **Expected:**
  - `on-shell residual: T*c*m2/(16*pi*G) | lambda-free: True`
  - `CTRL-FIRED off-shell residual depends on lambda`
  - `renormalised mass^2 (lambda=2/c): 32*pi*G*m2/(32*pi*G + c**2)`
  - `Top-norm residual = k m2 T`
  - `timelike u^a u^b X_ab = 0 (10 vectors) forces X = 0: True`
  - `CTRL-FIRED 9 vectors leave a free component`
  - `ALL PASS`

**r3 payload generator (both files)**
- **Build:** `python proposals/268-ch07-deltaA-G-normalisation/build_edits_r3.py`. It writes `edits_r3.txt` = `edits_r2.txt` + the E9 block extracted from review-r2.md, 7828 B.
- **Re-run:** `python proposals/268-ch07-deltaA-G-normalisation/make_payload_r3.py`. rc 0; output in `make_payload_r3.out`.
- **Expected lines:**
  - `E1-E8 identical to edits_r2.txt: OK`
  - `review-r2 snippet E9 OLD verbatim: OK` and `review-r2 snippet E9 NEW verbatim: OK`
  - `CTRL-FIRED review-r2-snippet-drift`
  - review-r1 E4, E5 and E7 verbatim: OK
  - `payload guards: CLEAN` ×9 and `escape-survival: OK` ×9, with html-entity and backslash-survival controls on all 9 edits
  - **206** CTRL-FIRED and **0** CTRL-DEAD. That is r2's 182, plus 23 for E9 (20 kit, html-entity, escape-survival, ch06-stale-teeth) and 1 for review-r2 drift.
  - `edit 9: OLD count 1; old 137 B -> new 317 B (delta +180)`
  - `stale ch06 bridge sentence: PRE 1, POST 0`
  - `POST chapters/ch07-massless-tensor.tex sha1 e7f71f3156641e3b8f7573992653303fc8915962 23116 B (byte-equal to spliced-r2)`
  - `POST chapters/ch06-entanglement-equilibrium.tex sha1 d56f4bf75de4cf42c4ac94b77ee205cf2f5f679d 23022 B`
  - `all refs in both POSTs resolve to a unique label`
  - `GENERATOR OK`
- **Both POSTs are pinned** inside the generator as assertions.

**Independent POST (r3, both files)**
- **Re-run:** `python proposals/268-ch07-deltaA-G-normalisation/indep_post_r3.py`. Output in `indep_post_r3.out`.
- **Method:** a separate line parser of `edits_r3.txt` with per-file positional byte splices from the live PREs.
- **Expected:**
  - `edits 9`
  - ch07: `edits 8 POST sha1 e7f71f3156641e3b8f7573992653303fc8915962 23116 B; equals ch07-massless-tensor-spliced-r3.tex: True | bare LF 0 bare CR 0`
  - ch06: `edits 1 POST sha1 d56f4bf75de4cf42c4ac94b77ee205cf2f5f679d 23022 B; equals ch06-entanglement-equilibrium-spliced-r3.tex: True | bare LF 0 bare CR 0`

**Certificate, r3 (out-of-repo, both spliced files)**
- **Re-run:** `python scripts/payload_kit.py cert <scratch-outside-repo> chapters/ch07-massless-tensor.tex=proposals/268-ch07-deltaA-G-normalisation/ch07-massless-tensor-spliced-r3.tex chapters/ch06-entanglement-equilibrium.tex=proposals/268-ch07-deltaA-G-normalisation/ch06-entanglement-equilibrium-spliced-r3.tex --probe "has two parts" --probe "therefore replaces that rule" --probe "whose stress response is normalised" --probe "they do not cancel" --probe "If the Einstein-operator terms of the two sides cancel"`. Output in `cert_r3.out`.
- **Result:**
  - rc [0,0,0,0]; undefined citations 0, undefined references 0, multiply defined 0; bibtex warnings 0;
  - **Overfull hbox total 0, >2pt 0**;
  - 627 pages, 4413127 B, the same as the gatekeeper's two-file certificate;
  - probes 1, 1, 1, 1 and **2**. The last phrase occurs once in E7 (ch07) and once in E9 (ch06), as expected;
  - git diff --check rc 0, control FIRED; scratch removed; `CERT PASS`.

**r2 payload generator (unchanged, retained)**
- **Re-run:** `python proposals/268-ch07-deltaA-G-normalisation/make_payload_r2.py`. rc 0; output in `make_payload_r2.out`.
- **Review-snippet check:** `review snippet E4 verbatim: OK`, `… E5 verbatim: OK` and `… E7 verbatim: OK`. These are extracted from the three ```latex fences of review-r1.md and compared byte-for-byte. E7's OLD is asserted equal to the review's quoted OLD. `CTRL-FIRED review-snippet-drift` confirms that a one-word mutation of the E4 snippet is detected.
- **Pins:** `PRE  chapters/ch07-massless-tensor.tex sha1 95524cc09f1e3ccd825f20e5e24a48c77030f3f2 20739 B`, live re-hash via `pk.read`.
- **Guards:**
  - `payload guards: CLEAN` ×8.
  - `escape-survival: OK` ×8.
  - 182 `CTRL-FIRED` lines and 0 `CTRL-DEAD`. The 20 kit controls ×8 include escape-tail, double-backslash-cmd and non-ascii.
  - The html-entity guard ×8 and the backslash-survival control ×8 come with their own positive controls.
  - There are 1 review-snippet-drift control, 1 wrong-coefficient teeth control and 6 r1-wording controls.
- **Replace-once counts:** `edit k: OLD count 1` for k = 1…8, with deltas +394, +208, +583, +147, +563, +228, +192, +62; `INS  delta +2377 B`.
- **r1-only wording absent.** These six strings each occur at least once in the r1 splice or in PRE (control) and 0 times in POST:
  - `displays \(\lambda=1\)`
  - `are fixed by the geometry.` followed by a line end
  - the r1 E4 tail
  - `terms add. The opposite sign`
  - `Compatibility for` / `arbitrary compactly`
  - `tensor block cannot sit in an entanglement-stationary condensate`
- **r2 wording present once:** 6/6.
- **Stale r1-era phrases:** 3/3 removed. The wrong eq:deltaA-G coefficient occurs once in PRE and 0 times in POST.
- **Output lines:** `POST chapters/ch07-massless-tensor.tex sha1 e7f71f3156641e3b8f7573992653303fc8915962 23116 B`, then `GENERATOR OK`.

**Independent POST**
- **Re-run:** `python proposals/268-ch07-deltaA-G-normalisation/indep_post_r2.py`.
- **Method:** a separate line-based parser; edits sorted by position, checked for no overlap, and spliced on bytes.
- **Expected:** `edits 8 POST sha1 e7f71f3156641e3b8f7573992653303fc8915962 23116 B; equals spliced-r2: True` and `bare LF 0 bare CR 0`.

**Certificate (out-of-repo)**
- **Re-run:** `python scripts/payload_kit.py cert <scratch-outside-repo> chapters/ch07-massless-tensor.tex=proposals/268-ch07-deltaA-G-normalisation/ch07-massless-tensor-spliced-r2.tex --probe "has two parts" --probe "therefore replaces that rule" --probe "whose stress response is normalised" --probe "they do not cancel"`. Output in `cert_r2.out`.
- **Result:**
  - rc [0,0,0,0];
  - undefined citations 0, undefined references 0, multiply defined 0;
  - bibtex warnings 0;
  - **Overfull hbox total 0, >2pt 0**;
  - 627 pages, 4412636 B;
  - all four probes = 1. They are PDF-text phrases, not labels;
  - git diff --check rc 0, control FIRED;
  - scratch removed;
  - `CERT PASS`.
- **Base tree:** the working tree, including the uncommitted items 266/267.

**Kit selftest (re-run in r3):** `python scripts/payload_kit.py selftest` gives `SELFTEST PASS (23 positive controls fired; …)`.

**Artifact sha1**

| File | sha1 |
|---|---|
| edits_r3.txt | 474b80aeab777c1a34bae9890c3594b107fb57f4 |
| build_edits_r3.py | fe2c82d569377978c1f5a29fe054b6c137433cb3 |
| make_payload_r3.py | aa6d816af1ce05a084932f9feaa917fb44c7725d |
| indep_post_r3.py | cbc713ac49916782f7538c46c819eb52191904d8 |
| ch07-massless-tensor-spliced-r3.tex | e7f71f3156641e3b8f7573992653303fc8915962 |
| ch06-entanglement-equilibrium-spliced-r3.tex | d56f4bf75de4cf42c4ac94b77ee205cf2f5f679d |
| review-r2.md (E9 snippet source) | 3a96831fe52499512bf4c54d7bd37987e2cb261a |
| edits_r2.txt | cba29af2a66e602de722382c5677edd712c99921 |
| make_payload_r2.py | 25916e57c9b1adde7e5a009084d4b902c9769c37 |
| ch07-massless-tensor-spliced-r2.tex | e7f71f3156641e3b8f7573992653303fc8915962 |
| indep_post_r2.py | a16851075f5fff6123cc36d08594cb5a78ec0008 |
| onshell_record_r2.py | 24568504a738b533ef23313757c44b2277b0ca3e |
| review-r1.md (snippet source) | abdb71a4fd1f5ae9473a2b4b2813eae8d422b70f |

The r1 and r2 artefacts are unmodified. ch07-massless-tensor-spliced-r1.tex is 95e6a66a…, and the r2 generator reads it as a control.

## Decisions Taken

1. **RESEARCHER-DECISION: option (i).** I integrate the posited-normalisation record now, with F1 and F2 fixed, and route the on-shell reformulation of thm:mT as the next item.
   - **Reasons.** (ii) is neither smaller nor fully verified. It would rewrite lem:arbitrary, which currently allows *spacetime*-compactly supported T. No nonzero solution of eq:FP-eom has compact spacetime support (d1), so (ii) also needs a new notion of allowed on-shell variation (Cauchy data on Σ∩D). It would need a check of def:allowed(3) under the FP constraints (d2), and it touches the block's unestablished constraint structure (d3). Each of these needs its own derivation and verification.
   - **What (i) gives.** It corrects the false display now, makes the posit honest, and keeps the hypothesis set consistent. It also leaves the theorem's conclusion and the infrared chain intact.
   - **Why the on-shell route comes next.** It is the most promising route favouring the infrared derivation, because it removes eq:Top-norm altogether. That is why it is the next item.
   - **Rejected:** (ii) now (larger and unverified); dropping thm:mT's conclusion (not false).
2. **F6: applied** (E8). The Remark's compatibility sentence restates the theorem's conclusion, so under the restated hypotheses it must carry the posit; without it, the sentence reads as the off-shell claim F1 showed inconsistent. The on-shell item will remove the qualifier if it succeeds.
3. **F4, F5: applied** as suggested. In F4 I also changed "it gives" to "this response gives" so that the antecedent is unambiguous.
4. **E4, E5 and E7 are taken verbatim from review-r1.** The generator checks this mechanically. I re-checked their content:
   - E5's "λ = 2/c … the two terms add" is r1 R5(ii).
   - E7's "For the metric stress they do not cancel" covers λ = 2/c (they add) and λ = 0 (no E-term on the stress side, so the area E-term is left over). Both readings are non-cancelling.
5. **F7–F10 are routed, not edited here.** No r2 edit makes one of them false in a new way (see Research and reasoning). The ch06 bridge (L504–507) moves to the top of the F10 audit because it now visibly disagrees with ch07's Strategy.
6. **General c kept** (unchanged from r1). Fixing c is F9 (STRUCTURAL, fundamentality).
7. **r3, F11: E9 adopted verbatim** as the gatekeeper's corrected snippet. The integrated text is then exactly this proposal's text.
   - **Rejected:** integrating ch07 alone. The book would print a sentence and its explicit correction one chapter apart.
   - **Rejected:** rewording E9. It is accepted and compiled as given, and it mirrors E7.
   - With E9 applied, the ch06 bridge leaves the F10 audit. The audit now starts at appJ L28-30.

## Milestone assessment

M3: this corrects a materially false prior claim. eq:deltaA-G was wrong in sign, normalisation and dimension. It also makes explicit that the off-shell thm:mT rests on a posited normalisation. This is not a breakthrough.

## Status-label recommendation

- **Critical-path set:** A, B, C, D1, E, F, G-derived, N (ch17 L19–40; appH).
- **Affected label:** Problem B, context only, **unchanged** (OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL).
- **thm:mT:** it carries no ledger label. Its ch17 L34–35 entry remains accurate in kind; naming the posit there belongs to the F10 audit.
- **Proposed label changes:** none.

## Author decision needed

None for this package.
- The c discrepancy (F9) is routed to the fundamentality agent as a pre-approved core-definition correction, as review-r1 F9 states.
- F7 carries a PRIOR-CLAIM-ERROR flag and is routed as its own correction item.

## Remaining open step

To remove the posit eq:Top-norm from thm:mT, the routed items are ranked derivation-first below.

1. **Next item: on-shell reformulation of thm:mT** (positive-aimed; it removes eq:Top-norm). Restrict the allowed tensor variations to solutions of eq:FP-eom. Then m_T = 0 follows for every λ (R6(d)). The proof obligations are:
   - (d1) restate lem:arbitrary with compactly supported Cauchy data on Σ∩D, or support near D, instead of spacetime compact support;
   - (d2) show that def:allowed(3) block independence survives the FP constraints ∂^μT_{μν} = 0 and tracelessness;
   - (d3) state honestly what is assumed about the constraint structure of the NAMCG block (ch07 L109–124);
   - re-run lem:point for on-shell variations: E_uu(p) = 0 for all p and all timelike u gives E = 0, hence m²T = 0.

   If this succeeds, Hypothesis 6 reduces to the geometry. The F6 qualifier (E8), E7's conditional and the Remark's posit sentence would then be revised.
2. **Source-stress identification** (positive-aimed, upstream: appH sec:status-B). Derive that the stress entering eq:first-law is the source stress with c² = 32πG_eff, i.e. G_T = G_A. The transferable finding from this item is that the sign is the source-stress sign (F8).
3. **F9 (STRUCTURAL, fundamentality).** Fix c via Repair II, c = 2/v. eq:Top-norm then becomes 8πG_eff v² = 1.
4. **F7 (PRIOR-CLAIM-ERROR).** Correct "holds for that full theory" at eq:Top-FP, ch07 L141–147, and re-check appH L4404 and L4415.
5. **F8 (wording).** State the sign convention at appH L4196; G_T = G_A is the source-stress reading.
6. **F10 (tier audit).** Name the posit, or the on-shell formulation once item 1 lands, in: appJ L28–30 (first; the ch06 bridge is handled by E9 in this package); ch16 L41–42; ch01 L58–61; ch05 L347–349; and, optionally, ch17 L34–35.

Problem B's stationarity step stays open in every case.

## Special instructions for the gatekeeper

- **Do not assert:**
  - that the E-cancellation is derived;
  - that the on-shell route is established (it is a conditional result with open obligations (d1)–(d3));
  - that c is fixed;
  - any label or scope change.
- **Re-check:**
  - the three review snippets are byte-identical (the generator does this, but please confirm independently);
  - E3 still reads correctly after the F4 rewording;
  - E8 is faithful to the restated theorem;
  - nothing in the r2 text claims the posit is needed in the on-shell reading. The payload speaks only of the theorem as stated, which uses lem:arbitrary.
- **r3 is packaging only.** Please confirm:
  - E1-E8 are byte-identical to r2;
  - E9 is byte-identical to review-r2 "Corrected snippet";
  - both POSTs are as pinned.

  There is no new mathematics to re-derive.
- **Integration: two files, atomic.**
  - ch07: PRE 95524cc0…/20739 B → POST e7f71f3156641e3b8f7573992653303fc8915962 / 23116 B.
  - ch06: PRE 54ae3e86…/22842 B → POST d56f4bf75de4cf42c4ac94b77ee205cf2f5f679d / 23022 B.
  - Re-hash both files before splicing and abort on mismatch.
  - Use `edits_r3.txt` (9 replace-once edits, LF→CRLF) or copy the bytes of `ch07-massless-tensor-spliced-r3.tex` and `ch06-entanglement-equilibrium-spliced-r3.tex`.
  - Do not integrate ch07 without E9.
