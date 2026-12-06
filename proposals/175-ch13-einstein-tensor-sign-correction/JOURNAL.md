# JOURNAL 175-ch13-einstein-tensor-sign-correction

## r1 (2026-12-06)

1. **Pinned PRE.** `chapters/ch13-cores-galaxies.tex`:
   - sha1 5518b57e5f55e07325d8eb82c8a5a2b5b9863f98, 17259 B, 409 CRLF, no BOM;
   - `git diff --stat` is empty;
   - `git hash-object` = index blob fdb45635…; HEAD is LF, 16850 B + 409 CR.
2. **Read the flag sources.** I read 174 review-r2 (L104–107 and Finding 5) and `scratch/gk174/scan-S5.md` (c)1.
3. **Read the sources in full.** I read ch13 in full, the ch02 conventions (L40–75), appH Problem J (label L4929–4933 and L4960–5035) and ch17 L596–626.
4. **Derivation.** `gsss175_sym.py` passed 31/31 in 2.0 s.
   - G^θ_θ = +(rf″ + 2f′)/(2r); the printed minus is wrong.
   - G^t_t is correct.
   - The Bianchi residual with the printed sign is 2(rf″ + 2f′)/r².
5. **Downstream audit.**
   - eq:G-sss has 0 uses (label_index query mode).
   - There is no tangential, anisotropic or energy-condition text, and no code or figs dependence.
   - The error is typographic and isolated.
6. **make175.py.** Guards CLEAN, 24 controls FIRED, NEW sha1 dd893113….
7. **edit175_r1.py.** One-byte deletion at offset 1891 (L51). POST is f305038a11bd66ccca103867375ad4567e5f5e04, 17258 B.
8. **Certificate.** `cert175-r1.out` reports CERT PASS:
   - 505 pages;
   - 0 undefined references and 0 undefined citations;
   - 0 Overfull boxes;
   - the scratch tree outside the repo was removed.
9. **Files.** No file outside `proposals/175-*` was written. The `label_index` query left `scratch/label-index.md`'s mtime unchanged.
