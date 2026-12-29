"""Build and guard the round-2 payload for package 318 and splice it into appH.

Run from the repository root:
    python -I proposals/318-a-smooth-boundary-cut-growth/build_318r2.py

This is the first payload of package 318 (round 1 was record-only).  The guards below
encode the three RESEARCHER-DECISION dispositions of review-r1 and the corrected
findings F1, F2, F3, F4, F8, F10:

  D1 (headline, option (b), absolute-value-first)
      The payload leads the growth data with the robust absolute statement: the
      smooth-profile C_2 is below the sharp-cut value at every computed size, with the
      ratio below 1 everywhere.  Fitted exponents are secondary and explicitly bounded:
      "not a bound, not a proof of convergence", sign moves with the separation rule.
      FORBID: "essentially constant" (F4), "much smaller", "derivation-grade".

  D2 (mechanism, replaced with corrected band fractions)
      The conjectured low-band mechanism is dropped.  The payload carries the corrected
      spectral-weight distribution (F3) with the causal link explicitly NOT established:
      "whether this distribution controls the fitted exponent is not established".
      FORBID: "identifies the mechanism", "real but resolvable", "established numerical".

  D3 (payload shipped, scoped)
      The paragraph is scoped to (i) the Richardson-verified closed-form extension to the
      smooth Xi (rel <= 3e-9) and (ii) CONDITIONAL/NUMERICAL growth data over the computed
      ranges, plus the F10 two-clause scoping of the no-cancellation class (outside the
      class in two clauses; class and statement unchanged) and the F1-corrected
      delta_s -> 0 limit behaviour (even-n deficit 35.7%; odd-n agreement as an identity).
      No conjectured mechanism.  Required tokens below pin each of these.

  F2  the unit convention "measured in lattice sites" is required, with the
      fixed-physical-width family named.

  Scope close: the house-style "closes nothing in Problem~A." (6 prior uses in appH),
  required as the closer token; the kit CLOSURE_CLAIM guard is on and passes.

Referent: "the paragraph on the closed form of the first-order mean number" resolves, by
topic, to the unique \\paragraph heading at PRE line 3124 ("Closed form of the first-order
mean number and its spectral ...").  No ordinal referent; S5/S6 check uniqueness and that
the splice does not move the referent block.

Anchor: PRE line 3147, the full line
    \\paragraph{Overall sign of the tree-level transfer of the quartic term on a constant
    background (not closure).}
(unique, preceded by a CRLF blank line).  The payload is inserted immediately before it,
i.e. directly after the item-228 block.

Writes:
    proposals/318-a-smooth-boundary-cut-growth/payload_318r2.tex   (CRLF, the integration payload)

Writes nothing else.  No repository file is touched; the POST bytes are recomputed
independently by cert_318r2.py from PRE and this payload.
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
SRC = os.path.join(HERE, 'payload_318r2_src.tex')
OUT = os.path.join(HERE, 'payload_318r2.tex')

APP_SHA = '679206c9dc85d4ef31d0068d3dd9545720831b7805226496967c6229b1bbd51c'
APP_BYTES = 1792406
APP_CRLF = 10772
ANCHOR_LINE = 3147
ANCHOR_PREFIX = b'\\paragraph{Overall sign of the tree-level transfer'
REFERENT_PHRASE = b'closed form of the first-order mean number'
CLOSER = b'closes nothing in Problem~A.\r\n\r\n'
CRLF = b'\r\n'


def sha(b):
    return hashlib.sha256(b).hexdigest()


# ------------------------------------------------------------------ payload bytes

src = open(SRC, 'rb').read()
assert b'\r' not in src, 'source must be stored with LF only'
payload = kit.to_crlf_payload(src)
assert payload.endswith(b'\r\n\r\n')
assert payload.startswith(b'\\paragraph{')
open(OUT, 'wb').write(payload)

diff = kit.escape_survival(src, payload)
assert not diff, 'escape survival: %r' % diff
print('escape-survival: identical command multiset (src LF vs payload CRLF)')
print('payload %d B, %d content lines + 1 blank, %d CRLF'
      % (len(payload), payload.count(CRLF) - 1, payload.count(CRLF)))

# ------------------------------------------------------------------ custom guards

FORBID = [
    # D2: the r1 "mechanism" language is dropped, not reclassified into the text.
    ('D2-no-established-numerical', rb'(?i)established[- ]numerical'),
    ('D2-no-mechanism-identified', rb'(?i)identif\w+ the mechanism'),
    ('F3-no-resolvable-tension', rb'(?i)real but resolvable'),
    # D1: the r1 overclaims that the guards below remove.
    ('D1-no-derivation-grade', rb'(?i)derivation[- ]grade'),
    ('F4-no-essentially-constant', rb'(?i)essentially constant'),
    ('no-much-smaller', rb'(?i)much smaller'),
    # process/frontier vocabulary that must not reach the manuscript.
    ('no-frontier-ids', rb'(?i)frontier|A\.omega-eps|rank[- ]post'),
    # the closure claim itself ("closes Problem~A"); the house-style negation "closes
    # nothing in Problem~A" does NOT match this regex and is required instead.
    ('no-closes-problem-a', rb'(?i)clos\w*\s+Problem~?A'),
    # B1 lesson from package 316: no ordinal paragraph referents at all.
    ('B1-no-ordinal-referent',
     rb'(?i)(?:first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth)'
     rb'\s+preceding\s+paragraph'),
]

INJECT = {
    'D2-no-established-numerical': rb' an established numerical result ',
    'D2-no-mechanism-identified': rb' identifies the mechanism ',
    'F3-no-resolvable-tension': rb' real but resolvable ',
    'D1-no-derivation-grade': rb' derivation-grade input ',
    'F4-no-essentially-constant': rb' essentially constant ',
    'no-much-smaller': rb' much smaller ',
    'no-frontier-ids': rb' frontier record A.omega-eps rank-post ',
    'no-closes-problem-a': rb' closes Problem~A ',
    'B1-no-ordinal-referent': rb' the third preceding paragraph ',
}

# REQUIRE: "must contain" clauses, each a raw substring that must occur exactly once.
# Positive control: a single-site deletion from the real payload.
REQUIRE = [
    ('F2-unit-convention', b'measured in lattice sites'),
    ('F10-two-clauses', b'in two clauses'),
    ('F10-class-unchanged', b'The class and its statement are unchanged'),
    ('F1-limit-deficit', b'35.7\\%'),
    ('F1-odd-n-identity', b'the complement profile leaves'),
    ('D3-richardson-extension', b'Richardson extrapolation'),
    ('D2-conditional-numerical', b'growth data are conditional and numerical'),
    ('D1-sub-polynomial-criterion', b'sub-polynomial growth under refinement'),
    ('D1-not-a-bound', b'not a bound, not a proof'),
    ('F3-causal-link-open', b'controls the fitted exponent is not established'),
    ('F7-area-law-regime', b'reduced by an order of magnitude only for'),
    ('F8-tension-conditional', b'is conditional on the dictionary consuming only sharp regions'),
    ('scope-close', b'closes nothing in Problem~A.'),
]

cfg = kit.GuardConfig(
    start=b'\\paragraph{',
    closer=CLOSER,
    closer_token=b'closes nothing in Problem~A.',
    labels=kit.chapter_labels(),
    cite_keys=None,
    ascii_only=True,
    allow_new_labels=False,
    max_inline=90,
    process_words=kit.PROCESS_WORDS,
    closure_check=True,
    escape_checks=True,
    allow_inline_split=False,
    token_counts=None,
    extra_forbidden=FORBID,
)


def custom_ok(p):
    bad = kit.guards(p, cfg)
    for name, s in REQUIRE:
        if p.count(s) != 1:
            bad.append('require:' + name)
    return bad


bad = custom_ok(payload)
print('custom guards: ' + ('CLEAN' if not bad else repr(bad)))
assert not bad, bad

print('custom positive controls (each injected/deleted string must fire its guard):')
n_ctrl = 0
for name, inj in INJECT.items():
    ok = name in custom_ok(kit._inject(payload, inj))
    print('  CTRL-%s %s' % ('FIRED' if ok else 'DEAD', name))
    assert ok, 'dead guard: ' + name
    n_ctrl += 1
for name, s in REQUIRE:
    ok = ('require:' + name) in custom_ok(payload.replace(s, b'', 1))
    print('  CTRL-%s %s' % ('FIRED' if ok else 'DEAD', name))
    assert ok, 'dead guard: require:' + name
    n_ctrl += 1
print('custom positive controls: %d fired, 0 dead' % n_ctrl)

print('kit guards and kit positive controls:')
kit.check_payload(payload, cfg)

# ------------------------------------------------------------------ PRE pin and anchor

pre = open(os.path.join(ROOT, APP), 'rb').read()
assert sha(pre) == APP_SHA, 'appH pin mismatch: %s' % sha(pre)
assert len(pre) == APP_BYTES, 'appH size mismatch: %d' % len(pre)
assert pre.count(CRLF) == APP_CRLF, 'appH CRLF count mismatch: %d' % pre.count(CRLF)
assert not re.search(rb'(?<!\r)\n', pre), 'bare LF in appH'
assert not pre.startswith(b'\xef\xbb\xbf'), 'BOM in appH'
print('PRE   sha256 %s  %d B  CRLF=%d' % (sha(pre), len(pre), pre.count(CRLF)))

lines = pre.split(CRLF)
anchor = lines[ANCHOR_LINE - 1]
assert anchor.startswith(ANCHOR_PREFIX), 'anchor line changed: %r' % anchor[:90]
assert pre.count(anchor) == 1, 'anchor occurs %d times' % pre.count(anchor)
ia = pre.index(anchor)
assert pre[ia - 4:ia] == CRLF + CRLF, 'anchor not preceded by a CRLF blank line'
print('anchor L%d, %d B, count 1: %s' % (ANCHOR_LINE, len(anchor), anchor.decode()[:92]))

ref_hits = [i for i, l in enumerate(lines, 1)
            if l.startswith(b'\\paragraph{') and REFERENT_PHRASE.lower() in l.lower()]
assert len(ref_hits) == 1, 'referent heading not unique in PRE: %r' % ref_hits
REF_LINE = ref_hits[0]
print('referent heading L%d: %s' % (REF_LINE, lines[REF_LINE - 1].decode()[:84]))

# ------------------------------------------------------------------ structural checks
# Every check takes (bytes, anchor) and a mutated argument that must make it fail.

def s1_unique(p, a):
    return p.count(a) == 1


def s2_standalone(p, a):
    ls = p.split(CRLF)
    return sum(1 for l in ls if l == a) == 1 and a.startswith(b'\\paragraph{')


def s3_blank_before(p, a):
    i = p.index(a)
    return p[i - 4:i] == CRLF + CRLF


def s4_pin(p, a):
    return (sha(p) == APP_SHA and len(p) == APP_BYTES and p.count(CRLF) == APP_CRLF
            and not re.search(rb'(?<!\r)\n', p) and not p.startswith(b'\xef\xbb\xbf'))


def s7_payload_absent(p, a):
    return payload not in p


def s5_referent_unique_post(p, a):
    ph = REFERENT_PHRASE.lower()
    return sum(1 for l in p.split(CRLF)
               if l.startswith(b'\\paragraph{') and ph in l.lower()) == 1


def s6_referent_line_unmoved(p, a):
    ph = REFERENT_PHRASE.lower()
    hits = [i for i, l in enumerate(p.split(CRLF), 1)
            if l.startswith(b'\\paragraph{') and ph in l.lower()]
    return hits == [REF_LINE]


flip = bytes([pre[0] ^ 0x01]) + pre[1:]
CHECKS = [
    ('S1-anchor-unique', s1_unique, (pre, anchor), (pre + CRLF + anchor + CRLF, anchor),
     'a second copy of the anchor line appended at EOF'),
    ('S2-anchor-standalone-line', s2_standalone, (pre, anchor),
     (pre.replace(anchor, b'XX ' + anchor, 1), anchor),
     'the anchor line prefixed with "XX " on the same line'),
    ('S3-anchor-preceded-by-blank', s3_blank_before, (pre, anchor),
     (pre[:ia - 4] + pre[ia - 2:], anchor),
     'one CRLF of the blank line before the anchor deleted'),
    ('S4-pre-pin', s4_pin, (pre, anchor), (flip, anchor),
     'first byte flipped, breaking the sha256 pin'),
    ('S7-payload-absent-in-pre', s7_payload_absent, (pre, anchor), (pre + payload, anchor),
     'the payload appended to PRE, so it is already present'),
]

# ------------------------------------------------------------------ splice

post = kit.splice_before(pre, anchor, payload)
kit.splice_report(pre, payload, post, anchor)
print('POST  sha256 %s  %d B  delta +%d' % (sha(post), len(post), len(post) - len(pre)))
assert post.count(anchor) == 1 and post.count(payload) == 1
assert len(post) == len(pre) + len(payload)

fake = CRLF + b'\\paragraph{The closed form of the first-order mean number, repeated}' + CRLF
shift = b'XX one\r\nXX two\r\n'
CHECKS += [
    ('S5-referent-heading-unique-in-post', s5_referent_unique_post, (post, anchor),
     (post + fake, anchor),
     'a duplicate referent heading appended at EOF'),
    ('S6-referent-line-unmoved-by-splice', s6_referent_line_unmoved, (post, anchor),
     (shift + post, anchor),
     'two lines prepended, shifting every line number by 2'),
]

print('\nstructural checks (each with a mutated argument that must make it fail):')
dead = []
for name, fn, pos, ctrl, desc in CHECKS:
    okp = bool(fn(*pos))
    print('  %-42s target %s' % (name, 'PASS' if okp else 'FAIL'))
    if not okp:
        dead.append(name + ':target')
    okc = bool(fn(*ctrl))
    print('      control: %s -> %s' % (desc, 'FIRED' if not okc else 'DEAD'))
    if okc:
        dead.append(name + ':ctrl')
assert not dead, 'dead structural guard(s): %r' % dead

# ------------------------------------------------------------------ accounting

lp, lq = pre.split(CRLF), post.split(CRLF)
assert len(lq) == len(lp) + payload.count(CRLF), 'line accounting'
nb_pre = sum(1 for l in lp if l.startswith(b'\\paragraph{'))
nb_post = sum(1 for l in lq if l.startswith(b'\\paragraph{'))
assert nb_post == nb_pre + 1, 'paragraph-block accounting'
assert lq[ANCHOR_LINE - 1] == payload.split(CRLF)[0], 'payload heading not at the anchor line'
print('POST line count %d (+%d), paragraph blocks %d -> %d (+1)'
      % (len(lq), len(lq) - len(lp), nb_pre, nb_post))
print('payload heading at POST line %d (= the anchor line); referent heading still at L%d'
      % (ANCHOR_LINE, REF_LINE))
print('BUILD OK')