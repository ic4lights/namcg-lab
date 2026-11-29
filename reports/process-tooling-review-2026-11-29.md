# Process/tooling review - 2026-11-29 (external review of the agent setup)

Scope: evaluates six candidate improvements against `CLAUDE.md`, `MILESTONE.md`, `.claude/commands/run-cycle.md`
and the eight agent definitions. Process tooling only: no manuscript text, no status/priority/completion label,
no core assumption, scope or completion criterion is touched. Sources: digest not used (no manuscript claims made);
targeted reads of the files named. Branch `local/gpu`, tree clean at start.

**Filing note.** This is filed under `reports/`, not `proposals/NNN-*`: run-cycle step 0.3 resumes any proposal
folder without an integration, so a process package there would be picked up as an unmerged manuscript proposal.
It is also not a `STRUCTURAL` package in the `CLAUDE.md` sense (that term means a change to the NAMCG core and
triggers a gatekeeper full scan of `chapters/`); the gatekeeper reviews mathematics, and a chapter scan would
check nothing here. The decisions below are the author's.

## Decisions

| # | Candidate | Decision | Reason |
|---|-----------|----------|--------|
| 6 | Systematic verification support | **(a) implemented**: `scripts/payload_kit.py` | Highest measured cost. Items 135-139 carry 1,377 lines of hand-written `make_*`/`cert_*` plumbing; recurring failures were in exactly this layer (vacuous join regex 117, POST accounting, missing compile cert 108, trailing space 137 r1 F1, which cost a round). Moving plumbing to one tested kit frees researcher context for the derivation and removes a class of AWRR rounds. |
| 3 | Knowledge layer | **(a) implemented, narrow**: `scripts/label_index.py` | Deterministic definition -> reference-site index (598 labels; e.g. `ass:EE` 28 sites with enclosing headings). Serves the read-every-label-you-use rule, rule 3(c) dependency checks and the fundamentality core register. Embeddings / knowledge graph **rejected**: not auditable, duplicates vector-miner, and a second state store would drift from the ledger. |
| 1 | Numerics/falsification agent | **(c) rejected** | SPARC/Gaia work is phenomenological input; rule 3 says fits close nothing, and no current critical-path missing step (A, B, C, D1, E, F, G-derived, N) is waiting for a data fit. The numerics that matter (heat-kernel coefficients, Hessians, spectra) already run inside researcher reproduction packs, gatekeeper off-default runs and adversary mode B. A new role would add a dispatch with no derivation output. Its useful part is covered by #6. |
| 2 | MCP literature servers | **(c) rejected as MCP; (b) small alternative below** | sme/vector-miner already query arXiv, INSPIRE, Semantic Scholar, OpenAlex and Crossref via stdlib/WebFetch. Third-party MCP servers bring supply-chain and maintenance cost for little gain. The real gap is mechanical **bib-entry verification** at gatekeeper/integrator time (item 140 citation package, repeated "not independently verified"). Proposed: `scripts/citecheck.py` (DOI -> Crossref, eprint -> arXiv API; compares title/authors/year to the BibTeX entry). Not written yet: it makes outbound calls, so it needs your OK. |
| 4 | Cross-model verification | **(b) author decision, narrow form only** | Sending unpublished manuscript text to an external provider is an outward disclosure that only you can authorise; not proposed. Within Claude: a **blind second gatekeeper pass** only on `ACCEPT` verdicts carrying `BREAKTHROUGH`, `LABEL-CHANGE-PROPOSED` or an M1 code. It gets the proposal but not the first review, is advisory, and on disagreement the item stops for the author. M1 is rare, so the cost is small; the protection matters most where a false ACCEPT would cost the most. |
| 5 | Process metrics | **(c) rejected as standing report** | Rule 8: it does not advance a target, and acceptance-rate metrics invite optimising for easy ACCEPTs, which runs against the derivation-first directive. One-off figure for context: 128 ACCEPT / 123 AWRR verdict lines across proposal reviews. If wanted, a one-off classification of AWRR blocking findings (hygiene vs mathematics) would measure #6's effect after ~5 items. |

## Implemented (uncommitted, author to commit)

### `scripts/payload_kit.py`
- Guards: BOM, non-ASCII, bare LF/CR, control bytes, start/closer/closer-count, double blank, trailing whitespace,
  process language, **closure claim** (ported from the unwired `guard.py` regex, broadened to any problem id incl.
  `D1`/`G-derived`), unknown `\ref`/`\cite`, display/inline/brace balance, new `\label`, over-long inline math.
- Every guard has an injected positive control. `check_payload` raises if any control is DEAD.
- `splice_before` (anchor exactly once, blank-line join, POST recomputed by slicing, byte accounting),
  `replace_once` (correction packages), `append_bib`, `check_bib_entry` (with controls), `splice_report`.
- `compile_cert`: out-of-repo copy; pdflatex/bibtex/pdflatex/pdflatex; undefined/multiply-defined scan;
  Overfull > 2pt; PDF probes; throwaway-repo `git diff --check` with a trailing-space control that must fire.
- Verification evidence:
  - `python scripts/payload_kit.py selftest` -> `SELFTEST PASS (19 positive controls fired; ...)`.
  - Byte regression against item 139 r2 (pending review; folder only read): the kit reproduced `insert-r2.tex`,
    `appH-spliced-139-r2.tex` (POST sha1 `9b974031...`, 931603 B) and `namcg-spliced-139-r2.bib` byte for byte.
  - `python scripts/payload_kit.py cert <scratchpad> chapters/appH-microscopic-proofs.tex=...139-r2.tex
    bib/namcg.bib=...139-r2.bib` -> rc `[0,0,0,0]`, 0 undefined/multiply defined, 1 box 1.215pt, 462 pp,
    3380703 B, diff-check clean, control FIRED, `CERT PASS`. This matches `cert-139-r2.txt`.
- Limits: hygiene checks and certificates are checks, not proofs. The kit does not judge mathematics or check
  parameter coverage of claims; that stays with the researcher's reproduction pack and the gatekeeper's
  off-default runs.

### `scripts/label_index.py`
- `python scripts/label_index.py` writes `scratch/label-index.md` (content-hash stamped). `... <label>` prints the
  definition and reference sites; `--prefix ass:` and `--unused` are also available. Read-only on `chapters/`.
  Index entries tell you where to read; they are not evidence.

## Proposed edits to protected files (author applies or approves; agents may not edit these)

1. `.claude/agents/researcher.md` section 3, after "...before re-deriving.":
   > For manuscript payloads, build the insert, splice and compile certificate with `scripts/payload_kit.py`
   > (`check_payload`, `splice_before`/`replace_once`, `compile_cert`) unless the package needs a guard the kit
   > lacks; then extend the per-proposal script and give the new guard its own positive control. Paste the kit's
   > CTRL/PRE/INS/POST/CERT lines into the reproduction pack. Use `python scripts/label_index.py <label>` to find
   > every use site of a definition or assumption you rely on; read those passages in full.
2. `.claude/agents/gatekeeper.md` step 3: "Re-run the kit lines (`payload_kit.py selftest`, the proposal's
   generator, `payload_kit.py cert`) and compare SHA-1/byte counts; any DEAD control or CERT FAIL is blocking."
3. `.claude/commands/run-cycle.md` step (c), optional (#4): "If an `ACCEPT` carries `BREAKTHROUGH`,
   `LABEL-CHANGE-PROPOSED` or M1, task a second, fresh `gatekeeper` with the proposal path only (not the first
   review). Save it as `review-rK-blind.md`. It is advisory; on any blocking disagreement, do not integrate and stop
   for the author."
4. `CLAUDE.md` "Build and verification": add one line naming `scripts/payload_kit.py selftest` and
   `scripts/label_index.py`.

## Discrepancies found (report only; nothing changed)

- **Guard hook is not wired.** `CLAUDE.md` and the external review both list "guard hook" as a safeguard, but no
  settings file references `.claude/hooks/guard.py`; the `hooks` block was removed from `.claude/settings.json`
  in commit b57085c (2026-10-14). Re-wiring it unchanged would block every integration: it allows `chapters/`
  edits only on `auto/*` branches, which conflicts with the 2026-11-05 current-branch directive (`local/gpu`).
  Today the only enforcement is the permission list, and `Bash(python:*)` allows arbitrary writes. Options: keep
  it as is, or re-wire it with the branch check changed to "not main/master".
- **Model allocation vs memory.** Memory records an author-approved allocation of fable for
  researcher/gatekeeper/fundamentality and opus for the orchestrator. The files say `opus` for those three and
  `model: sonnet` in `run-cycle.md`. One of the two is stale.
- **Concurrency.** `.claude/settings.local.json` sets `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS=2`, which silently caps
  the 2026-11-14 unlimited fan-out directive at two. This may be intentional for cost.

## Outcome 2026-11-29 (author: "proceed")

- Applied (uncommitted): researcher.md section 3 shared-tooling paragraph; gatekeeper.md steps 3 and 8 (kit
  re-run, citecheck); run-cycle.md step c' (blind second gatekeeper on BREAKTHROUGH / LABEL-CHANGE-PROPOSED / M1
  ACCEPTs); CLAUDE.md Build-and-verification bullet. All CRLF-preserving insertions at anchors that occur exactly once; no other bytes changed.
- `scripts/citecheck.py` built: selftest PASS; live checks `GomisMehen2000`, `Witten2021ComplexMetrics`,
  `Steinacker2019NoGhost`, `Solodukhin2011`, `EynardOrantin2009`, `BenArous1989` VERIFIED.
  **Candidate bib error for the citation package:** `HanadaKawaiKimura2006` has `year = {2006}`; Crossref gives
  2005 for doi 10.1143/PTP.114.1295 (Prog. Theor. Phys. 114). Not edited: route it through the pipeline.
- Guard hook re-wired (`.claude/settings.json` PreToolUse on Write|Edit|MultiEdit|NotebookEdit|Bash). The author's
  in-progress edit (`startswith("main")`) would have allowed chapters/bib edits and git add/commit ONLY on main;
  that copy is kept in the session scratchpad (sha1 cf5913d5...). The replacement guard (sha1 cbdaf8dc...):
  - denies on main/master/detached HEAD;
  - fails closed on unreadable input; decodes stdin as UTF-8;
  - puts bib/ with chapters/ behind the allow_chapters flag (the integrator's approved bib edits were blocked);
  - fixes the stale status token `PROGRAMME-CONDITIONAL` (0 occurrences) to `PROGRAMME CONDITIONAL` and compares
    with whitespace normalised;
  - flags net-new closure claims for any problem id;
  - denies restoring chapters from git, checkout/switch, reset and stash.
  - allows the session scratchpad and ~/.claude/projects outside the repo.
  Battery: 39/39 cases pass; live test blocked a root-level write and allowed scratch/.
- Known limits: (1) the guard inspects tool calls, not what a `python` script does, so `Bash(python:*)` can still
  write protected paths; closing that needs sandboxing, not a regex. (2) Bash patterns match the whole command
  text, so a heredoc that merely mentions a forbidden git command is blocked (seen once; use Write/Edit for prose).
- Model allocation resolved (author, 2026-11-29): the files are current, with opus for
  researcher/gatekeeper/fundamentality; fable was dropped as too expensive. The memory note was stale and has been
  updated. No file change.
