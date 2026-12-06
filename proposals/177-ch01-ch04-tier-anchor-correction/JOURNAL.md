# Item 177 journal (researcher, r1)

- 2026-12-06. Dispatch: M3 correction of the tier overstatements at ch01 L58-66 and ch04 L330-333. The scope is
  limited to ch01 and ch04.
- **Pre-flight.**
  - `git diff --stat` for ch01 and ch04 printed nothing, so both files are clean against HEAD cdfaecd.
  - PRE pins: ch01 d7c1ca4e4652856dada16d7fa89738763f14ab77 (16547 B); ch04
    d97143034e45f34740cbec47217ac2615bf4f35a (19141 B).
  - The HEAD blobs are LF; their CRLF conversion matches the pins.
- **Reads.**
  - ch01 and ch04 in full.
  - ch17: `sec:ch17-closed`, `sec:ch17-labels`, the B/C/E/F/N status lines and `sec:ch17-done`.
  - appH Ledger labels for B, C, F and N.
  - The claim objects: `ass:EE`, `prop:ward`, `thm:mT`, `thm:Geff` with its remark, `thm:conservation` with
    `eq:exchange`.
  - appF L1-30 and the ch13 conservation uses.
- **Findings.**
  - Item 12 is confirmed. In addition, L61-62 misstates `thm:conservation`, which concerns the total stress, not the
    entanglement stress alone.
  - Item 13 is confirmed. The sentence is conditioned on `ass:lorentzian` only and uses the derivation tier; the ch17
    tier is closed conditionally.
- **Minor items, listed and not fixed:**
  - ch01 L168-205 chapter pointers, the spine, L302, and the L324-325 role swap;
  - ch04 L270-274 and L326-327.
- **Artifacts:**
  - the old and new block sources;
  - `edit177_r1.py` and `make177.py` (output in `make177-r1.out`: MAKE177 PASS);
  - the spliced files: ch01 POST d823e999acd49774a63a10a13f3e9eec7de5baac, ch04 POST
    8c812aee6f8e70e9cdb58ece21240af65a2171e4;
  - `cert177-r1.out`: CERT PASS, 0 undefined references, 0 Overfull boxes, 507 pages. The scratch was outside the
    repository and has been removed.
- No file outside this folder was written, and no git write command was run.
