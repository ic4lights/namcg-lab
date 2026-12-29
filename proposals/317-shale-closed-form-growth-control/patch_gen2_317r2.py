"""Second byte-patch of gen_317r2.py: fix S2 (the anchor is a line prefix, not a whole line)
and S4 (heading positions must come from file order, not from p.index of a repeated line).

Run:  python -I proposals/317-shale-closed-form-growth-control/patch_gen2_317r2.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gen_317r2.py')

OLD_HEADS = r"""def _heads(p):
    return [l for l in p.split(CRLF) if l.startswith(b'\\paragraph{')]"""

NEW_HEADS = r"""def _heads_before(p, a):
    \"\"\"Paragraph headings strictly before the anchor, in file order.\"\"\"
    ia = p.index(a)
    out, pos = [], 0
    for l in p.split(CRLF):
        if pos < ia and l.startswith(b'\\paragraph{'):
            out.append(l)
        pos += len(l) + len(CRLF)
    return out"""

OLD_S2 = r"""def s2_standalone(p, a):
    return sum(1 for l in p.split(CRLF) if l == a) == 1"""

NEW_S2 = r"""def s2_standalone(p, a):
    return sum(1 for l in p.split(CRLF) if l.startswith(a)) == 1"""

OLD_S4 = r"""    h = [x for x in _heads(p) if p.index(x) < p.index(a)]"""
NEW_S4 = r"""    h = _heads_before(p, a)"""

OLD_PB = r"""_pb_head = next(h for h in _heads(pre)
                if pre.index(h) > pre.index(b'\\section{Problem B')
                and pre.index(h) < pre.index(b'\\section{Problem C'))"""
NEW_PB = r"""_pb_head = _heads_before(pre, b'\\section{Problem B')[-1]"""

raw = open(P, 'rb').read()
if b'_heads_before' in raw:
    print('already patched')
    raise SystemExit(0)

for old, new in ((OLD_HEADS, NEW_HEADS), (OLD_S2, NEW_S2), (OLD_S4, NEW_S4), (OLD_PB, NEW_PB)):
    ob, nb = old.encode(), new.encode()
    assert raw.count(ob) == 1, (raw.count(ob), old[:60])
    raw = raw.replace(ob, nb, 1)

open(P, 'wb').write(raw)
print('patched gen_317r2.py (S2 prefix, S4 file-order headings)')