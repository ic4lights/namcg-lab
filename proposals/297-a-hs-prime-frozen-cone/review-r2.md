VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
I recommend accepting this round. Corrections R1–R5 were applied verbatim as the only five changed lines, and every r1 finding is closed. The central identities are unchanged and I re-checked them. Splice, hashes and certificate all match the pack exactly.

## Source reading
- **Method:** digest plus targeted reads; this is not a full scan. This is item 211, so the 3(a) full scan falls at 212.
- **PRE:** I re-hashed the live `chapters/appH-microscopic-proofs.tex`: `59c058c9…` / 1679841, matching the pin. `git status` shows only `chapters/appH` modified (integrations 209 and 210).
- **Read in full:**
  - the r2 payload source (70 lines);
  - item 210 (iv) at appH L2731-2783, including the definition `k_n=|b·n|K_n` (L2769), the Λ³ kernel bound (L2772) and the rate sentences (L2778-2779);
  - B's order-s⁻¹ passage at L3765-3782, the source cited by R4;
  - the Problem A ledger label (L15-20).
- **Unreadable files:** none.
- **3(c):** not triggered. The changes are wording only, inside one new conditional paragraph.

## Claim under review
- **Claim:** unchanged from r1. Package 297 replaces H_S′ in item 210 (iv) at frozen-cone first order in ∇h. It consists of:
  - a gauge lemma;
  - the shift representation of T_κ;
  - a flow part equal to B's δA_G term;
  - a cone reduction to Υ_n.

  On that basis it gives the entropy ω-rate as (|b|Λ)²ℓ/ℓ_ω and the Rényi rate as (|b|Λ)^{2/n}ℓ/ℓ_ω for n=2,3,4. The n→1 closed form is numerical.
- **Target:** this is a sub-lemma inside route (b) of Problem A. The ledger reads, verbatim: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label." and "Completion: PROGRAMME CONDITIONAL."

## Checks performed
1. **Diff (check 1).**
   - My own `diff` of `payload_src_appH_r1.tex` against `_r2.tex` shows exactly 5 changed lines (L3, 33, 40, 42, 64).
   - Each line is byte-identical to my r1 snippets R1, R4, R2, R3 and R5. No other byte changed.
   - Read in context:
     - R1 now defines n as the normal and separates the replica subscript.
     - R2 uses `\frac{\mathrm d}{\mathrm dn}`, so it can no longer be confused with ∂_n.
     - R3 now says "thirteen values".
     - R4's citation is correct. L3743 is titled "The relative heat trace for data perturbed at first order…", and L3773 carries ∫D_μν d²u = 0 for normal μ,ν.
     - The scope clause of R5 now reads "n=2,3,4 computed above".
2. **Reconciling clause (R5).** Checked against 210:
   - 210 defines k_n = |b_n|K_n and assumes the Λ³ bound on K.
   - Here the entropy k-moment is ≤ b_n²Λ⁴/96π. The K-moment is therefore ≤ |b_n|Λ⁴/96π = Λ³·(|b_n|Λ)/96π, one power of |b|Λ below the bound.
   - 210 L2778 states the rate as |b|Λℓ/ℓ_ω. The clause is correct and agrees with 210 L2779.
   - 210 remains a correct conditional result that is simply not sharp, so there is no PRIOR-CLAIM-ERROR.
3. **Thirteen β values (check 2).** This is provenance only.
   - `u_ent` (quadrature) and `u_conj` (closed form) are separate code paths in `cone297.py`.
   - I re-ran `run_u13_297.py` and its output is byte-identical to `run_u13_297.out`: 4 PASS, teeth control fired, 0 FAIL.
   - By hand: u(1) = −(1.25/6)e^{−1/4} = −0.162250, u(2) = −(1/3)e^{−1} = −0.122626, u(4) = −(5/6)e^{−4} = −0.0152630 and u(0.3) = −0.166625. All match.
   - My independent r1 code (polar/Carslaw formulation) at the four new values gives differences of 6.6e-9, 4.7e-10, 5.6e-11 and 6.9e-13. That is consistent with my code's own accuracy.
   - The 1e-12 figure rests on the researcher's quadrature, as in r1. The union of the C4, B1 and new values gives 13 distinct β.
4. **Claims table (check 3).**
   - Claim 8 is numerical for n=2,3,4, and claim 8b (general-n exponent) is a conjecture.
   - Claim 11 limits the rate to n=2,3,4, and claim 11b (general-n rate) is a conjecture "not asserted in the payload".
   - The phrase "replica index n>1" no longer appears in the payload; the generator guard confirms this with a positive control.
   - Payload L60 keeps "as the order of the vertex terms suggests for every n>2". It is worded as a suggestion, which is acceptable.
5. **Earlier findings (check 4).**
   - Findings 1 to 5 are all closed, as described above.
   - Finding 6 (no issue on emergence, tier, closer or labels) still holds.
   - The central identities in (i) to (iv), the entropy display, Φ ≤ min(1, V²/2), the BW limit and the K_n Rényi scaling are textually unchanged. I re-checked them against my r1 derivations and they are consistent.
   - `verify_297.py` and `.out` hashes are unchanged since r1, where they reproduced 57 PASS.
6. **Mechanics (checks 5 and 6).**
   - `payload_kit.py selftest`: SELFTEST PASS (23 controls).
   - `make_payload_r2.py`, run from the repo root as documented: its 54 lines are byte-identical to the recorded `.out` prefix (everything before the certificate section). My first attempt from the folder failed with an import error, but that was the wrong working directory, not a defect.
   - Independent splice: the full anchor occurs once (the short form 9 times).
     - INS = `4739879ffe1ed1c2d7363041ce7f9ee9731b5308` / 10365.
     - POST = `3bc5e5b6051d0c31bf5d5f2076e27388fffc354c` / 1690206, equal to the spliced file.
   - Payload hygiene: no BOM, no bare LF or CR, all ASCII, ends with CRLF CRLF, and equal to the source after CRLF conversion. The anchor is preceded directly by the 210 closer.
7. **Certificate (check 7), my own run.** rc [0,0,0,0]; 0 undefined, 0 multiply defined; **676 pages; Overfull 0 (>2pt: 0)**; both probes 1; `git diff --check` clean; control fired; CERT PASS.
8. **Tiering, closer and labels (check 8).**
   - The header keeps "(derivation within the class; not closure)".
   - There is a single closer, "close nothing in Problem~A".
   - The closed form is marked "not proved here".
   - No status, priority or completion token is changed, and no new label is added.
   - Refs: `sec:status-B`, `ass:emergent-op`.

**Not verified:** an analytic proof of the n→1 identity, and Rényi exponents for n outside {1.5, 2, 2.5, 3, 4}. Both are tiered as such in the payload.

## Findings
None. All r1 findings are resolved.

## Scope of what is established
The scope is unchanged from r1, except that the Rényi rate is now stated only for n=2,3,4.
- **Exact:** (i), (ii), the expansion in (iii) and the cone reduction in (iv). This includes Υ_n″(0)=0 for all n, from B's ∫D_μν = 0.
- **Conditional:**
  - the flow-part Λ² term, under B's hypotheses;
  - the 210 (iv) conclusion without H_S′ at frozen-cone first order. This holds with a sharp limit, away from tangency, with b_J≠0, q₁=0 and the 210 (i) input.
- **Numerical:** the n→1 closed form, and the exponents 2+2/n for n=2,3,4.
- **Conjecture:** the general-n exponent and rate.
- **Labels:** this is a PROGRAMME-CONDITIONAL sub-lemma. Problem A stays OPEN and no label changes.
- **Open avenues, ranked as in r1:**
  1. an analytic proof of the n→1 identity;
  2. remainder bounds beyond first order and beyond the frozen cone (Mazzeo–Vertman front face);
  3. the tangency set;
  4. the P̂_ε ↔ P_ω link;
  5. b₂≠0;
  6. the general-n vertex exponent.

## Recommended disposition
Integrate as-is.

**Integrator instructions:**
- Re-verify PRE `59c058c91ba33917e3c1006ea6f0ef8bf90e58a1` / 1679841. If it has moved, stop and re-anchor.
- Insert `proposals/297-a-hs-prime-frozen-cone/payload_appH_r2.crlf.tex` (SHA-1 `4739879f…` / 10365 B) byte-exact, immediately before the unique anchor `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:` (canonical `replace(anchor, payload+anchor, 1)`).
- Expect POST `3bc5e5b6051d0c31bf5d5f2076e27388fffc354c` / 1690206.
- Run `python scripts/build_check.py`: expect 676 pp and 0 Overfull >2pt. Then refresh the digest.

**Ledger wording:** "211 (A, chain 4): frozen-cone first-order replacement of H_S′ in 210 (iv); gauge lemma, shift form, flow part = B's δA_G term; entropy ω-rate (|b|Λ)²ℓ/ℓ_ω, one power of |b|Λ below 210's bound-based rate; Rényi rate (|b|Λ)^{2/n}ℓ/ℓ_ω for n=2,3,4 (general n conjectural); H_S′ moment bound fails for n=3,4; n→1 closed form numerical, not proved. PROGRAMME-CONDITIONAL sub-lemma; A OPEN; no label change. Next gatekeeper item (212) carries the 3(a) full scan."

## Corrected snippet
None needed.

Key paths:
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\297-a-hs-prime-frozen-cone\payload_appH_r2.crlf.tex`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\297-a-hs-prime-frozen-cone\appH-microscopic-proofs-spliced-r2.tex`
- `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk297\r2_u4.out` (my independent quadrature at the four new β values)
