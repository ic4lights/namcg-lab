# FOLDER-DIGEST — 164-a-rank4-noncentral-left-action-locus, round 1

Edge: `A.map.rank4-noncentral-left-action-locus` (Problem A). Headline: the printed
dictionary left action on the noncentral rank-4 background is incompatible at every
point of Omega for every connection with A(x) != 0 (defect cocycle
L_k(Phi1 Phi2) - L_k(Phi1)Phi2 - Phi1 L_k(Phi2) = -Phi1 C_k Phi2, C_k = Theta_{kl}A^l;
exact, unsuppressed HS defect; rank-2 contrast shows rank drives the locus). Stated
without adopting either reading; O1 untouched; Problem A stays OPEN; nothing closed.

Read order for the gatekeeper: proposal-r1.md (all findings, landing contract, repro
pack) -> verify_164_r1.out -> gen_r1.out -> locus_164_r1.out -> cert_r1.out ->
pins164_r1.py output (re-run pins164_r1.py).

State: PRE = live appH 610b8f2531 / 1,028,906 B. Payload 4,422 B
(a98cf00540) inserted at offset 78914 / line 638 before the "Missing step."
paragraph of sec:status-A; POST = c43583c5243602236c80800b0b2267ba0fcdbd4f /
1,033,328 B; CERT PASS (491 pp, 0 overfull >2pt, 0 undefined/multiply). Invariants
12/11/11/59 preserved (V11). Closer "close nothing in Problem~A." 0 -> 1.

File roles:
- proposal-r1.md          the proposal (LF)
- TARGET.md               edge naming, verbatim edge question, constraints
- payload_src_r1.tex      LF source of record for the payload (first line @@BLOCK-A@@)
- insert-r1.tex           canonical insert artifact (CRLF, header line)
- appH-spliced-r1.tex     canonical spliced file (byte-certified)
- make_payload_r1.py      generator + guards (GEN PASS)
- locus_164_r1.py         sympy derivation checks C1-C10 (LOCUS PASS 30/0, 8 fired)
- verify_164_r1.py        independent artifact verification (VERIFY PASS 35/0, 15 fired)
- pins164_r1.py           pins table + landing contract (PINS PASS)
- gen_r1.out / *_164_r1.out / cert_r1.out   captured outputs
- _fix_r1.py, _fix2_r1.py, _fix3_r1.py, _findlong_r1.py
                          one-shot patch helpers (audit trail; effects contained in
                          the pinned hashes; _fix2 shortened two >53 B inline bodies)

No files outside this folder were changed. No citations added. No labels changed.
No sigma consumption (voided item 162 class not touched). Spacetime emergent.
