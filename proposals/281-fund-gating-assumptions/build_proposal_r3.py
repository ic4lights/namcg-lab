"""Package 281 r3 - write proposal-r3.template.md and proposal-r3.md.

The r3 template is the r2 template with the r3 text changes below (each anchor asserted to occur once), and
the {{EDITS}} placeholder is filled from payload_src_r3/ - the same bytes make_payload_r3.py splices.
Run: python build_proposal_r3.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from make_payload_r3 import EDITS  # noqa: E402

CHANGES = '''## Changes from r2

r3 is text-only. It applies the gatekeeper's provisional math-pass review (`review-r2.md`, sha1
f6bde62949002034ea954d8563e7e5e495293191) verbatim; derivations, verify scripts and all other payloads are
unchanged.

- **E17b (new edit, required, finding M1).** appH, the sentence E17 edits: "not a cover path integral and" is
  replaced by "equal at constant \\(\\Theta^{\\mu\\nu}\\) to a cover path integral only through the Weyl map
  (Section~\\ref{sec:status-B}),", removing the contradiction with appH L2948-2951. Review fence bytes.
- **E11b (new edit, required, finding m1).** ch07, the clause after E11: "applies to such variations" becomes
  "applies to variations of the state". Review fence bytes.
- **E09 (recommended, finding m2).** The witness ball is "of radius less than \\(q\\)", so its support avoids
  k = 0 and the negative z-axis (the ball about (0,0,q) of radius below q lies in z > 0). Review fence bytes.
- **E07 (recommended, finding m3).** "decoupled from the other components in the action."
- Mechanics: 19 edits (E11b after E11, E17b after E17); `make_payload_r3.py` extracts the fences from the
  pinned review and builds `payload_src_r3/`; new POST pins for ch07 and appH (ch06 and ch17 POST unchanged
  from r2); `post_check_r3.py`; certificate with three added probes (`cert-r3.log`).

**Routed (not edited in this package):**
- m4 (for the author): the 281-note says the electric centre and the modular identification become named
  Problem-A sub-problems; neither r1, r2 nor r3 text names them so in the A ledger (E01 names only the
  nonconstant-background construction as part of Problem A). Candidate for a later wording package.
- m5: appH L2249-2250 "the allowed class is then a codimension-one subspace" should read "lies in"; a
  pre-existing tier issue not caused by this package. Routed to the batched correction package.

'''

REPL = [
    ('# Proposal 281-fund-gating-assumptions, round 2  [STRUCTURAL - author only]',
     '# Proposal 281-fund-gating-assumptions, round 3  [STRUCTURAL - author only]'),
    ('mandatory 3(c) full scan). One integration: 17 replacements in four files',
     'mandatory 3(c) full scan). One integration: 19 replacements in four files'),
    ('r1 (`proposal-r1.md`) is superseded as to text; its derivations (T1-T4) are kept and re-run.\n\n',
     'r1 and r2 (`proposal-r1.md`, `proposal-r2.md`) are superseded as to text; their derivations (T1-T9) are\n'
     'kept and re-run.\n\n' + CHANGES),
    ('1. **Payload (mechanics).** 17 edits, each OLD exactly once',
     '1. **Payload (mechanics).** 19 edits, each OLD exactly once'),
    ('   0 Overfull \\hbox (total 0), 643 pages, 4 PDF probes found.',
     '   0 Overfull \\hbox (total 0), 643 pages, 7 PDF probes found.'),
    ('   packet over spatial wave vectors near (0,0,q), q^2 + m_T^2 > 0,',
     '   packet over spatial wave vectors in a ball about (0,0,q) of radius below q, q^2 + m_T^2 > 0,'),
    ('4. **Algebra re-run.** verify_281.py: 27/27 PASS at the default seed (281) and at seed 7',
     '4. **Algebra re-run.** verify_281.py: 27/27 PASS at the default seed (281) and at seeds 7 and 90210'),
    ('register-281.md; scripts/payload_kit.py.',
     'register-281.md; scripts/payload_kit.py. Round 3: review-r2.md in full; ch07 L468-482 and appH\n'
     'L8318-8336 (the E11b and E17b anchors and their sentences).'),
    ('  appH L8322-8326 (E17);', '  appH L8322-8331 (E17, E17b);'),
    ('witness (E09), paragraph after it (E10, E11),', 'witness (E09), paragraph after it (E10, E11, E11b),'),
    ('| def:allowed #122 (ch07 L274), #139 (L475) | inside E07, E11 | yes |',
     '| def:allowed #122 (ch07 L274), #139 (L475) | inside E07, E11 (E11b fixes the antecedent of the next clause) | yes |'),
    ('#140 follows E11 unchanged | E06 |', '#140 follows E11 unchanged (its clause is E11b) | E06, E11b |'),
    ('| L2927-2933 established and kept | E14, E17 |', '| L2927-2933 established and kept | E14, E17, E17b |'),
    ('no metric enters E02-E17 |', 'no metric enters E02-E17b |'),
    ('The authoritative bytes are `payload_src_r2/E*.old.tex` and `E*.new.tex` (LF; the integrator\'s splice is\n'
     '`make_payload_r2.py`, which converts to CRLF). The blocks below are generated from those files by\n'
     '`build_proposal_r2.py`.',
     'The authoritative bytes are `payload_src_r3/E*.old.tex` and `E*.new.tex` (LF; the integrator\'s splice is\n'
     '`make_payload_r3.py`, which converts to CRLF). The blocks below are generated from those files by\n'
     '`build_proposal_r3.py`.'),
    ('| chapters/ch07-massless-tensor.tex | df37ddd3e8ac00ebef812486a60dbd63407bda7b, 28725 | 824f21913433c88072bbb66dee5ed28d1eaa3030, 30875 |',
     '| chapters/ch07-massless-tensor.tex | df37ddd3e8ac00ebef812486a60dbd63407bda7b, 28725 | 29c7e4cccddd867fde7362f9345d4ddba4c6136f, 30924 |'),
    ('| chapters/appH-microscopic-proofs.tex | b498394c6f3d68a5495500220b8ecb01421519dd, 1578367 | 7efb21adecb967c095e043ff8f3a09503cfed3c9, 1578634 |',
     '| chapters/appH-microscopic-proofs.tex | b498394c6f3d68a5495500220b8ecb01421519dd, 1578367 | b55cca05df0c1b7143df7976fef5479ca604ca71, 1578724 |'),
    ('Spliced copies: `*-spliced-r2.tex` in this folder.', 'Spliced copies: `*-spliced-r3.tex` in this folder.'),
    ('  verify_281.py [seed]`: 27/27 PASS at seeds 281 and 7. Algebra only.',
     '  verify_281.py [seed]`: 27/27 PASS at seeds 281, 7 and 90210 (re-run in r3). Algebra only.'),
    ('''- `make_payload_r2.py`: pins, OLD-once, kit guards with all positive controls, HTML-entity and
  backslash-survival controls, label carry-over check (E07 keeps lem:arbitrary), splice, spliced copies.
  MAKE PAYLOAD R2 PASS.
- `post_check_r2.py` (independent of the kit): PRE unchanged against HEAD, POST recomputed by text split,
  equal to the spliced copies and the pinned sha1/bytes, byte deltas, EOL/BOM, NEW once / OLD absent, all
  refs resolve once in the POST tree, no duplicate label. POST CHECK R2 PASS.
- Compile certificate: `python scripts/payload_kit.py cert <scratch outside repo> <4 replacements>
  --probe ...` (log in `cert-r2.log`): rc 0/0/0/0, 0 undefined citations, 0 undefined references, 0
  multiply defined, Overfull \\hbox total 0 (> 2pt: 0), 643 pages, probes "Allowed tensor variations",
  "Why wave packets", "Jordan operators of the coordinate matrices", "counts as such a Ward identity" each
  found once, throwaway-repo git diff --check rc 0 with its trailing-space control FIRED. CERT PASS.
- `build_proposal_r2.py`: fills this file's LaTeX blocks from the payload sources.''',
     '''- `make_payload_r3.py` (sha1 8b8dfb1d0a4827cb184b81d67cbb1da95cd3f6d3): pins review-r2.md and the 34 r2
  payload sources; extracts the six review fences (count and lead-ins asserted); builds `payload_src_r3/`
  (E09 fence OLD once in r2 E09.new, NEW once in r3; m3 likewise in E07.new; E11b/E17b OLD once and NEW
  absent in the r2 POST, OLD absent and NEW once in the r3 POST); drift controls (review sha1, fence count,
  fence lead-in, r3-vs-r2 change set, OLD-once duplicated/absent) all FIRED; then every r2 guard: pinned
  PREs, OLD-once, kit guards with all positive controls, HTML-entity and backslash-survival controls, label
  carry-over (E07 keeps lem:arbitrary), splice, spliced copies. MAKE PAYLOAD R3 PASS.
- `post_check_r3.py` (sha1 a2a4d02e121b31bba887352436e7768812841445; independent of the kit and of
  make_payload_r3): two paths, (1) live PRE (unchanged against HEAD) + 19 edits by text split and (2) the
  pinned r2 POST + the four r3 changes from an independent line-based parse of the review fences; both
  equal to each other, to the spliced copies and to the pins; byte deltas, EOL/BOM, NEW once / OLD absent,
  all refs resolve once in the POST tree, no duplicate label. POST CHECK R3 PASS (101 checks).
- Compile certificate: `python scripts/payload_kit.py cert <scratch outside repo> <4 replacements>
  --probe ...` (log in `cert-r3.log`): rc 0/0/0/0, 0 undefined citations, 0 undefined references, 0
  multiply defined, Overfull \\hbox total 0 (> 2pt: 0), 643 pages, probes "Allowed tensor variations",
  "Why wave packets", "Jordan operators of the coordinate matrices", "counts as such a Ward identity",
  "to a cover path integral only through the Weyl map" (E17b), "applies to variations of the state" (E11b),
  "decoupled from the other components in the action" (E07) each found once, throwaway-repo git diff
  --check rc 0 with its trailing-space control FIRED. CERT PASS.
- `build_proposal_r3.py`: writes this file from the r2 template plus the r3 changes and the payload sources.
- r2 artefacts (`make_payload_r2.py`, `post_check_r2.py`, `payload_src_r2/`, `*-spliced-r2.tex`,
  `cert-r2.log`) are kept unchanged for the audit trail.'''),
    ('   r1\'s parenthetical.', '   r1\'s parenthetical. r3 adds E17b (gatekeeper text) so that the same sentence no longer denies\n'
     '   the cover path integral that appH L2948-2951 establishes at constant Theta.'),
    ('''- Re-run with off-default values: `python verify_281.py <seed>`; check T6e's ball radius and T7 at
  different k; re-run `make_payload_r2.py`, `post_check_r2.py` and the certificate''',
     '''- Re-run with off-default values: `python verify_281.py <seed>`; check T6e's ball radius and T7 at
  different k; re-run `make_payload_r3.py`, `post_check_r3.py` and the certificate'''),
]


def main():
    tpl = open(os.path.join(HERE, 'proposal-r2.template.md'), encoding='utf-8').read()
    for a, b in REPL:
        assert tpl.count(a) == 1, 'anchor not once: %r' % a[:70]
        tpl = tpl.replace(a, b)
    assert tpl.count('{{EDITS}}') == 1
    open(os.path.join(HERE, 'proposal-r3.template.md'), 'w', encoding='utf-8', newline='\n').write(tpl)
    parts = []
    for eid, f, role in EDITS:
        old = open(os.path.join(HERE, 'payload_src_r3', eid + '.old.tex'), encoding='utf-8').read()
        new = open(os.path.join(HERE, 'payload_src_r3', eid + '.new.tex'), encoding='utf-8').read()
        parts.append('**%s** (%s), `%s`. OLD (occurs once):\n\n```latex\n%s\n```\n\nNEW:\n\n```latex\n%s\n```\n'
                     % (eid, role, f, old, new))
    open(os.path.join(HERE, 'proposal-r3.md'), 'w', encoding='utf-8', newline='\n').write(
        tpl.replace('{{EDITS}}', '\n'.join(parts)))
    print('proposal-r3.template.md and proposal-r3.md written')


if __name__ == '__main__':
    main()
