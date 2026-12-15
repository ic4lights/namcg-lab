VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/0

## Verdict
The central reduction is correct. Gauge covariance of a coupling-uniform family, with one implementing U on an open interval, plus the kinetic action gives T = T_c + κ with σ arbitrary; the converse holds; (S) holds modulo shifts; (S) holds exactly when σ is homogeneous; and truncation needs continuity once (S) is dropped. Two minor wording corrections are still required, so the verdict is provisional and conditional on the split full-scan passes A, B1 and B2 finding no contradiction.

## Source reading
- **Method:** digest + targeted reads. The digest is at head 8a505a4, `dirty-chapters: yes` (expected from items 211-213), and `make_digest --check` prints DIGEST CURRENT. That check proves nothing on a dirty tree, so I re-hashed appH directly: sha1 d10cee0251cc955ae38193bc305f00ff68dfe036, 1,291,111 B, which matches the dispatch.
- **Read in full:**
  - appH: the Problem A ledger (L12-21), the background and stationarity passage (L150-160), the S_2 passage (L1323-1340), the S_3 passage (L1669-1676), the S_4 passage (L1731-1742), the U_0 definition and commutant argument (L1882, L1898-1903), items 209-213 (L2040-2153) and the Missing step (L2155-2162);
  - ch03 eq:Smatrix (L136-158);
  - ch17 L640-735 (order of work and completion items; grep-anchored);
  - review-213-r1: verdict, C-checks and avenues.
- **Read only partly:** ledger headers ## 210-213 were located but not reread in full. I relied on appH, which records their content.
- **Full scan:** not done by me. The protocol 3(a) full scan for ordinal 138 is delegated to passes A, B1 and B2.

## Claim under review
- **Claim:** the input (S) of the 202-213 sub-chain is replaced by a strictly weaker input: gauge covariance (one U) of a family uniform in the coupling on an open interval, with T preserving ΔS. Under it, the class-level statements and every recorded use survive (via the item-212 audit). (S) itself is exactly uniformity plus homogeneity of σ. Item 213's T_s lies in no such family. Without (S), truncation removes κ only under continuity of σ in c (arctan counterexample).
- **Original target:** derive Assumption~\ref{ass:dictionary} (Problem A). Ledger verbatim: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL. The general matrix-to-modular map remains unproved. A scope-limited Presentation-B model may retain Assumption~\ref{ass:dictionary} and claims no derivation from the matrix model."
- **Missing step:** appH L2155-2162. Untouched by this package.

## Checks performed
Each item below was verified directly unless it says otherwise.

1. **Expansion.**
   - S_g = -(1/4g²)Σ w w Tr(KK) with C = 0 and no matter (ch03 L143-153), so S_g = g⁻²S_1.
   - S_2, S_3 and S_4 each carry g_YM⁻² (L1328, L1673, L1735). The first variation vanishes at the stationary point (L1733; w_0 = w_1, L1332). The constants c drop out because only commutators enter.
   - With a = gf: g⁻²Σ s_n(gf) = g⁻¹s_1 + s_2 + g s_3 + g² s_4, and s_1 = 0. This is verified.
   - Dilation: g⁻²Σ(λg)ⁿs_n = λ²·(the same expression at λg). Verified.
   - Gauge action: V(X+gf)V* = X + g(VfV* + g⁻¹γ_V). Verified.
2. **Uniformity.**
   - T_g(X+gf) = X + gτ(f) is equivalent to T_{g'} = δ_{g'/g}T_gδ_{g/g'}. Verified.
   - Uniformity alone puts no condition on T, since T_g := δTδ⁻¹ always exists. The content is covariance of every transported member with one U. That condition is not (S): the (Tr a_2)² witness satisfies it without (S). It is not vacuous either: T_s fails it. So it is a genuine intermediate input and not circular.
   - The payload does **not** say that configuration-frame coupling-independence alone is vacuous; only proposal §5 does. See finding 2.
3. **Main reduction.**
   - Covariance transport: δ_{1/λ}(V δ_λ(X+f) V*) = X + tγ_V + VfV* with t = 1/λ. This gives the displayed relation for t ∈ g_YM/I. Verified.
   - Differences: with h = V*(k − t'γ_V)V, which is a fluctuation since V*γ_V V = −γ_{V*}, we get n(k + (t−t')γ_V) = n(k) + (t−t')γ'_W. J − J contains (−ε, ε), and iteration extends this to all real r. Covariance n(VfV*) = Wn(f)W* follows. Verified.
   - The step uses the same W for t and t'. This is exactly where "one U" is needed.
   - n(0) is invariant under U U_0 U* = U_0 (U D_0 = D_0 and the L1882 definition). The commutant argument (L1902) applies, so n(0) = c_* is scalar.
   - n − c_* satisfies every ingredient item 213 uses (L2130-2131). Homogeneity enters item 213 only at L2136, and n(0) = 0 only at L2130. I confirm both are the sole uses.
   - T_c = T − κ is gauge covariant (κ(VYV*) = κ(Y) since Tr γ_V = 0) and preserves ΔS, so it lies in the class with no circularity.
   - Converse: δ_λTδ_λ⁻¹ gives σ_λ = λσ(·/λ, ·/λ). Covariance of T_c + κ for arbitrary σ uses RUXU* = X − C; I checked it.
4. **(S) and shifts.**
   - Tδ_t − δ_tT = κ∘δ_t − tκ. (S) ⇔ σ(tx, tc) = tσ(x, c) ⇔ δ_λTδ_λ⁻¹ = T for all λ. Commuting on I/I, a neighbourhood of 1, generates all of (0, ∞).
   - Witness σ_0 = c_0 + x_2²: not homogeneous, T(X) = X.
   - L2139 class-level claims for arbitrary σ: T(Y+c') − T(Y) is scalar, and T∘T' = T_cT'_c + scalar. Both verified.
5. **T_s.** It is excluded by the reduction plus the m_3 certificate (L2147-2151), **given one U across couplings**. V6 tests only U = 1. See finding 1.
6. **Truncation.**
   - With a = xP_{u_1}: Q_j(a+c)Q_j = a + cQ_j, so Ψ(x,c) = σ(x,c) − Rc = lim ψ(x + jc). Ψ is invariant under the index shift and under passing to the subsequence for mc. Continuity of σ(x,·) at 0 gives Ψ(x,c) = ψ(x), then ψ is translation-invariant and κ = c_*. Verified.
   - Arctan example: the limit is (π/2)sgn c_2 for c_2 ≠ 0 and arctan x_2 for c_2 = 0. General a works because Tr(Q_j a Q_j) → Tr a. κ(X) = 0 but κ ≠ 0. The map is gauge covariant and ΔS-preserving by the converse. Verified.
   - **No PRIOR-CLAIM-ERROR:**
     - Item 213 L2140 uses σ(jc, 0) = jσ(c, 0), which is valid under its standing hypothesis (S).
     - Item 210 L2074 ("equivalent to κ=0") is stated under affinity, and the arctan map is not affine.
     - Both integrated statements are correctly qualified. This package adds the without-(S) caveat; it does not contradict them.
7. **Scripts.**
   - `verify214_r1.py` default: PASS, 0 failures. All seven control families fire; I checked the printed controls directly.
   - My off-default runs: `6 31 0.23` PASS, `3 5 9.0` PASS, and `4 99 1.0` gives FAIL ['CTRL-V6 lam=1.00'] as expected (defect 0.0000).
   - `payload_kit selftest`: SELFTEST PASS (23 controls).
   - `make214_r1.py`: rc 0, all guards and CTRL lines fired.
   - `test_pins_r1.py`: ALL PINS VERIFIED.
   - `cert214_r1.py`: CERT214-R1 PASS. rc [0,0,0,0], 0 undefined/multiply defined, Overfull total 0 (>2pt: 0), 561 pp, closer 31 in both PDF and source.
   - Live appH is unchanged after the runs.
   - Process note: I also started a stray 30-second rerun of the cert. It left no temporary directory and did not rewrite the recorded output file.
8. **Independent pins** (my own script, byte-level):
   - PRE d10cee02…, 1,291,111 B.
   - SRC 07a2eef9…, 8,012 B, 34 LF.
   - INS 8da96401…, 8,048 B, 35 CRLF plus a trailing blank line.
   - Two-line anchor: count 1, PRE L2155, preceded by CRLF CRLF.
   - POST 52826d8ffa56a5dade8c8f61801d69e18078e862, 1,299,159 B; equals `appH-spliced-r1.tex`.
   - Closer count 30 → 31.
   - Backslashes (bytes([92])): 459 in both SRC and INS. Doubled backslashes 0, control bytes 0, lone CR/LF 0, non-ASCII 0.
   - No status tokens, \label or \cite. Refs are def:rhoD (ch06 L133) and eq:Smatrix (ch03 L143), both unique.
   - The proposal's LaTeX block is byte-identical to SRC.
9. **Literature:** none cited. citecheck is not applicable.

## Findings
1. **Severity: minor (required).**
   - **Location:** payload sentence "Gauge covariance at the one coupling … so it is the member at g_YM of no family uniform in the coupling whose members are gauge covariant on an open interval."
   - **Finding:** "gauge covariant", as defined in item 213 (L2114), allows each member its own U. The exclusion is proved only for one U across couplings; the differences step needs the same W at t and t'. V6 tests U = 1 only.
   - **Reason:** as written, the sentence asserts more than is proved. The scope sentence's exclusion of coupling-dependent implementing operators does not repair a definite "no family" claim.
   - **Required action:** add "with one unitary or antiunitary \(U\)" (see Corrected snippet).
2. **Severity: minor (required).**
   - **Location:** the sentence "So uniformity in the coupling together with that independence is the scaling property…"
   - **Finding:** the payload never states that configuration-frame coupling-independence is, by itself, no condition: S_g = g⁻²S_1, and covariance on configurations does not involve g. Proposal §5 states this, but it is missing from the manuscript text.
   - **Reason:** without that clause, a reader can take (S) as the conjunction of two substantive requirements. In fact its content beyond uniform covariance is only the homogeneity of σ. This matters for the honesty of the framing ("not (S) in disguise").
   - **Required action:** insert the clause given below. It adds no new physics.
3. **Severity: minor (optional).** "for \(s\neq0\) and \(\mathsf m_3(u)\neq0\)" leaves u free. Consider "for \(s\neq0\), as \(\mathsf m_3(u)\neq0\) for some \(u\)", matching L2151.
4. **Severity: minor (optional).**
   - Under uniformity T(X) = X + c_*, so the background is fixed only modulo a constant shift unless c_* = 0. Item-212's L2102 "Every map above fixes X" was stated for affine κ.
   - The payload's class-level restriction ("statements … that concern only the classes") covers this correctly, and σ(0,0) = c_* is stated.
   - Optionally add "\(T(X)=X+c_*\)" after "constant shift" in the n(0) sentence.
5. **Observation (no action):** this does not derive (S) or uniformity, and the payload says so. Value: a genuine weakening of the last sub-chain input to a more natural perturbative requirement, plus an honest caveat on truncation. It is routine; no milestone and no breakthrough.

## Scope of what is established
- **Established identities:**
  - the expansion s_2 + g s_3 + g² s_4 at a stationary point;
  - dilation = change of coupling (factor λ²);
  - the g-dependent gauge action on canonical fluctuations.
- **Conditional (one U, open interval, C = 0, no matter, ΔS at one coupling):**
  - T = T_c + κ, with σ arbitrary, and its converse;
  - (S) modulo shifts;
  - every recorded use survives (conditional on the integrated item-212 audit);
  - (S) ⇔ σ homogeneous;
  - T_s is excluded (once finding 1 is fixed);
  - truncation plus continuity gives κ = c_*, and the arctan map is a counterexample without continuity.
- **Input, not derived:** uniformity, gauge covariance, one U, truncation, and continuity are all inputs.
- **PROGRAMME-CONDITIONAL.** Problem A remains OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL. No label change. The Missing step (K_0 ↔ H_D identification) is untouched and still gates A, and through ch17, B and F.
- **Relaxations still open (ranked):**
  1. Derive uniform covariance from the perturbative, background-field gauge-fixed matrix integral: a g-independent τ intertwining f ↦ VfV* + g⁻¹γ_V at each order, for example via Slavnov-Taylor identities. Positive-aimed; it would remove the last sub-chain input.
  2. Coupling-dependent U_g. The differences step fails as written; continuity of g ↦ U_g, or U_g U_{g'}* in the commutant, may restore it.
  3. Covariance only on a discrete coupling set, or at one coupling plus smoothness modulo U_0-orbits (review-213 avenue 2).
  4. Non-implemented automorphisms or σ_I homomorphisms.
  5. Cubic or matter terms, which break the uniform g⁻² scaling and are the only ingredients that could read σ.
- **Derivation-first note:** with the recorded uses now secured modulo a single input, further refinement of this symmetry sub-chain beyond avenue 1 has low marginal value. The gating Missing step should take priority.

## Recommended disposition
Revise (round 2). The fix is a wording-only edit of two sentences, after which re-pinning is needed. Provisional on the full-scan passes A, B1 and B2 finding no contradiction.

Current r1 pins, valid only for the unrevised text:
- PRE d10cee0251cc955ae38193bc305f00ff68dfe036, 1,291,111 B
- SRC 07a2eef9b87d68e8a01130a693f7cf0343c1f481, 8,012 B
- INS 8da96401923ef1750812acd65a39df2a5cbb0111, 8,048 B, 35 CRLF
- POST 52826d8ffa56a5dade8c8f61801d69e18078e862, 1,299,159 B
- Anchor PRE L2155 → POST L2190; closer 30 → 31

Round 2 must regenerate SRC, INS and POST, rerun the cert (0 overfull >2pt), and keep the guards and controls.

## Corrected snippet
No new assumptions.

Finding 1: replace the end of the T_s sentence with
```latex
so it is the member at \(g_{\mathrm{YM}}\) of no family uniform in the coupling whose members are gauge covariant, with one unitary or antiunitary \(U\), on an open interval.
```

Finding 2: replace "So uniformity in the coupling together with that independence is the scaling property, while uniformity alone is strictly weaker:" with
```latex
That independence alone is no condition, as \(S_g=g^{-2}S_1\) and gauge covariance on the configurations do not involve the coupling, so a gauge-covariant map preserving \(\Delta S\) at one coupling is one at every coupling; uniformity in the coupling together with that independence is the scaling property, while uniformity alone is strictly weaker:
```

Optional (finding 3): "for \(s\neq0\), as \(\mathsf m_3(u)\neq0\) for some \(u\), it is not affine modulo constant shifts".

Files: C:/Users/redgi/Projects/namcg-lab@gpu/proposals/214-a-rank4-scaling-from-coupling/proposal-r1.md, C:/Users/redgi/Projects/namcg-lab@gpu/proposals/214-a-rank4-scaling-from-coupling/payload_src_r1.tex, C:/Users/redgi/Projects/namcg-lab@gpu/chapters/appH-microscopic-proofs.tex (L2111-2162). Independent check scripts: C:/Users/redgi/AppData/Local/Temp/claude/s/770595257545/scratchpad/indep214.py and C:/Users/redgi/AppData/Local/Temp/claude/s/770595257545/scratchpad/indep214b.py.

END OF REVIEW 214-r1 MAIN
