#!/usr/bin/env python3
"""Package 298 r3 payload generator.  Run from the repository root:
    python proposals/298-a-pomega-slice-momenta-state/make_payload_r3.py
Builds payload_src_appH_r3.tex from the r2 source by applying the three "Corrected snippet" replacements of
review-r2.md (G1, G2) verbatim, each exactly once, and nothing else; writes diff_r2_r3.txt; re-pins the live appH
PRE first; checks the full Missing-step anchor of Problem A (exactly once) and its context; runs the payload_kit
guards with every positive control plus backslash-survival, status-token, number-provenance and verify-output
guards (each with a positive control); splices with the canonical replace(anchor, payload+anchor, 1) and writes the
spliced copy into this folder only.
"""
import difflib
import hashlib
import os
import re
import sys
sys.path.insert(0, 'scripts')
import payload_kit as pk  # noqa: E402

HERE = 'proposals/298-a-pomega-slice-momenta-state'
APPH = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1, PRE_LEN = '3bc5e5b6051d0c31bf5d5f2076e27388fffc354c', 1690206
ANCHOR = (b'\\paragraph{Missing step.}\r\n'
          b'Either route of the Problem~A item of Section~\\ref{sec:ch17-done}:')
R2_SRC_SHA1, R2_SRC_LEN = '04c107a353bc627f49f271ba6ff95bd95913f94c', 8768


def h(b):
    return hashlib.sha1(b).hexdigest()


# ---------------------------------------------------------------- PRE first
pre = pk.read(APPH, sha1=PRE_SHA1, length=PRE_LEN)
assert h(pre) == PRE_SHA1 and len(pre) == PRE_LEN
print('PRE %s %d B (re-hashed first, matches pin)' % (h(pre), len(pre)))

# ---------------------------------------------------------------- edit list: review-r2 Corrected snippets 1-3, verbatim
EDITS = [
    ('S1-G2',
     rb'(i) \emph{The time coordinate and the cut.}',
     rb'(i) \emph{The Euclidean time and the cut.}'),
    ('S2-G1',
     rb'The same holds for every transported slice \(\{x^2=\epsilon\sigma(y_J)\}\)',
     rb'The same holds for every transported slice \(\{x^2=\epsilon\gamma(y_J)\}\)'),
    ('S3-G1',
     rb'with \(\sigma=-(\theta_0\partial G)^2\) on \(\Pi\)',
     rb'with \(\gamma=-(\theta_0\partial G)^2\) on \(\Pi\), the index \(2\) denoting the component along \(x^2\)'),
]

src1 = open(os.path.join(HERE, 'payload_src_appH_r2.tex'), 'rb').read()
assert (h(src1), len(src1)) == (R2_SRC_SHA1, R2_SRC_LEN)
print('r2 source %s %d B (pinned)' % (h(src1), len(src1)))
src = src1
for tag, old, new in EDITS:
    n = src.count(old)
    assert n == 1, (tag, n)
    src = src.replace(old, new, 1)
    print('EDIT %-5s applied exactly once (%+d B)' % (tag, len(new) - len(old)))
fired = (src1 + EDITS[0][1]).count(EDITS[0][1]) == 1
print('CTRL-%s edit-uniqueness' % ('DEAD' if fired else 'FIRED'))
assert not fired
for tag, old, new in EDITS:
    assert old not in src, tag
assert b'\\gamma' not in src1 and src.count(b'\\gamma') == 2
assert src.count(b'\\sigma') == src1.count(b'\\sigma') - 2 == 3
print('sigma: 3 sites left (symplectic form only); gamma: 2 sites (graph function)')
open(os.path.join(HERE, 'payload_src_appH_r3.tex'), 'wb').write(src)
print('r3 source %s %d B' % (h(src), len(src)))

# ---------------------------------------------------------------- diff r2 -> r3 (sentence-split for readability)
def sents(b):
    return [x + '\n' for x in re.split(r'(?<=[.:;])\s+|\n', b.decode('ascii')) if x]


ud = list(difflib.unified_diff(sents(src1), sents(src), 'payload_src_appH_r2.tex', 'payload_src_appH_r3.tex', n=0))
minus = [l for l in ud if l.startswith('-') and not l.startswith('---')]
plus = [l for l in ud if l.startswith('+') and not l.startswith('+++')]
assert len(minus) == len(plus) == 3, (len(minus), len(plus))
for (tag, old, new), m, p in zip(EDITS, minus, plus):
    assert old.decode() in m and new.decode() in p and m[1:].replace(old.decode(), new.decode(), 1) == p[1:], tag
print('diff r2->r3: exactly 3 changed sentence units, each = one snippet replacement')
with open(os.path.join(HERE, 'diff_r2_r3.txt'), 'w', newline='\n') as f:
    f.write('diff of payload source r2 -> r3 (package 298), split at sentence boundaries\n')
    f.write('r2 %s %d B ; r3 %s %d B\n\n' % (h(src1), len(src1), h(src), len(src)))
    f.write('edits (review-r2 Corrected snippets 1-3, verbatim, each applied exactly once):\n')
    for tag, old, new in EDITS:
        f.write('[%s]\n  - %s\n  + %s\n' % (tag, old.decode(), new.decode()))
    f.write('\nunified diff (sentence units):\n')
    f.writelines(ud)
print('diff_r2_r3.txt written')

# ---------------------------------------------------------------- anchor, context
assert pre.count(ANCHOR) == 1, pre.count(ANCHOR)
print('anchor: full Missing-step anchor occurs exactly once (short form occurs %d times)'
      % pre.count(b'\\paragraph{Missing step.}'))
fired = (pre + ANCHOR).count(ANCHOR) != 1
print('CTRL-%s anchor-uniqueness' % ('FIRED' if fired else 'DEAD'))
assert fired
i = pre.index(ANCHOR)


def context_ok(data, j):
    prev = data[:j].rstrip(b'\r\n')
    return (prev.endswith(b'derive the proper-time limits or the dictionary assumption, and close nothing in Problem~A.')
            and b'\\paragraph{The response of the replica data of the Jordan cut to a weight on crossing pairs: '
                b'the frozen cone in place of the kernel assumption' in data[j - 14000:j])


assert context_ok(pre, i)
print('anchor context: preceded directly by the item-211 paragraph closer')
fired = not context_ok(pre.replace(b'the frozen cone in place of', b'the frozen cone instead of', 1), i)
print('CTRL-%s anchor-context' % ('FIRED' if fired else 'DEAD'))
assert fired

# ---------------------------------------------------------------- payload guards
assert b'\r' not in src
payload = pk.to_crlf_payload(src)
TOKENS = {b'\\ref': 4, b'\\eqref': 0, b'\\cite': 0, b'\\Xi': 16, b'\\LUV': 2, b'\\kappa': 9, b'\\Sigma': 4}
cfg = pk.GuardConfig(closer=b'close nothing in Problem~A.\r\n\r\n',
                     closer_token=b'close nothing in Problem~A',
                     cite_keys=set(),
                     token_counts=TOKENS)
pk.check_payload(payload, cfg)

d = pk.escape_survival(src, payload)
print('backslash-survival: ' + ('CLEAN' if not d else repr(d)))
assert not d
fired = bool(pk.escape_survival(src, payload.replace(b'\\partial R', b'partial R', 1)))
print('CTRL-%s backslash-survival' % ('FIRED' if fired else 'DEAD'))
assert fired
nb1, nb2 = src1.count(b'\\'), payload.count(b'\\')
nb_new = sum(new.count(b'\\') - old.count(b'\\') for _, old, new in EDITS)
print('backslash count: r2 %d + edits %d = %d ; payload %d' % (nb1, nb_new, nb1 + nb_new, nb2))
assert nb1 + nb_new == nb2


def label_tokens(p):
    return [t for t in (b'Status:', b'CRITICAL PATH', b'PROGRAMME CONDITIONAL', b'Chapter~1', b'Chapter~2',
                        b'Chapter 1', b'Appendix~H', b'DERIVED', b'breakthrough', b'milestone', b'solved',
                        b'closes Problem') if t in p]


assert not label_tokens(payload)
print('status/hard-number tokens: CLEAN')
fired = bool(label_tokens(payload.replace(b'close nothing', b'CRITICAL PATH close nothing', 1)))
print('CTRL-%s status-tokens' % ('FIRED' if fired else 'DEAD'))
assert fired

ALLOWED = {b'0', b'1', b'2', b'3', b'4', b'12'}


def numbers(p):
    t = re.sub(rb'\\(?:cite|ref|eqref)\{[^}]*\}', b'', p)
    t = re.sub(rb'\\[a-zA-Z]+', b'', t)
    return set(re.findall(rb'(?<![A-Za-z_^])\d+(?:\.\d+)?', t))


extra = numbers(payload) - ALLOWED
print('numbers in payload: %s ; unlisted: %s' % (sorted(numbers(payload)), sorted(extra)))
assert not extra
fired = bool(numbers(payload.replace(b'of order \\(\\lvert b\\rvert^3\\)', b'of order \\(0.7\\lvert b\\rvert^3\\)', 1))
             - ALLOWED)
print('CTRL-%s number-provenance' % ('FIRED' if fired else 'DEAD'))
assert fired

for fn, need in (('verify_298.out', b'SUMMARY: 46 PASS, 0 FAIL'),
                 ('verify_298_offdef.out', b'SUMMARY: 79 PASS, 0 FAIL (off-default included)')):
    out = open(os.path.join(HERE, fn), 'rb').read()
    assert need in out and b'\nFAIL' not in out, fn
    print('%s: %s' % (fn, need.decode()))
fired = b'SUMMARY: 46 PASS, 0 FAIL' in open(os.path.join(HERE, 'verify_298_offdef.out'), 'rb').read()
print('CTRL-%s verify-summary-pin (default pin must not match the off-default file)' % ('DEAD' if fired else 'FIRED'))
assert not fired

# ---------------------------------------------------------------- splice
post = pk.splice_before(pre, ANCHOR, payload)
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:]
assert post[i - 4:i] == b'\r\n\r\n' and post[i + len(payload) - 4:i + len(payload)] == b'\r\n\r\n'
assert len(post) == len(pre) + len(payload)
assert post == pre.replace(ANCHOR, payload + ANCHOR, 1)
open(os.path.join(HERE, 'payload_appH_r3.crlf.tex'), 'wb').write(payload)
open(os.path.join(HERE, 'appH-microscopic-proofs-spliced-r3.tex'), 'wb').write(post)
print(pk.splice_report(pre, payload, post, ANCHOR))
print('INS %s %d B' % (h(payload), len(payload)))
print('POST %s %d B (= PRE + INS, recomputed by slicing and by canonical replace)' % (h(post), len(post)))
print('splice at PRE byte %d, line %d' % (i, pre[:i].count(b'\n') + 1))
