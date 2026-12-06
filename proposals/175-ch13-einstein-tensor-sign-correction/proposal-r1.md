# Proposal 175-ch13-einstein-tensor-sign-correction, round 1

Classification: **PRIOR-CLAIM-ERROR correction (MILESTONE.md trigger 3, "M3")**. This is a one-byte sign correction to merged text. It touches no label, no status, no scope and no critical-path problem.

## Result

**Error.** `chapters/ch13-cores-galaxies.tex` eq:G-sss (L45–52) prints the angular component of the Einstein tensor of eq:sss with a spurious overall minus sign:

- printed: G^θ_θ = −(rf″ + 2f′)/(2r);
- correct, under the manuscript's own conventions (ch02 eq:christoffel, eq:riemann, eq:einstein-tensor; signature (−,+,+,+)): **G^θ_θ = G^φ_φ = +(rf″ + 2f′)/(2r)**.

The G^t_t = G^r_r = −(1 − f − rf′)/r² entry in the same display is correct and stays unchanged.

**Evidence.** Each item below was checked symbolically from first principles in `gsss175_sym.py` (all 31 checks pass, and every "teeth" control fails the printed sign):

- **de Sitter, f = 1 − Λr²/3.** The correct form gives G^μ_ν = −Λδ^μ_ν, as the field equation at ch13 L9 requires in vacuum. The printed form gives G^θ_θ = +Λ.
- **SdS, eq:SdS.** Same outcome as de Sitter: the correct form gives −Λ and the printed form gives +Λ.
- **Contracted Bianchi identity, ∇_μG^μ_r = 0.** It holds identically with the corrected sign. With the printed sign the residual is 2(rf″ + 2f′)/r² ≠ 0.
- **Reissner–Nordström.** The corrected sign gives a traceless angular component, G^θ_θ = −G^t_t = Q²/r⁴. The printed sign does not.
- **Schwarzschild.** Schwarzschild is blind to the sign, because rf″ + 2f′ ≡ 0 there. This is why the error is invisible in the vacuum exterior.

**Downstream audit.** Nothing in the manuscript consumes the wrong sign:

- eq:G-sss has **zero** `\ref`/`\eqref` uses in `chapters/`.
- No other passage states an angular or tangential Einstein-tensor component, a tangential pressure or an effective anisotropic stress for eq:sss.
- No number, figure, code path, status passage or Problem-J result depends on it.

The error is therefore an isolated defect in a displayed formula. It does not propagate. For ch13's own regular-core profile, eq:f-reg, the corrected sign gives the isotropic de Sitter core that eq:f-core describes: G^μ_ν → −(Λ_eff + 6M/r₀³)δ^μ_ν. The printed sign would have implied an anisotropic, non-conserved core stress. No manuscript sentence asserts either.

**Proposed change.** Delete one byte, the `-` in `=-\frac{rf''+2f'}{2r}` at ch13 L51.

## Target and status

- **Item type.** Correction of merged text (PRIOR-CLAIM-ERROR), not a ledger problem.
- **Location.** `chapters/ch13-cores-galaxies.tex` §`sec:ch13-ansatz`, eq:G-sss (L45–52).
- **Provenance of the flag:**
  - first raised by the 2026-11-24 full scan (`reports/full-scan-2026-11-24.md` item 2);
  - persisted through the scans of 11-25, 11-27 and 11-28, and the item-168 scan;
  - re-flagged by the 174 full scan, `scratch/gk174/scan-S5.md` (c) item 1, "ch13:51 MAJOR … wrong sign; should be +";
  - verified by the gatekeeper in `proposals/174-a-rank4-duflo-moore-modular-object/review-r2.md` (PRIOR-CLAIM-ERROR paragraph, L104–107, and Finding 5, L117–120, "a correction item").
- **Nearest ledger problem.** Problem J. The chapter states that its regular-core profile is "conditional on Problem~J" (ch13 L28–29).
  - appH L4929–4933: "Status: OPEN. Priority: OPTIONAL within the stated ECG model. Completion: PROGRAMME CONDITIONAL."
  - ch17 L596–620 is the Problem J passage.
  - Problem J is not on the current full-GR / matrix-derived critical path. ch17 and CLAUDE.md list A, B, C, D1, E, F, G-derived and N as critical path, with H, I and J optional.
  - The Problem J ledger derivation (appH L4929 ff.) works with the reduced ECG action and its first integral. It never uses eq:G-sss. It is unaffected.
- **Dependencies.** None. eq:G-sss is a standalone display.
- **Classification of the correction.** DERIVED. It is an established identity under the manuscript's stated conventions.

## Source reading

Digest + targeted reads (not a full scan).

- **Read in full:**
  - `chapters/ch13-cores-galaxies.tex` (all 409 lines);
  - ch02 L40–75 (conventions: eq:christoffel, eq:riemann, eq:einstein-tensor);
  - appH L4929–4933 (Problem J ledger label) and L4960–5035 (Problem J reduction and its audit; no use of eq:G-sss);
  - ch17 L596–626 (Problem J);
  - ch15 L318–332 (the only use of eq:f-reg outside ch13).
- **Flag sources read:**
  - `proposals/174-.../review-r2.md` L1–128;
  - `scratch/gk174/scan-S5.md` L1–60.
- **ch13 is clean against HEAD:**
  - `git diff --stat -- chapters/ch13-cores-galaxies.tex` prints nothing;
  - `git hash-object` gives fdb45635…, which equals the index blob;
  - with core.autocrlf=input, HEAD stores LF: 16,850 B + 409 CR = 17,259 B.
- **Searches across `chapters/*.tex`:**
  - `G-sss`;
  - `G^\theta`, `G^{\theta`, `G_{\theta`, `\theta\theta`, `T^\theta`, `T_{\theta`;
  - `angular component`, `tangential`, `p_t`, `p_\perp`, `radial pressure`, `anisotropic stress`, `energy condition`, `de Sitter core`;
  - `f''`, `rf''+2f'`, `1-f-rf'`;
  - `G^t`, `G^r`, `G_{tt}`, `G_{rr}`, `Hayward`, `effective stress`, `m''`.
- **Searches in `code/`, `figs/` and `*.py`/`*.md` repo-wide**, excluding proposals 170–174 and the gk174 scratch. The formula occurs only at its definition and in scan or ledger reports that record this flag.
- **`python scripts/label_index.py eq:G-sss eq:sss eq:SdS eq:f-reg eq:f-core eq:mass-function eq:einstein-tensor eq:riemann`** was run in query mode, which does not rewrite `scratch/label-index.md`. The use sites are listed in the downstream audit below.
- Every file I tried to read was readable.

## Research and reasoning

### 1. Conventions

ch02 fixes:

- Γ^ρ_{μν} = ½g^{ρσ}(∂_μg_{νσ} + ∂_νg_{μσ} − ∂_σg_{μν});
- R^ρ_{σμν} = ∂_μΓ^ρ_{νσ} − ∂_νΓ^ρ_{μσ} + Γ^ρ_{μλ}Γ^λ_{νσ} − Γ^ρ_{νλ}Γ^λ_{μσ};
- R_{μν} = R^ρ_{μρν};
- G_{μν} = R_{μν} − ½g_{μν}R;
- signature (−,+,+,+).

Under this convention the unit 2-sphere has R = +2. The script checks that as a convention control. ch13 L9 writes the infrared equation as G_{μν} + Λ_eff g_{μν} = 8πG_eff T_{μν}. In vacuum with Λ_eff it therefore requires G^μ_ν = −Λ_eff δ^μ_ν.

### 2. Derivation, hand version, checked by sympy

Take ds² = −f dt² + dr²/f + r²dΩ². The nonzero Ricci components are:

- R^t_t = R^r_r = −(f″/2 + f′/r);
- R^θ_θ = R^φ_φ = (1 − f − rf′)/r².

The Ricci scalar is

R = −f″ − 4f′/r + 2(1 − f)/r² = −[r²f″ + 4rf′ + 2f − 2]/r².

From these:

- G^t_t = R^t_t − R/2 = (rf′ + f − 1)/r² = −(1 − f − rf′)/r². This is **as printed**.
- G^θ_θ = R^θ_θ − R/2 = (1 − f − rf′)/r² + f″/2 + 2f′/r − (1 − f)/r² = f″/2 + f′/r = **+(rf″ + 2f′)/(2r)**.

So the printed G^θ_θ has the wrong overall sign. sympy reproduces all four mixed components from the metric with no input formula. It also shows that G^μ_ν is diagonal, G^φ_φ = G^θ_θ, and R = −G^μ_μ.

**Internal-consistency argument, independent of any convention.** For any static diagonal G^μ_ν with G^t_t = G^r_r, the r-component of the contracted Bianchi identity forces

G^θ_θ = G^r_r + (r/2)∂_r G^r_r.

Insert the printed G^r_r = (rf′ + f − 1)/r². The result is (rf″ + 2f′)/(2r). So once the display's own G^t_t entry is given, the Bianchi identity fixes the sign of its G^θ_θ entry. The two entries of the printed display are mutually inconsistent, and a convention choice cannot repair that. With the printed sign the residual is 2(rf″ + 2f′)/r².

### 3. Positive controls and teeth (all in `gsss175_sym.py`)

| metric f(r) | G^t_t | correct G^θ_θ | printed G^θ_θ | required |
|---|---|---|---|---|
| 1 − Λr²/3 (dS) | −Λ | −Λ | **+Λ** | −Λδ (ch13 L9) |
| eq:SdS 1 − 2M/r − Λr²/3 | −Λ | −Λ | **+Λ** | −Λδ |
| 1 − 2M/r (Schw.) | 0 | 0 | 0 | 0 (sign-blind) |
| RN 1 − 2M/r + Q²/r² | −Q²/r⁴ | +Q²/r⁴ | **−Q²/r⁴** | traceless Maxwell stress |

The de Sitter case is also computed directly as a full 4×4 G^μ_ν from scratch, and equals −Λ·1.

### 4. ch13 profiles

- **eq:mass-function, f = 1 − 2m(r)/r − Λr²/3:**
  - G^t_t = −2m′/r² − Λ;
  - G^θ_θ = −m″/r − Λ, which is the standard mass-function form.
- **eq:f-reg, the regular-core model:**
  - As r → 0, G^t_t and the corrected G^θ_θ both tend to −(Λ_eff + 6M/r₀³). The core is isotropic and of de Sitter type.
  - This matches eq:f-core, whose r² coefficient is −(Λ_eff/3 + 2M/r₀³).
  - The printed sign gives G^θ_θ → +(Λ_eff + 6M/r₀³), an anisotropic core stress.
  - As r → ∞, both components tend to −Λ_eff.
  - The Bianchi identity holds identically with the corrected sign.
- **eq:f-core, truncated:** G^t_t equals the corrected G^θ_θ, both −(Λ_eff + 6M/r₀³).
- **Exercise 2 (ch13 L369–371), "compute R at r = 0 from eq:f-core":**
  - Directly, R = 24M/r₀³ (Λ_eff = 0), which is finite for r₀ ≠ 0, as the exercise asks.
  - A reader who took the trace of the **printed** eq:G-sss would get R = 0 instead.
  - The exercise text states no value, so it needs no change. The correction removes the trap.

### 5. Downstream audit

| use site | depends on G^θ_θ sign? | evidence |
|---|---|---|
| `\eqref{eq:G-sss}` anywhere | — | `label_index.py`: defined ch13:46, **0 uses** |
| ch13 L53–59 (SdS vacuum statement) | no | statement about eq:SdS; correct under the corrected sign (table above). Under the printed sign SdS would *fail* to be a Λ-vacuum, so the text was already written against the correct sign |
| ch13 L103–121 (Limits, eq:f-core, "curvature scalars remain finite") | no | uses f directly; the finiteness of R and of the other invariants is independent of eq:G-sss |
| ch13 L122–133 (Model remark) | no | refers to the first-integral equation of sec:status-J, not to eq:G-sss |
| ch13 L138 (horizons = roots of f) | no | Killing-horizon statement |
| ch13 L350–353 (matching f, f′) | no | junction statement, no component used |
| ch13 Exercises 1–3 | no | Ex. 2 answer R = 24M/r₀³ independent; see §4 |
| ch15 L325, ch17 L620 (`eq:f-reg`) | no | name the profile only |
| appH sec:status-J (L4929 ff.) | no | reduced ECG action, 𝓔_f, 𝓔_N, first integral 𝓕[f], 𝓑[f]; no Einstein-tensor component from eq:G-sss; the audit operator 2 − 2f − 4rf′ − r²f″ there comes from the reduced action |
| appF (field equation appendix) | no | G_{μν} named generically, no spherical components |
| `code/*.py`, `figs/` | no | no Einstein-tensor component (grep `G_th`, `Gthth`, `G_theta`, `fpp`, `f''`: 0 hits) |
| tangential pressure / anisotropic stress / energy-condition claims for eq:sss | — | none exist in `chapters/` |

**Conclusion.** The error is confined to the display. No equation, number, figure or claim was derived from it.

Positive evidence that the surrounding text was written against the correct sign:

- L53–57 asserts SdS is the Λ-vacuum, which holds only with the corrected G^θ_θ.
- eq:f-core is presented as a regular core whose curvature stays finite. With the corrected sign that is the isotropic de Sitter core. The printed sign is not even consistent with ∇_μG^μ_ν = 0.

**Status relevance.** No status passage or status-relevant claim changes. Problem J stays OPEN, OPTIONAL, PROGRAMME CONDITIONAL. Its recorded results do not use eq:G-sss.

### 6. Literature

This is a textbook identity, and the derivation above is complete without citation. For orientation only, the mass-function form G^θ_θ = −m″/r appears in the standard regular-black-hole literature, for example Hayward's (2006) regular core. That source was **not independently verified** in this package and is not cited in the payload.

## Claim classification

- **Established derivation:** G^t_t = G^r_r = −(1 − f − rf′)/r² and G^θ_θ = G^φ_φ = +(rf″ + 2f′)/(2r) for eq:sss under ch02's conventions. This is sympy-verified from the metric.
- **Established:** the printed G^θ_θ is inconsistent with the contracted Bianchi identity given the display's own G^r_r. Residual: 2(rf″ + 2f′)/r².
- **Established:** de Sitter and SdS satisfy ch13 L9 with the corrected sign and violate it with the printed sign. Schwarzschild is sign-blind.
- **Established:** for eq:f-reg and eq:f-core the corrected components give an isotropic core, G^μ_ν(0) = −(Λ_eff + 6M/r₀³)δ^μ_ν. With Λ_eff = 0, R(0) = 24M/r₀³.
- **Established (audit):** eq:G-sss has no downstream consumer in `chapters/`, `code/` or `figs/`.
- **Unchanged and not touched:** eq:f-reg remains a phenomenological model conditional on Problem J, which stays open.

## Proposed changes

**File.** `chapters/ch13-cores-galaxies.tex`. This is a replacement, not an insertion.

- **PRE:** sha1 `5518b57e5f55e07325d8eb82c8a5a2b5b9863f98`, 17,259 B, 409 CRLF, no BOM; clean against HEAD.
- **Anchor (OLD), L50–51:** occurs exactly once in PRE, 47 B, sha1 `274afb8246c26514743689fcfa783ff551a3b485`.

```latex
  G^\theta{}_\theta
  =-\frac{rf''+2f'}{2r}.
```

- **Replacement (NEW):** 46 B, sha1 `dd8931135def1e0a11adbbb543e3728a0bf2e766`; occurs 0 times in PRE.

```latex
  G^\theta{}_\theta
  =\frac{rf''+2f'}{2r}.
```

**What changes.** The single byte `-` at offset 1891 (L51) is deleted.

**What stays.** Everything else stays byte-identical, including:

- the G^t_t = G^r_r line (L47–48);
- the label `eq:G-sss`;
- the sentence "The Einstein tensor of~\eqref{eq:sss} has the standard components", which is accurate after the correction.

**Result.**

- **POST:** sha1 `f305038a11bd66ccca103867375ad4567e5f5e04`, 17,258 B, 409 CRLF.
- **Spliced file:** `ch13-spliced-r1.tex`.

**Stale passages elsewhere.** None (see the downstream audit). No other file is touched, and there is no bib change.

**Why only the sign.** It is the smallest text that records the correction. I considered adding an explanatory sentence, for example "the de Sitter check …", and rejected it. The book does not annotate other standard identities that way, and the corrected display is self-evidently standard.

## Verification scripts

All scripts are in `proposals/175-ch13-einstein-tensor-sign-correction/`. Run them from the repository root.

| script | checks | output |
|---|---|---|
| `gsss175_sym.py` | Einstein tensor of eq:sss from ch02 conventions. Controls: 2-sphere R = +2, dS, SdS, Schwarzschild, RN, Bianchi, trace. Teeth: the printed sign fails dS, SdS, RN, Bianchi, the eq:f-reg/eq:f-core centre and the Ex. 2 trace. Also covers the ch13 profiles eq:mass-function, eq:f-reg and eq:f-core | `gsss175_sym.out` |
| `make175.py` | Kit guards on NEW, with all 20 kit positive controls fired; escape survival src→NEW and OLD→NEW, with an eaten-backslash control; a sign-only guard (NEW = OLD minus one `-`) with 3 controls; PRE pin; OLD unique, NEW absent. Writes `payload-r1.bin` | `make175-r1.out` |
| `edit175_r1.py` | PRE pin, payload pin, exactly-once replacement via `pk.replace_once`, stale-text controls (duplicate-OLD and missing-OLD must raise; the edit is not re-applicable to POST), one-byte locality and accounting, CRLF count. Writes `ch13-spliced-r1.tex` | `edit175-r1.out` |
| `scripts/payload_kit.py cert` | out-of-repo full-book compile with POST ch13 | `cert175-r1.out` |

### Reproduction pack

```
python scripts/run_capped.py --timeout 300 -- python proposals/175-ch13-einstein-tensor-sign-correction/gsss175_sym.py
  expect: "G^th_th = (r*Derivative(f(r), (r, 2)) + 2*Derivative(f(r), r))/(2*r)"
          "Bianchi residual with printed G^th_th = 2*(r*Derivative(f(r), (r, 2)) + 2*Derivative(f(r), r))/r**2"
          "de Sitter: G^t_t = -Lambda  corrected G^th_th = -Lambda  printed G^th_th = Lambda"
          "eq:f-reg r->0: G^t_t -> -Lambda - 6*M/r_0**3 ; corrected G^th_th -> -Lambda - 6*M/r_0**3 ; printed G^th_th -> Lambda + 6*M/r_0**3"
          "Exercise 2: R(eq:f-core, Lambda=0) = 24*M/r_0**3"
          "SUMMARY: ALL PASS"   (31 PASS lines, rc=0)

python proposals/175-ch13-einstein-tensor-sign-correction/make175.py
  expect: payload guards: CLEAN; 20 x CTRL-FIRED (kit) + CTRL-FIRED escape-survival + 3 x CTRL-FIRED sign-only/*
          OLD   sha1 274afb8246c26514743689fcfa783ff551a3b485  47 B
          NEW   sha1 dd8931135def1e0a11adbbb543e3728a0bf2e766  46 B
          PRE   sha1 5518b57e5f55e07325d8eb82c8a5a2b5b9863f98  17259 B; OLD count 1 at line 50; NEW count 0

python proposals/175-ch13-einstein-tensor-sign-correction/edit175_r1.py
  expect: CTRL-FIRED replace_once/duplicate-OLD, CTRL-FIRED replace_once/missing-OLD, CTRL-FIRED stale-text
          diff: exactly one byte "-" removed at offset 1891 (line 51)
          PRE   sha1 5518b57e5f55e07325d8eb82c8a5a2b5b9863f98  17259 B
          POST  sha1 f305038a11bd66ccca103867375ad4567e5f5e04  17258 B

python scripts/payload_kit.py cert <scratch-outside-repo> chapters/ch13-cores-galaxies.tex=proposals/175-ch13-einstein-tensor-sign-correction/ch13-spliced-r1.tex --probe "G"
  recorded (cert175-r1.out):
    f305038a11bd66ccca103867375ad4567e5f5e04 chapters/ch13-cores-galaxies.tex (17258 B)
    sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
    undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
    Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
    Output written: 505 pages
    control (trailing space injected): git diff --check rc=2 -> FIRED
    CERT PASS
```

**Notes on the certificate.**

- The `--probe "G"` is non-evidential: PDF text extraction of display math is unreliable. Evidence that the edit landed is the POST sha1 together with the one-byte diff in `edit175-r1.out`.
- Overfull scan: 0 boxes in total, so none above 2pt. The edit shortens a display line and cannot add a margin breach.

**Teeth — every one fires on the printed sign:**

- dS and SdS: printed G^θ_θ = +Λ;
- RN: printed G^θ_θ = G^t_t, so the trace is nonzero;
- Bianchi: residual ≠ 0;
- eq:f-reg and eq:f-core centre: anisotropic, +(Λ + 6M/r₀³);
- Ex. 2: the trace of the printed display gives R = 0.

**Parameter coverage.**

- The general-f identity is symbolic in f, so it holds for every profile.
- The profile checks keep Λ, M, r₀ and Q symbolic and positive.
- Λ = 0 is covered by the Schwarzschild and Exercise 2 cases.

## Decisions Taken

- **D1, how to record the correction.** I chose an in-place one-byte replacement with no explanatory sentence. It is the smallest accurate text, and the display is a standard identity. I rejected adding a de Sitter check sentence (unneeded annotation) and rejected an erratum remark (process-like, and it adds nothing a reader needs).
- **D2, scope of the package.** The package is the sign only. Other S5 findings, such as the ch01:297 / ch12:342 core-expansion wording, were not bundled. They do not share this derivation (CLAUDE.md "do not bundle unrelated targets"). They remain on the routing list.
- **D3, Exercise 2.** No text change. The exercise states no value. With the corrected display the trace route and the direct route agree (R = 24M/r₀³ at Λ_eff = 0).

## Milestone assessment

**Trigger 3 (PRIOR-CLAIM-ERROR, M3)** applies: an already merged display carries a sign error. It is verified here from first principles, and independently by the gatekeeper in 174 review-r2.

Substantively the error is isolated and non-load-bearing: it has zero downstream consumers and no status impact. MILESTONE.md lists "sign corrections to non-load-bearing text" as routine. The flag was raised as M3 by the gatekeeper, so I record it as M3; whether it stops the loop is the gatekeeper's and orchestrator's call. This is not a breakthrough.

## Status-label recommendation

Current critical-path set, from ch17 and the appH ledger: A, B, C, D1, E, F, G-derived and N; H, I and J are optional. No label is affected. Problem J stays OPEN, OPTIONAL within the stated ECG model, PROGRAMME CONDITIONAL, and its recorded results do not use eq:G-sss. **No label change.**

## Author decision needed

None.

## Remaining open step

None for this correction. Problem J's own open steps (ch17 L615–620) are unchanged:

- justify the reduction;
- establish the cubic truncation and its matching;
- construct a sourced regular core.

When a regular core's entanglement stress is eventually computed, it should be read off the corrected eq:G-sss. Its centre is then isotropic, G^μ_ν(0) = −(Λ_eff + 6M/r₀³)δ^μ_ν, for the eq:f-reg model.

## Special instructions for the gatekeeper

- **Re-derive G^θ_θ independently.** The Bianchi route of §2 is the quickest convention-free check. It needs only the display's own G^r_r.
- **Verify the edit.** Confirm that the edit is a one-byte deletion at L51 and that G^t_t is untouched. Re-pin PRE `5518b57e…` before relying on the offsets.
- **Do not let the package assert any of the following:**
  - that the correction affects Problem J's results;
  - that the corrected core stress is derived from NAMCG (eq:f-reg stays a model);
  - any physical consequence beyond the identity.
- **Re-run the downstream grep yourself.** In particular, confirm that `\eqref{eq:G-sss}` has 0 uses and that no tangential-pressure or energy-condition statement exists for eq:sss.
