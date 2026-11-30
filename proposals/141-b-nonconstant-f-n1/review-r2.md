VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
Round 2 resolves N1-N6 exactly as required. The payload diff is the three required wording fixes plus the optional N5 scope clause, with no other change to the mathematics. All hashes reproduce and the certificate passes, so the payload is ready to integrate.

## Source reading
Digest + targeted reads; no full scan (ordinal 67, not a trigger). I re-hashed the PRE pins live: appH `eb0d2f84326dfc5fa09447cdc19d0588d60ee88a` (932248 B) and bib `d9b11fc122ffc1ff4c702b828e07f9567934f675` (40285 B). Both are unchanged since r1, and nothing has been integrated since.

Read for this round: `proposal-r2.md`, `build_r2.py`, the r1 → r2 generator diff, and the `ass:lorentzian` definition (ch04 L321-328). I did not repeat the round 1 reads of the Problem B ledger and ch17; I re-checked only the findings and the diff, as protocol 5 requires.

## Claim under review
The claim is unchanged from r1. Problem B (verbatim from the ledger): "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL." The payload does not change it.

## Checks performed

**Payload diff.** I compared `insert-r1.tex` and `insert-r2.tex` with CR stripped. Exactly four lines differ, and the r2 text of each matches the `build_r2.py` replacement byte for byte:
- **L2 (N1):** "and the wedge of the preceding paragraph" is deleted. The Weyl-symbol wedge is no longer imported. The wedge is now defined only as the chart region "\(x^1>0\) of the slice \(x^2=0\)", and the scope sentence ties it to ass:dictionary. F3 is fully met.
- **L16 (N3):** now reads "for constant \(F\) and \(b\)".
- **L20 (N2):** now reads "not by \(\Theta\) as in the family …, unlike the smooth first-order cone". This is consistent with L316.
- **L28 (N5):** adds "for nonradial profiles first order in \(\varepsilon\), and, for the boost and its Killing flow, the Lorentzian section of Assumption~\ref{ass:lorentzian}".

No equation, number, citation, label or closer changed.

**N5 scope.** `ass:lorentzian` (ch04 L322, "The locked vacuum is Lorentzian") exists and resolves (0 undefined references in the certificate). The clause is limited to the boost and its Killing flow. It leaves the Euclidean statements unrestricted: ρ_D ∝ e^{-2πK}, the replica, c_A and Lemma 2. That scoping is correct.

**N4.** `make_payload_r2.py` now asserts POST bib == PRE + CRLF + `bib-insert-crlf-r2.bib` (aa03d520…, 655 B). The assert passes. The r1 note is corrected.

**N6.** `sym_block_r2.out` contains the S1 diagnostic line, 14 PASS lines and ALL PASS. It matches a fresh run of `sym_block_r1.py` (075e1707…) up to CRLF versus LF line endings, which come from saving the output on Windows.

**Re-runs.**
- `payload_kit.py selftest`: PASS.
- `build_r2.py` (b6e86244…): 4 replacements, 7083 B, and it rewrites `make_payload_r2.py` byte-identically (728dca51…).
- `make_payload_r2.py` with the pins: output identical to `make_payload_r2.out`.
  - 32 controls fired (20 payload, 12 bib), none DEAD; guards CLEAN.
  - INS `36d747e583b252c9c603c10d2e66720f0cf622ee`, 7112 B.
  - POST appH `1347f17952b6606d387c38a0a94a903e03775eba`, 939360 B (= PRE + INS).
  - POST bib `b46df27cd4d8eaa5da7b9d6d3f5f969746e58571`, 40942 B.
  - SLICE-CHECK OK.

**Certificate.** My own run of `payload_kit.py cert`, out of repo, on the r2 spliced files:
- rc = [0,0,0,0].
- 0 undefined citations or references, 0 multiply defined.
- Overfull \hbox: 0 boxes, max 0.000pt.
- Probes ("Modular flow …", "Lorentzian section of Assumption", "unlike the smooth first-order cone") each found once.
- The diff-check control fired, and the result is CERT PASS.

**Hygiene.** The payload is ASCII with CRLF only (0 bare LF/CR) and has a single closer. The anchor still occurs exactly once. The working tree is unchanged by my runs, apart from the proposal folder's regenerated r2 outputs, which are byte-identical.

**Earlier mathematical checks.** The r1 re-derivations still hold:
- operator, G, A_G, rotation invariance of all three sectors, angular quantisation, cone coefficient and Lemma 2;
- lattice a² convergence, including at N = 240 and 320 and in my own test with bumps placed on the two axes.

## Findings
- **N1 (major): resolved.** The 139 Weyl-symbol wedge is no longer imported.
- **N2 (minor): resolved.**
- **N3 (minor): resolved.**
- **N4 (minor): resolved.** The integration rule is stated, and the generator now asserts the bib invariant.
- **N5 (optional): taken.** The clause is correctly scoped.
- **N6 (minor): resolved.**

No new findings.

## Scope of what is established
Unchanged from review-r1, plus the explicit Lorentzian premise for the boost reading.
- **Proved identities:** the block Poisson class; G = f²δ⊥ + b²δ∥ with √G = ρ²; A_G(Σ) = ∫b², independent of f; rotation invariance of all three sectors; the boost is Killing for G and preserves ρ.
- **Conditional derivations (PROGRAMME-CONDITIONAL):** the fixed-state replica and the geometric modular flow for radial F, with no BW or HL input; S_D|_{Λ²} = N_tot Λ² A_G/(48π) with c_A = N_tot/6, where f is a null direction (an identity of the class, not stationarity); Lemma 2 at first order.
  - These rest on the Poisson limit, Gaussian order, ass:dictionary and ass:emergent-op, the usual path-integral assumptions, and ass:lorentzian for the boost reading.

Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL, and its DERIVED classification is gated on Problem A (ch17). Follow-up avenues, ranked as in review-r1 (r2 adopts this order):
1. The Λ⁰/log term in the radial class.
2. Rotation-invariant non-block Θ classes that contain the δρ = 0 tensor directions.
3. Dirac fields in the radial class.
4. A dictionary-free, rotation-covariant cut from Problem A.
5. Exact-level radial profiles.
6. O(ε²) work, last.

Not a breakthrough.

## Recommended disposition
Integrate as-is.
- **appH:** insert `proposals/141-b-nonconstant-f-n1/insert-r2.tex` (sha1 `36d747e5…`, 7112 B) immediately before the unique line beginning `\paragraph{Nearest published statements and the reduced-action charge mechanism` (PRE L617). The expected POST appH is `1347f17952b6606d387c38a0a94a903e03775eba` (939360 B).
- **bib:** apply the POST produced by `make_payload_r2.py` (entries KabatStrassler1994 and Sewell1982 from `bib-insert-r1.bib`). The expected POST bib is `b46df27cd4d8eaa5da7b9d6d3f5f969746e58571` (40942 B).
- **Do not use** the loose `bib-insert-crlf-r1.bib` / `bib-insert-crlf-r2.bib` files or any `-r1` spliced or insert files as authoritative.
- **Re-pin first.** Before integrating, re-hash PRE (it must still be `eb0d2f84…` / `d9b11fc1…`). If it has drifted, re-run the generator without pins; INS must stay `36d747e5…`.
- No label change. The closer "Problem~B remains open and PROGRAMME CONDITIONAL." is unchanged.

## Corrected snippet
None needed.
