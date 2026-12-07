# JOURNAL 181-appF-Tent-sign-and-followups

## r1 (2026-12-06, researcher)

1. **Sources read.** review-180-r2 (Findings 3-5, Corrected snippet) and scratch/gk180/scan-T5.md.
2. **N1.**
   - Read appF (whole file), ch11 `eq:Tent-var`, `thm:conservation` and `eq:four-force`, ch06 `def:Uent`, ch02
     `eq:T-def`, and ch13 `ass:track`.
   - Verdict: a real sign error. `int dt` is density bookkeeping only.
   - `check_n1_sign.py`: TEST1/2/3 PASS.
3. **Other items.**
   - C1 and C2 verified against `thm:conservation`.
   - N9: the McGaugh2016 key exists. citecheck returns NO-IDENTIFIER on the repository entry and VERIFIED (doi)
     on a scratch copy with DOI 10.1103/PhysRevLett.117.201101.
   - N5: "ultraviolet note" is unidentifiable (2 occurrences, no bib entry), so both sites were reworded.
   - N3 was included (trivial). N4 and N7 were left out.
4. **PRE pins taken.**
   - appF ccbc82a1 / 3333 and ch04 c17edefd / 19956 (item 178, uncommitted).
   - ch06 693d82a1 / 20182, ch02 b009e50e / 23627 and appC 0a88b1f1 / 7901 (item 180).
   - ch16 81b2f23e / 16832 and appD 56f36208 / 4630 (= HEAD).
5. **`edit181_r1.py`.** 7 replace-once edits and 9 stale controls, which fired on PRE and are absent in POST.
   Spliced files were written.
6. **`make181.py`.** Its first run failed because a heredoc ate the backslashes in section 3. It was repaired by
   `fix_make181.py`, a Write-tool raw-string helper. Result: 141 CTRL-FIRED, 0 DEAD, MAKE181 OK.
7. **Certificate.** CERT PASS: 513 pages, 0 undefined refs/cites, 0 Overfull hbox > 2pt (max 0.000pt), probes
   1/1 (cert181-r1.out).
8. **Not touched.** appH and bib. No git writes.
