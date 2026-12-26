"""Package 281 r4 - write proposal-r4.md from proposal-r4.template.md and payload_src_r4/.

The {{EDITS}} placeholder is filled from payload_src_r4/ (the bytes make_payload_r4.py splices). A source that
ends with a newline is marked so; the fence body is the source without that final newline.
Run: python build_proposal_r4.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from make_payload_r4 import EDITS  # noqa: E402


def body(t):
    return (t[:-1], ' (source ends with a newline)') if t.endswith('\n') else (t, '')


def main():
    tpl = open(os.path.join(HERE, 'proposal-r4.template.md'), encoding='utf-8').read()
    assert tpl.count('{{EDITS}}') == 1
    parts = []
    for eid, f, role in EDITS:
        old, on = body(open(os.path.join(HERE, 'payload_src_r4', eid + '.old.tex'), encoding='utf-8', newline='').read())
        new, nn = body(open(os.path.join(HERE, 'payload_src_r4', eid + '.new.tex'), encoding='utf-8', newline='').read())
        parts.append('**%s** (%s), `%s`. OLD (occurs once)%s:\n\n```latex\n%s\n```\n\nNEW%s:\n\n```latex\n%s\n```\n'
                     % (eid, role, f, on, old, nn, new))
    open(os.path.join(HERE, 'proposal-r4.md'), 'w', encoding='utf-8', newline='\n').write(
        tpl.replace('{{EDITS}}', '\n'.join(parts)))
    print('proposal-r4.md written: %d edits' % len(parts))


if __name__ == '__main__':
    main()
