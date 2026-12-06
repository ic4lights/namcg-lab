#!/usr/bin/env python3
"""Item 175 r1: build and guard the replacement bytes for ch13 eq:G-sss (G^theta_theta sign).

Run from the repository root:  python proposals/175-ch13-einstein-tensor-sign-correction/make175.py
Writes payload-r1.bin (the NEW bytes) into the proposal folder only.
"""
import os
import re
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk

HERE = os.path.dirname(os.path.abspath(__file__))
REL = 'chapters/ch13-cores-galaxies.tex'
PRE_SHA1, PRE_LEN = '5518b57e5f55e07325d8eb82c8a5a2b5b9863f98', 17259

# Stale text, as it stands at ch13 L50-51 (raw bytes; backslashes literal).
OLD = rb"  G^\theta{}_\theta" + b"\r\n" + rb"  =-\frac{rf''+2f'}{2r}." + b"\r\n"

pre = pk.read(REL, sha1=PRE_SHA1, length=PRE_LEN)
src = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
new = src.replace(b'\r\n', b'\n').rstrip(b'\n').replace(b'\n', b'\r\n') + b'\r\n'
print('OLD   sha1 %s  %d B' % (pk.sha1(OLD), len(OLD)))
print('NEW   sha1 %s  %d B' % (pk.sha1(new), len(new)))

# Kit guards (fragment of an existing display: no \paragraph start, no closer, no labels/refs).
cfg = pk.GuardConfig(start=None, closer=None, closer_token=None,
                     token_counts={b'\\theta': 2, b'\\frac': 1})
pk.check_payload(new, cfg)

# Backslash survival: source -> payload, and OLD -> NEW (only a sign may change).
d1 = pk.escape_survival(src, new)
d2 = pk.escape_survival(OLD, new)
print('escape-survival src->NEW: ' + ('OK' if not d1 else repr(d1)))
print('escape-survival OLD->NEW: ' + ('OK' if not d2 else repr(d2)))
assert not d1 and not d2
# Positive control: a non-raw string eats the backslash of \theta / \frac.
eaten = new.replace(b'\\theta', b'\theta', 1)
assert pk.escape_survival(src, eaten), 'escape-survival control DEAD'
print('CTRL-FIRED escape-survival (eaten backslash)')


# Item-specific guard: NEW equals OLD with exactly the one '=-' of the theta line turned into '='.
def sign_only(old, nw):
    return (len(old) - len(nw) == 1 and old.count(b'=-\\frac') == 1 and nw.count(b'=-') == 0
            and old.replace(b'=-\\frac', b'=\\frac', 1) == nw)


assert sign_only(OLD, new), 'NEW is not OLD with exactly one sign removed'
print('sign-only guard: CLEAN')
for name, mut in [('kept-minus', OLD),
                  ('extra-change', new.replace(b'2r', b'2 r')),
                  ('moved-minus', new.replace(b'{rf', b'{-rf'))]:
    fired = not sign_only(OLD, mut)
    print('CTRL-%s sign-only/%s' % ('FIRED' if fired else 'DEAD', name))
    assert fired

# Anchor sanity on PRE: OLD unique, NEW absent.
assert pre.count(OLD) == 1 and pre.count(new) == 0
print('PRE   sha1 %s  %d B; OLD count 1 at line %d; NEW count 0'
      % (pk.sha1(pre), len(pre), pk.line_of(pre, pre.index(OLD))))
assert re.search(rb'(?<!\r)\n', new) is None
open(os.path.join(HERE, 'payload-r1.bin'), 'wb').write(new)
print('wrote payload-r1.bin sha1 %s' % pk.sha1(new))
