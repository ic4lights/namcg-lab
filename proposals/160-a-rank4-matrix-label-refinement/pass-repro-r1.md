# Item 160 r1 — gatekeeper REPRO+CERT pass (verbatim)

Orchestrator note: transcribed verbatim from the repro+cert pass (agent ac1fa1e8b22c5858f, 2026-12-02), transport `&gt;`/`&lt;`/`&amp;` escapes un-escaped. Evidence pass: no verdict line; no mathematics adjudication (math pass findings untouched by design). Gatekeeper journal: `scratch/gk160-repro/`. Routed next: composite verdict pass.

---

All jobs finished and relied on. No `VERDICT:` line per tasking.

## REPRO-FACTS ledger — proposal 160 r1, repro+cert pass (2026-12-02)

**Integrity/cert severity only; no math adjudication.** Zero integrity-severity findings: every shipped artifact reproduces byte-for-byte. One factual note on the orchestrator prompt itself (R5-fact).

### Task 1 — Pin cross-check (all `sha1sum`, rc=0)
- Live `chapters/appH-microscopic-proofs.tex` = `aa23b6e2ae7e7cbcd378a8f6d66f2cd9f709e602` / 1,014,774 B ✓. All 10 folder pins + `proposal-r1.md` `d80146f6…`/29,348 + `TARGET.md` `d3f4f14d…`/403 match disk exactly (payload `acf7d363`/3,442; insert `c8cc0a48`/3,499; spliced `6fe8440a`/1,018,273; verify `3e0cb5be`/10,601 + `.out` `2fc94b0c`/475; make `b6c0fbce`/1,393 + `.out` `856c4090`/888; patch `786159b1`/1,287; cert `893eccba`/695).
- Splice identity recomputed independently: `PRE[:72446]+insert+PRE[72446:] == spliced` **True**; 1,014,774+3,499=1,018,273 ✓. Two-line anchor count = 1 (one-line `\paragraph{Missing step.}` count = 9 — uniqueness claim true; one-line greps genuinely miss it). Anchor at 0-based 72,446 = PRE line 542; POST anchor line 598; payload POST lines 542–597 (56 CRLFs) — all recorded values confirmed.
- **Join:** `insert == payload.replace(LF→CRLF) + CRLF` = `pk.to_crlf_payload(payload)` exactly. `payload_src_r1.tex` is LF-only (0 CR, 55 LF); insert CRLF (56/56). Closer token: in insert it spans CRLF (`do not\r\nclose Problem~A.`), in payload LF (`do not\nclose`); kit closer `b'close Problem~A.'+CRLF+CRLF` + closer-count=1 verified via guards.
- **Byte "72,457" is in NO artifact** (grep rc=1). The proposal records 72,446 (correct, 0-based). 72,457 (1-based) is the `{` of `\paragraph{`. This figure came from the task prompt, not from the proposal — no proposal defect.

### Task 2 — Reproduction (journal copies in `scratch/gk160-repro/`; shipped files never run-in-place)
- `python -I verify_160_r1.py` (journal copy `3e0cb5be`): **rc=0**, stdout 475 B sha1 `2fc94b0c…` **BYTE-EQUAL shipped `.out`**: `PASS 133 FAIL 0`, `FIRED(20)` identical list, `MUT.minimum PASS need>= 20`.
- `python -I proposals/…/make_payload_r1.py` from mirror root (PRE copy `aa23b6e2`): rc=0; `payload guards: CLEAN`, **22/22 CTRL-FIRED (no DEAD)**, `escape_survival: CLEAN`; regenerated `insert-r1.tex` = `c8cc0a48`, `appH-spliced-r1.tex` = `6fe8440a` — both **byte-identical to shipped** (`cmp`); stdout byte-equal shipped `.out` (`MAKE_OUT_BYTE_EQUAL`).
- `python -I …/patch160_r1.py` re-run (mirror copy): **aborts `AssertionError: ('old count', 0)`, rc=1, no writes** (payload copy and shipped file both still `acf7d363`); assert precedes the write. One-shot semantics hold.
- `python -I scripts/payload_kit.py selftest`: **SELFTEST PASS (23 positive controls fired)**, rc=0.

### Task 3 — Mechanical read of `verify_160_r1.py` (no adjudication; composite verdict pass rules, incl. math-pass MAJOR finding 2)
- **S1.qbar** (lines 44–52): with slot polynomial `qform = K·W^m·e^{2nt}`, `W='zlab'`, it checks `qform.subs(W, c/2−iσ) == qd` and `qform.subs(W, −iσ) == q0d`, where `qd`/`q0d` are the recorded `q̄_c`/`q̄` **rebuilt from the same expression**. That is pair/substitution self-consistency (both sides algebraically identical by construction), not an extraction from an operator. The "wrong slot" control is `qw = K·(−c/2−iσ)^m·e^{2nt}` (n=2, m=3; fires at c=0.7, σ=1.3): the slot with the c-shift sign flipped — i.e., per the math pass's own terminology, the honest-adjoint slot — while the recorded slot is the unmutated one.
- **Adjoint-operator derivation: none present.** `S1.conj` verifies the operator conjugation `e^{cτ/2}∘(E+λ)BⁿDᵐ∘e^{−cτ/2} = (E+λ−c/2)Bⁿ(D−c/2)ᵐ` (symbolic); `S5.eigen` checks `(D−c/2)` on `e^{iσ τ}` = `−(c/2−iσ)`; `S2.ode0/odec` check `(q̄,ψ)` pair self-consistency against the ODE. No check applies the fibre/adjoint operator to the character `e^{iσ τ}Φ` and reads off the scalar slot. (This matches, as reproduction context, the premise of the math pass's finding 5; whose correctness is not mine to rule.)
- **Mutations:** `S2.mut-drift` flips the drift to `λ+c/2−iσ` keeping the correct `q̄_c`; `S2.mut-slotmix` swaps the slot to `−c/2−iσ` keeping drift `λ−c/2−iσ`. Both expect nonzero residual (they fire for all 4 (n,m) pairs, m∈{1,3}). Whether they "kill the right claims" is exactly the disputed slot-attribution question — deferred.
- **Parameter coverage:** `m` never 0 anywhere (S1.conj m∈{1,3}, n∈{1,2,3}; S1.qbar (n,m)=(2,3); S2.ode0/odec (1,1),(1,3),(2,3),(3,1) — (2,1) only in S1; S4.pole (1,1),(2,1),(3,2),(4,1),(5,1); refl m=1..4; Re n=2 s=±1 m=1..6; count/loc/no0 m=1..8). **c=0 tested only as S2.ode0** (the recorded pair); deformed-c checks symbolic in S1/S2 (hold ∀c), numeric only c=±0.7 (S4/S4b, c/2=0.35 in S2.quad via p=λ−0.35−1) and c=0.8/0.4 (S0/S3 grids); m=0, n=0, even-m≥2 vs odd-m split numerics not swept in verify (S4.Re m up to 6 includes even). S5b: fixed N=16 model.
- **slot160e.py** (math pass script; run from journal copy `016b4243…`): **reproduces the reported output exactly, rc=0**: `S-B … True` (flat slot (−iσ−c/2)^m), `S-B2 … True` (weighted (−iσ−c)^m), `S-C … True` (unitary conjugacy), both CONTROL lines `True` (recorded slot `(c/2−iσ)^m` "never matches"; c=0 slot never matches deformed). Reproduction only; interpretation of what "never matches" scopes over is for the verdict pass.

### Task 4 — Fresh certificate (`scratch/gk160-repro/cert_mine.out`, kept)
Command (from repo root): `python -I scripts/payload_kit.py cert "C:/Users/redgi/AppData/Local/Temp/gk160cert-mine" "chapters/appH-microscopic-proofs.tex=proposals/160-a-rank4-matrix-label-refinement/appH-spliced-r1.tex" --probe "Complexified label structure"` → rc=0:
```
6fe8440afef280b29940eaca3f0e4aed8cad502e chapters/appH-microscopic-proofs.tex (1018273 B)
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
bibtex Warning--: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
Output written: 487 pages, 3535415 bytes
probe 'Complexified label structure': 1
throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines
control (trailing space injected): git diff --check rc=2 -> FIRED
scratch trees removed: True
CERT PASS
```
Slot hash `6fe8440a`/1,018,273 confirmed on the line cert itself echoes; scratch dir was fresh under %TEMP% (out-of-repo), removed after. `cert_mine.out` **BYTE-EQUAL shipped `cert_r1.out`**. **Page count: my fresh run = 487 pp, matching the claimed 487** for +3,499 B over the ordinal-84 baseline (485 pp). Recorded as a fact to be explained (float/paragraph flow across the 56 inserted lines; +2 pages is not implausible but is unexplained by page-arithmetic alone); not deeply investigated per tasking.

### Task 5 — Record notes
- `proposal-r1.md` EOL: **mixed** — LF body + 31 CRLF lines (exactly the pin-table/folder-digest block, md lines 468–498). 158/159 records were LF; convention note only, non-gating (md files are not manuscript text).
- Self-pins: 2 mentions of `proposal-r1.md` (md L469 "self-pin omitted", L485 "excluded as self"); **neither asserts its own hash or size** — consistent.
- Pin table + folder digest: **all 20 recorded hash/size values match disk**; folder digest lists exactly the 10 shipped files (proposal excluded as self; `pass-math-r1.md` postdates it — expected, math-pass artifact). **No stale folder-digest entry** (contrast 159 r2 R2-F1: none here).
- Fenced payload block (md lines 296–350): **byte-identical (LF-normalized) to `payload_src_r1.tex`** (3,442 B) — claim holds; first extraction attempt false-mismatched on my own fence-terminator handling, not a proposal defect.
- Hygiene recount (my `hyg160_mine.py`): insert-r1 and payload_src both `bodies=65 longest=53 over53=0 badlines=0`, **backslash count 271** in both (escape survival); longest inline `[G_{n,j,\lambda},\mathrm e^{\mathrm i\alpha\hat\tau}]` = 53 B — matches patch's recorded PASS line and the 53-byte directive.
- Shipped files and working tree re-hashed after all runs: unchanged (`acf7d363`, `c8cc0a48`, `6fe8440a`, `aa23b6e2`); `git status` identical to session start.

### Findings (REPRO-FACTS severity; integrity only)
- **None blocking, none major.** All repro/cert artifacts reproduce exactly.
- R5-fact (informational, prompt-side): "sequence byte 72,457" from the task prompt matches no artifact; proposal's 72,446 is correct. No action for the researcher.

### Source reading
digest + targeted reads. Read in full: `proposal-r1.md`, `TARGET.md`, `pass-math-r1.md` (for repro-scope context only), `verify_160_r1.py`, `make_payload_r1.py`, `patch160_r1.py`, `scripts/payload_kit.py`, `scratch/gk160-math/slot160e.py`, plus byte-level inspection of `payload_src_r1.tex`, `insert-r1.tex`, `appH-spliced-r1.tex`, live PRE (anchor region + line 542), all four `.out` files. Live appH anchor passages were byte-verified; no chapter was scanned beyond the anchor neighborhood (cert compiled the full manuscript).

### Not verified (deliberately)
Mathematical correctness of any claim (math pass findings 1–5, incl. MAJOR-2 slot attribution — untouched); literature (none cited); math validity of the m=0/c=0 scope; the 485→487 page mechanism; the L485 adjoint inputs the math pass accepted as recorded; git-history provenance of the live PRE; ordinal-84 baseline cert re-run. Background job status: the only backgrounded job (cert) **completed and is relied on**; nothing outstanding.

Journal and cert kept: `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk160-repro\journal.md`, `…\cert_mine.out`, plus `verify_mine.out`, `make_mine.out`, `slot160e_mine.out`, `hyg160_mine.py`, `mirror160/`.
