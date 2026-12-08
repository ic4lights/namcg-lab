# JOURNAL 184-varying-Uent-and-ecg-overstatement

## r1 (2026-12-06)
- PRE: `git diff --stat` empty for ch08, ch10 and ch11, so the tree equals HEAD d61f8db. Item 180's ch10/ch11 edits are committed there.
- PRE sha1 values:
  - ch08: fe313f3480ca550f8d82fa8d2f1f38f002bdb2be (17190 B)
  - ch10: 13aa049fead9528eaab0afeeac36d6d820813061 (18498 B)
  - ch11: ccb796f5ddebb7abc561b27c4172ded77806b827 (18379 B)
- Item 1: real. Fixed ch11 L9-10 and ch10 L409-410 to name S_ent=-int dt U_ent; ch10 adds an eqref to eq:Tent-var.
- Item 2 (N4): real. The ch08 L409-411 sentence is re-tiered. ECG is now a model (ass:ECG, at ch09:278), and the ghost clause is narrowed to the quadratic-order flat-space statement. The text now says the profile is phenomenological and not derived from ECG. Confirmed against ch09 L253-274, the ch13 remark at L122-133, and Problem J at appH L5231-5297.
- POST sha1 values:
  - ch08: 0bfbb4c6cd8b14865e1a71ff91ec45b8787274cc (17305 B)
  - ch10: a13d4797891deb9a140f28fc5ef387ae6cd822e8 (18582 B)
  - ch11: 77c8853919be614a3fae33b3d5ea8e4678f5e6dc (18414 B)
- make184.py: ALL CHECKS PASS, with 69 CTRL-FIRED and 0 DEAD.
- cert184-r1.out: CERT PASS. 0 undefined, 0 multiply defined, 0 Overfull above 2pt, 515 pages.
- Out of scope and recorded: the same informal phrase at ch13 L184 and L358, and the hard-coded "Chapter~9" at ch08 L407.
- The guard hook denied removing `__pycache__/` from this folder.
