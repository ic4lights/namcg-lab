# Item 178 journal

## r1 (2026-12-06)

**PRE re-hashed.**

| file | sha1 | bytes |
|---|---|---|
| ch01 | d823e999acd49774a63a10a13f3e9eec7de5baac | 16920 |
| ch04 | 8c812aee6f8e70e9cdb58ece21240af65a2171e4 | 19570 |
| appF | 1628b18ac23b1059d0539daef8734c987ef462aa | 3211 |

The ch01 and ch04 hashes match the dispatch. appF has an empty `git diff --stat`.

**Line numbers.** The dispatch ch01 line numbers were 6 low. The actual lines are:
- L268: Problem~\ref B;
- L279: Problem~\ref I, the same defect;
- L307–310: conserved extra tensor;
- L330–332: Ch16/17.

**Verification of each item.**
- **Item 1.** Confirmed: `thm:Geff` supplies no value, and `thm:conservation` gives joint conservation only.
- **Item 2.** Confirmed at three in-scope sites: ch01 L308, the appF title and appF L93.
- **Item 3.** Confirmed as partial: ch16 does restate the chain, and only the falsifier role was swapped.
- **Item 4.** Confirmed: the aux file gives sec:status-B = L.2 and sec:status-I = L.9.

**Out of scope, recorded only.**
- appE L16, appJ L118 and ch18 L6 (separately conserved phrasing).
- 15 further `Problem~\ref{sec:status-I}` sites.

**Run.**
- `mkblocks_r1.py`, then `make178.py`, which ends with MAKE178 PASS.
- POST:

| file | sha1 | bytes |
|---|---|---|
| ch01 | c4c548a3e7dc140443916fa3985bb68c271c483f | 17272 |
| ch04 | 362759b558e8fcd54552d30be1de4058a3845ca8 | 19910 |
| appF | ccbc82a191eb9d8798be13390f9cb631c7e58624 | 3333 |

- The cert, using a scratchpad outside the repository, gave CERT PASS: 0 undefined references, 0 Overfull hbox, 507 pages and all 6 probes hit.

**Note.** `rm` of `__pycache__` in the folder was denied by permissions, so it is left in place and is harmless.

## r2 (2026-12-06)

**Scope.** Address review-r1 (ACCEPT WITH REQUIRED REVISIONS). Only the ch04 block changes as required; the ch01 block B changes because optional Finding 2 was adopted. appF is unchanged.

**PRE re-hashed.** All three match:

| file | sha1 | bytes |
|---|---|---|
| ch01 | d823e999acd49774a63a10a13f3e9eec7de5baac | 16920 |
| ch04 | 8c812aee6f8e70e9cdb58ece21240af65a2171e4 | 19570 |
| appF | 1628b18ac23b1059d0539daef8734c987ef462aa | 3211 |

**Finding 1 (required).** `new_ch04_A_r2.tex` is the gatekeeper's corrected snippet. The script check gives VERBATIM True (738 B), and the mutation control FIRED. New ref pin `eq:Tent-var`: one definition (ch11 L66), control FIRED.

**Finding 2 (optional, adopted).** `new_ch01_B_r2.tex` reads "established, under the hypotheses of Theorem~ef{thm:conservation}, only jointly with the matter and tensor stresses, sources". The redundant parenthetical citation was dropped, leaving one `ef`.

**File name.** The dispatch said `new_ch01_E_r2.tex`, but the edited span is block B. E is the Problem~B ref block and is unchanged.

**Files.** New only: `mkblocks_r2.py`, `edit178_r2.py` (pins the 14 r1 blocks, adds r1->r2 stale controls) and `make178_r2.py`. No r1 file was edited.

**Run.**
- MAKE178-R2 PASS.
- POST:

| file | sha1 | bytes |
|---|---|---|
| ch01 | 63b868f62589f9e3aa18c438d51494df3dc0074c | 17296 |
| ch04 | c17edefd44ad2e8b07d4ac2388d3401071231411 | 19956 |
| appF | ccbc82a191eb9d8798be13390f9cb631c7e58624 | 3333 (= r1) |

- `payload_kit selftest`: SELFTEST PASS (23 controls).
- Cert, run out of repo on the current tree (appH 5ad72b56, bib 1acf6e41): CERT PASS, rc [0,0,0,0], 0 undefined references, Overfull hbox total 0, 507 pages, 8/8 probes hit. Saved as `cert178-r2.out`.
