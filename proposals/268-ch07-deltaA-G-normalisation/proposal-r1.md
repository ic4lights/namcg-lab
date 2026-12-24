# Proposal 268-ch07-deltaA-G-normalisation, round 1

## Result

M3 PRIOR-CLAIM-ERROR correction of ch07 eq:deltaA-G (review-267-r1 F3).

1. **Error confirmed, independently re-derived.** About Minkowski spacetime, to first order, take the fixed-volume law (ch06, the display after eq:ball-moment), the ball moment eq:ball-moment, and the identity G⁽¹⁾_{μν}[cT] = −(c/2)E_{μν}[T] for traceless T. Together they give
   κδA|_V/(8πG_eff) = **+(c/16πG_eff)** ∫dΣ^μ ξ^ν E_{μν}[T] + O(ℓ⁶),
   where h_{μν} = cT_{μν} (c = 1 in eq:h-is-T). The printed eq:deltaA-G has coefficient −1. That is wrong in sign and in normalisation, and for a canonically normalised T it is also dimensionally inconsistent.
2. **Does the E-cancellation survive?** Write the bulk stress response in the form of eq:Top-improved with an overall constant λ, i.e. λ(E − m_T²T). The E-terms in eq:ward cancel **if and only if λ = −c/(16πG_eff)**. Three readings were checked:
   - **eq:Top-improved as printed (λ = 1).** The terms add, for every c > 0.
   - **eq:T-def applied to the block through h = cT (λ = +2/c).** The terms add, for every real c ≠ 0.
   - **Source-stress reading (λ = −2/c).** This is the stress that the block's field equation assigns to its sources when the block action is read as the gravitational action. The terms cancel **if and only if c² = 32πG_eff**, i.e. G_T = G_eff, where G_T = c²/32π is the Newton constant of the block's own linearised Einstein form. This is the G_T = G_A condition already recorded at appH L4196.

   So the cancellation survives as geometry for exactly one normalisation, and only in the source-stress reading. Neither the sign of λ nor c² = 32πG_eff is supplied by the existing definitions, so the cancellation is a **posit**.
3. **Correction: option (b), informed by (a).**
   - eq:deltaA-G now states the correct geometric identity, derived from integrated ch06 displays.
   - A new display eq:Top-norm (λ = −c/16πG_eff) records the cancellation condition.
   - thm:mT Hypothesis 6 becomes "the geometric identity eq:deltaA-G … and the normalisation eq:Top-norm of the stress response".
   - The Remark and Exercise 4 are updated to match.
   - **thm:mT's conclusion is unchanged, and its proof is valid under the restated hypotheses.** With eq:Top-norm, the residual divided by −c/(16πG_eff) is exactly eq:mass-identity; lem:point is untouched.
4. **Finding for the author (reported, not edited).** Without the posit, the hypotheses do not give m_T = 0:
   - Under the eq:T-def reading (λ = 2/c) with lem:arbitrary (arbitrary off-shell T), the hypotheses are jointly inconsistent. The identity (λ + c/16πG)E[T] = λm²T cannot hold for all T (script F7).
   - Read instead as a field equation on states, it gives E[T] = [m_T²/(1 + c²/32πG_eff)]T. That is a renormalised Fierz–Pauli mass, not m_T = 0.

   The conclusion is therefore not false, but it depends on the posit eq:Top-norm. Until this item, that posit was presented as geometry. No label change follows (see below).

## Target and status

- **Target:** M3 correction of merged text in ch07. It is not a ledger problem. It was routed from review-267-r1 F3, avenue 1 in its "Avenues favouring the infrared derivation".
- **Context problem: B.** appH L2203–2205, verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived." ch17 L121–136: Problem B is CRITICAL PATH and OPEN, and "Assumption~\ref{ass:EE} is the physical engine of Theorem~\ref{thm:mT}". There is no discrepancy between the two sources.
- **Theorem role.** thm:mT is listed at ch17 L34–35 under "closed conditionally inside the book". It is not a problem label.
- **Dependencies:** ch06 eq:ball-moment and the δA|_V display (item 267); ch02 eq:T-def; ch07 eq:h-is-T, eq:einstein-op, eq:FP, eq:Top-improved; appH L4196 (the G_T = G_A paragraph).
- **Classification of this item:** DERIVED for the geometry and the algebra. The thm:mT cancellation is PROGRAMME-CONDITIONAL; it is now an explicit posit.

## Source reading

Digest plus targeted reads. `make_digest.py --check` reported DIGEST CURRENT, but the tree is dirty, so that check is weak evidence. I re-hashed live: ch07 is 95524cc0…/20739 B, matching the pin.

**Read in full or in the relevant range:**

| Source | Range |
|---|---|
| ch07 | whole file |
| ch06 | L60–140 (ass:EE, eq:vol-exp); L200–330 (eq:first-law, eq:ball-moment, δA\|_V, eq:first-law-zero); L400–450 (prop:ward) |
| ch05 | L40–300: eq:delta-Phi, eq:convert, eq:algebraic-split, eq:pieces-def, eq:psi-h, eq:ST-generic |
| ch04 | L75–400: eq:higgs-frame, eq:vev-is-frame, def:vierbein, eq:g-from-e, eq:linear-frame, eq:linear-metric |
| ch02 | eq:T-def |
| ch17 | L25–40, L119–136, L770–778 |
| appH | L2203–2205; L4195–4198 (normalisation paragraph); L4404; L4415; L5548, L5644, L6460, L7006 |
| ch11 | L45–60 |
| other thm:mT use sites | ch16 L38–46, L338–346; appE L12–18; appF L3–8; ch08 L90–96; ch01 L58–63 |
| review-267 | r1 (in full, including F3 and Scope avenues) and r2 (in full) |
| ledger | block ## 267 |

None of these restates Hypothesis 6 or the sign of eq:deltaA-G. The only uses outside ch07 are appH L4196 (eq:deltaA-G, eq:Top-improved), L4404 and L4415 (eq:Top-FP), all checked; see below. `label_index_r1.out` lists every use site of eq:deltaA-G, eq:Top-improved, eq:mass-identity, eq:h-is-T, eq:ward, eq:ball-moment, eq:T-def and thm:mT. No file was unreadable.

**Scan coverage under protocol 3(c).** Hypothesis 6 of a theorem changes, so 3(c) applies; the gatekeeper decides coverage. The literal full scan at ordinal 182 (scratch/gk267/scan-attestation-{1..5}-of-5.md) covers the manifest. Since then, only item 267's ch06/ch07/appB integration has changed chapter files (review-267-r2 manifest check). This item edits ch07 only.

## Research and reasoning

**R1. Linearised Einstein tensor on the tensor block.** For traceless h, R⁽¹⁾_{μν} = ½(∂_μ∂^ρh_{ρν} + ∂_ν∂^ρh_{ρμ} − □h_{μν}) and R⁽¹⁾ = ∂∂h. So G⁽¹⁾_{μν}[h] = −½E_{μν}[h], with E as in eq:einstein-op.
- Script A1 checks this from Christoffel symbols and Riemann, built from scratch for a random degree-3 traceless h.
- Teeth A2: the sign +½ fails.
- Teeth A3: an h with trace fails, because of the trace terms.
- For a variation supported on the tensor block, δψ = 0 by Definition def:allowed(3) and eq:algebraic-split, so h = cT and G⁽¹⁾[h] = −(c/2)E[T].

**R2. Fixed-volume area and ball moment.** These come from ch06 (item 267). I re-derived them with exact sphere-monomial integrals on random degree-5 data.
- δA|_V = δA − (2/ℓ)δV has ℓ⁴ coefficient −(4π/15)G⁽¹⁾_{00}(p) (B1). It has no ℓ⁰…ℓ³ or ℓ⁵ terms (B2).
- Teeth B3: without the volume correction an ℓ² term survives.
- A4: G⁽¹⁾_{00} = ½R⁽¹⁾_Σ at t = 0 for a general h_{μν}(t,x).
- C1/C2: ∫ξ^0 X_{00}dV = (4πκ/15)ℓ⁴X_{00}(p) + O(ℓ⁶).

**R3. Corrected eq:deltaA-G.**
κδA|_V/(8πG) = −(κ/8πG)(4π/15)ℓ⁴G⁽¹⁾_uu = −(1/8πG)∫dΣξG⁽¹⁾ = +(c/16πG)∫dΣ ξ E[T] + O(ℓ⁶).
- Script D1 obtains the exact ratio c/(16πG) symbolically on a random degree-4 traceless T.
- D2: the printed coefficient −1 fails.
- D3: −c/(16πG) fails.
- D4 checks the sign against ordinary matter. With T_m = G⁽¹⁾/(8πG), eq:ward vanishes at ℓ⁴, which is Jacobson's δG = 8πG δ⟨T⟩.
- Teeth D5: the opposite sign fails.
- The review-267-r1 F3 statement, "+(1/16πG_eff)∫dΣξE for h = T", is the case c = 1.

**R4. Which c do the definitions fix? Discrepancy flagged, not fixed.**
- **c = 1** (ch07 eq:h-is-T and ch05 eq:psi-h). ψ = η^{μν}h_{μν} with h = T + ¼ηψ.
- **c = 2/v** (ch04 Repair II, eq:vev-is-frame). We have e = Φ/v and ch05 eq:delta-Phi gives Φ = vδ + δΦ, so e = δ + δΦ/v. With eq:linear-frame, e = δ + ½h + ω. Then h = (2/v)(T + ¼ηψ) and tr h = (2/v)ψ, which contradicts eq:psi-h by the factor 2/v.
- With eq:FP canonically normalised (mass dimension [T] = 1) and h dimensionless, c has dimension of length. "c = 1" is then a choice of units at best.

Reconciling eq:h-is-T / eq:psi-h with Repair II changes a core definition (ch04/ch05). Under the brief this is STRUCTURAL, so it is reported under "Author decision needed" and not proposed. The correction is therefore written for a general constant c, noting "c = 1 in eq:h-is-T", and it is valid under either normalisation.

**R5. Stress normalisation and the cancellation.** Write the bulk stress as λ(E − m²T), the form of eq:Top-improved. Then eq:ward gives ∫ξ[(λ + c/16πG)E − λm²T] = O(ℓ⁶), and cancellation holds ⟺ λ = −c/(16πG) (F1).
- **(i) eq:Top-improved as printed, λ = 1.** Cancellation would need c = −16πG; for c > 0 the terms add (F4 teeth).
- **(ii) eq:T-def applied through h = cT.**
  - E1 shows that the full Fierz–Pauli EL at traceless h is δS/δh_{ab} = (E − m²T)^{ab}. This is a sympy euler_equations check over all 10 components, with the off-diagonal factor ½; it is eq:FP-eom.
  - Since g^{μν} = η^{μν} − cT^{μν} + O(T²), the chain rule gives T^op = −2δS/δg^{μν} = (2/c)δS/δT^{μν}, so λ = +2/c.
  - λ and c/(16πG) have the same sign for every real c ≠ 0, so the terms always add (F2).
- **(iii) Source-stress reading.**
  - Add a source with eq:T-def stress τ through S_m = ½∫h_{μν}τ^{μν}. The block's field equation then gives τ = −(2/c)(E − m²T) (E2), so λ = −2/c.
  - Cancellation ⟺ 2/c = c/(16πG) ⟺ c² = 32πG_eff (F3).
  - At m = 0, S_T = ½∫TET = (1/2c²)∫hEh. The traceless EH quadratic form is (1/64πG_T)∫hEh, from S_EH⁽²⁾ = −(1/32πG)∫hG⁽¹⁾[h] (standard, from δS_EH = (1/16πG)∫√−g G_{μν}δg^{μν}). Hence G_T = c²/32π (F6), and F3 ⟺ G_T = G_eff.
  - This is exactly the "G_T = G_A" requirement of appH L4196. That paragraph reads the condition as G⁽¹⁾ = 8πG_A δ⟨T^op⟩, which is the source-stress sign. Its sign convention for "metric response" is not stated there; see the follow-up below.
- **(iv) eq:T-def applied to the background metric at fixed T,** as ch07 L141–144 literally says. The metric stress of a quadratic action is quadratic in T, so its first-order variation about T = 0 vanishes and λ = 0; there is no cancellation either. This is a standard observation and is not scripted. It also bears on the statement at ch07 L145–147 that eq:Top-FP "holds for that full theory". That is routed as a follow-up; this item does not edit it (smallest text).

**R6. Consequence for thm:mT.**
- With eq:Top-norm, the residual is −λm²∫ξT = (c/16πG)m²∫ξT. F5 checks this pointwise on the integrand. Dividing by −c/(16πG) gives exactly eq:mass-identity, and lem:point and the proof follow unchanged.
- Without eq:Top-norm, two outcomes are possible:
  - **Identity reading** (lem:arbitrary: arbitrary off-shell T). Take T with T(x₀) = 0 and E[T](x₀) ≠ 0; F7 gives T_xy = z² − 1 at (0,0,0,1). Such a T forces λ + c/16πG = 0, which is impossible for λ = 1 or λ = 2/c. The hypothesis set is then inconsistent.
  - **Field-equation reading** (states only). One gets (λ + c/16πG)E[T] = λm²T. For λ = 2/c this is E[T] = m²/(1 + c²/32πG)·T, a massive Fierz–Pauli equation, so m_T = 0 does not follow.
- So m_T = 0 rests on eq:Top-norm. The Remark already said, before this item, that the coefficient equality was "part of the content of Hypotheses 5 and 6 as written". This item makes the posit explicit and correctly signed. It does not create a new dependence.

**R7. Dimensions** (G1–G3). With canonical T, h dimensionless and [G] = −2:
- [c/(16πG)·E[T]] = 4, the dimension of a stress;
- [E[T]] = 3 ≠ 4, so the printed eq:deltaA-G, with coefficient −1, is inconsistent (G2 teeth);
- [λ] = 1 for both 2/c and −c/16πG.

**Literature.** Jacobson 2016 (bib key Jacobson2016; arXiv:1505.04753) is cited only for "the leading term", i.e. δA|_V ∝ −(4π/15)ℓ⁴G_00 (eq. (7)). That attribution is already integrated in ch06 L255–257. The gatekeeper body-verified it in review-267-r1 (pdftotext of v4). I did not re-fetch it this round. My script re-derives the coefficient independently (B1). `python scripts/citecheck.py bib/namcg.bib Jacobson2016` (re-run this round) returns `NO-IDENTIFIER  not independently verified`, since the entry has no DOI or eprint, so the record metadata is not independently verified by the tool. No new bibliography entry is added.

## Claim classification

| Claim | Class |
|---|---|
| G⁽¹⁾[cT] = −(c/2)E[T] (traceless T) | established (A1) |
| δA\|_V ℓ⁴ law, ball moment, O(ℓ⁶) remainders (Minkowski, first order) | established (item 267; B1/B2/C1/C2) |
| Corrected eq:deltaA-G, coefficient +c/(16πG_eff) | established derivation (D1), conditional on the area-prefactor identification (Problem F) as before |
| Printed eq:deltaA-G (−1) wrong in sign, normalisation and dimension | established (D2/D3/G2) |
| E-cancellation ⟺ λ = −c/(16πG_eff) | established algebra (F1) |
| eq:T-def through h = cT gives λ = +2/c, so the terms add | established (E1 + chain rule, F2) |
| Source-stress reading gives λ = −2/c; cancellation ⟺ c² = 32πG_eff ⟺ G_T = G_eff | established (E2, F3, F6) |
| eq:Top-norm holds for the NAMCG tensor block | **posit** (Hypothesis 6, second part) |
| c = 1 (eq:h-is-T) vs c = 2/v (Repair II) | unresolved definitional discrepancy (flagged) |
| Without eq:Top-norm: inconsistency (identity reading) or renormalised FP mass (field-equation reading) | established conditional consequence (F7 + algebra) |
| thm:mT conclusion m_T = 0 | conditional on Hypotheses 1–6 as restated (unchanged in kind) |

## Proposed changes

There is one file, `chapters/ch07-massless-tensor.tex`, with PRE 95524cc09f1e3ccd825f20e5e24a48c77030f3f2 / 20739 B. It receives 6 replace-once edits, each OLD occurring exactly once (asserted), with source in `edits_r1.txt` (LF; applied as CRLF). POST is 95e6a66aad03bf72517411e12673ed843c7805c6 / 22572 B (+1833 B). There is one new label, `eq:Top-norm`, verified absent before the edit and defined once after it. All refs resolve: eq:ball-moment, eq:h-is-T, eq:RNC, eq:Top-improved, eq:deltaA-G, eq:ward, eq:Top-norm, eq:mass-identity, eq:T-def, sec:status-B, sec:ch6-first-law. The cite key Jacobson2016 is in the bib.

**E1. sec:ch7-area, L182–193.** This replaces the sentence "Jacobson's geometric identity converts the same variation, …" and the eq:deltaA-G display. The label is kept. The following "The right-hand side contains the Einstein operator…" paragraph is kept verbatim.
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

**E2. L199–205.** This replaces "Equation~\eqref{eq:deltaA-G} is imported from the geometry of small diamonds, not re-derived here. … Chapter~8 gives only the truncated heat-kernel identity."
```latex
Equation~\eqref{eq:deltaA-G} is geometry of small diamonds, with the
leading term of~\cite{Jacobson2016}; it is derived here only for
first-order variations about Minkowski spacetime. Its hypotheses are:
Riemann normal coordinates of a smooth metric, with leading
terms~\eqref{eq:RNC}, fixed volume, the normalisation \(c\), and the
identification of the area prefactor with \(\Geff\). The latter
remains conditional on the specified sector calculation in Problem~F;
Chapter~8 gives only the truncated heat-kernel identity. The sign and
the coefficient \(c/(16\pi\Geff)\) are fixed by the geometry.
```

**E3. sec:ch7-substitution, L210–212.** This replaces "Insert~… The Einstein-operator terms cancel, and what remains is". The eq:mass-identity display that follows is kept verbatim.
```latex
The bulk stress~\eqref{eq:Top-improved} has the form
\(\lambda(\mathcal{E}_{\mu\nu}[T]-m_T^2T_{\mu\nu})\), where the
constant \(\lambda\) depends on the definition of
\(T_{\mu\nu}^{\mathrm{op}}\) and on the normalisation of
\(T_{\mu\nu}\); \eqref{eq:Top-improved} displays \(\lambda=1\).
Inserted with~\eqref{eq:deltaA-G} into~\eqref{eq:ward}, it gives the
coefficient \(\lambda+c/(16\pi\Geff)\) of
\(\mathcal{E}_{\mu\nu}[T]\). The Einstein-operator terms therefore
cancel if and only if
\begin{equation}
  \label{eq:Top-norm}
  \lambda=-\frac{c}{16\pi\Geff}.
\end{equation}
For \(\lambda=1\) and \(c>0\) they add. With~\eqref{eq:Top-norm},
what remains, divided by \(-c/(16\pi\Geff)\), is
```

**E4. thm:mT, Hypothesis 6, L301–302.**
```latex
    \item the geometric identity~\eqref{eq:deltaA-G} for small
          diamonds, and the normalisation~\eqref{eq:Top-norm} of the
          stress response.
```

**E5. Remark, L330–338.** This replaces "Hypothesis~6 borrows … (Section~\ref{sec:status-B}). The". The first two sentences of the Remark and the "theorem is therefore a compatibility statement …" tail are kept.
```latex
  quadratic terms; the latter return in Chapter~9. Hypothesis~6
  has two parts. The identity~\eqref{eq:deltaA-G} is the geometry of
  Jacobson's argument. The normalisation~\eqref{eq:Top-norm}, on which
  the cancellation of the Einstein-operator terms
  before~\eqref{eq:mass-identity} rests, is posited. The
  rule~\eqref{eq:T-def}, applied to the block through
  \(h_{\mu\nu}=cT_{\mu\nu}\), gives \(\lambda=2/c\), for which the two
  terms add. The opposite sign, \(\lambda=-2/c\), is the stress that
  the field equation of the block assigns to its sources when its
  action is read as the gravitational action. It
  satisfies~\eqref{eq:Top-norm} if and only if \(c^2=32\pi\Geff\), that
  is, if the Newton constant \(c^2/32\pi\) of the linearized Einstein
  form of the block equals \(\Geff\) (Section~\ref{sec:status-B}).
  Neither this sign nor this coefficient is supplied by Hypothesis~4 or
  by the identification of the area prefactor with \(\Geff\). The
```

**E6. Exercise 4, L452–457.**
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

**Use sites checked; none needs an edit in this item:**
- **appH L4196.** It already uses "eq:deltaA-G in the form of Jacobson2016, in which δA|_V is proportional to G⁽¹⁾_00[h]". After E1, eq:deltaA-G is exactly that form, so the old conflict disappears. Its G_T = G_A is the c² = 32πG_eff condition of E5.
- **appH L4404 and L4415** (eq:Top-FP superpotential). They are consistent: L4415 already notes that the superpotential edge term changes the coefficient of E, i.e. λ.
- **Summaries that cite only the conclusion of thm:mT,** not Hypothesis 6:
  - ch01 L61; ch05 L349; ch08 L22, L93; ch09 L165, L328; ch11 L54;
  - ch12 L390; ch16 L14, L42, L148, L190, L255, L342; ch17 L35, L126, L775;
  - appE L15, L190; appF L5; appI L7; appJ L31.
- **appH L5548, L5644, L6460, L7006.** These cite Hypothesis 5 only.
- **ch07 internal references.** L12 (learning outcome: "say which hypotheses are still assumptions") is consistent. The Strategy paragraph at L41–45 ("The geometric side does not [contain m_T²]") stays true.

## Verification scripts

All scripts are in `proposals/268-ch07-deltaA-G-normalisation/`. Run them from the repository root unless noted.

**Mathematics**
- **Re-run:** `python proposals/268-ch07-deltaA-G-normalisation/deltaA_norm_check.py`, about 45 s.
- **Expected output:** `deltaA_norm_check.out`, with 18 PASS and 8 CTRL-FIRED lines (A2, A3, B3, D2, D3, D5, F4, G2) and last line `ALL PASS`. The key printed invariant is `ratio [kappa dA|_V/(8 pi G)] / [int xi E[T]] at l^4 = c/(16*pi*G)`.
- **Seed:** 20261222. The gatekeeper should also run an off-default seed, by editing `random.seed`; every check is seed-independent.

**Payload**
- **Re-run:** `python proposals/268-ch07-deltaA-G-normalisation/make_payload_r1.py`, expected rc 0. Output: `make_payload_r1.out`.
- **PRE:** `PRE chapters/ch07-massless-tensor.tex sha1 95524cc09f1e3ccd825f20e5e24a48c77030f3f2 20739 B` (live re-hash).
- **Guards:** `payload guards: CLEAN` ×6 and `escape-survival: OK` ×6. There are 131 `CTRL-FIRED` lines and 0 `CTRL-DEAD`. They include the html-entity control ×6, the escape-survival control ×6 and `wrong-coefficient-teeth`.
- **Edit deltas:** +394, +187, +569, +77, +378, +228. `INS delta +1833 B`.
- **POST:** `POST chapters/ch07-massless-tensor.tex sha1 95e6a66aad03bf72517411e12673ed843c7805c6 22572 B`. It is recomputed independently with str.replace and is byte-equal to `ch07-massless-tensor-spliced-r1.tex`.
- **Content teeth:** the wrong coefficient appears once in PRE and 0 times in POST; the 3 stale phrases are removed; `label eq:Top-norm defined 1 time(s)`; all refs in POST resolve to a unique label; `GENERATOR OK`.

**Certificate**
- **Re-run:** `python scripts/payload_kit.py cert <scratch-outside-repo> chapters/ch07-massless-tensor.tex=proposals/268-ch07-deltaA-G-normalisation/ch07-massless-tensor-spliced-r1.tex --probe "are fixed by the geometry" --probe "has two parts" --probe "they add"`. Output: `cert_r1.out`.
- **Result:** rc [0,0,0,0]; undefined citations 0, undefined references 0, multiply defined 0; Overfull hbox total 0, >2pt 0; 627 pages, 4410834 B; diff --check control FIRED; `CERT PASS`.
- **Probes:** the first two return 1. "they add" returns 7 because the phrase also occurs elsewhere in the book; the first two probes are the specific ones.
- **Base tree:** the working tree, including the uncommitted items 266 and 267.

**Other checks**
- **Kit selftest:** `python scripts/payload_kit.py selftest` gives `SELFTEST PASS (23 positive controls fired; …)`.
- **Use-site index:** `python scripts/label_index.py eq:deltaA-G eq:Top-improved eq:mass-identity eq:h-is-T eq:ward eq:ball-moment eq:T-def thm:mT`, output `label_index_r1.out` (printing mode; scratch/label-index.md was not rewritten).

**Artifact hashes**

| File | sha1 |
|---|---|
| deltaA_norm_check.py | 1224468a30651ff8f1ee95cacd2947608e1e19d5 |
| make_payload_r1.py | 7b43bb7658c30f5b2f874d8d6c7ab54295ae6cd1 |
| edits_r1.txt | f4787d0a5317bf4ad2273f5759bc7a5279f195f3 |
| ch07-massless-tensor-spliced-r1.tex | 95e6a66aad03bf72517411e12673ed843c7805c6 |

## Decisions Taken

1. **Write the correction with a general c, and do not fix c.** The two existing definitional chains give c = 1 and c = 2/v. Choosing between them redefines h(T) in ch04/ch05, which is STRUCTURAL under the brief. The general-c identity is correct under both. Rejected: writing c = 1 only, which keeps the dimensional inconsistency implicit; and redefining eq:h-is-T, which is excluded.
2. **Option (b) with the derived content of (a): keep thm:mT's conclusion and restate Hypothesis 6 as geometry plus a posited normalisation (eq:Top-norm).**
   - This keeps the infrared chain intact and states precisely which coefficient a microscopic derivation must deliver: λ = −c/16πG_eff, equivalently G_T = G_eff in the source-stress reading. That is the same target that the appH G_T-vs-G_A programme computes.
   - Rejected: changing eq:Top-improved or eq:Top-FP. Their "holds for the full theory" wording is a separate issue, routed below, and a change there would widen this item.
   - Rejected: dropping thm:mT's conclusion. It is not false; it is conditional on the posit.
3. **Do not edit appH L4196.** It is consistent with the corrected eq:deltaA-G under the source-stress sign. Clarifying its sign convention is a separate wording item.
4. **New label `eq:Top-norm`.** It is needed so that Hypothesis 6, the Remark and Exercise 4 can reference the posit; a display is better than an inline condition.

## Milestone assessment

M3: correction of a materially false prior claim. The printed eq:deltaA-G was wrong in sign, normalisation and dimension, and it was presented as an imported geometric identity. This is not a breakthrough. It also sharpens a substantive point: thm:mT's E-cancellation is a posited normalisation. That posit is the same coefficient condition, G_T = G_eff, that appH's G_T-vs-G_A programme tests. This gives that programme a precise target and fixes its sign.

## Status-label recommendation

Current critical-path set (ch17 L19–40 and appH): A, B, C, D1, E, F, G-derived, N.
- Affected label: Problem B, only through context. Recommendation: **unchanged** (OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL).
- thm:mT carries no ledger label. Its entry at ch17 L34–35 ("closed conditionally inside the book") remains accurate in kind.
- Optional wording follow-up: ch17 L35 could name the posited normalisation. That is a scope-statement edit, so it is not proposed here.

## Author decision needed

1. **(Definitional / STRUCTURAL, report only.)** The normalisation of the tensor block relative to the metric is inconsistent across the core:
   - ch07 eq:h-is-T and ch05 eq:psi-h give c = 1;
   - ch04 Repair II (eq:vev-is-frame with ch05 eq:delta-Phi and ch04 eq:linear-frame) gives h = (2/v)(T + ¼ηψ), i.e. c = 2/v. That makes tr h = (2/v)ψ, not ψ.

   For a canonically normalised T (eq:FP), c must have the dimension of length. The choice also fixes what eq:Top-norm demands. With c = 2/v and the source-stress reading, the posit becomes 8πG_eff v² = 1. That relation is not supplied anywhere and is consistent with the Higgs-gravity pattern only as a posit. This is for the author or the fundamentality agent; no edit is proposed.
2. None other. No label changes are proposed.

## Remaining open step

To turn Hypothesis 6's second part into a derivation, one of the following is needed:
- **(a)** derive, from the microscopic action and the replica/modular construction, that the tensor block's stress response entering eq:first-law is the source stress (λ = −2/c) and not the eq:T-def matter stress of the block (λ = +2/c, or 0 under the background-metric reading);
- **(b)** derive c² = 32πG_eff, i.e. G_T = G_A. This is the appH sec:status-B programme. Its current bounded results find c_A − c_T ≠ 0 in the classes computed (appH L4198, L4207, L4236, L4493, L7524).

Problem B's stationarity step stays open regardless.

**Ranked follow-ups (derivation-first):**
1. **Upstream, positive-aimed.** Fix the sign convention of "metric response" in appH L4196 against eq:T-def, and state that the G_T = G_A requirement is the source-stress reading. If the appH computations instead used the eq:T-def sign, the requirement would read G_T = −G_A and the comparison programme would need re-reading. This transfers directly to Problem B / F.
2. **Definitional.** Reconcile c (eq:h-is-T / eq:psi-h vs Repair II). This is STRUCTURAL and needs the author or the fundamentality agent.
3. **ch07 L145–147.** The phrase "The following relation holds for that full theory" (eq:Top-FP) conflicts with R5(iv): under the background-metric reading of eq:T-def, the first-order metric stress of a quadratic action vanishes. Either narrow the phrase to "up to the overall constant λ" or route it as a PRIOR-CLAIM-ERROR. This is a wording/correction item.
4. **ch17 L35 wording.** Optionally name the posit; this is a scope statement and comes under 3(c).

## Special instructions for the gatekeeper

- **Do not assert:**
  - that the E-cancellation is derived;
  - that c is fixed;
  - that eq:Top-norm follows from eq:T-def;
  - any change of label or scope.

  The conclusion of thm:mT is unchanged, and it remains a conditional compatibility statement.
- **Re-check the sign chain independently:**
  - G⁽¹⁾ = −½E on traceless tensors (A1);
  - the δA|_V sign (B1);
  - the D4 matter check;
  - λ = +2/c from eq:T-def via g^{μν} = η^{μν} − cT^{μν};
  - λ = −2/c from the source equation (E2).
- **Run the scripts on an off-default seed.**
- **Wording:**
  - The E5 claim "λ = −2/c is the stress that the field equation of the block assigns to its sources when its action is read as the gravitational action" rests on E2. Check that this is a fair verbal rendering.
  - The E3 sentence "For λ = 1 and c > 0 they add" is literally true. λ = 1 is in any case dimensionally inconsistent for canonical T (R7); that is not stated in the text, to keep the edit small.
- **Scan coverage.** Hypothesis 6 of thm:mT changes, so 3(c) applies. Decide whether the ordinal-182 literal full scan, plus the unchanged-manifest check (only items 266/267 differ), suffices.
- **Integration.** There is a single file, PRE 95524cc0…/20739 B to POST 95e6a66a…/22572 B. The integrator must re-hash ch07 before splicing.
