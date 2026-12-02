#!/usr/bin/env python3
"""One-shot patch: fix garbled D1 algebra lines in proposal-r1.md. Run with:
python -I proposals/157-a-h3-state-compatibility/patch_r1.py"""
p = 'proposals/157-a-h3-state-compatibility/proposal-r1.md'
s = open(p, encoding='utf-8').read()
bad = (
    'Reality: \\(VC=CV\\) reads \\(a_-(k,\\sigma)=\\overline{a_+(-k,-\\sigma)}\\); substituting,\n'
    '\\(\\rho(-k,\\sigma)=\\overline{a_+(-k,-\\sigma)}\\,\\overline{\\rho(k,-\\sigma)}\\!\\)! ... explicitly\n'
    '\\(\\rho(-k,\\sigma)=a_-(-k,\\sigma)\\overline{a_+(k,-\\sigma)}\n'
    '=\\overline{a_+(k,-\\sigma)}\\,\\overline{a_+(k,-\\sigma)}\\big|_{\\text{paired}}\\) - the exact\n'
    'statement verified mechanically is:'
)
good = (
    'Reality: \\(VC=CV\\) reads \\(a_-(k,\\sigma)=\\overline{a_+(-k,-\\sigma)}\\) (and\n'
    'conversely); substituting,\n'
    '\\(\\rho(-k,\\sigma)=a_-(-k,\\sigma)\\,\\overline{a_+(k,-\\sigma)}\n'
    '=\\overline{a_+(k,-\\sigma)}\\,a_-(k,\\sigma)=\\rho(k,\\sigma)\\), even under\n'
    '\\(k\\mapsto-k\\). The exact statement verified mechanically is:'
)
assert s.count(bad) == 1, 'bad block not found exactly once: count=%d' % s.count(bad)
s = s.replace(bad, good)
open(p, 'w', encoding='utf-8', newline='\r\n').write(s)
data = open(p, 'rb').read()
import hashlib
print('patched proposal-r1.md bytes', len(data), 'sha1', hashlib.sha1(data).hexdigest())
print('garbled-present', b'\\big|_{\\text{paired}}' in data)
