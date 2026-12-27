#!/usr/bin/env python3
"""Package 297 r1 payload generator.  Run from the repository root:
    python proposals/297-a-hs-prime-frozen-cone/make_payload_r1.py
Pins the live appH PRE, loads the LF payload source, converts it to CRLF, runs the payload_kit guards with every
positive control plus backslash-survival, status-token, number-provenance and anchor-context guards (each with
its own positive control), splices the paragraph before the full unique Missing-step anchor of Problem A
(directly after the item-210 paragraph), and writes the CRLF payload and the spliced copy into this folder only.
"""
import hashlib
import os
import re
import sys
sys.path.insert(0, 'scripts')
import payload_kit as pk  # noqa: E402

HERE = 'proposals/297-a-hs-prime-frozen-cone'
APPH = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1, PRE_LEN = '59c058c91ba33917e3c1006ea6f0ef8bf90e58a1', 1679841
ANCHOR = (b'\\paragraph{Missing step.}\r\n'
          b'Either route of the Problem~A item of Section~\\ref{sec:ch17-done}:')


def h(b):
    return hashlib.sha1(b).hexdigest()


pre = pk.read(APPH, sha1=PRE_SHA1, length=PRE_LEN)
print('PRE %s %d B' % (h(pre), len(pre)))
assert pre.count(ANCHOR) == 1, 'anchor count %d' % pre.count(ANCHOR)
print('anchor: full Missing-step anchor occurs exactly once (short form occurs %d times)'
      % pre.count(b'\\paragraph{Missing step.}'))
i = pre.index(ANCHOR)


def context_ok(data, j):
    prev = data[:j].rstrip(b'\r\n')
    return (prev.endswith(b'derive the dictionary assumption, and close nothing in Problem~A.')
            and b'\\paragraph{The response of the replica data of the Jordan cut to the first-order change of '
                b'\\(P_\\omega\\): the tangent half-space cancels' in data[j - 12000:j])


assert context_ok(pre, i)
print('anchor context: preceded directly by the item-210 paragraph closer')
fired = not context_ok(pre.replace(b'the tangent half-space cancels', b'the tangent half-space vanishes', 1), i)
print('CTRL-%s anchor-context' % ('FIRED' if fired else 'DEAD'))
assert fired

src = open(os.path.join(HERE, 'payload_src_appH_r1.tex'), 'rb').read()
assert b'\r' not in src
payload = pk.to_crlf_payload(src)

TOKENS = {b'\\ref': 3, b'\\eqref': 0, b'\\cite': 0, b'\\Upsilon': 10, b'\\Xi': 15, b'\\LUV': 3, b'\\kappa': 2}
cfg = pk.GuardConfig(closer=b'close nothing in Problem~A.\r\n\r\n',
                     closer_token=b'close nothing in Problem~A',
                     cite_keys=set(),
                     token_counts=TOKENS)
pk.check_payload(payload, cfg)

diff = pk.escape_survival(src, payload)
print('backslash-survival: ' + ('CLEAN' if not diff else repr(diff)))
assert not diff
ctrl = payload.replace(b'\\partial R', b'partial R', 1)
fired = bool(pk.escape_survival(src, ctrl))
print('CTRL-%s backslash-survival' % ('FIRED' if fired else 'DEAD'))
assert fired


def label_tokens(p):
    return [t for t in (b'Status:', b'CRITICAL PATH', b'PROGRAMME CONDITIONAL', b'Chapter~1', b'Chapter~2',
                        b'Chapter 1', b'Appendix~H', b'DERIVED', b'breakthrough', b'milestone') if t in p]


assert not label_tokens(payload)
print('status/hard-number tokens: CLEAN')
fired = bool(label_tokens(payload.replace(b'close nothing', b'CRITICAL PATH close nothing', 1)))
print('CTRL-%s status-tokens' % ('FIRED' if fired else 'DEAD'))
assert fired

# number provenance: each bare number is a structural constant of a displayed formula or is recorded in
# verify_297.out / run outputs (checked below)
ALLOWED = {b'0', b'1', b'2', b'3', b'4', b'5', b'6', b'12', b'24', b'48', b'96', b'192',
           b'0.05', b'1.5', b'0.2',
           b'10',   # base of 10^{-12}, 10^{-6}
           b'16'}   # \frac16 = 1/6 after macro stripping


def numbers(p):
    t = re.sub(rb'\\(?:cite|ref|eqref)\{[^}]*\}', b'', p)
    t = re.sub(rb'\\[a-zA-Z]+', b'', t)
    return set(re.findall(rb'(?<![A-Za-z_^])\d+(?:\.\d+)?', t))


extra = numbers(payload) - ALLOWED
print('numbers in payload: %s ; unlisted: %s' % (sorted(numbers(payload)), sorted(extra)))
assert not extra
fired = bool(numbers(payload.replace(b'within \\(0.2\\) per cent', b'within \\(0.07\\) per cent', 1)) - ALLOWED)
print('CTRL-%s number-provenance' % ('FIRED' if fired else 'DEAD'))
assert fired
out = open(os.path.join(HERE, 'verify_297.out'), 'rb').read()
for need in (b'SUMMARY: 0 FAIL', b'PASS B1 u(4.5) quadrature = closed form', b'PASS C4 u(0.05) run file = closed form',
             b'PASS C4 u(6.00) run file = closed form', b'PASS C3 Bessel-series difference quotient',
             b'PASS D1 gauge invariance on lattice cover', b'beta=1.0  0.02750 vs 0.02746',
             b'beta=1.5  0.04525 vs 0.04519', b'beta=2.0  0.05193 vs 0.05187',
             b'PASS C5 n=3 exponent', b'PASS C5 n=4 exponent', b'PASS C5 n=2 exponent',
             b'PASS A4 entropy normal remainder', b'PASS A4 tangential entropy remainder closed form',
             b'PASS A4 0 <= Phi(V) <= min(1, V^2/2)', b'PASS A2 Xi_h - 2 D_{hbar b} = O(b^3)'):
    assert need in out, need
print('sourced numerics: 1e-12 (B1/C4 thresholds), 1e-6 (C3), 0.05..6 (C4), 0.2%% (D3: 0.15/0.13/0.12%%), '
      'exponents n=2,3,4 (C5) present in verify_297.out')

post = pk.splice_before(pre, ANCHOR, payload)
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:]
assert post[i - 4:i] == b'\r\n\r\n' and post[i + len(payload) - 4:i + len(payload)] == b'\r\n\r\n'
assert post.count(ANCHOR) == 1
post2 = pre[:i] + payload + pre[i:]
assert post2 == post
print('INS %s %d B %d CRLF' % (h(payload), len(payload), payload.count(b'\r\n')))
print('POST %s %d B (= PRE + INS: %s)' % (h(post), len(post), len(post) == len(pre) + len(payload)))
print('insert at PRE line %d (before the Missing step of Problem A)' % (pre[:i].count(b'\n') + 1))
open(os.path.join(HERE, 'payload_appH_r1.crlf.tex'), 'wb').write(payload)
open(os.path.join(HERE, 'appH-microscopic-proofs-spliced-r1.tex'), 'wb').write(post)
print('wrote payload_appH_r1.crlf.tex and appH-microscopic-proofs-spliced-r1.tex')
