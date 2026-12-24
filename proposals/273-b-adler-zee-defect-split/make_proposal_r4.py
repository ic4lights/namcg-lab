"""Builds proposal-r4.md from proposal-r3.md: swaps the payload block for payload_src_r4.tex verbatim and applies the
r4 record edits (each anchor asserted unique).  Run from the proposal folder:  python make_proposal_r4.py"""
r3 = open('proposal-r3.md', encoding='utf-8').read()
src3 = open('payload_src_r3.tex', encoding='utf-8').read()
src4 = open('payload_src_r4.tex', encoding='utf-8').read()
blk3 = '```latex\n' + src3 + '```'
assert r3.count(blk3) == 1, 'r3 block not verbatim'
s = r3.replace(blk3, '```latex\n' + src4 + '```')


def rep(a, b):
    global s
    assert s.count(a) == 1, (a[:60], s.count(a))
    s = s.replace(a, b)


rep('# Proposal 273-b-adler-zee-defect-split, round 3\n\n## Result\n\n',
'''# Proposal 273-b-adler-zee-defect-split, round 4

## Result

Round 4 applies the gatekeeper's review-r3 finding N2 (minor) **verbatim**: in the Identification sentence, `with the stress taken from the induced action, a term of the form` becomes the two-line review snippet `with the stress taken from the induced action and with the sign that the field equation of the block` / `assigns to its sources, as in the normalisation paragraph, a term of the form`. The generator extracts the OLD/NEW pair from review-r3.md (sha1 `0434af0e5a3d38db5f13659da0aa55e63d8ddbdd`) and asserts byte equality, with drift controls. Nothing else in the payload changes (+113 B LF source, +114 B CRLF payload, one added line). No mathematics changes. INS/POST match the gatekeeper-computed values exactly: INS `0f3872046591f8a26b2dfd49eff6e2938d56ee04` / 8,115 B / 89 CRLF; appH POST `163a735e3a604543311711d5e061d22176ccdb0b` / 1,538,056 B; bib POST `2773ecfe179dcf7de3884ed17a9f6cba53962bec` (unchanged).

**Convention now explicit (record).** The (b) pairing (entropy term of coefficient Delta together with a xi-term at c_T Lambda^2 S/16pi^2 = S/(8 pi G_T)) holds **under the field-equation stress sign**, the convention adopted in the normalisation paragraph (appH L4249), under which the requirement reads G_T = G_A. Under the eq:T-def sign, L4249 records the response -G^(1)/(8 pi G_T); the induced stress then enters as +c_T dA against the fixed compensator -c_A dA, and the paired entropy coefficient would be -(c_A + c_T), not Delta. The payload's "Lorentzian sign" scope sentence concerns the separate Euclidean-Lorentzian sign of L3679-3680 and is unchanged.

The rest of this Result is carried over from round 3.

Round 3 applied the gatekeeper's review-r2 finding N1 (minor) **verbatim**: in the Identification sentence, ''')
rep('''Round 3 applies the gatekeeper's review-r2 finding N1 (minor) **verbatim**: in the Identification sentence, ''', '')
rep('**with the stress taken from the induced action**, (b) a xi-term with c_T Lambda^2 S/16pi^2 (F5). Neither is supplied.',
    '**with the stress taken from the induced action and with the field-equation sign of the normalisation paragraph (N2; L4249)**, (b) a xi-term with c_T Lambda^2 S/16pi^2 (F5). Neither is supplied. Under the eq:T-def sign the paired entropy coefficient would be -(c_A + c_T).')
rep('- **Pins re-hashed live (r3, unchanged from r2):**', '- **Pins re-hashed live (r4, unchanged from r2/r3):**')
rep('- **Read for r3:** review-r2.md',
    '- **Read for r4:** review-r3.md in full (N2, adjudications, routed list); proposal-r3.md, payload_src_r3.tex, make_payload_r3.py and its output; a grep for the N2 phrase "assigns to its sources" in the live chapters (pre-splice occurrences: appH L4249, the normalisation paragraph, and ch07 L381).\n- **Read for r3:** review-r2.md')
rep('This section records only what r2 and r3 change and why.\n\n',
'''This section records only what r2, r3 and r4 change and why.

### N2 (r4): stress-sign convention of the (b) pairing (minor)

-c_A dA is fixed. Write -c_A = Delta - c_T. The term -c_T dA is the response of the induced action, c_T Lambda^2 S/16pi^2 = S/(8 pi G_T) since 1/G_T = c_T Lambda^2/2pi, only under the sign that the field equation of the block assigns to its sources; that is the convention adopted at L4249, where the requirement is G_T = G_A. Under the eq:T-def sign L4249 records the response with the opposite sign (requirement G_T = -G_A); if the induced stress enters as +c_T dA, the entropy coefficient pairing with it is -c_A - c_T = -(c_A + c_T). The r3 wording left the convention implicit. N2 names it by citing the normalisation paragraph; no new physics and no new claim. The generator asserts the r3-only wording is absent (positive control: present in r3) and that the review snippet occurs byte-for-byte once.

''')
rep('| C12 | Compensator **can be written as** (a) entropy of coefficient Delta + (b) a xi-term at c_T, with the stress taken from the induced action | identification (rewriting, one member of a one-parameter family singled out by the stress choice; supplies nothing) |',
    '| C12 | Compensator **can be written as** (a) entropy of coefficient Delta + (b) a xi-term at c_T, with the stress taken from the induced action **under the field-equation sign of L4249** (N2) | identification (rewriting, one member of a one-parameter family singled out by the stress choice and its sign convention; supplies nothing; under the eq:T-def sign the pairing is -(c_A + c_T)) |')
rep('''  - INS `d4e532f2cf8b2e4c7b79c34e1be4b84ce286f646` / 8,001 B / 88 CRLF (r3; equals the gatekeeper-computed value).
  - POST `b8034580b48f43afe5fdee035b73a266c43ad83a` / 1,537,942 B (r3; equals the gatekeeper-computed value), recomputed by slicing in the generator and again in a separate one-liner.
  - Payload POST lines 3768-3855; the anchor moves to L3856.
- **Authoritative bytes.** `payload_src_r3.tex` (sha1 `ebd7ac1e185959388c9c27672c9647b9cd0dd863`, 7,912 B, LF) and the CRLF `payload_r3_crlf.tex`.''',
'''  - INS `0f3872046591f8a26b2dfd49eff6e2938d56ee04` / 8,115 B / 89 CRLF (r4; equals the gatekeeper-computed value).
  - POST `163a735e3a604543311711d5e061d22176ccdb0b` / 1,538,056 B (r4; equals the gatekeeper-computed value), recomputed by slicing in the generator and again in a separate one-liner.
  - Payload POST lines 3768-3856; the anchor moves to L3857.
- **Authoritative bytes.** `payload_src_r4.tex` (sha1 `1801fb2f30c0702526b58a971a8ec7d453a51ad7`, 8,025 B, LF) and the CRLF `payload_r4_crlf.tex`.''')
rep('### r2 -> r3 diff table\n',
'''### r3 -> r4 diff table

| N | r3 text (source) | r4 text (verbatim from review-r3) | NEW sha1 |
|---|---|---|---|
| N2 | `and, for \\(c_T\\neq0\\), with the stress taken from the induced action, a term of the form of the \\(\\xi\\)-term of Equation~\\eqref{eq:first-law} with` | `and, for \\(c_T\\neq0\\), with the stress taken from the induced action and with the sign that the field equation of the block` + newline + `assigns to its sources, as in the normalisation paragraph, a term of the form of the \\(\\xi\\)-term of Equation~\\eqref{eq:first-law} with` | 89b2f9ea |

Size: SRC 7,912 -> 8,025 B (LF); INS 8,001 -> 8,115 B; CRLF 88 -> 89. The CRLF payloads differ only by this replacement (asserted in the independent POST check). Longest source line 175 characters (reflowed by TeX; certificate 0 Overfull).

### r2 -> r3 diff table
''')
rep('### Right-margin certificate (r3, out-of-repo; `cert_r3_out.txt`)\n',
'''### Right-margin certificate (r4, out-of-repo; `cert_r4_out.txt`)

- `sequence: pdflatex; bibtex; pdflatex; pdflatex rc=[0, 0, 0, 0]`
- `undefined citations: 0, undefined references: 0, multiply defined: 0`; `bibtex Warning--: 0`
- `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`; 629 pages
- probes: `'Adler'` 3, `'in the presentation above'` 1, `'total area coefficient zero'` 1, `'antiperiodic Dirac gluing in'` 1, `'minus the gap of the normalisation'` 1, `'assigns to its sources'` 3 (N2 phrase; the two pre-existing occurrences are appH L4249 and ch07 L381, so the count rises 2 -> 3)
- certified files: appH `163a735e…` (1,538,056 B), bib `2773ecfe…` (45,195 B)
- `git diff --check rc=0`; trailing-space control FIRED; scratch trees removed
- `CERT PASS`

### Right-margin certificate (r3, superseded; `cert_r3_out.txt`)
''')
rep('## Verification scripts\n\nNew in r3 (r1 and r2 files untouched):\n',
'''## Verification scripts

New in r4 (r1-r3 files untouched):

| file | sha1 | role |
|---|---|---|
| `make_payload_r4.py` | `5c4ddbd1cccea079f8a4daf6d2740b09e016d312` | extracts the N2 pair from review-r3.md, applies it verbatim, drift controls, r3-only wording absent control, kit guards, own guards (html-entity, backslash survival incl. `\\rho` -> CR and `\\neq` -> LF), quote-check, splice, bib, expected INS/CRLF/POST/BIB-POST check |
| `make_payload_r4_out.txt` | | generator output |
| `payload_src_r4.tex` | `1801fb2f30c0702526b58a971a8ec7d453a51ad7` | LF source |
| `payload_r4_crlf.tex` | `0f3872046591f8a26b2dfd49eff6e2938d56ee04` | CRLF payload |
| `appH-spliced-r4.tex` / `namcg-spliced-r4.bib` / `bib_entry_r4_crlf.bib` | `163a735e…` / `2773ecfe…` / `1719093c…` | spliced files |
| `cert_r4_out.txt` | | compile certificate |
| `make_proposal_r4.py` | | builds this record from proposal-r3.md (payload block swapped verbatim from `payload_src_r4.tex`) |

Inputs pinned by the r4 generator: `payload_src_r3.tex` `ebd7ac1e185959388c9c27672c9647b9cd0dd863`; `review-r3.md` `0434af0e5a3d38db5f13659da0aa55e63d8ddbdd`.

**r4 generator checks.** Extraction of the single `Replace` / `with` ```` ```latex ```` pair after "## Corrected snippet" in review-r3.md (asserted to differ from OLD only by the inserted clause " and with the sign that the field equation of the block\\nassigns to its sources, as in the normalisation paragraph" and to contain exactly one newline); OLD unique in the r3 source; NEW present exactly once and OLD absent in r4; drift controls (altered review snippet -> mismatch; altered payload -> mismatch; absent OLD refused), each fired; r3-only wording absent (positive control on r3); r2-only and r1-only wording still absent; gap-sign consistency; literal `>` kept; kit guards with all 23 controls and 6 bib controls; html-entity and backslash-survival controls; quote-check (11 quotes, 2 controls); splice; POST by slicing; assertion against the gatekeeper-computed INS (sha1, bytes, 89 CRLF), POST and BIB POST.

r3 record (kept for audit):

New in r3 (r1 and r2 files untouched):
''')
rep('**r3 (current):**\n',
'''**r4 (current):** all commands from the repo root, each capped at 10 minutes.

1. `python -B proposals/273-b-adler-zee-defect-split/make_payload_r4.py`. Expected:
   - `PRE appH 79a3a97e6f377cb7890072627b5efd96d2cb9369 1529941 anchor line 3768`; `PRE bib  f41cd0c0461d0c7574b3d0dd38da216a6cd87629 44866`
   - `review-r3.md sha1 0434af0e5a3d38db5f13659da0aa55e63d8ddbdd 15021`
   - `extracted N2 OLD 146 B -> NEW 259 B  sha1(NEW) 89b2f9ea6f726b4fc9fccd79cfd3ed130a4840eb`
   - `VERBATIM: review N2 NEW present byte-for-byte exactly once; OLD absent; +113 B`
   - three drift/old-resolution `CTRL-FIRED` lines; `r3-only wording absent: 1 phrase (CTRL-FIRED on r3)`; `r2-only wording still absent: 1 phrase`; `r1-only wording still absent: 8 phrases`; `gap sign consistent: -Delta is the gap (two sites)`
   - `SRC r4 1801fb2f30c0702526b58a971a8ec7d453a51ad7 8025`
   - `bib guards: CLEAN` (6 `BCTRL-FIRED`); `payload guards: CLEAN` (23 kit `CTRL-FIRED`); `CTRL-FIRED html-entity (own guard, &gt;)`; `backslash survival: OK 232 commands` with `\\ell`, `\\rho -> CR`, `\\neq -> LF` controls fired; `quote-check: 11 quotes present and backed` with 2 controls
   - `INS sha1 0f3872046591f8a26b2dfd49eff6e2938d56ee04 8115 B CRLF=89`
   - `POST sha1 163a735e3a604543311711d5e061d22176ccdb0b 1538056 B`; anchor POST line 3857
   - `BIB POST sha1 2773ecfe179dcf7de3884ed17a9f6cba53962bec 45195 B`
   - `EXPECTED (gatekeeper-computed) INS/POST/BIB POST: MATCH`; `DONE`
   - `grep -c CTRL-FIRED` = 39.
2. Independent POST check (separate one-liner): `pre[:i] + payload_r4_crlf + pre[i:]` -> `163a735e… 1538056`, equal to `appH-spliced-r4.tex`; `bib + CRLF + entry` -> `2773ecfe…`, entry identical to r3; `payload_r3_crlf` with the N2 replacement (CRLF form) equals `payload_r4_crlf` (True, +114 B, 89 CRLF); longest LF source line 175.
3. `python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/273-b-adler-zee-defect-split/appH-spliced-r4.tex bib/namcg.bib=proposals/273-b-adler-zee-defect-split/namcg-spliced-r4.bib --probe "Adler" --probe "in the presentation above" --probe "total area coefficient zero" --probe "antiperiodic Dirac gluing in" --probe "minus the gap of the normalisation" --probe "assigns to its sources"` -> `CERT PASS`, 0 undefined, 0 Overfull > 2pt, probe `assigns to its sources` 3.

**r3 (superseded; kept for audit):**
''')
rep('## Decisions Taken\n\n',
'''## Decisions Taken

- **N2 adopted verbatim (r4)** with no counter-argument: the (b) pairing with Delta holds only under the field-equation stress sign of L4249; under the eq:T-def sign the paired coefficient would be -(c_A + c_T). Naming the convention in the payload is the minimal fix; enforced by byte equality against review-r3.md. Record wording (Result, C12) aligned. No other payload change.
- **Routed, not bundled (r4).** The gatekeeper's review-r3 routed list is recorded as routed and left untouched by this package: (R-d) optional Moser back-pointer at L4436/L4404; (R-e) L4400 pointwise wording; (R-g) Delta notation harmonisation near L3715-3766; (R-h) "gap of the normalisation paragraph" naming at L4380/4381 vs L7577; (R-i) ch06 L232-235 and appB L139-141 forward promise; **appH L1544 multiplier PRIOR-CLAIM-ERROR** (minor; correct form `u_1^2(1+2\\mathsf q_1)-2\\mathsf q_2u_1u_2`, conclusion unaffected; routed to the author, not caused by item 273); appH L1514-1519 Sym^n defect (MAJOR, AUTHOR-DECISION, carried); appH L893 Problem A closer; L1710/L1726 upright n; L1716 disclaimer; hard-coded chapter numbers (appH, ch17, ch06, appA); appH per-ray status hygiene; appH L6315/L6328 stale pointers; R7 (author only); ch08/ch17/ch16 content-independent A; ch02 L500-504 bosonic scope note; gk267 F4-F6; carried C1-C14.
''')
rep('- **r3:** re-run `make_payload_r3.py`;',
'''- **r4:** re-run `make_payload_r4.py`; confirm the extracted N2 pair is your snippet (review-r3.md sha1 `0434af0e…`), that INS (8,115 B / 89 CRLF) / POST equal your computed values, and that the r3 -> r4 CRLF payload difference is exactly N2 (+114 B). The ordinal-187 full scan should carry over if the 31 manifest hashes are unchanged (only proposal-folder files were written). Do not let the payload be read as asserting that the book's induced-action stress supplies term (b) under the eq:T-def sign.
- **r3:** re-run `make_payload_r3.py`;''')
assert src4.count('assigns to its sources, as in the normalisation paragraph') == 1 and s.count(src4) == 1
open('proposal-r4.md', 'w', encoding='utf-8', newline='\n').write(s)
print('proposal-r4.md', len(s.encode('utf-8')), 'B')
