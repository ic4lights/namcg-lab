"""Item 219 r1: replace-type tier corrections in appH (P1 of review 218-r1; m3 of review 217-r1).

TeX backslash is written as '@' and converted with bytes([92]); the only backslashes in this file are in raw regex
literals (rb'...'), never in TeX text.
Every old string must occur exactly once in PRE and every new string zero times. Writes appH-spliced-r1.tex
(POST) and splice-r1.txt (edit table) into this folder only. Run from the repository root:
    python proposals/219-b-p-pairing-tier-correction/edit219_r1.py
"""
import hashlib, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk

BS = bytes([92])
T = lambda s: s.encode('ascii').replace(b'@', BS)
PRE_SHA, PRE_LEN = '6d3f5fcc7065e53bec982651106bb991ba56c1a0', 1334514
pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA, length=PRE_LEN)

EDITS = [
 ('E1', 'L2701 Reflection of the slice, first sentence: tier (P1); verbatim review-218-r1 wording',
  T('is the Gaussian integral over that half-space glued to its image under the reflection @(P@colon x^2@mapsto-x^2@) of the chart and the matrix index.'),
  T('is taken here to be the Gaussian integral over that half-space glued to its image under the reflection @(P@colon x^2@mapsto-x^2@) of the chart and the matrix index; which pairing gives the conjugate of that state is treated in the paragraph on the conjugate of the half-space state.')),
 ('E2', 'L2708 connection sector: tier (P1), "taken here to be"',
  T('so its reduced density matrix is the integral over the background doubled by @(P@)'),
  T('so its reduced density matrix is taken here to be the integral over the background doubled by @(P@)')),
 ('E3', 'L2715 DtN conclusion: re-scope to the two pairings computed; P_* comparison not made (P1)',
  T('For these directions the integral over the background is therefore not the reduced density matrix of the connection sector.'),
  T('For these directions the integral over the background is therefore not the reduced density matrix of the connection sector defined with @(P@) or with the reflection of the chart alone; the comparison for the pairing @(P_@ast@) of the paragraph on the conjugate of the half-space state is not made here.')),
 ('E4', 'L2717 definition of rho_D: tier ("defined with"); transfer to P_* recorded from L2931',
  T('@(H_-@), with the reflection @(P@) of the preceding paragraph: the integral over @(H_-@) glued to its image under @(P@).'),
  T('@(H_-@), defined with the reflection @(P@) of the preceding paragraph: the integral over @(H_-@) glued to its image under @(P@). Since @(@varpi@) is rotation-invariant, @(@rho_D@) defined with @(P_@ast@) has the same first-order replica data, by the paragraph on Dirac fields and the reflection of the slice.')),
 ('E5', 'L2748 Pairing: false for n_D Dirac fields with P (P1/m3); P_* for the whole content, P bosonic only',
  T('On the radial block class with the reflection @(P@) the reduced density matrix is the integral over the background and the statements above apply;'),
  T('On the radial block class the reduced density matrix defined with the pairing @(P_@ast@) of the paragraph on Dirac fields and the reflection of the slice is the integral over the background for the whole content, and the statements above apply; defined with the reflection @(P@) it is so for the bosonic sectors only, by that paragraph;')),
 ('E6', 'L2907 item-216 rho_D: tier (P1), "taken here to be"',
  T('@(@rho_D@) is the reduced density matrix on the wedge'),
  T('@(@rho_D@) is taken here to be the reduced density matrix on the wedge')),
]

def cmds(b):
    from collections import Counter
    return Counter(re.findall(rb'\\[A-Za-z]+', b))

post = pre
rows = []
for tag, why, old, new in EDITS:
    assert pre.count(old) == 1, (tag, 'old count in PRE', pre.count(old))
    assert pre.count(new) == 0 and post.count(new) == 0, (tag, 'new already present')
    i = post.index(old)
    ln = pk.line_of(post, i)
    post = pk.replace_once(post, old, new)
    assert post.count(new) == 1 and post.count(old) == 0
    d = cmds(new); d.subtract(cmds(old)); d = {k.decode(): v for k, v in d.items() if v}
    rows.append((tag, ln, why, old, new, len(new) - len(old), d))
    print('EDIT %s line %d applied exactly once (%+d B); backslash cmds delta %s' % (tag, ln, len(new) - len(old), d))

# exact per-command deltas (commands matched as backslash+letters; inline-math delimiters counted separately)
K = lambda *n: {(chr(92) + x): 1 for x in n}
EXP = {'E1': {}, 'E2': {}, 'E3': K('ast'), 'E4': K('varpi', 'rho', 'ast'), 'E5': K('ast'), 'E6': {}}
for tag, ln, why, old, new, db, d in rows:
    assert d == EXP[tag], (tag, d)
    po = (old.count(BS + b'('), old.count(BS + b')')); pn = (new.count(BS + b'('), new.count(BS + b')'))
    print('  %s inline-math open/close before %s after %s' % (tag, po, pn))
print('total backslashes PRE %d POST %d (delta %d)' % (pre.count(BS), post.count(BS), post.count(BS) - pre.count(BS)))
# E3: two inline pairs (4) + ast = 5; E4: three inline pairs (6) + varpi, rho, ast = 9; E5: one pair (2) + ast = 3
assert post.count(BS) - pre.count(BS) == 5 + 9 + 3, post.count(BS) - pre.count(BS)
# control bytes / EOL / BOM in the new spans and in POST overall
for tag, ln, why, old, new, db, d in rows:
    assert all(32 <= c < 127 for c in new), (tag, 'control or non-ascii byte in new span')
assert not post.startswith(bytes([0xEF, 0xBB, 0xBF]))
assert post.count(b'\r\n') == pre.count(b'\r\n') and post.count(b'\n') == pre.count(b'\n'), 'line count changed'
assert len(re.findall(rb'(?<!\r)\n', post)) == len(re.findall(rb'(?<!\r)\n', pre))
print('0 control bytes in new spans; CRLF count unchanged (%d); line count unchanged' % post.count(b'\r\n'))

# kit guards on the full modified lines (each with its CRLF): hygiene + positive controls
starts = sorted(set(pk.line_of(post, post.index(r[4])) for r in rows))
lines = post.split(b'\r\n')
block = b''.join(lines[n - 1] + b'\r\n' for n in starts)
cfg = pk.GuardConfig(start=None, closer=None, closer_token=None, cite_keys=None)
pk.check_payload(block, cfg)
print('guarded lines (POST):', starts)

open(os.path.join(HERE, 'appH-spliced-r1.tex'), 'wb').write(post)
with open(os.path.join(HERE, 'splice-r1.txt'), 'w', encoding='ascii', newline='\n') as f:
    f.write('PRE  sha1 %s %d B\nPOST sha1 %s %d B\n\n' % (pk.sha1(pre), len(pre), pk.sha1(post), len(post)))
    for tag, ln, why, old, new, db, d in rows:
        f.write('%s  line %d  (%+d B)  %s\n  OLD: %s\n  NEW: %s\n\n' % (tag, ln, db, why, old.decode(), new.decode()))
print('PRE  sha1 %s %d B' % (pk.sha1(pre), len(pre)))
print('POST sha1 %s %d B (delta %+d)' % (pk.sha1(post), len(post), len(post) - len(pre)))
