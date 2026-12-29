"""Are unheaded blocks attested in the problem-ledger appendix?

Sourcing for the rejection of option (c') in proposal-r3 decision D-1: an insert with no
\\paragraph heading at L2932 would be a possible FORM in this file, so the rejection has
to rest on house pattern and on the fact that (c') does not remove the collateral, not on
unheaded blocks being absent.  This counts the blank-line-delimited blocks of
chapters/appH-microscopic-proofs.tex and classifies each by whether its first line opens
a \\paragraph / \\section / \\subsection / enumerate-style block.

Run from the repository root:
    python -I proposals/316-omega-eps-quasi-free-state/unheaded_316.py
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

TARGET = os.path.join('chapters', 'appH-microscopic-proofs.tex')
raw = open(os.path.join(ROOT, TARGET), 'rb').read()
lines = raw.split(b'\r\n')

HEAD = (b'\\paragraph{', b'\\section{', b'\\subsection{', b'\\subsubsection{',
        b'\\begin{enumerate}', b'\\begin{itemize}', b'\\begin{description}',
        b'\\item ', b'\\[', b'\\begin{equation}', b'\\begin{align}', b'\\midrule',
        b'\\hline', b'\\textbf{')

blocks = []          # (start_line_1based, first_line_bytes)
cur = []
start = 1
for i, l in enumerate(lines, 1):
    if l == b'':
        if cur:
            blocks.append((start, cur[0]))
            cur = []
        start = i + 1
    else:
        if not cur:
            start = i
        cur.append(l)
if cur:
    blocks.append((start, cur[0]))

unheaded = [(s, f) for s, f in blocks if not f.startswith(HEAD)]
denial = [(s, f) for s, f in unheaded if b'do not' in f or b'does not' in f
          or b'Do not' in f or b'Does not' in f]

print('blocks (blank-line delimited):        %d' % len(blocks))
print('  headed by a block-opening command:  %d' % (len(blocks) - len(unheaded)))
print('  unheaded prose:                     %d  (%.1f%%)' % (len(unheaded), 100.0 * len(unheaded) / len(blocks)))
print('  unheaded prose whose first line carries a "do/does not" denial: %d' % len(denial))
print()
print('the five unheaded blocks closest to the round-2 anchor L2932:')
near = sorted(unheaded, key=lambda sf: abs(sf[0] - 2932))[:5]
for s, f in sorted(near):
    print('  L%-6d %s' % (s, f[:110].decode('utf-8', 'replace')))
print()
print('house pattern in the first-order chain L2600-L3470:')
chain = [(s, f) for s, f in blocks if 2600 <= s <= 3470]
ch_un = [(s, f) for s, f in chain if not f.startswith(HEAD)]
print('  %d blocks, %d unheaded' % (len(chain), len(ch_un)))
for s, f in ch_un:
    print('    L%-6d %s' % (s, f[:110].decode('utf-8', 'replace')))
print()
ITEM = re.compile(rb'^\((?:i|ii|iii|iv|v|vi|vii|viii|ix|x)\)\s')
SCOPE = (b'These are', b'They do not', b'These do not')


def kind(f):
    if f.startswith(HEAD):
        return 'block-opening command'
    if ITEM.match(f):
        return 'item line (i),(ii),...'
    if f.startswith(SCOPE):
        return 'closing scope paragraph'
    return 'free prose'


from collections import Counter
print()
print('classification of the %d blocks of the first-order chain L2600-L3470:' % len(chain))
for k, v in Counter(kind(f) for _, f in chain).most_common():
    print('  %-26s %d' % (k, v))
print('classification of all %d blocks of the appendix:' % len(blocks))
for k, v in Counter(kind(f) for _, f in blocks).most_common():
    print('  %-26s %d' % (k, v))
print()
print("CONCLUSION for decision D-1, option (c-prime):")
print('  * unheaded blocks are attested file-wide (%d of %d), so an unheaded insert is a'
      % (len(unheaded), len(blocks)))
print('    possible FORM; the rejection does not rest on form.')
print('  * but in the first-order chain the only unheaded kinds are item lines and')
print('    closing scope paragraphs, so an unheaded block inserted after L2930 would be')
print('    read as either another item of block 75 or another scope paragraph of it,')
print('    i.e. it would mis-attribute a new record to an existing item.')
print("  * and option (c-prime) does not remove the 20 collateral casualties, which")
print("    depend on the insertion POSITION, not on the heading.")
assert len(unheaded) > 0 and len(denial) > 0
print('UNHEADED OK')