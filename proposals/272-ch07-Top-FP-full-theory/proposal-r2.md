# Proposal 272-ch07-Top-FP-full-theory, round 2

## Result

This round only repackages r1. The mathematics, scope and classification of r1 are unchanged. The r1 review (ACCEPT WITH REQUIRED REVISIONS | M3 | PRIOR-CLAIM-ERROR) asked for four things, and each is addressed:

- **F2 (required).** The review's E2 snippet is applied verbatim. The claim "eq:Top-FP is not a consequence of eq:T-def" now states its exception where it is made: Σ = 0 in the second reading with c = 2. The later sentence no longer repeats the exception; it now reads "The case Σ=0 is the bulk response".
- **F3 (required).** The review's E3 snippet is applied verbatim. The source-stress sign is now marked as a convention ("is taken with"), and c is identified as the constant of `sec:ch7-area`. The second E3 sentence is byte-identical to r1.
- **F1 (record).** The record is corrected. The displayed equations are byte-identical except for the removal of the trailing comma in eq:Top-FP. The generator now asserts exactly that difference for eq:Top-FP, and byte-identity for eq:Top-improved and eq:Top-norm. Each assertion has positive controls.
- **F4 (record).** C5's invariant is restated as "exactly one free constant times E". `topfp_check.py` already tests that invariant, not a literal string: L240 checks `len(free constants) == 1 and is_const_multiple_of_E`. So no script change is needed, and the r1 script stays at sha1 ce4cc1dc….

**Unchanged from r1:**
- the M3 correction itself;
- the established derivations C1–C6: R-bg gives λ = 0, R-h gives λ = 2/c, G_T = c²/32π, the eq:T-def sign requires G_T = −G_A while the source sign gives G_T = G_A, ∂Σ = a·E, and the CKV Σ-term is bulk.

No status, priority or completion label changes. No label is added or removed. This is not STRUCTURAL.

## Target and status

The target is unchanged from r1 and re-read for this round.
- **Target.** M3 PRIOR-CLAIM-ERROR correction of ch07 `sec:ch7-stress` (review-268-r1 F7), with F8 (the appH G_T-versus-G_A sign convention) bundled.
- **Context problem.** Problem B: appH sec:status-B reads "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL". ch17 reads "CRITICAL PATH; OPEN". They agree; there is no discrepancy.
- **Consumer.** thm:mT. Its hypotheses and conclusion are unchanged.
- **Classification.** DERIVED for the algebra (C1–C6). The package is a correction and derives no missing step.

## Source reading

**Coverage:** digest + targeted reads. A 3(c) scan is not triggered; the review confirmed this.

**PRE re-hashed live** at the start and at the end of this round:
- ch07 `0f94c11d25654e6c1f33da7a9be830f8cb9f31bb` / 27976 B;
- appH `c1a420e0758fbd852f11d827b71462e728be3045` / 1529435 B.

Both are unchanged from r1, so the review's own POST recomputation basis still applies.

**Reads:**
- review-r1.md in full (sha1 bd26a84e…, the snippet source);
- proposal-r1.md in full;
- ch07 L170–195 (`sec:ch7-area`, where c is defined: "h_{μν} = c T_{μν}, where the constant c normalises T_{μν} relative to the metric").

**Label index** (`label_index_r2.out`):
- `sec:ch7-area` is defined once, at ch07:173. It has no other use sites in PRE; E2 and E3 add the first two.
- `thm:mT` is defined once, at ch07:315, with 27 use sites. These are unchanged, and E3's use was already present in r1.

## Research and reasoning

No new mathematics. Each change is checked as follows.

- **F2 consistency.** After E2, the paragraph says three things:
  - eq:Top-FP is not a consequence of eq:T-def, except for Σ = 0 in the second reading with c = 2;
  - it is otherwise a posited form;
  - Σ = 0 is the bulk response eq:Top-improved.

  By r1's R-h derivation (C1: EL_FP at traceless h equals E − m²T; λ = 2/c), λ = 1 exactly when c = 2, so the stated exception is precisely the case R-h covers. Under R-bg (λ = 0) no member of eq:Top-FP follows. The statement is therefore exact. sec:ch7-substitution L229 ("eq:Top-improved is the case λ = 1") remains consistent.
- **F3 consistency.** The first E3 sentence now reads as a convention: "is taken with the sign of the stress that the field equation of the block assigns to its sources, λ = −2/c …, with c as in Section sec:ch7-area". This matches the review's finding that prop:ward and eq:T-def do not supply this sign, and the item-268 Remark ("not supplied by Hypothesis 4"). Naming c by its section removes the clash with the different coefficient c of the next appH paragraph ("A term c ρR[g_ρ]").

  The second sentence (eq:T-def sign ⇒ G_T = −G_A, no positive solution) is unchanged. Its content is C3/C4.

## Claim classification

Unchanged from r1:
- **Established derivations:** C1–C6.
- **Posited:** eq:Top-FP and eq:Top-improved as forms of the response, eq:Top-norm (Hypothesis 6), H6′ of prop:mT-onshell.
- **Convention, now explicitly marked as such in E3:** the source-stress sign behind G_T = G_A.
- **Unresolved:** which reading or sign Assumption EE / prop:ward fixes for T^op; F9; Problem B.

The parity-odd part of the superpotential classification was relied on in r1. The review has since verified it independently (`sigodd.py`: two free constants, each with divergence 1·E). The record notes this, and the manuscript text is unaffected.

## Proposed changes

All three edits are replace-once. Each OLD occurs once in PRE and is byte-identical to r1. The text below is LF; the generator converts it to CRLF. The machine source is `edits_r2.txt` (sha1 b03fd54b…).

### chapters/ch07-massless-tensor.tex (PRE 0f94c11d… / 27976 B)

**E1 (Strategy, PRE L41–43).** Unchanged from r1, byte for byte (see proposal-r1.md, E1).

**E2 (`sec:ch7-stress` body, PRE L146–170).** It replaces PRE L146–170 verbatim (OLD as in r1). The section heading and label (L143–144) are kept, and so is everything from L172 on. Relative to r1 NEW, exactly two spans change, and each is the review's fence, byte for byte:
- "is therefore not a consequence … of a superpotential" (3 lines) becomes fence 1 (4 lines);
- "The case \(\Sigma_{\rho\mu\nu}=0\), which the second reading gives for \(c=2\), is the bulk response" becomes fence 2.

The lines between them are unchanged. Of the displays, eq:Top-FP is byte-identical to PRE except for the removal of the trailing comma after `\Sigma_{\rho\mu\nu}`, and eq:Top-improved is byte-identical.

NEW:
```latex
The operator \(T_{\mu\nu}^{\mathrm{op}}\) in
Proposition~\ref{prop:ward} is defined by the same rule
as~\eqref{eq:T-def}. For the tensor block that rule has two readings.
Applied to the full Fierz--Pauli action treated as a matter action on
the background metric that defines the diamond, with \(T_{\mu\nu}\)
held fixed, it gives a stress quadratic in \(T_{\mu\nu}\), as for the
tensor stress of Chapter~\ref{ch:conservation}; its first-order
variation about \(T_{\mu\nu}=0\) vanishes. Applied to the block through
the metric perturbation \(h_{\mu\nu}=cT_{\mu\nu}\) of
Section~\ref{sec:ch7-area}, it gives \(2/c\) times the Euler--Lagrange
expression of the full Fierz--Pauli action at vanishing trace, the
left-hand side of~\eqref{eq:FP-eom}. The first-order response
\begin{equation}
  \label{eq:Top-FP}
  \delta\langle T_{\mu\nu}^{\mathrm{op}}\rangle
  =\mathcal{E}_{\mu\nu}[T]-m_T^2 T_{\mu\nu}
   +\partial^\rho\Sigma_{\rho\mu\nu}
\end{equation}
is therefore not a consequence of~\eqref{eq:T-def} for the full
theory, except for \(\Sigma_{\rho\mu\nu}=0\) in the second reading
with \(c=2\). It is a posited form: the Euler--Lagrange expression with unit
coefficient, plus the divergence of a superpotential
\(\Sigma_{\rho\mu\nu}\) that is linear in \(\partial T\), antisymmetric
in \((\rho,\mu)\) and has a symmetric divergence. On traceless
\(T_{\mu\nu}\) that divergence is a constant multiple of
\(\mathcal{E}_{\mu\nu}[T]\) (Section~\ref{sec:status-B}). It is not
confined to the edge \(\mathcal{B}\), where \(\xi^\nu\) vanishes; it
changes the coefficient of \(\mathcal{E}_{\mu\nu}[T]\) relative to that
of \(m_T^2T_{\mu\nu}\). The case \(\Sigma_{\rho\mu\nu}=0\) is the bulk response
\begin{equation}
  \label{eq:Top-improved}
  \delta\langle T_{\mu\nu}^{\mathrm{op}}\rangle_{\mathrm{bulk}}
  =\mathcal{E}_{\mu\nu}[T]-m_T^2 T_{\mu\nu}.
\end{equation}
```

The sentences removed from PRE are the same as in r1 (see proposal-r1.md, "Sentences removed, and why").

### chapters/appH-microscopic-proofs.tex (PRE c1a420e0… / 1529435 B)

**E3 (F8; end of the paragraph "Normalisation of the tensor kinetic term against the area coefficient", PRE L4249).** OLD is unchanged from r1:
```latex
it equates the coefficient of the quadratic term of the block with the coefficient of the area term.
```
NEW (the first appended sentence is the review's E3 fence verbatim; the second is unchanged from r1):
```latex
it equates the coefficient of the quadratic term of the block with the coefficient of the area term. Here \(\delta\langle T^{\mathrm{op}}_{\mu\nu}\rangle\) is taken with the sign of the stress that the field equation of the block assigns to its sources, \(\lambda=-2/c\) in the remark that follows Theorem~\ref{thm:mT}, with \(c\) as in Section~\ref{sec:ch7-area}. With the sign of Equation~\eqref{eq:T-def}, applied through \(h_{\mu\nu}=cT_{\mu\nu}\), the response is \(-G^{(1)}_{\mu\nu}[h]/(8\pi G_T)\) and the requirement reads \(G_T=-G_A\), which has no solution with \(G_T\) and \(G_A\) both positive.
```

**Labels referenced** (all verified defined once):
- prop:ward, eq:T-def, ch:conservation, sec:ch7-area, eq:FP-eom, sec:status-B, sec:ch7-stress, thm:mT.

The generator asserts that sec:ch7-area and thm:mT are present in the chapter label set; its positive control is that an absent label is reported absent. No label is created or removed, and the label multiset of each file is unchanged (asserted).

**Stale passages elsewhere:** none. Routed items R1–R3 are below and not in this payload.

### r1 → r2 diff table

| Edit | r1 NEW (B, CRLF) | r2 NEW (B, CRLF) | Change |
|---|---|---|---|
| E1 ch07 | 270 | 270 | none |
| E2 ch07 | 1863 | 1891 (+28) | fence 1 replaces the 3-line "is therefore not a consequence … superpotential" span; fence 2 replaces "The case Σ=0, which the second reading gives for c=2, is the bulk response" (F2) |
| E3 appH | 551 | 606 (+55) | first appended sentence replaced by the review's fence ("is taken with …, with c as in Section~\ref{sec:ch7-area}.") (F3); second sentence identical |
| POST ch07 | 6ee545b2… / 28697 B | df37ddd3e8ac00ebef812486a60dbd63407bda7b / 28725 B | +28 |
| POST appH | d2fbd4d1… / 1529886 B | 79a3a97e6f377cb7890072627b5efd96d2cb9369 / 1529941 B | +55 |

**Byte accounting:**
- ch07: +749 = (270 − 192) + (1891 − 1220) = 78 + 671;
- appH: +506 = 606 − 100.

## Verification scripts

Run everything from the repo root. The r1 files are kept unmodified, and every r2 artefact has a new filename.

1. **`make_payload_r2.py`** (sha1 9ff7df9d…) is the generator; output in `make_payload_r2.out`.
   - Run: `python proposals/272-ch07-Top-FP-full-theory/make_payload_r2.py`
   - Expected output:
     - `review-r1.md sha1 bd26a84e081f7a723ecfcaf95fa736ac11946705`
     - `snippet fidelity: edits_r2 == edits_r1 with E2 fences 1,2 and E3 fence 3 substituted (byte-equal)`. The three fences are extracted by regex from the "## Corrected snippet" section of review-r1.md. The check covers files and OLDs equal to r1, E1 NEW equal to r1, and fence 1 occupying whole lines.
     - `CTRL-FIRED snippet-drift fence 1/2/3`: a one-byte mutation of each fence breaks the equality.
     - `E3 second sentence byte-identical to r1`
     - `PRE chapters/ch07-massless-tensor.tex 0f94c11d25654e6c1f33da7a9be830f8cb9f31bb 27976 B`
     - `PRE chapters/appH-microscopic-proofs.tex c1a420e0758fbd852f11d827b71462e728be3045 1529435 B`
     - `labels present: sec:ch7-area thm:mT …` followed by `CTRL-FIRED label-present`.
     - For each of E1, E2 and E3: `OLD count in PRE: 1`, `payload guards: CLEAN`, all 19 kit controls FIRED, `extra guards: CLEAN`, `CTRL-FIRED html-entity / backslash-survival / label-multiset`, and `NEW count in POST: 1`.
       - The kit controls are bom, bare-lf, bare-cr, control-byte, double-blank, trailing-ws, label, display/inline/brace-balance, long-inline, non-ascii, closure-claim, process-language, cite, escape-tail, inline-split, double-backslash-cmd and orphan-name.
     - `F1: eq:Top-FP display = PRE display minus the trailing comma after \Sigma_{\rho\mu\nu} (-1 B); eq:Top-improved, eq:Top-norm byte-identical`, with these controls FIRED:
       - extra change in eq:Top-FP;
       - comma kept in eq:Top-FP;
       - change in eq:Top-improved;
       - change in eq:Top-norm.
     - r1-only wording absent from POST. The strings are "theory. It is a posited form", "), which the⏎second reading gives for" and "has the sign of the stress that the field equation". Controls: each is present once in the r1 spliced file (3 FIRED). The r2 wording is present exactly once in POST and absent from PRE.
     - `POST chapters/ch07-massless-tensor.tex df37ddd3e8ac00ebef812486a60dbd63407bda7b 28725 B (delta +749)`
     - `POST chapters/appH-microscopic-proofs.tex 79a3a97e6f377cb7890072627b5efd96d2cb9369 1529941 B (delta +506)`
     - CRLF-only, no BOM, labels unchanged; E1, E2 and E3 at PRE lines 41, 146 and 4249.
     - `controls fired: 77`, 77 CTRL-FIRED lines, 0 CTRL-DEAD, `GENERATOR OK`, rc 0.
   - Spliced files: `ch07-massless-tensor-spliced-r2.tex` and `appH-microscopic-proofs-spliced-r2.tex`.
2. **`indep_post_r2.py`** (sha1 be5625e8…) is independent of the kit; output in `indep_post_r2.out`. It recomputes POST two ways.
   - **Path A:** a line-marker parser on edits_r2.txt with an index-slicing splice, plus a reverse application.
   - **Path B:** starts from the r1 spliced files, substitutes the review fences (extracted by a line scan, not a regex) and compares with Path A.
   - Expected output:
     - `INDEP POST chapters/ch07-massless-tensor.tex df37ddd3… 28725 B equal-to-generator=True reverse-to-PRE=True`
     - `INDEP POST chapters/appH-microscopic-proofs.tex 79a3a97e… 1529941 B equal-to-generator=True reverse-to-PRE=True`
     - two `PATH-B POST … equal-to-path-A=True` lines with the same sha1 and sizes.
3. **Kit selftest.** `python scripts/payload_kit.py selftest` gives `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`.
4. **Compile certificate** (`cert_r2.out`).
   - Run: `python scripts/payload_kit.py cert <scratch-outside-repo> chapters/ch07-massless-tensor.tex=proposals/272-ch07-Top-FP-full-theory/ch07-massless-tensor-spliced-r2.tex chapters/appH-microscopic-proofs.tex=proposals/272-ch07-Top-FP-full-theory/appH-microscopic-proofs-spliced-r2.tex --probe "For the tensor block that rule has two readings" --probe "in the second reading" --probe "is taken with the sign of the stress" --probe "which has no solution with"`
   - Result:
     - rc [0,0,0,0];
     - 0 undefined citations, 0 undefined references, 0 multiply defined;
     - bibtex 0 warnings;
     - Overfull hbox: total 0, 0 above 2pt, max 0.000pt;
     - 627 pages, 4434529 B;
     - each of the 4 probes found once;
     - git diff --check rc 0, and the trailing-space control FIRED;
     - scratch trees removed;
     - `CERT PASS`.
5. **`topfp_check.py`** (unchanged, sha1 ce4cc1dc…).
   - Run: `python proposals/272-ch07-Top-FP-full-theory/topfp_check.py <seed>`
   - Expected: 11 PASS, 5 CTRL-FIRED, `ALL PASS`, and C6 value −8πκℓ⁴/15.
   - **C5 invariant (F4):** exactly one free constant times E. The printed name of that constant depends on sympy's set ordering: it was `(s1)` at seed 272 in r1's saved output and at the gatekeeper's seed 9137, and `(-s5)` in r1's pack text. The script asserts the invariant itself, not the string.
6. **`label_index_r2.out`** is the output of `python scripts/label_index.py sec:ch7-area` and `python scripts/label_index.py thm:mT`.

## Decisions Taken

1. **Apply F2 and F3 exactly as the review worded them.** This is a packaging round. The fences are mechanically extracted and asserted byte-equal, so no wording of mine enters the corrected sentences.
2. **F4: no new script.** `topfp_check.py` already tests the invariant (one free constant, and the result is a constant multiple of E). Only the reproduction-pack wording was wrong. Changing a pinned script would add an artefact without adding a check.
3. **The F1 assertion covers eq:Top-norm as well.** eq:Top-norm is outside the edited span, but it is the posited normalisation that the correction must not touch, so its byte-identity is asserted with a control.

## Milestone assessment

M3 (correction of a materially false claim in integrated critical-path text), unchanged from r1. Not a breakthrough.

## Status-label recommendation

The critical-path set from ch17 and appH is A, B, C, D1, E, F, G-derived and N. Problem B is OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL, and I recommend no change. No label is affected.

## Author decision needed

None.

## Remaining open step

None of the following is touched by this package, and all are listed unchanged.

**Routed by review-r1 (not in this payload):**
- **R1.** ch06 prop:ward L447–449 ("T^op is the metric variation of the quadratic action of that block") is ambiguous between R-bg and R-h. It is definition-level, so it goes to fundamentality together with the ledger ## 269 ROUTED (1) state-variation reading and F9.
- **R2.** ch06 bridge L505–507 implicitly assumes λ ≠ 0. This is an optional tidy; the tier is fine.
- **R3.** appH L4468 says "its edge contribution". The substance agrees with E2; an optional wording tidy.

**Still open from earlier items:**
- **F9** (STRUCTURAL: c = 1 in eq:h-is-T versus Repair II's c = 2/v), for fundamentality or the author;
- the **F10** tier audit;
- ledger **## 267 R2–R8**.

**Open for Problem B:** which reading or sign Assumption EE / prop:ward fixes for T^op. With the source sign, eq:Top-norm reduces to c² = 32πG_eff, which is the G_T = G_A programme. The on-shell route (prop:mT-onshell) is insensitive to the reading and remains the most promising route to m_T = 0.

## Special instructions for the gatekeeper

- **Expected scope:** the F2 and F3 fences verbatim, the F1 and F4 record fixes, and a fresh certificate. Nothing else changed in E1, in the OLDs, or in the second E3 sentence; `make_payload_r2.py` asserts each of these.
- **Re-check snippet fidelity independently.** Diff edits_r1.txt against edits_r2.txt. Only the two E2 spans and the first E3 sentence should differ.
- **Integration:** atomic over both files.
  1. Re-verify PRE pins ch07 0f94c11d… / 27976 B and appH c1a420e0… / 1529435 B.
  2. appH is shared with chain 3. If appH has moved, re-check that the E3 OLD count is 1.
  3. Splice both files.
  4. Re-hash against the r2 POSTs: ch07 df37ddd3e8ac00ebef812486a60dbd63407bda7b / 28725 B; appH 79a3a97e6f377cb7890072627b5efd96d2cb9369 / 1529941 B.
  5. Run `scripts/build_check.py`.
  6. Leave every Status, Priority and Completion line untouched.
- **Must not be asserted:** that eq:Top-FP or eq:Top-norm is derived, or that the source-stress sign is supplied by eq:T-def or prop:ward.
