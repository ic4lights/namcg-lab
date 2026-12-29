"""Build and guard the round-3 payload for package 316 and splice it into appH.

Run from the repository root:
    python -I proposals/316-omega-eps-quasi-free-state/build_316r3.py

Round-3 changes relative to build_316r2.py (review-r2 findings B1, B2, M1, m1, m2):

  B1  r2's REQUIRE entry `m6-referent` pinned the string
      "item~(ii) of the third preceding paragraph" and its structural check split the text
      before the anchor on blank lines and asserted on `_paras[-3]`.  Both were wrong: the
      appendix counts `\\paragraph` blocks, so the first preceding block of L2932 is P_g
      item (ii) "Modes with b_2=0", not the third.  r3 carries no ordinal referent at all
      (finding B2, option (b)), so the whole class is now FORBIDDEN by a guard whose
      positive control injects "the third preceding paragraph".

  B2  the anchor moves from L2932 to L3089 and the payload names its referent by topic.
      The zero-collateral claim is checked empirically by importing ords_316 and running the
      insertion simulation at BOTH anchors: L2932 must report a non-zero casualty set
      (positive control - the test can fail) and L3089 must report zero.

  M1  the unsupported "Hilbert--Schmidt norm in the one-particle metric" gloss is deleted;
      both phrases are now FORBIDDEN.

  m1  "quadratic in epsilon" becomes "behaves as epsilon^2 to leading order"; required.

  m2  the duplicated closing clause "and closes nothing in Problem~A" is dropped; the phrase
      "closes nothing in" is now FORBIDDEN and the payload's own scope close is required.

Writes:
    proposals/316-omega-eps-quasi-free-state/payload_316r3.tex   (CRLF, the integration payload)

Writes nothing else.  No repository file is touched and no scratch/ file is used; the POST
bytes are recomputed independently by cert_316r3.py from PRE and this payload.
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
import ords_316 as ords    # noqa: E402

APP = 'chapters/appH-microscopic-proofs.tex'
SRC = os.path.join(HERE, 'payload_316r3_src.tex')
OUT = os.path.join(HERE, 'payload_316r3.tex')

APP_SHA = '95739b4894a77917ce6d6801e3b4afec0a6b314d44a96efc3f9014a81f028ff2'
ANCHOR_LINE = 3089          # review-r2 B2 option (b): zero-collateral re-anchor
CTRL_ANCHOR_LINE = 2932     # the r2 anchor, kept only as a positive control
REFERENT_PHRASE = rb'the slice, the momenta and the state on the range of \(P_\omega\) at first order'
CRLF = b'\r\n'


def sha(b):
    return hashlib.sha256(b).hexdigest()


# ------------------------------------------------------------------ payload bytes

src = open(SRC, 'rb').read()
assert b'\r' not in src, 'source must be stored with LF only'
payload = kit.to_crlf_payload(src)
assert payload.endswith(b'\r\n\r\n')
assert payload == ords.payload_crlf().encode('utf-8'), 'ords_316 and this build disagree on the payload'
open(OUT, 'wb').write(payload)

diff = kit.escape_survival(src, payload)
assert not diff, 'escape survival: %r' % diff
print('escape-survival: identical command multiset (src LF vs payload CRLF)')
print('payload %d B, %d content lines + 1 blank, %d CRLF'
      % (len(payload), payload.count(CRLF) - 1, payload.count(CRLF)))

# ------------------------------------------------------------------ payload guards

ORD_WORDS = (b'first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth'
             b'|eleventh|twelfth|one|two|three|four|five|six|seven|eight|nine|ten')

FORBID = [
    ('M6-bare-beta-epsilon', rb'\\beta_\\epsilon(?!\^)'),
    ('M6-J-zero', rb'J_\{?0\}?'),
    ('M6-mathcal-H-minus', rb'\\mathcal H_-'),
    # B1 + B2: the payload must carry no ordinal paragraph reference at all, so that it is
    # neither a casualty of a future insertion nor a cause of one.
    ('B1-no-ordinal-referent', rb'(?:' + ORD_WORDS + rb')\s+preceding\s+paragraph'),
    # M1: the gloss deleted in r3 named a metric that occurs nowhere in the manuscript.
    ('M1-no-hs-gloss', rb'Hilbert--Schmidt'),
    ('M1-no-oneparticle-metric', rb'one-particle metric'),
    # m2: the clause duplicating appH L2930 is dropped.
    ('m2-no-dup-close', rb'closes nothing in'),
]

INJECT = {
    'M6-bare-beta-epsilon': rb' \(\beta_\epsilon\) ',
    'M6-J-zero': rb' \(J_0\) ',
    'M6-mathcal-H-minus': rb' \(\mathcal H_-\) ',
    'B1-no-ordinal-referent': rb' item~(ii) of the third preceding paragraph, ',
    'M1-no-hs-gloss': rb' the Hilbert--Schmidt norm of \(\beta_\epsilon\) ',
    'M1-no-oneparticle-metric': rb' in the one-particle metric of \(\omega_0\) ',
    'm2-no-dup-close': rb', and closes nothing in Problem~A.',
}

# REQUIRE: "must contain" clauses.  Each is a raw substring inside ONE source line, so the
# positive control is a single-site deletion from the real payload.
REQUIRE = [
    ('scope-heading', b'not closure'),
    ('B2-referent-head', b'item~(ii) of the paragraph on the slice, the momenta and'),
    ('B2-referent-tail', b'the state on the range of \\(P_\\omega\\) at first order, with'),
    ('M5-finite-size', b'At every finite matrix size'),
    ('m1-leading-order', b'behaves as \\(\\epsilon^2\\) to leading order on the range computed'),
    ('M2-ranges-stated', b'ranges computed (\\(n\\le256\\) in one dimension'),
    ('M4-no-divergence', b'increases under refinement'),
    ('M2-d23-one-site', b'keeps the separation at'),
    ('M2-d1-half-site', b'within half a lattice spacing of'),
    ('M5-no-continuum', b'does not take the continuum limit of the sum'),
    ('m2-scope-close', b'not treat \\(b_2\\neq0\\) or orders beyond the first.'),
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
    for name, _ in FORBID:
        c[name] = kit._inject(p, INJECT[name])
    for name, s in REQUIRE:
        c['require:' + name] = p.replace(s, b'', 1)
    return c


bad = custom_ok(payload)
print('custom guards: ' + ('CLEAN' if not bad else repr(bad)))
assert not bad, bad
ctrls = custom_controls(payload)
dead = []
for name in [n for n, _ in FORBID] + ['require:' + n for n, _ in REQUIRE]:
    fired = name in custom_ok(ctrls[name])
    print('CTRL-%s %s' % ('FIRED' if fired else 'DEAD', name))
    if not fired:
        dead.append(name)
assert not dead, 'dead custom guard(s): %r' % dead
print('custom positive controls: %d fired, 0 dead' % len(ctrls))

# ------------------------------------------------------------------ PRE and anchor

pre = open(os.path.join(ROOT, APP), 'rb').read()
assert sha(pre) == APP_SHA, 'appH pin mismatch: %s' % sha(pre)
print('PRE   %s  %d B' % (sha(pre), len(pre)))

lines = pre.split(CRLF)
anchor = lines[ANCHOR_LINE - 1]
assert pre.count(anchor) == 1, 'anchor occurs %d times' % pre.count(anchor)
print('anchor L%d, %d B, count 1: %s' % (ANCHOR_LINE, len(anchor), anchor.decode()[:92]))

# ------------------------------------------------------------------ structural checks
# Every check takes (pre_bytes, anchor_bytes) and a mutated argument that must make it
# fail.  A guard that cannot fail is not a guard.

def _sec_head(p, i):
    j = p[:i].rfind(b'\\section{')
    return (j, p[j:j + 60]) if j >= 0 else (-1, b'')


def _heads(p):
    return [l for l in p.split(CRLF) if l.startswith(b'\\paragraph{')]


def _drop_they_do_not(p):
    """Control mutation: delete every line before the anchor that opens with 'They do not'."""
    i = p.index(anchor)
    out = [l for l in p[:i].split(CRLF) if not l.startswith(b'They do not')]
    return CRLF.join(out) + CRLF + p[i:]


def _block_before(p, a):
    i = p.index(a)
    before = p[:i - 4]
    return before[before.rfind(CRLF + CRLF) + 4:]


def s1_unique(p, a):
    return p.count(a) == 1


def s2_block_opening(p, a):
    ls = p.split(CRLF)
    return sum(1 for l in ls if l == a) == 1 and a.startswith(b'\\paragraph{')


def s3_blank_before(p, a):
    i = p.index(a)
    return p[i - 4:i] == CRLF + CRLF


def s4_problem_a(p, a):
    j, head = _sec_head(p, p.index(a))
    return j > 0 and b'Problem A' in head


def s5_scope_close(p, a):
    tail = _block_before(p, a)
    return tail.count(b'They do not') >= 1 and b'not closure' not in tail


def s6_referent_unique(p, a, phrase=None):
    # case-insensitive: the payload says "the paragraph on the slice, ..." mid-sentence,
    # the heading it names opens with a capital "The slice, ...".
    ph = (REFERENT_PHRASE if phrase is None else phrase).lower()
    return sum(1 for h in _heads(p) if ph in h.lower()) == 1


def s7_no_covariance_between(p, a, lo=None):
    lo = CTRL_ANCHOR_LINE if lo is None else lo
    seg = CRLF.join(lines[lo - 1:ANCHOR_LINE - 1])
    return seg.count(b'covarianc') == 0


def _collateral(p, a):
    text = p.decode('utf-8')
    ls, st = ords.parse(text)
    a = a.decode('utf-8') if isinstance(a, bytes) else a
    ln = next((i for i, l in enumerate(ls, 1) if l == a), None)
    assert ln is not None, 'anchor not a PRE line'
    h = ords.containing(st, ln)
    assert st[h] == ln
    ch, npl, _, _, _, own = ords.empirical(ls, st, ln, ords.payload_crlf())
    an = ords.analytic_refs(ls, st, h)
    assert sorted((c['pre_line'], c['text'], c['N']) for c in ch) == \
           sorted((r['line'], r['text'], r['N']) for r in an), 'empirical/analytic disagree'
    return ch, own


def s8_zero_collateral(p, a):
    ch, own = _collateral(p, a)
    assert not own, 'the payload carries an ordinal reference'
    return len(ch) == 0


# (name, predicate, control description, control argument pair)
_prose_after_anchor = lines[ANCHOR_LINE]              # L3090, prose inside the same block
_sec_b = pre.index(b'\\section{Problem B')
_pb_head = next(h for h in _heads(pre)
                if pre.index(h) > _sec_b and pre.index(h) < pre.index(b'\\section{Problem C'))

CHECKS = [
    ('S1-anchor-unique', s1_unique,
     'same anchor with a second copy of the anchor line appended at EOF',
     (pre + CRLF + anchor, anchor)),
    ('S2-anchor-is-a-standalone-block-opening', s2_block_opening,
     'the anchor line prefixed with "XX " on the same line',
     (pre.replace(anchor, b'XX ' + anchor, 1), anchor)),
    ('S3-anchor-preceded-by-blank', s3_blank_before,
     'one CRLF of the blank line before the anchor deleted',
     (pre[:pre.index(anchor) - 2] + pre[pre.index(anchor):], anchor)),
    ('S4-anchor-in-problem-A', s4_problem_a,
     'the same predicate at a paragraph opening inside Problem B',
     (pre, _pb_head)),
    ('S5-preceding-block-closes-with-scope', s5_scope_close,
     'every "They do not ..." line deleted from the block before the anchor',
     (_drop_they_do_not(pre), anchor)),
    ('S6-referent-findable', s6_referent_unique,
     'predicate run with the non-unique phrase "the slice" (7 headings match)',
     (pre, anchor)),
    ('S7-no-intervening-covariance-assertion', s7_no_covariance_between,
     'segment widened back to L2600, which does contain covariance assertions',
     (pre, anchor)),
    ('S8-zero-collateral', s8_zero_collateral,
     'the same simulation at the r2 anchor L%d (must report casualties)' % CTRL_ANCHOR_LINE,
     (pre, lines[CTRL_ANCHOR_LINE - 1])),
]

print('\nstructural checks (each with a mutated argument that must make it fail):')
struct_dead = []
for name, fn, desc, (cp, ca) in CHECKS:
    okp = bool(fn(pre, anchor))
    print('  %-44s PRE %s' % (name, 'PASS' if okp else 'FAIL'))
    if not okp:
        struct_dead.append(name + ':pre')
    kw = {}
    if name == 'S6-referent-findable':
        kw = dict(phrase=rb'the slice')
    elif name == 'S7-no-intervening-covariance-assertion':
        kw = dict(lo=2600)
        desc += ' -> %d covariance mentions' % CRLF.join(lines[2599:ANCHOR_LINE - 1]).count(b'covarianc')
    okc = bool(fn(cp, ca, **kw))
    print('      control: %s -> %s' % (desc, 'FIRED' if not okc else 'DEAD'))
    if okc:
        struct_dead.append(name + ':ctrl')
assert not struct_dead, 'dead structural guard(s): %r' % struct_dead
print('  guards total: %d custom + %d structural, every control firing'
      % (len(FORBID) + len(REQUIRE), len(CHECKS)))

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
                                # this payload's longest inline is well below it.  The
                                # operative margin check is the compile certificate.
    allow_inline_split=True,   # appH splits \( ... \) on 68 lines; see measure316.py
    token_counts={rb'\beta_\epsilon': 3},
)
kit.check_payload(payload, cfg)

# ------------------------------------------------------------------ splice

post = kit.splice_before(pre, anchor, payload)
kit.splice_report(pre, payload, post, anchor)
print('POST  sha256 %s  %d B  delta +%d' % (sha(post), len(post), len(post) - len(pre)))
assert post.count(anchor) == 1 and post.count(payload) == 1
assert len(post) == len(pre) + len(payload)

lp, lq = pre.split(CRLF), post.split(CRLF)
assert len(lq) == len(lp) + payload.count(CRLF)
nb_pre = sum(1 for l in lp if l.startswith(b'\\paragraph{'))
nb_post = sum(1 for l in lq if l.startswith(b'\\paragraph{'))
assert nb_post == nb_pre + 1
print('POST line count %d (+%d), paragraph blocks %d -> %d (+1)'
      % (len(lq), len(lq) - len(lp), nb_pre, nb_post))

# the payload's own referent must resolve, in POST, to the P_g block it names
post_lines = post.split(CRLF)
ins_line = next(i for i, l in enumerate(post_lines, 1)
                if l.startswith(b'\\paragraph{The first-order lift:'))
_ph = REFERENT_PHRASE.lower()
named = [i for i, l in enumerate(post_lines, 1)
         if l.startswith(b'\\paragraph{') and _ph in l.lower()]
assert len(named) == 1, 'the referent heading is not unique in POST: %r' % named
pre_named = [i for i, l in enumerate(lines, 1)
             if l.startswith(b'\\paragraph{') and _ph in l.lower()]
assert len(pre_named) == 1 and pre_named[0] == named[0], (
    'the referent block moved across the splice: PRE %r POST %r' % (pre_named, named))
assert ins_line == ANCHOR_LINE, 'payload heading is not at the anchor line: %d' % ins_line
print('payload heading at POST line %d (= the anchor); the block it names opens at '
      'POST line %d, unchanged from PRE' % (ins_line, named[0]))
print('BUILD OK')