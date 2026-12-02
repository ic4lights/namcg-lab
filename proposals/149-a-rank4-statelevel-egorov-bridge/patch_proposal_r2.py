# Build proposal-r2.md from proposal-r1.md by applying the gatekeeper-mandated r2 edits.
# Run from repo root: python -I proposals/149-a-rank4-statelevel-egorov-bridge/patch_proposal_r2.py
import io, os, re
d = os.path.dirname(os.path.abspath(__file__))
s = io.open(os.path.join(d, 'proposal-r1.md'), 'r', encoding='utf-8', newline='').read()

def rep(old, new, cnt=1, rx=False):
    global s
    if rx:
        n = len(re.findall(old, s))
        assert n == cnt, ('MISS-RX', old[:60], n)
        # lambda keeps the replacement byte-literal (no re-template processing);
        # the replacement below already carries real newlines.
        s = re.sub(old, lambda m: new, s, count=cnt)
    else:
        assert s.count(old) == cnt, ('MISS', old[:60], s.count(old))
        s = s.replace(old, new)

rep('# Proposal 149-a-rank4-statelevel-egorov-bridge, round 1',
    '# Proposal 149-a-rank4-statelevel-egorov-bridge, round 2')

# ---- Payload fence: apply the Finding-1 clause edit so the fenced block matches payload_src_r2.tex.
# Must run BEFORE the review-response insert (which quotes the old clause intentionally).
rep('These are exact symbolic identities with firing positive controls for every check,',
    'These are exact symbolic identities verified by symbolic computations,')

# ---- Round-1 review response section (insert after title) ----
rep('\n\n## Result',
    '''

## Round-1 review response (review-r1.md: ACCEPT WITH REQUIRED REVISIONS)

- Finding 1 (required, payload): clause replaced in `payload_src_r2.tex` exactly as directed -
  "These are exact symbolic identities verified by symbolic computations," replacing
  "These are exact symbolic identities with firing positive controls for every check,"; rest of the
  sentence unchanged; no other payload byte changes. Guards, escape_survival and STAR controls re-run and
  re-fired; new pins below; certificate re-run on the new bytes.
- Finding 2 (proposal text): "Proposed changes" boundary description corrected (the quoted "These two
  paragraphs..." sentence is at appH L174; the paragraph preceding the anchor ends "These three
  paragraphs..." at L208). Splice is anchor-based; nothing mechanical changed.
- Finding 3 (proposal text): Result summary now states the extension correctly: the printed L182 identity
  already holds for all compactly supported smooth symbols; the increment is dropping compact support
  (polynomial growth), not extending a smaller stated class.
- Finding 4 (note, no action): acknowledged; the check-history paragraph already records why the payload's
  generic translation vector is correct for either vector, and the payload text was not changed for this.
- Nothing else changed: core battery (mathematics), anchor, guards, closer and claim tiers are unchanged
  from r1 as accepted by the review.

## Result''')

# ---- Finding 3: Result summary wording ----
rep(r'\n\(matrix-trace paragraph, appH\)\s+extends\s+from\s+the\s+stated\s+symbol\s+class\s+to\s+every\s+smooth\s+symbol\s+of\s+polynomial\s+growth,\s+with\s+no\s+remainder\s+and\s+no\s+asymptotics;',
    '\n(matrix-trace paragraph, appH L182) already holds for every compactly supported smooth symbol on\n'
    '\\(\\Omega\\); the increment here is the drop of compact support: the identity continues, with no remainder and\n'
    'no asymptotics, for every smooth symbol of polynomial growth on \\(\\Omega\\);',
    rx=True)

# ---- Finding 2: boundary description ----
rep(r'''- Boundary (kept, end of preceding paragraph, exactly once):
  `...These two paragraphs therefore do not derive the dictionary assumption and do not close Problem~A.`''',
    r'''- Boundary (end of the paragraph immediately preceding the anchor, appH L208, exactly once):
  `...These three paragraphs therefore do not derive the dictionary assumption and do not close Problem~A.`
  (r2 correction of the r1 description: the sentence `These two paragraphs therefore do not derive the
  dictionary assumption and do not close Problem~A.` is real and unique but sits at appH L174 inside the
  Weyl-pair paragraph, not at the splice boundary. The splice is anchor-based; the anchor is unchanged.)''')

# ---- pins / filenames / script records ----
rep(r'''INS `8ff3207b8db884f76134314290aceb64d99898fe` / 2992 B (CRLF, ends closer+CRLF CRLF);
  POST `cac71c5d889c26260d99009b350ff58df38f7623` / 982666 B''',
    r'''INS `ff6ea542a2e60e20cd2c7ddd729d23bd5a943050` / 2980 B (CRLF, ends closer+CRLF CRLF);
  POST `5d7f55f9ff82b8c96331b7d6ce1efe58e801b020` / 982654 B''')
rep(r'Spliced file for review: `appH-spliced-r1.tex`; payload only: `insert-r1.tex`',
    r'Spliced file for review: `appH-spliced-r2.tex`; payload only: `insert-r2.tex`')
rep(r'Payload text (file `payload_src.tex`, sha1 `4aa6b6e294217de171df678b46660241d0e8b9ec`)',
    r'Payload text (file `payload_src_r2.tex`, sha1 `7d758c52aab221ec1c94aa2ac49c405fa049d288`)')
rep(r'''`make_payload.py` splices before that anchor.''',
    r'''`make_payload_r2.py` splices before that anchor (identical to the accepted `make_payload.py`
  except the source/output filenames).''')
rep('(`aca3eecd1814711e8fda8b3387dff2fd8ad3bfeb`) - guards + splice + byte pins. Re-run:\n   `python -I proposals/149-a-rank4-statelevel-egorov-bridge/make_payload.py`',
    '(`aca3eecd1814711e8fda8b3387dff2fd8ad3bfeb`) - guards + splice + byte pins. Re-run:\n   `python -I proposals/149-a-rank4-statelevel-egorov-bridge/make_payload_r2.py`')
rep(r'''`INS 8ff3207b8db884f76134314290aceb64d99898fe / 2992 B`;
   `POST cac71c5d889c26260d99009b350ff58df38f7623 / 982666 B`; `SLICE-CHECK OK`; `anchor line 210 (PRE)`;''',
    r'''`INS ff6ea542a2e60e20cd2c7ddd729d23bd5a943050 / 2980 B`;
   `POST 5d7f55f9ff82b8c96331b7d6ce1efe58e801b020 / 982654 B`; `SLICE-CHECK OK`; `anchor line 210 (PRE)`;''')
rep('(Re-run live in this round after the payload edit: all reproduced with the new INS/POST.)',
    '(Re-run live in round 2 after the clause edit: guards CLEAN, all controls FIRING, new INS/POST reproduced.)')
rep(r'`make_cert.py` (`1f087f75bc0838268b2ec31228c9d16d31011c2c`)',
    r'`make_cert_r2.py` (`df8437acb70cda5e5198da054e856255c0a770ca`)')
rep('`python -I proposals/149-a-rank4-statelevel-egorov-bridge/make_cert.py`',
    '`python -I proposals/149-a-rank4-statelevel-egorov-bridge/make_cert_r2.py`')
rep(r'''Recorded certificate
   for exactly these payload bytes (POST `cac71c5d889c26260d99009b350ff58df38f7623`): `CERT PASS` /''',
    r'''Recorded certificate
   for exactly these payload bytes (POST `5d7f55f9ff82b8c96331b7d6ce1efe58e801b020`): `CERT PASS` /''')

# certificate line replaced by placeholder to fill from the live run
rep(r'''477 pages / 3472038 bytes, probes
   `Egorov` / `Per-order vanishing` / `exact finite-time Egorov identity` each 1, throwaway
   `git diff --check` rc=0 with injected trailing-space control FIRED, scratch trees removed.''',
    r'''probes
   `Egorov` / `Per-order vanishing` / `exact finite-time Egorov identity` each 1. <<CERT-R2>>''')

# Decisions Taken: prepend round-2 decision
rep('## Decisions Taken\n',
    '''## Decisions Taken

- Round 2 applied only the three mandated revisions (gatekeeper wording fix in the payload; two
  proposal-text corrections). Chose versioned r2 artifacts (`payload_src_r2.tex`, `insert-r2.tex`,
  `appH-spliced-r2.tex`, `make_payload_r2.py`, `make_cert_r2.py`) and left the r1 bytes in the folder as
  the auditable superseded pair (both hash pairs recorded); rejected in-place editing of the pinned r1
  files (pinned-file supersession rule). The core battery was NOT touched in round 2 - the review found
  no mathematics error, so re-certification covers text mechanics only.''')

io.open(os.path.join(d, 'proposal-r2.md'), 'w', encoding='utf-8', newline='').write(s)
print('R2-OK', len(s))
