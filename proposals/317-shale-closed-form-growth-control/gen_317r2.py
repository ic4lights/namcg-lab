"""Build and guard the round-2 integration payload of package 317 and splice it into appH.

Run from the repository root:
    python -I proposals/317-shale-closed-form-growth-control/gen_317r2.py

Round-2 changes relative to the round-1 DRAFT snippet (review-r1 findings):

  F1 (the only pre-integration text change)  the heading drops the workflow metadata
     "package 317" and carries the corrected wording VERBATIM from review-r1.md, which is
     extracted from that file's own fenced block rather than retyped here.

  optional tightening TAKEN  "positive definite on the support of \\(\\Xi\\)" becomes
     "let \\(\\Delta_\\Pi\\) be positive definite, so that \\(\\Delta_\\Pi^{-1/2}\\) exists,
      as in the identity above" - the gatekeeper's exact wording, offered in review-r1.
     Reason: the draft hypothesis does not literally justify the \\(\\Delta_\\Pi^{-1/2}\\)
     that the display itself writes; the accepted wording names the hypothesis in use.

  optional tightening NOT taken  "the mean number of the first-order lift" is kept.  The
     alternative wording is vocabulary polish only and would add a second positional
     backward referent to a paragraph inserted between two existing ones.

  Everything else in the snippet is byte-identical to the round-1 DRAFT, which the review
     re-derived and accepted verbatim ("All remaining snippet lines ... are accepted
     verbatim as drafted").  The snippet bytes are therefore EXTRACTED from proposal-r1.md
     by this script, never retyped, so a transcription drift is impossible.

Writes:
    proposals/317-shale-closed-form-growth-control/payload_317r2_src.tex  (LF, the source)
    proposals/317-shale-closed-form-growth-control/payload_317r2.tex      (CRLF, the payload)

Writes nothing else.  No repository file is touched; POST is recomputed independently by
cert_317r2.py from PRE and these payload bytes.
"""
import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))

import payload_kit as kit  # noqa: E402

APP = 'chapters/appH-microscopic-proofs.tex'
SRC = os.path.join(HERE, 'payload_317r2_src.tex')
OUT = os.path.join(HERE, 'payload_317r2.tex')
R1 = os.path.join(HERE, 'proposal-r1.md')
RV = os.path.join(HERE, 'review-r1.md')

APP_SHA = 'a9fad86c12d1333284b09478d7d31b7edb715187f4d6d1e1d1da3e378d13b417'
APP_LEN = 1790975
ANCHOR = b'\\paragraph{Overall sign of the tree-level transfer'
ANCHOR_LINE = 3124
CRLF = b'\r\n'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def fenced(path):
    """The single ```latex fenced block of a markdown file, as bytes (leading blank removed)."""
    t = open(path, 'rb').read()
    assert t.count(b'```latex') == 1, 'expected exactly one latex block in %s' % path
    body = t.split(b'```latex', 1)[1].split(b'```', 1)[0]
    assert body.startswith(b'\n'), 'block must start on its own line'
    return body[1:]


# ------------------------------------------------------------------ payload bytes

draft = fenced(R1)
head_new = fenced(RV)                        # the review's corrected heading, verbatim
assert head_new.endswith(b'\n') and head_new.count(b'\n') == 2, head_new
assert b'package' not in head_new and b'317' not in head_new, 'the review heading carries metadata'

OLD_HEAD = (b'\\paragraph{Closed form of the first-order mean number and its spectral '
            b'positivity (package 317;\n'
            b'established identity; growth still uncontrolled).}\n')
OLD_HYP = (b'be positive definite on\n'
           b'the support of \\(\\Xi\\). The coefficient of \\(\\epsilon^2\\) in the mean number '
           b'of the first-order\nlift equals')
NEW_HYP = (b'be positive definite,\n'
           b'so that \\(\\Delta_\\Pi^{-1/2}\\) exists, as in the identity above. The coefficient\n'
           b'of \\(\\epsilon^2\\) in the mean number of the first-order\nlift equals')

assert draft.count(OLD_HEAD) == 1, 'round-1 heading not found verbatim'
assert draft.count(OLD_HYP) == 1, 'round-1 hypothesis line not found verbatim'

src = draft.replace(OLD_HEAD, head_new, 1).replace(OLD_HYP, NEW_HYP, 1)
assert b'package' not in src and b'317' not in src, 'workflow metadata survived'
assert b'positive definite on' not in src, 'the untightened hypothesis survived'
assert src.count(b'as in the identity above') == 1

# the heading and the hypothesis sentence are the only sanctioned differences
r1_lines, new_lines = draft.split(b'\n'), src.split(b'\n')
assert len(new_lines) == len(r1_lines) + 1, 'line count %d -> %d' % (len(r1_lines), len(new_lines))
assert r1_lines[5:] == new_lines[6:], \
    'a line beyond the heading and the hypothesis sentence changed'


def wds(x):
    return re.sub(rb'\s+', b' ', x).strip()


w_old = wds(draft)
w_old = w_old.replace(b'(package 317; established identity; growth still uncontrolled).}',
                      b'(finite-size identity; growth still uncontrolled; not closure).}', 1)
w_old = w_old.replace(b'be positive definite on the support of \\(\\Xi\\).',
                      b'be positive definite, so that \\(\\Delta_\\Pi^{-1/2}\\) exists, '
                      b'as in the identity above.', 1)
assert w_old == wds(src), 'a word beyond the two sanctioned edits changed'
print('word-level invariant: nothing outside the heading and the hypothesis clause changed')
for i in range(3, 7):
    print('  r2 L%d (%3d B): %s' % (i, len(new_lines[i]), new_lines[i].decode()))
assert all(len(l) <= 100 for l in new_lines[:6]), [len(l) for l in new_lines[:6]]

open(SRC, 'wb').write(src)
assert b'\r' not in src
payload = kit.to_crlf_payload(src)
assert payload.endswith(b'\r\n\r\n')
open(OUT, 'wb').write(payload)

diff = kit.escape_survival(src, payload)
assert not diff, 'escape survival: %r' % diff
print('escape-survival: identical command multiset (src LF vs payload CRLF)')
print('payload %s  %d B, %d CRLF' % (sha(payload), len(payload), payload.count(CRLF)))

# the heading must be the review's, byte for byte
pl = payload.split(CRLF)
assert pl[:2] == head_new.rstrip(b'\n').split(b'\n'), 'the payload heading is not the review\'s'
print('heading matches review-r1 verbatim: %r' % pl[0].decode()[:60])

# ------------------------------------------------------------------ custom guards

FORBID = [
    ('F1-workflow-metadata', rb'(?i)\b(package|proposal|review|round)\b|item~?\s*\(?227'),
    ('F1-old-heading', rb'\(package 317;|established identity; growth still uncontrolled\)\.'),
    ('F7-no-uv-cutoff-claim', rb'(?i)\b(UV|ultraviolet)\b'),
    ('hypothesis-replaced', rb'positive definite on'),
    ('no-closure-word', rb'(?i)\b(closes|is now solved|is now derived)\b'),
]
INJECT = {
    'F1-workflow-metadata': b' (package 317)',
    'F1-old-heading': b' positivity (package 317; established identity; growth still uncontrolled).',
    'F7-no-uv-cutoff-claim': b' A UV cutoff would not absorb the growth. ',
    'hypothesis-replaced': b' be positive definite on the support of \\(\\Xi\\) ',
    'no-closure-word': b' This closes the argument. ',
}
# REQUIRE fragments are single-line substrings (the payload is CRLF, so a fragment that
# spans a line break would never match); each must occur exactly once.
REQUIRE = [
    ('F1-heading-line1', b'\\paragraph{Closed form of the first-order mean number and its spectral'),
    ('F1-heading-line2', b'positivity (finite-size identity; growth still uncontrolled; not closure).}'),
    ('opt-hypothesis-a', b'be positive definite,'),
    ('opt-hypothesis-b', b'so that \\(\\Delta_\\Pi^{-1/2}\\) exists, as in the identity above.'),
    ('closed-form-trace', b'C_2 &= \\tfrac12\\big[\\operatorname{Tr}(\\Xi^2)'),
    ('closed-form-square', b'\\tfrac14\\operatorname{Tr}\\Big['),
    ('closed-form-conj', b'\\tfrac12\\Big(\\|\\Delta_\\Pi^{1/4}\\Xi\\Delta_\\Pi^{-1/4}\\|_{\\mathrm F}^2'),
    ('spectral-final', b'C_2=\\tfrac12\\sum_{i<k}\\frac{(\\sqrt{\\lambda_i}-\\sqrt{\\lambda_k})^2}'
                       b'{\\sqrt{\\lambda_i\\lambda_k}}'),
    ('positivity', b'Hence \\(C_2\\ge0\\)'),
    ('no-leading-order-cancellation', b'admits no cancellation at leading order'),
    ('scope-no-continuum', b'does not take the continuum limit'),
    ('scope-no-growth-control', b'does not control the refinement growth'),
    ('scope-no-b2', b'does not treat \\(b_2\\neq0\\) or orders beyond the first.'),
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
assert sha(pre) == APP_SHA and len(pre) == APP_LEN, 'appH pin mismatch: %s %d B' % (sha(pre), len(pre))
print('PRE   %s  %d B  CRLF=%d' % (sha(pre), len(pre), pre.count(CRLF)))
assert pre.count(ANCHOR) == 1, 'anchor occurs %d times' % pre.count(ANCHOR)
lines = pre.split(CRLF)
assert lines[ANCHOR_LINE - 1].startswith(ANCHOR), 'anchor is not at line %d' % ANCHOR_LINE
print('anchor L%d occurs exactly once in the live bytes (%d B)'
      % (ANCHOR_LINE, len(lines[ANCHOR_LINE - 1])))

# ------------------------------------------------------------------ structural checks

def _heads_before(p, a):
    # paragraph headings strictly before the anchor, in file order
    ia = p.index(a)
    out, pos = [], 0
    for l in p.split(CRLF):
        if pos < ia and l.startswith(b'\\paragraph{'):
            out.append(l)
        pos += len(l) + len(CRLF)
    return out


def _drop_last_content_line(p, a):
    """Delete the last text line of the block immediately above the anchor."""
    i = p.index(a)
    j = p.rfind(CRLF + CRLF, 0, i)            # the blank line before the anchor
    k = p.rfind(CRLF, 0, j) + 2               # start of the last content line
    deleted = p[k:j]
    assert deleted.endswith(b'or orders beyond the first.'), deleted
    return p[:k] + p[j:]


def s1_unique(p, a):
    return p.count(a) == 1


def s2_standalone(p, a):
    return sum(1 for l in p.split(CRLF) if l.startswith(a)) == 1


def s3_blank_before(p, a):
    i = p.index(a)
    return p[i - 4:i] == CRLF + CRLF


def s4_preceding_block_is_item227(p, a):
    """The last paragraph heading before the anchor must open the item-227 block."""
    h = _heads_before(p, a)
    return bool(h) and h[-1].startswith(b'\\paragraph{The first-order lift:')


def s5_item227_denial_intact(p, a):
    """The item-227 closing denial must end the block immediately above the anchor."""
    i = p.index(a)
    before = p[:i - 4]
    tail = before[before.rfind(CRLF + CRLF) + 4:]
    return tail.rstrip().endswith(b'or orders beyond the first.')


def s6_join(p, a):
    """The payload must join the anchor keeping exactly one blank line, and add one block."""
    q = p.replace(a, PAYLOAD + a, 1)
    i = q.index(a)
    return (PAYLOAD.endswith(CRLF + CRLF) and q[i - 4:i] == CRLF + CRLF
            and CRLF * 3 not in q[max(0, i - len(PAYLOAD) - 4):i])


PAYLOAD = payload
_pb_head = _heads_before(pre, b'\\section{Problem B')[-1]

CHECKS = [
    ('S1-anchor-unique', s1_unique, 'the anchor line duplicated at EOF', (pre + CRLF + ANCHOR, ANCHOR)),
    ('S2-anchor-standalone-line', s2_standalone, 'the anchor prefixed with "XX " on its line',
     (pre.replace(ANCHOR, b'XX ' + ANCHOR, 1), ANCHOR)),
    ('S3-anchor-preceded-by-blank', s3_blank_before, 'one CRLF of the blank line deleted',
     (pre[:pre.index(ANCHOR) - 2] + pre[pre.index(ANCHOR):], ANCHOR)),
    ('S4-preceding-block-is-item227', s4_preceding_block_is_item227,
     'the predicate run at a paragraph heading inside Problem B', (pre, _pb_head)),
    ('S5-item227-denial-intact', s5_item227_denial_intact,
     'the item-227 denial line deleted from the block above the anchor',
     (_drop_last_content_line(pre, ANCHOR), ANCHOR)),
    ('S6-join-guard', s6_join, 'the payload tail CRLF removed (the join would lose the blank line)',
     (pre, ANCHOR)),
]

print('\nstructural checks (each with a mutated argument that must make it fail):')
struct_dead = []
for name, fn, desc, (cp, ca) in CHECKS:
    okp = bool(fn(pre, ANCHOR))
    print('  %-32s PRE %s' % (name, 'PASS' if okp else 'FAIL'))
    if not okp:
        struct_dead.append(name + ':pre')
    if name == 'S6-join-guard':
        PAYLOAD = payload[:-2]                       # positive control: corrupt the payload tail
    okc = bool(fn(cp, ca))
    if name == 'S6-join-guard':
        PAYLOAD = payload
    print('      control: %s -> %s' % (desc, 'FIRED' if not okc else 'DEAD'))
    if okc:
        struct_dead.append(name + ':ctrl')
assert not struct_dead, 'dead structural guard(s): %r' % struct_dead
print('  guards total: %d custom + %d structural, every control firing'
      % (len(FORBID) + len(REQUIRE), len(CHECKS)))

# ------------------------------------------------------------------ kit guards

longest_inline = max((len(m) for m in re.findall(rb'\\\((.*?)\\\)', payload, re.S)), default=0)
appH_inline = max((len(m) for m in re.findall(rb'\\\((.*?)\\\)', pre, re.S)), default=0)
print('longest inline math body: payload %d B, appH %d B' % (longest_inline, appH_inline))


def tk(p, tok):
    return len(re.findall(re.escape(tok) + rb'(?![A-Za-z])', p))


cfg = kit.GuardConfig(
    start=b'\\paragraph{',
    closer=b'or orders beyond the first.\r\n\r\n',
    closer_token=b'or orders beyond the first',
    labels=kit.chapter_labels(),
    cite_keys=None,
    ascii_only=True,
    allow_new_labels=False,
    max_inline=max(90, longest_inline),   # the operative margin check is the compile certificate
    allow_inline_split=False,             # every \( ... \) in the payload stays on one line
    token_counts={rb'\Delta_\Pi': tk(payload, rb'\Delta_\Pi'), rb'C_2': tk(payload, rb'C_2')},
)
kit.check_payload(payload, cfg)

# ------------------------------------------------------------------ splice

post = kit.splice_before(pre, ANCHOR, payload)
kit.splice_report(pre, payload, post, ANCHOR)
print('POST  sha256 %s  %d B  CRLF=%d  delta +%d'
      % (sha(post), len(post), post.count(CRLF), len(post) - len(pre)))
assert post == pre.replace(ANCHOR, payload + ANCHOR, 1), 'splice identity failed'
assert post == pre[:pre.index(ANCHOR)] + payload + pre[pre.index(ANCHOR):], 'slice identity failed'
assert len(post) == len(pre) + len(payload)
assert post.count(ANCHOR) == 1 and post.count(payload) == 1
assert post.count(CRLF) == pre.count(CRLF) + payload.count(CRLF)
nb_pre = sum(1 for l in pre.split(CRLF) if l.startswith(b'\\paragraph{'))
nb_post = sum(1 for l in post.split(CRLF) if l.startswith(b'\\paragraph{'))
assert nb_post == nb_pre + 1, 'paragraph-block accounting'
print('POST lines %d (+%d), paragraph blocks %d -> %d (+1)'
      % (len(post.split(CRLF)), post.count(CRLF) - pre.count(CRLF), nb_pre, nb_post))

plq = post.split(CRLF)
ins = next(i for i, l in enumerate(plq, 1)
           if l.startswith(b'\\paragraph{Closed form of the first-order'))
assert ins == ANCHOR_LINE, 'payload heading is not at the anchor line: %d' % ins
al = next(i for i, l in enumerate(plq, 1) if l.startswith(ANCHOR))
assert al == ins + len(payload.split(CRLF)) - 1, 'anchor did not move by the payload length'
print('payload heading at POST line %d (= the PRE anchor line %d); the anchor moves to line %d'
      % (ins, ANCHOR_LINE, al))

# right-margin proxy: payload line lengths against the manuscript's own wrapping
ll = [len(l) for l in src.decode('utf-8').split('\n') if l]
al = [len(l) for l in pre.decode('utf-8', 'replace').split('\r\n') if l]
print('payload line lengths: max %d, mean %.1f; appH: max %d, median %d'
      % (max(ll), sum(ll) / len(ll), max(al), sorted(al)[len(al) // 2]))
print('BUILD OK')