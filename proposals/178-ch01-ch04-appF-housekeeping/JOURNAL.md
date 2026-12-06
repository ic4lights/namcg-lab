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
