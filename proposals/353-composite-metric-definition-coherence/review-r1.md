[PROVENANCE - added by the orchestrator, not by the gatekeeper. This review was
extracted VERBATIM from the gatekeeper subagent transcript (record 229 of 230,
17377 characters, sha1 d64a82f679f1d2885ae9900e0b0e90e357bd208e) because the gatekeeper did not write it to this path
despite being instructed to. The text below the banner is unmodified; the
original is preserved exactly as a suffix and was verified as such after write.
Uniqueness was tested: exactly one record in the transcript carries a VERDICT
line and there is exactly one distinct verdict line. Do not treat the banner as
gatekeeper text.]

VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: M3 | FLAGS: PRIOR-CLAIM-ERROR, AUTHOR-DECISION | PROGRESS: first | OPEN: 0/1

## Verdict

The eleven edits are correct, minimal, fully pinned and compile-verified, and the census is complete — but three factual errors in the proposal's own supporting prose (a spurious `ch17` label attribution, an incorrect "different object" characterisation in R8, and an overstatement about typing) must be corrected before the record is accurate, and the `frontmatter/`+`figs/` write scope needs an author ruling.

## Source reading

**Digest + targeted reads. NOT a full scan.** No full scan claimed. `scratch/digest.md` (36398 B) was not relied on; every line number was re-pinned by me against the live bytes independently. No unreadable files. Read in full: `CLAUDE.md`, `MILESTONE.md`, `chapters/ch04-vierbein-emergence.tex` L20–L180 + L390–L400, `frontmatter/notation.tex` (all 36 lines), `figs/fig02-derivation-spine.tex`, `chapters/ch05-lorentz-decomposition.tex` L25–L64, `chapters/ch02-preliminaries.tex` L34–L42/L74–L96/L113–L136/L542–L552/L570–L586, `chapters/ch03-matrix-action.tex` L266–L282/L918–L935, `chapters/ch01-geometrogenesis.tex` L44–L58/L140–L152/L168–L178/L224–L234, `chapters/appH-microscopic-proofs.tex` L8345–L8399, `scripts/payload_kit.py` L340–L425, `cert_353_r1.py`, and the proposal in full.

## Claim under review

Not a problem-ledger problem. A prior-claim-error accuracy defect in the *statement* of the composite metric and emergent vierbein. It bears on two critical-path problems, whose ledger statuses I re-derived and quote verbatim:

- **Problem A** — `chapters/appH-microscopic-proofs.tex` L16 - 'Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.' Status: OPEN. Priority: CRITICAL PATH.
- **Problem C** — `chapters/appH-microscopic-proofs.tex` L8158 - 'Status: OPEN. Priority: CRITICAL PATH. Completion:' Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.

The proposal changes no status, priority or completion classification. I verified that: the package adds, removes and alters no `definition`, `assumption`, `theorem`, `label`, status, priority or completion text anywhere.

## Checks performed

**Reproduction pack — all steps re-run by me, all pass.**

| step | command | result |
|---|---|---|
| selftest | `python scripts/payload_kit.py selftest` | `SELFTEST PASS (23 positive controls fired)` |
| 1 generator | `gen_payload_353_r1.py` | `GEN-353 OK`, rc=0, 0.2 s |
| 2 verify | `verify_353_r1.py` | `RESULT: ALL PASS - 175/175 citations OK, 4 citation controls fired, 9 PRE pins verified, 5 POST pins verified, 11 edits landed, 18 labels resolved, site census 11 (7 out + 4 in ch04)` |
| 3 audit | `audit_353_r1.py` | `AUDIT-353 PASS - 79/79 full citations verified...; 86 shorthand tokens covered; 158 controls run with 0 spurious passes; negative control OK` |
| 4 cert | `cert_353_r1.py` (cap 580 s) | `CERT-353 PASS`, rc=0, wall 20.8 s |

I ran step 5 (`diag_353_r1_probe.py`, ~5 GB scratch) **not**: it is optional, disclosed as such, and its only output is the R9 probe-artefact explanation already recorded. No background work; nothing left running.

**Pins — independently recomputed, all match.** All six PRE pins and all five POST pins reproduce byte-exactly:

- `chapters/ch01-geometrogenesis.tex` 17268 B / 398 CRLF, `chapters/ch02-preliminaries.tex` 23859 B / 585 CRLF, `chapters/ch03-matrix-action.tex` 38966 B / 934 CRLF, `chapters/ch04-vierbein-emergence.tex` 19928 B sha1 `8900666d5e0f…`, `figs/fig02-derivation-spine.tex` 1226 B / 41 CRLF, `frontmatter/notation.tex` 1681 B / 35 CRLF.
- POST: 17326/400, 24011/589, 38976/934, 1221/41, 1679/35 — all five sha1s match the table. Net +213 B. ch04 re-pinned untouched.

**Anchors.** I dumped every anchor region verbatim. All eleven anchors exist at the stated lines. Unified diffs of PRE → each spliced POST confirm **exactly** the eleven intended changes and nothing else; no `\label` is added or removed; `eq:composite-metric`, `eq:spine`, `eq:composite-vierbein`, `eq:vierbein-next` all survive. Every label the new text references is defined exactly once: `ch:vierbein-emergence` (ch04 L2), `ass:nondeg` (ch04 L171), `eq:vierbein-def` (ch02 L82). `eq:vierbein-def` keeps its single reference (ch02 L122); `eq:composite-vierbein` keeps both (ch02 L123, L585) — R6 verified.

**Right margin.** The certificate compiles the *patched* tree out-of-repo: `scripts/payload_kit.py` L360 - 'for sub in ['chapters', 'bib', 'figs', 'frontmatter']:' then L366 - 'open(os.path.join(D, rp), 'wb').write(data)'. So `frontmatter/notation.tex` and `figs/fig02` are genuinely compiled, and the probe `'condensate vacuum expectation value'` (notation L14, untouched, same table) proves it. Result: `Overfull hbox: total 1, > 2.0pt 0, max 0.245pt`, 734 pages, 0 undefined refs/citations, 0 multiply defined, 0 bibtex warnings, 7/7 PDF probes, `git diff --check` rc=0 with its trailing-space control firing (rc=2). **No breach.**

**Citations.** I spot-checked 16 citations myself, independent of the audit: 16/16 verbatim (two initial "BAD" were my own typo of `{}_\mu/`, not the proposal's). The audit is non-vacuous: 158 controls (line+1 and one-char corruption of each of 79), 0 spurious passes, and a meta-control that injects a known-wrong citation and requires rejection.

**Not verified:** no literature is cited anywhere in the package, so `citecheck.py` has no input and no citation needed external checking.

## Findings

**F1 — MAJOR — label-census "where" column is wrong in 4 of 5 rows.** Location: proposal "Research and reasoning" §1(f) table. The *totals* (24, 17, 8, 42, 2) are all correct and match `verify_353_r1.py` §(3). The per-file attribution does not:

- `eq:vev-is-frame` — proposal lists "ch16, ch17". Measured: `grep -c` on `chapters/ch17-agenda.tex` returns **0** for `eq:vev-is-frame`. Actual per-file uses: appH 16, ch04 3, ch09 2, ch10 2, ch16 1 = 24. `ch17` is spurious.
- `eq:g-from-e` — proposal lists "appH, ch17". `ch17` has **0** uses. Actual: appH 12, ch03 1, ch04 3, ch06 1 = 17. Both the ch17 entry and the omission of ch03/ch04/ch06 are wrong.
- `def:vierbein` — proposal lists "ch04 ×5, appH, ch09", omitting `ch17` L31 and L227 (2 uses).
- `ass:nondeg` — proposal lists "appH, ch04, ch16, ch17", omitting ch07 (1) and ch10 (2).

Reason: the proposal states "Every number in this proposal is either quoted from a cited line or measured by a script in this folder." The per-file breakdown is neither — `verify_353_r1.py` prints only the total and the first six sites. This is a sourcing claim the table does not meet, and one entry points at a site that does not exist. **Required action:** correct the four rows to the measured per-file counts, or delete the "where" column and keep the verified totals.

**F2 — MINOR — R8 mischaracterises Φ^{IA} and Φ^I{}_A as different objects.** Location: residual table R8. Reason: `chapters/ch04-vierbein-emergence.tex` L42 - '\langle\partial_\mu\Phi^{IA}\rangle=0.' is *derived from* L37 - '\langle\Phi^I{}_A\rangle=v\,\delta^I{}_A.'; ch04 itself treats them as the same condensate field with the tangent index placed differently. They are not different objects. **The disposition is nonetheless correct**: those sites carry the polar decomposition `eq:polar`, not the vierbein prescription, so they are outside the confirmed defect. **Required action:** restate the reason as "a different equation (the polar decomposition), not a different field", not "a different object".

**F3 — MINOR — "the object cannot be typed at all within the prescription" overstates.** Location: "Result", non-separability paragraph. Reason: ch04 *does* type it — `chapters/ch04-vierbein-emergence.tex` L47 - '\mathcal{E}^A{}_{\mu I}(x)' assigns it three indices, so the dangling-`I` defect is specific to the seven outside-ch04 sites that drop the index. What ch04 says is that the three-index object "is not a vierbein" (L131). The substance of the non-separability argument is unaffected. **Required action:** reword to "cannot be typed *as a vierbein*".

**F4 — DISCLOSURE — scratch directory.** My step-4 run left `%TEMP%\namcg353-cert-r1` (0 entries, 0 bytes), exactly as R10 predicts. My attempt to remove it was denied by the permission system. It is outside the repository and harmless; the author may delete it.

**No blocking findings.** The manuscript payload is correct as specified.

## Census completeness — the orchestrator's specific question

**The census of eleven is COMPLETE and CORRECT. ch05, ch09, ch10 and ch12 do not carry the defective equation, and the correction leaves no site unfixed.** The discrepancy is entirely legitimate: the orchestrator's grep counted *token* occurrences of `e^A_`, which is the vierbein symbol used legitimately throughout the book. I established this three independent ways over all 34 `.tex` files in `chapters/`, `figs/`, `frontmatter/`:

1. Every line containing `e^A_`, `\Phi^{IA}` or `\Phi^I{}` — 60+ hits, each classified.
2. A regex requiring a frame symbol joined by `\equiv` or `=` to `\partial_\mu\Phi`.
3. A **multiline** scan allowing the equation to span lines (guards against a line-broken display).

All three return the same 7 outside-ch04 sites. The ch05/ch09/ch10/ch12 hits are: ch05 L34/L48/L50 the polar decomposition and its expansion; ch09 L164 the vev, L294/L396 uses of the *correct* `eq:vev-is-frame`, L300 the field strength `∂_μe^A_ν−∂_νe^A_μ`; ch10 L64 the covariant derivative `D_μΦ^I{}_A`, L186/L385 the *correct* frame `e^A_\mu=Φ^A{}_\mu/v`, L202 the polar gauge; ch12 L132 the background `ē^A_\mu=δ^A_\mu`. None is the dangling-index prescription.

One further check the proposal did not report: `chapters/ch03-matrix-action.tex` L926 - 'emergent vierbein as the condensate gradient' is the only surviving "gradient" phrasing, and E7 replaces it. After the eleven edits, a repo-wide scan for the abandoned leg returns **0** residual sites outside ch04.

## Non-separability — does it hold?

**Yes.** I verified the representation-theoretic premise independently rather than accepting the ledger record. `dΩ = ∂_μΛ^A{}_I` is antisymmetric in (A,I) and lies in `V⊗Λ²V` with `Λ²V = (1,0)⊕(0,1)`. Computing the decomposition: `V⊗Λ²V = (½,½)×2 ⊕ (3/2,½) ⊕ (½,3/2)` — **half-integer spin only**, since tensoring the spinor rep `(½,½)` with an integer-spin rep shifts by half-integers. Meanwhile `V⊗V = (1,1)⊕(1,0)⊕(0,1)⊕(0,0)` — **integer spin only**. The intersection is empty, so `Hom_{SO(3,1)}(dΩ, V⊗V) = 0`, matching `chapters/appH-microscopic-proofs.tex` L8367 - '$\operatorname{Hom}_{\mathrm{SO}(3,1)}(\mathrm{d}\Omega,V\otimes V)=\operatorname{Hom}_{\mathrm{SO}(3,1)}(\mathrm{d}\Omega,\operatorname{Sym}^{2}V)=0$,'. There is genuinely no equivariant linear contraction to insert, so repairing only the typing would require a new mathematical claim. This package makes none. The argument is sound.

## Residuals R1–R10

All ten are honestly disclosed rather than silently corrected. I confirmed **R10 independently and it is accurate**: `scripts/payload_kit.py` L352 - '_rm(D); _rm(G)' and L419 - '_rm(D); _rm(G)' remove only the two subdirectories; L420 - 'not os.path.exists(D) and not os.path.exists(G)' reports only those two; the `scratch` root is never removed. My own run reproduced it exactly. **The proposal did not touch shared tooling**: `git status --short scripts/payload_kit.py` is empty. R1, R2, R6 and R9 verified accurate. R3, R4, R5, R7 are scope judgements I accept as stated.

## Scope of what is established

- **Established (verified by me):** the eleven-site census; that ch04 deliberately abandons the prescription and gives `eq:vev-is-frame` as the live definition; that the seven outside-ch04 sites contradict it; that `frontmatter/notation.tex` L34–L36 makes that table the book's default; that the eleven edits are minimal, land exactly where specified, change nothing else, and compile with no margin breach; that `Hom(dΩ,V⊗V)=0`.
- **Conditional / not derived here:** nothing. This package derives nothing and closes nothing.
- **Still OPEN:** Problems A and C keep `Status: OPEN. Priority: CRITICAL PATH.` / `Completion: PROGRAMME CONDITIONAL.` The promotion of the vacuum to a spacetime-dependent profile remains unresolved (`chapters/ch04-vierbein-emergence.tex` L395 - 'is addressed only by positing, in Repair~II, a spacetime-dependent'); a corrected Repair I frame remains unresolved (L148 - 'independent coframe, which is part of Problem~C.').

**Avenues that could still favour the infrared / full-GR derivation** (ranked, per the 2026-10-15 directive): (1) the Repair-I correction that ch04 L148 says needs "additional background tensors or an independent coframe" — this is the upstream gating step for Problem C and the only route that would turn the abandoned prescription into a constructed frame; (2) discharging the posited spacetime-dependent profile in Repair II (ch04 L395–L397), which Problem A's dictionary consumes; (3) the bilocal composite-frame mechanism at `sec:status-C`, which is a candidate but "neither constructs the Repair~I linear map nor closes Problem~C or Problem~D". This package constrains none of them; it only makes the book's *statement* consistent.

**Emergence:** preserved. The metric stays composite, `g_{\mu\nu}=η_{AB}e^A_\mu e^B_\nu` with `e^A_\mu` built from the condensate `Φ`. Nothing makes the metric or spacetime fundamental. ch04 — which owns the core definition — is never opened for writing.

## Recommended disposition

**Revise, then integrate.** Integrate the eleven edits as specified; they are correct. First correct F1–F3 in the proposal so the record is accurate.

**On the frontmatter/figs scope question — my recommendation: authorise the integrator to edit these two files for this package; do not narrow to `chapters/`.** Grounds I verified: `namcg-book7.tex` L115 - '\include{frontmatter/notation}' and L114 - '\include{frontmatter/preface}' put the front matter in the compiled book, and `chapters/ch01-geometrogenesis.tex` L247 inputs `figs/fig02-derivation-spine.tex`. Both files are git-tracked. Narrowing to `chapters/` would leave `frontmatter/notation.tex` L18 setting the book's **default** meaning of `e^A_\mu` (L36 - 'the default.') to the abandoned prescription, overriding the very fix it is meant to support — the proposal is right that this is the more consequential of the two missed sites. The verification already covers them: the certificate copies and compiles `frontmatter/` and `figs/`.

**Why this is flagged `AUTHOR-DECISION`:** `CLAUDE.md` hard rule 4 names the integrator's editable scope as `chapters/` only, and protocol 3(a)'s full-scan manifest is `chapters/**/*.tex`. Extending the write scope is a rule change only the author can make, and it is not a label change, so it does not fit `RESEARCHER-DECISION` cleanly. **Options:** (a) authorise `frontmatter/` and `figs/` for accepted, compile-certified corrections and extend the scan manifest to match; (b) narrow this package to the five `chapters/` sites and route the front matter and figure separately. I recommend (a); (b) leaves the defect half-fixed in a way that is worse than not fixing it.

**Milestone M3:** `MILESTONE.md` trigger 3 covers finding that "an already merged or accepted claim is wrong ... error in a merged paragraph". That is what this package does — the composite-metric definition merged into ch01, ch02, ch03, the front matter and fig02 contradicts the chapter that owns it, and the 2026-11-26 README audit found it and fixed only the README. I flag it on the honest reading of the trigger, while noting the counter-argument: this is a statement-level error in text no derivation consumes, which the "Routine items that are NOT milestones" list arguably covers. The author may judge it routine.

## Corrected snippet

No new physics or assumptions are needed for F1–F3; all three are corrections to the proposal's own prose.

F1, replace the four "where" entries with the measured counts:

```
| `eq:vev-is-frame` | 1 (ch04 L91) | **24** | appH x16, ch04 x3, ch09 x2, ch10 x2, ch16 x1 |
| `eq:g-from-e`     | 1 (ch04 L161) | **17** | appH x12, ch04 x3, ch03 x1, ch06 x1 |
| `def:vierbein`    | 1 (ch04 L117) | 8  | ch04 x4, ch17 x2, appH x1, ch09 x1 |
| `ass:nondeg`      | 1 (ch04 L171) | **42** | appH x24, ch04 x7, ch17 x6, ch10 x2, ch16 x2, ch07 x1 |
```

(No extra assumption; these are the counts `verify_353_r1.py` §(3) and my independent recount both produce.)

F2, R8 reason column: `a different equation (the polar decomposition eq:polar), not a different field; the same condensate Phi with the tangent index placed differently, as ch04 L37 -> L42 itself treats it; pre-existing; outside the confirmed defect`

F3: `ch04 records that the object cannot be typed as a vierbein within the prescription` — ch04 types it as the three-index `\mathcal{E}^A{}_{\mu I}` (ch04 L47) and states at L131 that it "is not a vierbein".

Relevant paths: `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/353-composite-metric-definition-coherence/proposal-r1.md`, `C:/Users/redgi/Projects/namcg-lab@gpu/chapters/ch04-vierbein-emergence.tex`, `C:/Users/redgi/Projects/namcg-lab@gpu/frontmatter/notation.tex`, `C:/Users/redgi/Projects/namcg-lab@gpu/figs/fig02-derivation-spine.tex`, `C:/Users/redgi/Projects/namcg-lab@gpu/scripts/payload_kit.py`.
