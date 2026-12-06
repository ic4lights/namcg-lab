# JOURNAL 173 (researcher r1)
- PRE re-hash OK: appH sha1 6b78f57bfe32fe5059dffa0a689a5ef3e09396b1, 1071999 B. DIGEST CURRENT.
- Read: ledger A (L12-20), D_k def (L210-219), items 170/171/172 paragraphs (L844-1030), Missing step L1032-1039,
  ch17 L377-392 + L671-676, frontier chain-4 lead, review-170-r3, review-172-r2, review-169-r3 (C9), SME scout 20261205-1701.
- Target decision: MAIN (higher-order D-transcription). Key finding: complex fields D_w=D_0+iD_1=2l z d_z,
  D_z=D_2+iD_3=-2l z d_w; Wirtinger chart fields d_pbar=-D_z/(2l), d_zeta=-(D_w-(w/z)D_z)/(2z);
  all-order closed form via Euler falling factorial: d_zeta^m d_pbar^m' = (-l/z)^m sum_q C(m,q)(w/z)^q
  prod_{i=q}^{m-1}(D_w/(2l)-i) (-D_z/(2l))^{q+m'}. C9 bundled as n=2 corollary (chain rule, N constant).
- derive173.py written (T0-T5); quick order-2 run all expected. Full runs (ell=3/7 order 5; ell=5/2 order 4) in background -> derive173.out, derive173-ell5over2.out.
- num173.py (N1 kernel, N2 Gaussian Wirtinger truncation bound, N3 window HS bound) running -> num173.out.
- frozen173.py: ALL EXPECTED (frozen fields, powers form, B*_n, Wirtinger scaling) -> frozen173.out.
- Notation: Wirtinger fields named \mathsf Z, \mathsf P (since 170 uses \partial_\zeta^{\beta_\zeta} as real multi-index); sum index j, product index \iota; D_w, D_z new (0 hits in sec:status-A).
- make173.py run OK -> make173.out: PRE 6b78f57b.. 1071999 B; INS 5fcf721a64886b46dbec6e0cee4b996aa0991e3c 7806 B; POST 3ce300ac5a37ec114c2254c3fd0c2a7dc9a83855 1079805 B. src sha1 8e6c9250f87feabc989eb3f5df28a143756f3459.
- cert running in background -> cert173-r1.out. Pending: derive173.out (two ell), num173.out, proposal-r1.md.
- cert v1 FAILED on one Overfull 39.7pt (HS bound display); split into aligned. Regenerated: src 1e9df434..., INS c1c868f004bdfc7049f1adb4c85a42111069fa1e 7850 B, POST c730db848a05c2e0c2f3b991b538a7fbd83e5400 1079849 B. cert v2 running.
- derive173-ell5over2.out (order<=4): ALL EXPECTED. TARGET.md written.
- HS-bound display restructured with K_j(h); final src 043888c7..., INS 589af7624564d4c9081b7c00446e7009409005b1 7845 B, POST a2e063d79ea34959956f9b1b1ea5b63cfaa43d8c 1079844 B. CERT PASS (0 overfull, 0 undefined) -> cert173-r1.out.
- NOTE: bash heredocs here collapse '\' to '\' -> use Write-tool helper scripts for backslash edits.
- num173 restructured into parts (N1 OK 2.4 s); derive173 ell=3/7 order 5 timed out (580 s) -> rerun at order 4.
- FINAL r1: derive173.out (3/7, order 4) ALL EXPECTED; derive173-ell5over2.out ALL EXPECTED; hiorder173.out PASS (72 pairs, m+m'<=7) + CTRL FIRED;
  frozen173.out ALL EXPECTED; num173.out ALL EXPECTED (N2 max ratio 0.2525, 23 no-2^N violations; N3 5 sets); cert PASS.
- proposal-r1.md written. appH untouched (sha1 6b78f57b...). Scratch cert trees removed.

# r2 (researcher, 2026-12-06)
- Read review-r1.md in full (ACCEPT WITH REQUIRED REVISIONS; 6 findings). PRE re-hash OK: 6b78f57bfe32fe5059dffa0a689a5ef3e09396b1, 1071999 B (start, after cert, and on resume).
- r1 files untouched: payload_src_r1.tex 043888c7..., make173.py da0dba74..., derive173.py cd5362c3....
- edit173_r2.py: H1 (F1 Corrected snippet verbatim), H2 (F2 W_{s',t'} of item 172 + general widths), H3 (F3 Euler fields), H4 (F4 k->q); each OLD exactly once, stale controls fired x4 -> payload_src_r2.tex 96eb221e0b318f014d547e0d4b0037cd4c0d7804, 7968 B.
- q scan: 0 hits in items 170-172 (L844-1031); other sec:status-A uses L142, L164-170 (Weyl-pair q), L250-582; payload q confined to the truncation display (7 hits).
- derive173_r2.py = copy of derive173.py + docstring edit (8c2515e9...) + patch_derive173_r2.py (T3f 1.1*Thinv, T3g index-swap controls) -> 6add731c0cc692c5e31410de7e7eaa2ceb3a7600. Runs: 3/7 order 3 (111 s) and 9/4 order 2: ALL EXPECTED; T3f/T3g FAIL as required at n=1,2,3 (deg 2,4,6).
- NOTE: the Edit tool is unavailable in this session; all edits were made with byte-wise Python scripts.
- make173_r2.py (a1105ab4...): all guards CLEAN, every CTRL fired, snippet-verbatim check OK. INS 9fdf65b3502854536c74d4767dffb47ac259d949 8032 B CRLF=64; POST c5f79e808752add37ca0835057272d95c3ca357d 1080031 B; same two-line anchor (PRE L1032).
- payload_kit selftest PASS (23). cert173-r2.out: rc [0,0,0,0], 0 undefined/multiply defined, Overfull 0 (max 0.000pt), 505 pages, diff --check clean + control FIRED, CERT PASS; scratch removed.
- proposal-r2.md written (Changes from r1, Finding 6 corrected: product-level star-product error control, not the ch17 dictionary-map "error at each order in Theta", which L218 records as zero). Resumed after usage-limit reset: verified all artifacts, appended this entry.
