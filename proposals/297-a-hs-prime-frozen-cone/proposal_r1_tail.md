```

## Verification scripts

All scripts are in `proposals/297-a-hs-prime-frozen-cone/`; run them from that folder unless noted. Each run finishes in under 10 minutes.

| File | sha1 | Purpose |
|---|---|---|
| `cone297.py` | 24366b8a… | Υ_n by Bessel series; u(β) by the closed Carslaw-derivative integrand; graded Gauss–Legendre panels |
| `run_cone297.py` → `run_cone297.out` (d99e5b96…) | 0b355d1b… | Υ_n for n=2,3,4,1.5; evenness; FD in n; u at 7 β |
| `run_tau2deriv297.py` → `run_tau2deriv297.out` (317a2a8d…) | 7480ebbf… | Continuum Υ₂′ at β=1,1.5,2; small-β points at levels 14 |
| `lattice297.py` → `lattice297.out` (2b2fcf7c…) | 3c4cf833… | `python lattice297.py 36 16,36,64,144`: gauge invariance, shift representation, lattice Υ₂′ |
| `lattice297_r0buggy.py.txt` | 8e40488f… | Pre-fix copy, kept for audit: flat and twisted sector signs were swapped. Fixed before any reported number. |
| `verify_297.py` → `verify_297.out` (586e374f…) | c91dff0e… | 57 checks, listed below |
| `make_payload_r1.py` → `make_payload_r1.out` (d45446d7…) | 7d99f1b8… | Run from the repo root |
| `cert-r1.log` | 7e81adee… | Out-of-repo compile certificate |

What `verify_297.py` checks:
- **A1** shift algebra, with sign teeth.
- **A2** midpoint expansion, with unshifted-h teeth.
- **A3** frozen trace formulas.
- **A4** entropy closed forms and limits, and Φ bounds.
- **B1** live quadrature at off-default β 0.7, 2.2, 4.5, plus 3 rejected alternative closed forms.
- **C** run-file checks: m₀, evenness, FD in n, u values, Rényi exponents with non-analytic teeth, n=1.5.
- **D** lattice: gauge invariance, relative trace → −1/8, extrapolated Υ₂′ against continuum, plus sign teeth.

### Reproduction pack

```
cd proposals/297-a-hs-prime-frozen-cone
python verify_297.py            # expect: 57 PASS lines; "SUMMARY: 0 FAIL"
#   invariants: "PASS B1 u(2.2) quadrature = closed form  -1.098359979233418e-01 vs -1.098359979233418e-01"
#               "PASS C3 ... -0.162250252 vs -0.162250163"
#               "n=3 local exponents ['2.668', '2.693', '2.707'] ; fitted C_n=0.0195"
#               "PASS D3 lattice ... beta=1.0  0.02750 vs 0.02746"
python run_cone297.py           # optional (about 2 min, 16 procs); regenerates run_cone297.out
python run_tau2deriv297.py      # optional (about 2 min)
python lattice297.py 36 16,36,64,144   # optional (about 3 min); "block-diag resp" <= 4e-13
cd ../..
python proposals/297-a-hs-prime-frozen-cone/make_payload_r1.py
```

Expected output of `make_payload_r1.py`:

```
PRE 59c058c91ba33917e3c1006ea6f0ef8bf90e58a1 1679841 B
anchor: full Missing-step anchor occurs exactly once (short form occurs 9 times)
anchor context: preceded directly by the item-210 paragraph closer
CTRL-FIRED anchor-context
payload guards: CLEAN
CTRL-FIRED (all 24 kit controls: bom ... token-count:\ref)
backslash-survival: CLEAN / CTRL-FIRED backslash-survival
status/hard-number tokens: CLEAN / CTRL-FIRED status-tokens
numbers in payload: [...] ; unlisted: [] / CTRL-FIRED number-provenance
INS 467deec299c7de34a6a545e8bf093ba7212bf65d 9776 B 70 CRLF
POST 25fe050ec6766262c0a9c96db92c21f799de4802 1689617 B (= PRE + INS: True)
insert at PRE line 2785 (before the Missing step of Problem A)
```

Compile certificate (scratch outside the repository; removed afterwards):

```
python scripts/payload_kit.py cert <scratch> chapters/appH-microscopic-proofs.tex=proposals/297-a-hs-prime-frozen-cone/appH-microscopic-proofs-spliced-r1.tex --probe "the frozen cone in place of the kernel assumption"
  -> sequence rc=[0,0,0,0]; undefined citations 0, undefined references 0, multiply defined 0
     Overfull hbox: total 0, > 2.0pt 0, max 0.000pt ; 676 pages ; probe 1 ; git diff --check rc=0 ; CTRL FIRED
     CERT PASS
```

Payload sha1s:
- Source (LF): `payload_src_appH_r1.tex` f9147a43… (9705 B).
- CRLF payload: `payload_appH_r1.crlf.tex` 467deec2… (9776 B).
- Spliced copy: `appH-microscopic-proofs-spliced-r1.tex` 25fe050e… (1689617 B).

## Decisions Taken

1. **Gauge choice for the response.** I represent T_κ through the globally defined Ξ_h, licensed by lemma (i), rather than the pair-local Ξ_T = [T,1_R]. Ξ_T's Taylor expansion fails at the edge, while Ξ_h has smooth coefficients and makes the R_ε part exact.
   - Rejected: direct parametrix of the pair kernel K_n(τ). It is non-smooth at the cone vertex at scale |b|, which is exactly the obstruction 210 recorded.
2. **Target the entering moment, not the pointwise H_S′.** The 210 (iv) conclusion consumes only the pairing of the τ-odd part of the weight, which is linear in τ at leading order. Deriving that pairing turns the chain into a derivation. A pointwise kernel bound would be stronger than needed, and it is false for n≥3.
3. **Record the n≥3 failure of H_S′ as a bounded statement inside the new paragraph, without editing 210.** 210 (iv) is a correct conditional, and its consequence survives at a different rate. An erratum to 210 would be disproportionate. This is the smallest accurate text.
4. **Sharp proper-time limit.** It is B's stated scheme (one constant limit per sector). Φ is specific to it; the small-|b|Λ powers are not. This is stated in the scope.
5. **Numerical identity status.** The n→1 closed form is presented as established by quadrature and explicitly "not proved". Upgrading it needs an analytic proof, left as an open item.

## Milestone assessment

Routine: a sub-lemma. No milestone is claimed. This was considered against two triggers:
- **Trigger 1.** It is not a critical-path step for Problem A. `ass:dictionary` and route (b) remain. It replaces an assumption inside a conditional sub-chain of route (b) step 1b, at frozen-cone first order.
- **Trigger 3.** It finds that the *assumption* H_S′ of the merged item 210 (iv) has a bound that fails for Rényi n≥3 as |b|Λ→0. This is not an error in a merged claim:
  - 210 states H_S′ as an assumption and draws conditional consequences;
  - those consequences remain true where H_S′ holds (entropy, n=2);
  - for n≥3 the conclusion still holds, at a slower rate.

  The gatekeeper may judge otherwise. If so, the n≥3 sentence is the place to look, and its evidence is the C5 exponent fits.

## Status-label recommendation

Current critical-path list, re-derived from ch17 L719-730 and the ledger: A, B, C, D1, E, F, G-derived, N. Affected labels: none. Problem A stays "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."

## Author decision needed

None.

## Remaining open step

Ranked derivation-first:
1. **Analytic proof of ∂_nΥ_n|₁ = −(1/6)(1+β²/4)e^{−β²/4}.** Positive-aimed and transfers directly. Leads:
   - the elliptic reduction in (σ = r+r′, δ = r−r′, w);
   - the observation u = −(2π/3)(2+s∂_s)K₁(b).
2. **Bound the remainder beyond first order in ∇h and the frozen cone.**
   - Needs the Mazzeo–Vertman front-face expansion applied to finite-shift pairings, uniformly in β ≤ |b|Λ.
   - This turns claim 11 from frozen-cone first order into a full statement at |b|Λ≪1.
3. **H_T (tangency points)** (frontier edge 5). Ξ_h is singular where ⟨b·∂ω⟩→0. The shift representation may help: h blows up like 1/⟨b·∂ω⟩ on a set of measure ∼|b|, and the response is linear in h.
4. **b₂≠0** (edge 4). The shift S_b then moves x², so lemma (i)'s slice-wise U no longer acts within slices. Gated on the slice construction (edge 6). Transferable: (i) and (ii) are algebraic.
5. **Link P̂_ε ↔ P_ω** (210 (i) input). Lemma (i) reduces it to the existence of an orthogonal transport whose generator has off-diagonal part [Ṗ_ω,1_R]. Kato's construction gives one when Ṗ is bounded, which fails here (209 (ii)).
6. **|b|Λ≳1 and the O1-b map** (edge 8). The frozen-model formulas above are valid at all |b|Λ. At |b|Λ≫1 the Λ² term is not R_ε's; recorded in the proposal only.
7. Bottom (negative-aimed): extending the n≥3 failure of the pointwise H_S′ to higher odd moments. It would only sharpen a bounded statement, and it is not proposed as the next package.

The original target of Problem A (the dictionary, or route (b) in full) is untouched.

## Special instructions for the gatekeeper

- **Re-derive (i).** Check that slice-wise block-diagonal U preserves the cover form domain, including at x²=0±, and the quadratic form.
- **Re-check the sign chain** h = σw, σ = 1_R(y+b)−1_R(y), κ = ½σcos·ratio, and h for T_κ. The lattice D3 sign and verify A1 test it.
- **Re-derive [Δ_Π,Ξ_h] and the frozen trace formula.** Confirm especially Resp_X(h=y_n)=0, which needs Υ_n″(0)=0 (true since the exponent is >2).
- **Off-default runs.** Run `u_ent(β)` at a β of your choice against the closed form (about 5 s each), and `tau(n, β)` for a non-integer n.
- **Must not be asserted:**
  - that H_S′ is derived;
  - that the n→1 closed form is proved;
  - that the remainder beyond first order is bounded;
  - anything about tangency, b₂≠0, b_J=0, or the slice/momenta/state;
  - any closure of Problem A or label change.
- **The payload's ω-rates** hold relative to the area change Λ²|ζ|/ℓ, for |b|Λ≪1, at first order in ∇h about the frozen cone. Check that the payload says so.
- The `__pycache__` in the folder is a Python artefact. Ignore it.
