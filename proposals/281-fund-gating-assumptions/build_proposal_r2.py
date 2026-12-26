"""Package 281 r2 - fill proposal-r2.md from proposal-r2.template.md and the payload sources.

The {{EDITS}} placeholder is replaced by one block per edit: file, role, OLD (fenced latex) and NEW (fenced
latex), read from payload_src_r2/ - the same bytes make_payload_r2.py splices (there converted to CRLF).
Run: python build_proposal_r2.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from make_payload_r2 import EDITS  # noqa: E402

parts = []
for eid, f, role in EDITS:
    old = open(os.path.join(HERE, 'payload_src_r2', eid + '.old.tex'), encoding='utf-8').read()
    new = open(os.path.join(HERE, 'payload_src_r2', eid + '.new.tex'), encoding='utf-8').read()
    parts.append('**%s** (%s), `%s`. OLD (occurs once):\n\n```latex\n%s\n```\n\nNEW:\n\n```latex\n%s\n```\n'
                 % (eid, role, f, old, new))
tpl = open(os.path.join(HERE, 'proposal-r2.template.md'), encoding='utf-8').read()
assert tpl.count('{{EDITS}}') == 1
open(os.path.join(HERE, 'proposal-r2.md'), 'w', encoding='utf-8', newline='\n').write(
    tpl.replace('{{EDITS}}', '\n'.join(parts)))
print('proposal-r2.md written')
