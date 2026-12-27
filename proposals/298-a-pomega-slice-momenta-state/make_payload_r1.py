#!/usr/bin/env python3
"""Package 298 r1 payload generator.  Run from the repository root:
    python proposals/298-a-pomega-slice-momenta-state/make_payload_r1.py
Pins the live appH PRE, checks the full Missing-step anchor of Problem A (exactly once) and its context (directly
after the item-211 paragraph), runs the payload_kit guards with every positive control, plus backslash-survival,
status-token, number-provenance and verify-output guards (each with its own positive control), splices with the
canonical replace(anchor, payload+anchor, 1) and writes the spliced copy into this folder only.
"""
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


def h(b):
    return hashlib.sha1(b).hexdigest()


pre = pk.read(APPH, sha1=PRE_SHA1, length=PRE_LEN)
print('PRE %s %d B' % (h(pre), len(pre)))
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

src = open(os.path.join(HERE, 'payload_src_appH_r1.tex'), 'rb').read()
assert b'\r' not in src
payload = pk.to_crlf_payload(src)
TOKENS = {b'\\ref': 3, b'\\eqref': 0, b'\\cite': 0, b'\\Xi': 15, b'\\LUV': 1, b'\\kappa': 8, b'\\Sigma': 4}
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

post = pk.splice_before(pre, ANCHOR, payload)
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:]
assert post[i - 4:i] == b'\r\n\r\n' and post[i + len(payload) - 4:i + len(payload)] == b'\r\n\r\n'
assert len(post) == len(pre) + len(payload)
open(os.path.join(HERE, 'payload_appH_r1.crlf.tex'), 'wb').write(payload)
open(os.path.join(HERE, 'appH-microscopic-proofs-spliced-r1.tex'), 'wb').write(post)
print(pk.splice_report(pre, payload, post, ANCHOR))
print('INS %s %d B' % (h(payload), len(payload)))
print('POST %s %d B (= PRE + INS, recomputed by slicing)' % (h(post), len(post)))
print('splice at PRE byte %d, line %d' % (i, pre[:i].count(b'\n') + 1))
