# fix_template_r1.py -- remove duplicate token occurrences so each @@TOKEN@@ appears
# exactly once (make_proposal_r1.py contract). ASCII-only edit; re-run is idempotent.
import os
HERE = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(HERE, 'proposal_r1_template.md')
b = open(p, 'rb').read()
assert b.count(b'@@INS_SHA@@') == 2 and b.count(b'@@POST_SHA@@') == 2, 'unexpected token counts'
old = (b'  slicing; writes `insert-r1.tex` (sha1 `@@INS_SHA@@`, 4533 B, CRLF=6) and `appH-spliced-r1.tex` (sha1\r\n'
       b'  `@@POST_SHA@@`, 999983 B). `make_proposal_r1.py` (sha1 `@@PROPGEN_SHA@@`) regenerates this file with the payload')
if old in b:
    nl = '\r\n'
else:
    nl = '\n'
    old = old.replace(b'\r\n', b'\n')
new = (b'  slicing; writes `insert-r1.tex` (4533 B, CRLF=6) and `appH-spliced-r1.tex` (999983 B); both sha1s are' + nl.encode() +
       b'  pinned in the Proposed changes section. `make_proposal_r1.py` (sha1 `@@PROPGEN_SHA@@`) regenerates this file with the payload')
assert old in b, 'target passage not found'
b = b.replace(old, new, 1)
for t in [b'@@INS_SHA@@', b'@@POST_SHA@@']:
    assert b.count(t) == 1, (t, b.count(t))
open(p, 'wb').write(b)
print('template fixed; each token count = 1; line ending %r' % nl)
