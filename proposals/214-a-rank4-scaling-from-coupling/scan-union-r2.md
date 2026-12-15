# Protocol 3(a) full scan, ordinal 138 (item 214, r2 payload): split-pass union record (orchestrator)

The full scan is the UNION of three gatekeeper passes plus the main-review reads; no single pass is a full scan.
- Pass A: every chapters/*.tex except appH, 29/29 files FULL -> scan-passA-r2.md (journal scratch/gk214-scan/passA-journal.md)
- Pass B1: appH L1-3300 FULL -> scan-passB1-r2.md (journal scratch/gk214-scan/passB1-journal.md)
- Pass B2: appH L3301-6582 FULL -> scan-passB2-r2.md (journal scratch/gk214-scan/passB2-journal.md)
- appH pin during all passes: sha1 d10cee0251cc955ae38193bc305f00ff68dfe036; payload pin (r2) f656799896cf04b7b865c73282c62ad466c5e3bd.
- Orchestrator audit of B1/B2 transcripts: every appH line L1-6582 is covered by a Read result at least the
  byte size of its range (one oversized B2 read returned an error and was re-read in smaller batches).
Result: contradictions none; prior-claim candidates none (all three passes). The provisional ACCEPT of
review-r2-main.md (copied verbatim to review-r2.md) stands as the final verdict: ACCEPT | none | none | improving.
Pre-existing minor notes (g_YM symbol overload ch03 L810 / ch10 L226; plain U_0 vs calligraphic U_0;
hard-coded chapter numbers; \ref vs \eqref; blank-line spacing) are in the pass files; none blocks.
