# Protocol 3(a) full scan, ordinal 133 (item 209): split-pass union record (orchestrator)

The full scan is the UNION of three gatekeeper passes plus the main-review reads; no single pass is a full scan.
- Pass A: every chapters/*.tex except appH, 29/29 files FULL -> scan-passA-r1.md (journal scratch/gk209-scan/passA-journal.md)
- Pass B1: appH L1-3200 FULL -> scan-passB1-r1.md (journal scratch/gk209-scan/passB1-journal.md)
- Pass B2: appH L3201-6374 FULL -> scan-passB2-r1.md (journal scratch/gk209-scan/passB2-journal.md)
- appH pin during all passes: sha1 5beb9bdcf2bf702770f1c8e5c2b6580f761b236e; payload pin f4fb617dc5e65b449b030a3f30023ff9e5bf3a9f.
- Orchestrator audit of B1/B2 transcripts: Read calls cover L1-3200 and L3201-6374 contiguously; every
  read result is at least the byte size of its line range (no truncated reads).
Result: contradictions none; prior-claim candidates none (all three passes). The provisional ACCEPT of
review-r1-main.md (copied verbatim to review-r1.md) therefore stands as the final verdict:
ACCEPT | none | none | first.
Pre-existing minor notes (not blocking, outside the payload) are listed in the pass files.
