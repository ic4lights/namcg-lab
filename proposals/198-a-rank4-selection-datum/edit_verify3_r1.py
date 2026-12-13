# -*- coding: utf-8 -*-
"""Fix Part D of verify198_r1.py: the payload slice must run from the payload
heading to the FIRST closer occurrence AT OR AFTER the heading (the house
closer occurs 18 times in the whole chapter), not to the first closer in the
file.  File-based edit to avoid heredoc backslash collapse.
Run:  python -X utf8 proposals/198-a-rank4-selection-datum/edit_verify3_r1.py
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')
p = 'proposals/198-a-rank4-selection-datum/verify198_r1.py'
s = open(p, 'rb').read().decode('utf-8')

old = """    needles = [
        'The fourth-order term of the kinetic action, the all-orders invariance',
        'S_4=-\\\\frac{1}{4g_{\\\\mathrm{YM}}^2}',
        '2\\\\operatorname{Tr}\\\\bigl(\\\\varphi\\\\,\\\\mathsf k_{\\\\mu\\\\nu}^{(2)}\\\\,\\\\Delta_{\\\\mu\\\\nu}\\\\bigr)',
        'frac12\\\\operatorname{Tr}(\\\\Delta\\\\Delta)',
        'to be sought on the weight-flow or dictionary side',
        'These are an exact fourth-order term of the kinetic action',
        'and close nothing in Problem~A.',
    ]
    for nd in needles:
        check('D1 payload contains: %s' % nd[:48], s.count(nd) == 1,
              'count %d' % s.count(nd))
    for tok in ['Status:', 'CRITICAL PATH', 'PROGRAMME CONDITIONAL',
                '\\\\label{', '\\\\cite{']:
        check('D2 payload has no %s' % tok, tok not in s[s.find('The fourth-order term'):s.find('close nothing in Problem~A.')],
              'found' if tok in s[s.find('The fourth-order term'):s.find('close nothing in Problem~A.')] else 'absent')
    nref = s[s.find('The fourth-order term'):s.find('close nothing in Problem~A.')].count('\\\\ref{')
    check('D2 payload has exactly 2 \\\\ref (def:rhoD, def:Uent)', nref == 2,
          'count %d' % nref)"""

new = """    h = s.find('The fourth-order term of the kinetic action, the all-orders invariance')
    closer = 'and close nothing in Problem~A.'
    c = s.find(closer, h)
    assert h >= 0 and c > h, 'payload heading or closer not found in spliced file'
    pay = s[h:c + len(closer)]
    needles = [
        'The fourth-order term of the kinetic action, the all-orders invariance',
        'S_4=-\\\\frac{1}{4g_{\\\\mathrm{YM}}^2}',
        '2\\\\operatorname{Tr}\\\\bigl(\\\\varphi\\\\,\\\\mathsf k_{\\\\mu\\\\nu}^{(2)}\\\\,\\\\Delta_{\\\\mu\\\\nu}\\\\bigr)',
        'frac12\\\\operatorname{Tr}(\\\\Delta\\\\Delta)',
        'to be sought on the weight-flow or dictionary side',
        'These are an exact fourth-order term of the kinetic action',
        closer,
    ]
    for nd in needles:
        check('D1 payload contains: %s' % nd[:48], pay.count(nd) == 1,
              'count %d' % pay.count(nd))
    for tok in ['Status:', 'CRITICAL PATH', 'PROGRAMME CONDITIONAL',
                '\\\\label{', '\\\\cite{']:
        check('D2 payload has no %s' % tok, tok not in pay,
              'found' if tok in pay else 'absent')
    nref = pay.count('\\\\ref{')
    check('D2 payload has exactly 2 \\\\ref (def:rhoD, def:Uent)', nref == 2,
          'count %d' % nref)"""

assert s.count(old) == 1, 'Part D block not found exactly once (count %d)' % s.count(old)
s = s.replace(old, new)
open(p, 'wb').write(s.encode('utf-8'))
print('Part D slice fixed')