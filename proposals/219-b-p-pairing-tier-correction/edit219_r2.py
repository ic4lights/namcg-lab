"""Item 219 r2: replace-type tier corrections in appH (P1 of review 218-r1; m3 of review 217-r1),
revised per review 219-r1: E4 split into E4a (L2717, tier only) and E4b (L2721, transfer sentence); new E7 (L2922).

TeX backslash is written as '@' and converted with bytes([92]); the only backslashes in this file are in raw regex
literals (rb'...'), never in TeX text.
Every old string must occur exactly once in PRE and every new string zero times. Writes appH-spliced-r2.tex
(POST) and splice-r2.txt (edit table) into this folder only. Run from the repository root:
    python proposals/219-b-p-pairing-tier-correction/edit219_r2.py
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
 ('E4a', 'L2717 definition of rho_D: tier only ("defined with"); review 219-r1 Finding 1',
  T('@(H_-@), with the reflection @(P@) of the preceding paragraph: the integral over @(H_-@) glued to its image under @(P@).'),
  T('@(H_-@), defined with the reflection @(P@) of the preceding paragraph: the integral over @(H_-@) glued to its image under @(P@).')),
 ('E4b', 'L2721 transfer of the first-order replica data to P_* (from L2931), after the computation; review 219-r1 Finding 1',
  T('breaks these statements). Along these directions'),
  T('breaks these statements). Since @(@varpi@) is rotation-invariant, the same holds for @(@rho_D@) defined with @(P_@ast@), which has the same first-order replica data by the paragraph on Dirac fields and the reflection of the slice. Along these directions')),
 ('E5', 'L2748 Pairing: false for n_D Dirac fields with P (P1/m3); P_* for the whole content, P bosonic only',
  T('On the radial block class with the reflection @(P@) the reduced density matrix is the integral over the background and the statements above apply;'),
  T('On the radial block class the reduced density matrix defined with the pairing @(P_@ast@) of the paragraph on Dirac fields and the reflection of the slice is the integral over the background for the whole content, and the statements above apply; defined with the reflection @(P@) it is so for the bosonic sectors only, by that paragraph;')),
 ('E6', 'L2907 item-216 rho_D: tier (P1), "taken here to be"',
  T('@(@rho_D@) is the reduced density matrix on the wedge'),
  T('@(@rho_D@) is taken here to be the reduced density matrix on the wedge')),
 ('E7', 'L2922 item-216 Dirac sentence: "not examined here" (examined at L2931/L2939); review 219-r1 Finding 2',
  T('with the recorded gluings is not examined; for'),
  T('with the recorded gluings is not examined here; for')),
]

def cmds(b):
    from collections import Counter
    return Counter(re.findall(rb'\\[A-Za-z]+', b))

# positive control for the exactly-once anchor guard: a string occurring twice must be rejected
_dup = T('@(P@)')
assert pre.count(_dup) > 1
try:
    pk.replace_once(pre, _dup, b'X')
    print('CTRL-DEAD replace_once accepted a non-unique anchor'); sys.exit(1)
except Exception:
    print('CTRL-FIRED replace_once rejects non-unique anchor (count %d)' % pre.count(_dup))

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
    print('EDIT %s line %d applied exactly once (%+d B); backslash cmds delta %s; backslashes old %d new %d'
          % (tag, ln, len(new) - len(old), d, old.count(BS), new.count(BS)))

K = lambda *n: {(chr(92) + x): 1 for x in n}
EXP = {'E1': {}, 'E2': {}, 'E3': K('ast'), 'E4a': {}, 'E4b': K('varpi', 'rho', 'ast'), 'E5': K('ast'),
       'E6': {}, 'E7': {}}
EXPBS = {'E1': 0, 'E2': 0, 'E3': 5, 'E4a': 0, 'E4b': 9, 'E5': 3, 'E6': 0, 'E7': 0}
EXPLN = {'E1': 2701, 'E2': 2708, 'E3': 2715, 'E4a': 2717, 'E4b': 2721, 'E5': 2748, 'E6': 2907, 'E7': 2922}
for tag, ln, why, old, new, db, d in rows:
    assert d == EXP[tag], (tag, d)
    assert new.count(BS) - old.count(BS) == EXPBS[tag], (tag, new.count(BS) - old.count(BS))
    assert ln == EXPLN[tag], (tag, ln)
    po = (old.count(BS + b'('), old.count(BS + b')')); pn = (new.count(BS + b'('), new.count(BS + b')'))
    assert pn[0] == pn[1]
    print('  %s inline-math open/close before %s after %s' % (tag, po, pn))
print('total backslashes PRE %d POST %d (delta %d)' % (pre.count(BS), post.count(BS), post.count(BS) - pre.count(BS)))
assert post.count(BS) - pre.count(BS) == 17
for tag, ln, why, old, new, db, d in rows:
    assert all(32 <= c < 127 for c in new), (tag, 'control or non-ascii byte in new span')
ctl = sum(1 for c in post if c < 32 and c not in (9, 10, 13)) - sum(1 for c in pre if c < 32 and c not in (9, 10, 13))
assert ctl == 0, ctl
# positive control for the control-byte scan
assert sum(1 for c in (b'a' + bytes([13 - 1]) + b'b') if c < 32 and c not in (9, 10, 13)) == 1
print('CTRL-FIRED control-byte scan counts an injected 0x0C')
assert not post.startswith(bytes([0xEF, 0xBB, 0xBF]))
assert post.count(b'\r\n') == pre.count(b'\r\n') and post.count(b'\n') == pre.count(b'\n'), 'line count changed'
assert len(re.findall(rb'(?<!\r)\n', post)) == len(re.findall(rb'(?<!\r)\n', pre))
print('0 new control bytes in POST; CRLF count unchanged (%d); line count unchanged' % post.count(b'\r\n'))

starts = sorted(set(pk.line_of(post, post.index(r[4])) for r in rows))
assert starts == [2701, 2708, 2715, 2717, 2721, 2748, 2907, 2922], starts
lines = post.split(b'\r\n')
block = b''.join(lines[n - 1] + b'\r\n' for n in starts)
cfg = pk.GuardConfig(start=None, closer=None, closer_token=None, cite_keys=None)
pk.check_payload(block, cfg)
print('guarded lines (POST):', starts)

open(os.path.join(HERE, 'appH-spliced-r2.tex'), 'wb').write(post)
with open(os.path.join(HERE, 'splice-r2.txt'), 'w', encoding='ascii', newline='\n') as f:
    f.write('PRE  sha1 %s %d B\nPOST sha1 %s %d B (delta %+d), lines %d\n\n'
            % (pk.sha1(pre), len(pre), pk.sha1(post), len(post), len(post) - len(pre), post.count(b'\r\n')))
    for tag, ln, why, old, new, db, d in rows:
        f.write('%s  line %d  (%+d B)  %s\n  OLD: %s\n  NEW: %s\n\n' % (tag, ln, db, why, old.decode(), new.decode()))
print('PRE  sha1 %s %d B' % (pk.sha1(pre), len(pre)))
print('POST sha1 %s %d B (delta %+d)' % (pk.sha1(post), len(post), len(post) - len(pre)))
