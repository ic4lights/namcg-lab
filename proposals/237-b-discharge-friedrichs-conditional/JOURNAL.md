# Journal — item 237, round 1 (discharge the Friedrichs conditional)

Target edge: `B.nonblock-h2-discharge-friedrichs-conditional` (Problem B, chain-3 head).
K = 1. No prior round / no gatekeeper review to address.

## Goal

Discharge item-236 claim 3 (appH L2294-2295): "the one-loop operator is the Friedrichs
extension of the doubled-coefficient form". If discharged, the item-236 identification
\((\tau,\sigma)=(1,0)\), \(J=\mathbb 1\) loses its extra domain assumption and becomes a
consequence of the standard one-loop definition + a representation theorem. If not
attainable from the core, produce a bounded negative and name the open route.

## Steps taken

1. Re-read the digest (appH pin 931b39b7..., `dirty-chapters: yes`) and the target
   passages in full: Problem B ledger (L2199-2313), item-235 payload (L2236-2287), item-236
   payload (L2288-2307), interface-deformed cone + regular-scalar-domain (L2345-2444, esp.
   L2415), matrix-algebra replica + Dirac-on-replica (L2640-2729), doubling structure +
   reflection (L2960-3079, esp. L3037-3043), ch17 Problem B criterion + order (L118-147,
   L645-684), ledger items 235/236, and the latest SME scout (full).
2. Re-derived the gating from LIVE sources: ch17 L650-676 order (D1->C->F->N->B->G; A and E
   attackable anytime; L674-676 gating: "A derivation of B or F that still invokes
   Assumption ass:dictionary is DERIVED only after Problem A is"); appH Problem B ledger
   L2199-2234. Confirmed B missing-input avenue (2) is attackable as a conditional/partial
   result without claiming closure.
3. Derived the discharge via the first representation theorem for closed semi-bounded forms:
   one-loop operator = Hessian of the quadratic action = form operator of the doubled-
   coefficient form (recorded doubling structure, appH L3037-3043) = Friedrichs extension.
   Form domain \(H^1\) forces \([u]=0\); operator equation forces \([\partial_n u]=0\);
   regular domain = \((\tau,\sigma)=(1,0)\).
4. Built `verify237_r1.py` (45 checks, sections A-G) and saved its output; demonstrated
   teeth by corrupting A2b in a temp copy (exit 1, 44/45), then removed the temp files.
5. Resolved the scout tension: the actual escape from the item-235 obstruction is \(\sigma=0\)
   (not \(\tau\neq1\)); the matrix action's rotation symmetry (appH L3039) points to the
   uniform data, so the uniform-class identification is the right first step.
6. Weighed the finite-\(N\) continuum limit: NOT derived here; it is Problem A territory,
   gated on `ass:dictionary`. The matrix-algebra replica (appH L2665-2705) is consistent
   with but does not establish the discharge (L2682/L2705: "do not show that Tr rho_D^n of
   the matrix state is this replica").
7. Drafted a minimal insert-only conditional paragraph for appH (DRAFT; full payload deferred
   to a later round on gatekeeper ACCEPT). Verified the anchor heading is unique (count 1).
8. Softened two unverified Kato theorem-number citations (web lookup returned no record);
   flagged for gatekeeper confirmation; no `bib-insert-r1.bib` this round.

## Key decisions (recorded in proposal "Decisions Taken")

- Route: first representation theorem (Kato). Rejected: re-deriving the domain analysis from
  scratch; attacking the finite-\(N\) limit directly (Problem A, gated); treating the
  connection-sector domain choice (appH L2415) as primary (that is avenue 2, different sector).
- Scope: scalar + Dirac sectors with the recorded gluings (the item-236 scope), not the
  connection sector.
- Manuscript change: insert-only conditional paragraph, DRAFT this round.
- No bibliography entry this round (theorem named generically, not cited in manuscript text).
- Scout tension resolved in favor of the uniform-class identification.

## Outcome

Claim 3 is **discharged as an independent assumption** within the one-loop / Gaussian scope
and the recorded doubling structure; the identification remains PROGRAMME-CONDITIONAL (the
path-integral premise at appH L2220-2222 is used, not derived; the finite-\(N\) continuum
limit is Problem A). Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. Milestone
assessment: routine (no MILESTONE.md trigger); gatekeeper decides.

## Files in this folder

- `proposal-r1.md` — the package.
- `verify237_r1.py` — 45-check verification (sections A-G), sha1 889d0f55...
- `verify237_r1_output.txt` — saved output, "all 45 checks PASS", exit 0, sha1 dc59cdb8...
- `JOURNAL.md` — this file.

No files outside this proposals/ folder were changed.

---

## Round 2 (r2) — gatekeeper corrections + full payload preparation

Gatekeeper review-r1.md: VERDICT ACCEPT WITH REQUIRED REVISIONS | MILESTONE none | FLAGS none
| PROGRESS first | OPEN 0/1 (0 blocking / 1 major / 2 minor / 1 recommendation).

### What changed and why
- **Finding 1 (major) — false script attribution, option (b).** The r1 proposal twice credited
  verify237_r1.py section D with the sigma=0 branch-equation escape, which the script does not
  perform (section D carries D1/D2a/D2b/D2c only). Corrected the attribution in the proposal
  record: the escape is "established in item-236's review (review-r1, Checks performed), not
  re-run in this script"; the section-D bullet is marked "(item-236; not re-checked here)".
  Option (a) (add a check) rejected: no new code, and the r1 pack stays the verification record.
  The real section-C attribution (J=1 <=> (tau,sigma)=(1,0), L128-129) was left untouched.
- **Finding 2 (minor) — payload wording.** "selected by the matrix action itself" ->
  "selected by the one-loop quadratic form" (keeps the finite-N continuum limit, Problem A,
  clearly out of scope).
- **Finding 3 (minor) — payload scope sentence.** Made the Dirac distinction explicit:
  covered = "the scalar and Dirac sectors' transmission data with the recorded gluings";
  not-treated = "the Dirac half of the locality assumption (the monodromy statement)".
- **Finding 4 (recommendation) — citation.** None asserted; generic naming accepted; no bib file.

### Full payload prepared (deferred from r1 per gatekeeper disposition L62)
- Corrected fence (r1 fence + Findings 2-3; Finding 3b spans an r1 line break, so the body is
  re-wrapped at width 80) -> canonical bytes scratch/payload237_r2_canonical.tex.
- Canonical: 1,579 B, sha1 fd5d827fa3f4be46c3e61ae469a3f724f34d24ca, 7 backslashes, 21 CRLF
  pairs, wrapped closer, ASCII, no BOM.
- payload_kit guards (wrapped-closer GuardConfig, cite_keys=set(), token_counts tau/sigma):
  CLEAN; 24 positive controls all FIRED (incl. escape-tail item-144, inline-split,
  token-count:\tau); escape_survival(r1 fence, payload) = {} (backslash survival).
- Out-of-repo compile certificate (payload_kit.compile_cert, scratch outside repo):
  pdflatex;bibtex;pdflatex;pdflatex rc=[0,0,0,0]; 0 undefined citations/references; 0
  multiply-defined; 0 Overfull hbox >2pt (max 0.000pt); 579 pages; probes "forced by the
  one-loop form" x1 and "selected by the one-loop quadratic form" x1; git diff --check rc=0
  with trailing-space control FIRED. CERT PASS.
- Splice accounting: PRE appH sha1 931b39b7.../1,359,468 B; INS 1,579 B; POST sha1
  87c3c02c7abf7f31ee4487815af11f49de324f1a/1,361,047 B = PRE + INS exactly; independent slice
  == splice_before; anchor L2309 -> L2330; payload POST lines 2309-2329; insert-only, anchor
  preceded by CRLF blank line; item-236 payload + anchor kept verbatim.
- Live anchor re-verified: exactly once (appH L2309). Tree pins matched (no stop-and-report).
- Fence cross-check (scratch/emit237_payload.py): proposal-r2.md fence reproduces the canonical
  payload byte-for-byte. EMIT CROSS-CHECK PASS.

### r1 pack re-run
verify237_r1.py re-run -> "RESULT: all 45 checks PASS.", exit 0, output byte-identical to the
pin (sha1 dc59cdb8..., 4,055 B). No new script code (Finding 1 option (b)).

### Pins (r1 artifacts byte-immutable, untouched)
proposal-r1.md 28,423 B sha1 2edd50892747...; review-r1.md 19,646 B sha1 0ec7fdf4...;
verify237_r1.py 19,051 B sha1 889d0f55...; verify237_r1_output.txt 4,055 B sha1 dc59cdb8...

### Scope / labels
No citation asserted. No status/priority/completion-label change; Problem B stays OPEN /
CRITICAL PATH / PROGRAMME CONDITIONAL verbatim. No closure by scope. build_check.py and
make_digest.py NOT run (orchestrator-exclusive); the out-of-repo compile is the certificate.

### r2 files
proposal-r2.md; JOURNAL.md (this entry); scratch/payload237_r2_canonical.tex;
scratch/build237_payload.py, guard237_r2.py, cert237_r2.py, emit237_payload.py.
