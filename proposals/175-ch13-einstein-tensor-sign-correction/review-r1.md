VERDICT: ACCEPT | MILESTONE: M3 | FLAGS: PRIOR-CLAIM-ERROR | PROGRESS: first | OPEN: 0/0

## Verdict
The merged display eq:G-sss has the wrong sign on G^θ_θ, and deleting the one `-` byte fixes it. I re-derived the result from the metric under the ch02 conventions. The edit is mechanically exact, nothing downstream uses the sign, and the full book compiles cleanly with the current working tree.

## Source reading
Digest + targeted reads. This is not a full scan.
- **Digest:** `make_digest.py --check` printed `DIGEST CURRENT`. The tree is dirty because appH and bib hold item 174, so that output does not prove the digest is fresh. I re-pinned ch13 directly instead.
- **Why no full scan:** ordinal 99 is not a cadence point, and the edit changes no definition, assumption, scope or status passage. The last full scan was at ordinal 98 (`scratch/gk174/scan-S1..S5.md`).
- **Read in full:** `chapters/ch13-cores-galaxies.tex` (all 409 lines).
- **Read in part:**
  - ch02 L40–75 (eq:christoffel, eq:riemann, eq:einstein-tensor, signature);
  - appH Problem J ledger label and status paragraph (now at L5005 ff.) and the reduced-operator passage L5040–5106;
  - ch17 L596–620 (Problem J);
  - ch15 L320–330 and ch10 L210–218 (the only other mentions of ch13's cores);
  - MILESTONE.md L1–30;
  - `proposals/174-…/review-r2.md` L1 and L100–122;
  - the ledger lines that record the queued correction.
- Every file was readable.

## Claim under review
- **Claim:** under the conventions of ch02 (signature (−,+,+,+), R_{μν}=R^ρ_{μρν}, G=Ric−½gR), the metric eq:sss has these mixed Einstein-tensor components:
  - G^t_t = G^r_r = −(1−f−rf′)/r², which is correct as printed;
  - G^θ_θ = G^φ_φ = **+**(rf″+2f′)/(2r), whereas ch13 L51 prints a minus sign.
- **Original target:** this is not a ledger problem. It corrects merged text in §sec:ch13-ansatz.
- **Nearest ledger problem:** Problem J. The appH status line reads verbatim: "Status: OPEN. Priority: OPTIONAL within the stated ECG model. Completion: PROGRAMME CONDITIONAL." The ch17 passage reads "*OPEN; OPTIONAL research within the stated model scope.*"
- **Critical path:** no critical-path problem is involved. The current ch17/appH set is A, B, C, D1, E, F, G-derived and N; H, I and J are optional.

## Checks performed
1. **My own derivation** (`C:/Users/redgi/AppData/Local/Temp/claude/e183f96696156b12/9cd9332b-cbe9-4fa7-8f0d-ee67449c893c/scratchpad/gk175/gk_gsss.py`). The script computes Γ, Riemann, Ricci and the mixed Einstein tensor from the 4×4 metric using exactly the index placement of ch02 eq:riemann. Results:
   - The off-diagonal components vanish.
   - G^t_t equals the printed expression, and G^r_r = G^t_t.
   - G^θ_θ = +(rf″+2f′)/(2r) and does not equal the printed form. G^φ_φ = G^θ_θ, and R = −G^μ_μ.
   - **Convention check:** for de Sitter the full 4×4 tensor is G^μ_ν = −Λδ and R = +4Λ, which confirms the sign convention.
   - **Contracted Bianchi identity, r-component** (static diagonal form, which holds in any convention): the residual is 0 with the corrected sign and 2(rf″+2f′)/r² with the printed sign. With the display's own G^r_r, the printed G^θ_θ is therefore internally inconsistent.
   - **Positive controls, each of which fails on the printed sign:**
     - dS and SdS: corrected −Λ, printed +Λ.
     - Reissner–Nordström: the corrected trace is 0, the printed trace is −4Q²/r⁴.
     - eq:f-reg as r→0: corrected −(Λ+6M/r₀³) for every component, so the core is isotropic. Printed: +(Λ+6M/r₀³).
     - eq:f-reg as r→∞: corrected −Λ.
     - eq:f-core: the direct 4×4 calculation gives an isotropic −(Λ+6M/r₀³)δ, with R = 4Λ + 24M/r₀³. Exercise 2 (Λ=0) therefore gives R(0) = 24M/r₀³. The trace of the printed display gives 0.
     - eq:mass-function: corrected G^θ_θ = −m″/r − Λ.
   - **Schwarzschild** cannot distinguish the signs (rf″+2f′ ≡ 0). That explains why the error went unnoticed.
2. **Reproduction pack.** I re-ran it from an out-of-repo mirror with cwd at the repo root, so nothing was written in the repository.
   - `gsss175_sym.py`: rc=0, 31 PASS lines plus `SUMMARY: ALL PASS`. Output identical to the recorded `.out` apart from the run_capped wall line.
   - `payload_kit.py selftest`: SELFTEST PASS, 23 controls.
   - `make175.py`: guards CLEAN, 24 CTRL-FIRED and none DEAD.
     - OLD 274afb82…, 47 B. NEW dd893113…, 46 B.
     - PRE 5518b57e…, 17259 B. OLD occurs once, at L50; NEW occurs 0 times.
     - The regenerated payload is byte-identical to `payload-r1.bin`.
   - `edit175_r1.py`: `replace_once` applied exactly once. The duplicate-OLD, missing-OLD and stale-text controls all fired. POST f305038a…, 17258 B. The regenerated splice is byte-identical to `ch13-spliced-r1.tex`.
3. **Byte check (my own script).**
   - PRE and POST differ only by the `-` at offset 1891 on line 51; the rest is equal.
   - Both files have 409 CRLF, 0 bare CR, are pure ASCII and have no BOM.
   - The G^t_t line is unchanged.
   - PRE is clean against HEAD: `git diff --stat` is empty and the sha1 matches.
4. **Certificate against the current tree** (appH 5ad72b56… and bib 1acf6e41…, both holding item 174), run with POST ch13 out of repo.
   - rc=[0,0,0,0], 507 pages.
   - 0 undefined citations, 0 undefined references, 0 multiply defined.
   - Overfull hbox: 0 in total, so none above 2pt.
   - The `git diff --check` control fired, and the result is CERT PASS.
   - The repository status was unchanged afterwards.
5. **Downstream audit** (my own greps over `chapters/*.tex`, `code/` and `figs/`).
   - `G-sss` appears only at its definition (and in the `.aux` file). It has 0 `\ref`/`\eqref` uses.
   - The patterns `G^\theta`, `\theta\theta`, `T_{\theta`, `rf''` and `1-f-rf'` match only ch13 L48 and L51.
   - "Tangential", "anisotropic stress/pressure", `p_\perp` and the energy conditions give no hits for eq:sss. The only hit, ch06:61 ("null energy flux"), is unrelated.
   - The appH operator 2−2f−4rf′−r²f″ (L5101) and 𝓑[f] come from the reduced ECG action, not from eq:G-sss.
   - The code hit `code/symbolic_problem_c.py` is a pure-trace Einstein–Hilbert Hessian and has no spherical components.
   - ch15 L325 and ch17 L620 only name eq:f-reg. ch10 L215 is qualitative.
   - Exercise 2 states no value, so it needs no change. After the correction, the trace route and the direct route agree.
6. **Status and wording.**
   - No status passage is touched, and no label changes.
   - The edit adds no process language.
   - The lead-in "has the standard components" becomes accurate.

## Findings
1. **Severity minor (record only; no action on the payload).** *Location:* proposal "Target and status" and "Source reading". *Finding:* the appH line numbers for Problem J (L4929–4933, L4960–5035) are stale. After the item-174 integration, sec:status-J is at L5005. *Reason:* the pinned-PRE replacement does not touch appH, so the edit is unaffected. *Required action:* none.

No blocking or major findings.

## Scope of what is established
- **Established identity:** G^t_t = G^r_r = −(1−f−rf′)/r² and G^θ_θ = G^φ_φ = +(rf″+2f′)/(2r) for eq:sss under the ch02 conventions. Classification: DERIVED.
- **Established (consistency):** with the printed sign, de Sitter and SdS would not be Λ-vacua, and the display would violate ∇_μG^μ_ν = 0 by its own G^r_r. ch13 L53–59 already assumes the correct sign.
- **Established (audit):** no equation, number, figure, code path or status statement uses the sign.
- **Not established, and not claimed:** that the isotropic de Sitter-type centre of eq:f-reg is derived from NAMCG. eq:f-reg remains a phenomenological model conditional on Problem J.
- **Status:** Problem J stays OPEN, OPTIONAL within the stated ECG model, and PROGRAMME CONDITIONAL. No critical-path problem is affected.
- **Milestone judgement:**
  - Trigger 3 explicitly names "a sign/factor error" in an already merged claim. The error was flagged as PRIOR-CLAIM-ERROR in 174 review-r2 with MILESTONE none, which deferred it to this correction item. I therefore record M3.
  - In substance, the text is not load-bearing, and MILESTONE.md lists sign corrections to such text as routine. The author's stop should be brief: inspect the one-byte diff.
  - It is not a breakthrough, and no label changes.

## Recommended disposition
Integrate as-is.
- **File:** `chapters/ch13-cores-galaxies.tex`.
- **PRE:** sha1 `5518b57e5f55e07325d8eb82c8a5a2b5b9863f98`, 17,259 B, 409 CRLF. The integrator must re-pin before editing.
- **Replacement**, exactly once at L50–51:
  - OLD (47 B, sha1 `274afb8246c26514743689fcfa783ff551a3b485`):
    ```
      G^\theta{}_\theta
      =-\frac{rf''+2f'}{2r}.
    ```
  - NEW (46 B, sha1 `dd8931135def1e0a11adbbb543e3728a0bf2e766`, = `payload-r1.bin`):
    ```
      G^\theta{}_\theta
      =\frac{rf''+2f'}{2r}.
    ```
- **POST:** sha1 `f305038a11bd66ccca103867375ad4567e5f5e04`, 17,258 B, 409 CRLF. It is byte-identical to `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\175-ch13-einstein-tensor-sign-correction\ch13-spliced-r1.tex`.
- **After integration:** run `python scripts/build_check.py` and refresh the digest.

## Corrected snippet
None needed. The proposed replacement above is the correct text, and it adds no assumptions.
