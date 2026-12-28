"""Build and guard the round-2 payload for package 316 and splice it into appH.

Run from the repository root:
    python proposals/316-omega-eps-quasi-free-state/build_316r2.py

Writes:
    proposals/316-omega-eps-quasi-free-state/payload_316r2.tex   (CRLF, the integration payload)
    scratch/appH_316r2_post.tex                                   (POST, for the compile certificate)

Touches no repository file.
"""
import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
sys.path.insert(0, HERE)

import payload_kit as kit  # noqa: E402

APP = 'chapters/appH-microscopic-proofs.tex'
SRC = os.path.join(HERE, 'payload_316r2_src.tex')
OUT = os.path.join(HERE, 'payload_316r2.tex')
POST = os.path.join(ROOT, 'scratch', 'appH_316r2_post.tex')

APP_SHA = '95739b4894a77917ce6d6801e3b4afec0a6b314d44a96efc3f9014a81f028ff2'

CRLF = b'\r\n'


def sha(b):
    return hashlib.sha256(b).hexdigest()


# ------------------------------------------------------------------ payload bytes

src = open(SRC, 'rb').read()
assert b'\r' not in src, 'source must be stored with LF only'
payload = kit.to_crlf_payload(src)
assert payload.endswith(b'\r\n\r\n')
open(OUT, 'wb').write(payload)

diff = kit.escape_survival(src, payload)
assert not diff, 'escape survival: %r' % diff
print('escape-survival: identical command multiset (src LF vs payload CRLF)')

# ------------------------------------------------------------------ custom guards
# The kit's max_inline=90 and allow_inline_split=False are stricter than appH itself:
# scratch/measure316.py measures 124 inline bodies > 90 B (max 176 B) and 68 CRLF lines
# that split \( ... \) in appH.  Both are relaxed below with the compile certificate as
# the real right-margin check; the kit's own long-inline positive control still fires
# against the raised limit.

FORBID = [
    ('M6-bare-beta-epsilon', rb'\\beta_\\epsilon(?!\^)'),
    ('M6-J-zero', rb'J_\{?0\}?'),
    ('M6-mathcal-H-minus', rb'\\mathcal H_-'),
]

# "must contain" clauses: each records a required revision (M2/M4/M5/m6) or the scope close.
REQUIRE = [
    ('M5-finite-size', b'At every finite matrix size'),
    ('M5-no-continuum', b'does not take the continuum limit of the sum'),
    ('M2-ranges-stated', b'over the ranges'),
    ('M2-d23-one-site', b'keeps the separation at'),
    ('M2-d1-half-site', b'within half a lattice spacing of'),
    ('m6-referent', b'item~(ii) of the third preceding paragraph'),
    ('scope-close', b'closes nothing in'),
    ('M4-no-divergence', b'increases under refinement'),
]


def custom_ok(p):
    bad = []
    for name, rx in FORBID:
        if re.search(rx, p):
            bad.append(name)
    for name, s in REQUIRE:
        if p.count(s) != 1:
            bad.append('require:' + name)
    return bad


def custom_controls(p):
    c = {}
    for name, rx in FORBID:
        if name == 'M6-J-zero':
            c[name] = kit._inject(p, b' \\(J_0\\) ')
        elif name == 'M6-bare-beta-epsilon':
            c[name] = kit._inject(p, b' \\(\\beta_\\epsilon\\) ')
        else:
            c[name] = kit._inject(p, b' \\(\\mathcal H_-\\) ')
    for name, s in REQUIRE:
        c['require:' + name] = p.replace(s, b'', 1)
    return c


bad = custom_ok(payload)
print('custom guards: ' + ('CLEAN' if not bad else repr(bad)))
assert not bad, bad
dead = []
for name, mut in custom_controls(payload).items():
    fired = name in custom_ok(mut)
    print('CTRL-%s %s' % ('FIRED' if fired else 'DEAD', name))
    if not fired:
        dead.append(name)
assert not dead, 'dead custom guard(s): %r' % dead

# ------------------------------------------------------------------ kit guards

cfg = kit.GuardConfig(
    start=b'\\paragraph{',
    closer=None,
    closer_token=None,
    labels=kit.chapter_labels(),
    cite_keys=None,
    ascii_only=True,
    allow_new_labels=False,
    max_inline=176,            # = the longest inline body already in appH (measure316.py);
                                # this payload's longest is 129 B.  The operative margin check
                                # is the compile certificate, not this byte proxy.
    allow_inline_split=True,   # appH splits \( ... \) on 68 lines; see measure316.py
    token_counts={rb'\beta_\epsilon': 3},
)
kit.check_payload(payload, cfg)

# ------------------------------------------------------------------ anchor and splice

pre = open(os.path.join(ROOT, APP), 'rb').read()
assert sha(pre) == APP_SHA, 'appH pin mismatch: %s' % sha(pre)
print('PRE   %s  %d B' % (sha(pre), len(pre)))

lines = pre.split(CRLF)
anchor = lines[2932 - 1]
assert pre.count(anchor) == 1, 'anchor occurs %d times' % pre.count(anchor)
# m6: verify the referent structurally, not by line number.  Splitting the text before
# the anchor on blank lines gives the paragraph blocks; from the insertion point the
# third preceding block must open with item (ii) "Modes with b_2=0".
_i = pre.index(anchor)
_paras = [q for q in pre[:_i].split(CRLF + CRLF) if q.strip()]
_third = _paras[-3].lstrip()
assert _third.startswith(b'(ii) \\emph{Modes with \\(b_2=0\\).}'), _third[:80]
print('m6 referent: 3rd preceding paragraph opens with', _third[:44].decode())
print('        (1st/2nd precede it: %r / %r)' % (_paras[-1].lstrip()[:34].decode('utf-8','replace'),
                                                 _paras[-2].lstrip()[:34].decode('utf-8','replace')))
print('anchor PRE line 2932, %d B, count 1: %s' % (len(anchor), anchor.decode('utf-8')[:90]))

post = kit.splice_before(pre, anchor, payload)
kit.splice_report(pre, payload, post, anchor)
print('POST  sha256 %s  %d B  delta +%d' % (sha(post), len(post), len(post) - len(pre)))
assert post.count(anchor) == 1 and post.count(payload) == 1
assert len(post) == len(pre) + len(payload)

os.makedirs(os.path.dirname(POST), exist_ok=True)
open(POST, 'wb').write(post)
print('wrote %s' % os.path.relpath(POST, ROOT))
print('BUILD OK')