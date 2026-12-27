#!/usr/bin/env python3
"""Package 299 r1 payload generator.  Run from the repository root:
    python proposals/299-a-tangency-HT/make_payload_r1.py
Pins the live appH PRE, converts the LF source to the CRLF payload, runs the payload_kit guards with every positive
control plus backslash-survival, status-token, number-provenance, verify-output and anchor-context guards (each with
its own positive control), and splices before the full unique Missing-step anchor of Problem A.
Writes only into this folder.
"""
import os
import re
import sys
sys.path.insert(0, 'scripts')
import payload_kit as pk  # noqa: E402

HERE = 'proposals/299-a-tangency-HT'
APPH = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1, PRE_LEN = '29d16eeef5a06d545306fbe46fc1fc2608a08d5a', 1699077
ANCHOR = (b'\\paragraph{Missing step.}\r\n'
          b'Either route of the Problem~A item of Section~\\ref{sec:ch17-done}:')

src = open(os.path.join(HERE, 'payload_src_appH_r1.tex'), 'rb').read()
assert b'\r' not in src
print('source %s %d B' % (pk.sha1(src), len(src)))

# ---- PRE and anchor ---------------------------------------------------------------------------------------------
pre = pk.read(APPH, sha1=PRE_SHA1, length=PRE_LEN)
print('PRE %s %d B' % (pk.sha1(pre), len(pre)))
assert pre.count(ANCHOR) == 1, 'anchor count %d' % pre.count(ANCHOR)
print('anchor: full Missing-step anchor occurs exactly once (short form occurs %d times)'
      % pre.count(b'\\paragraph{Missing step.}'))
fired = (pre + ANCHOR).count(ANCHOR) != 1
print('CTRL-%s anchor-uniqueness' % ('FIRED' if fired else 'DEAD'))
assert fired
i = pre.index(ANCHOR)
T212 = (b'\\paragraph{The slice, the momenta and the state on the range of \\(P_\\omega\\) at first order '
        b'(derivation within the class; not closure).}')


def context_ok(data, j):
    prev = data[:j].rstrip(b'\r\n')
    return (prev.endswith(b'derive the dictionary assumption, and close nothing in Problem~A.')
            and T212 in data[j - 14000:j] and data[j - 14000:j].count(b'\\paragraph{') == 1)


assert context_ok(pre, i)
print('anchor context: preceded directly by the item-212 paragraph (title within 14000 B, no other paragraph)')
fired = not context_ok(pre.replace(b'The slice, the momenta and the state on the range',
                                   b'The slice, the momenta and the states on the range', 1), i)
print('CTRL-%s anchor-context' % ('FIRED' if fired else 'DEAD'))
assert fired

# ---- payload guards ---------------------------------------------------------------------------------------------
payload = pk.to_crlf_payload(src)
TOKENS = {b'\\ref': 1, b'\\eqref': 0, b'\\cite': 0, b'\\kappa': 12, b'\\LUV': 2, b'\\mathcal': 26, b'\\Xi': 4}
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
# raw-string survival of the escape-prone commands (\rvert, \rho, \tau, \nu, \frac, \tfrac, \bigl)
for cmd in (b'\\rvert', b'\\rho', b'\\tau', b'\\nu', b'\\frac', b'\\tfrac', b'\\bigl', b'\\varepsilon'):
    assert payload.count(cmd) == src.count(cmd) > 0, cmd
fired = payload.replace(b'\\rho', b'\rho', 1).count(b'\\rho') == src.count(b'\\rho')
print('escape-prone commands survive; CTRL-%s escape-prone' % ('DEAD' if fired else 'FIRED'))
assert not fired


def label_tokens(p):
    return [t for t in (rb'Status:', rb'CRITICAL PATH', rb'PROGRAMME CONDITIONAL', rb'Chapter~\d', rb'Chapter \d',
                        rb'Appendix~H', rb'DERIVED', rb'(?i)breakthrough', rb'(?i)milestone', rb'(?i)\bswarm',
                        rb'(?i)\bvisual', rb'(?i)\blead\b', rb'(?i)\bfigure')
            if re.search(t, p)]


assert not label_tokens(payload)
print('status/process/credit tokens: CLEAN')
fired = bool(label_tokens(payload.replace(b'close nothing', b'CRITICAL PATH close nothing', 1)))
print('CTRL-%s status-tokens' % ('FIRED' if fired else 'DEAD'))
assert fired
fired = bool(label_tokens(payload.replace(b'close nothing', b'the visual lead close nothing', 1)))
print('CTRL-%s credit-tokens' % ('FIRED' if fired else 'DEAD'))
assert fired

ALLOWED = {b'0', b'1', b'2', b'3', b'4', b'1.96', b'2.01', b'12', b'14'}   # 12, 14: \tfrac12, \tfrac14


def numbers(p):
    t = re.sub(rb'\\(?:cite|ref|eqref)\{[^}]*\}', b'', p)
    t = re.sub(rb'\\[a-zA-Z]+', b'', t)
    return set(re.findall(rb'(?<![A-Za-z_^])\d+(?:\.\d+)?', t))


extra = numbers(payload) - ALLOWED
print('numbers in payload: %s ; unlisted: %s' % (sorted(numbers(payload)), sorted(extra)))
assert not extra
fired = bool(numbers(payload.replace(b'1.96', b'1.95', 1)) - ALLOWED)
print('CTRL-%s number-provenance' % ('FIRED' if fired else 'DEAD'))
assert fired

# the quoted exponent range must be the range of the pairing slopes in the two verify outputs
outs = b''.join(open(os.path.join(HERE, f), 'rb').read() for f in ('verify_299.out', 'verify_299_offdef.out'))
assert outs.count(b'SUMMARY: 0 FAIL') == 2
sl = [float(x) for x in re.findall(rb'PASS B[1-59]o? [^\n]*?slope (\d\.\d+)', outs)]
sl += [float(x) for x in re.findall(rb'PASS B6b [^\n]*?slope (\d\.\d+)', outs)]
print('pairing / profile-difference slopes in PASS lines: n=%d, min %.3f, max %.3f' % (len(sl), min(sl), max(sl)))
assert len(sl) >= 12 and 1.96 <= min(sl) and max(sl) <= 2.01
fired = not (1.96 <= min(sl + [1.95]))
print('CTRL-%s slope-range' % ('FIRED' if fired else 'DEAD'))
assert fired
for need in (b'PASS A2 no eps^1 term', b'PASS A3 eps^2 coefficient polynomial in f0', b'PASS C1 dropping the window',
             b'PASS C3 stadium', b'PASS D1 per-line int |kappa|^2.0', b'PASS D2 sup over crossing pairs',
             b'PASS E1 window half-width', b'PASS F1 odd boundary weight', b'PASS B8 slab delta=0.01|b|'):
    assert need in outs, need
print('verify outputs carry every PASS line the payload relies on')

# ---- splice -----------------------------------------------------------------------------------------------------
post = pk.splice_before(pre, ANCHOR, payload)
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:]
assert post[i - 4:i] == b'\r\n\r\n' and post[i + len(payload) - 4:i + len(payload)] == b'\r\n\r\n'
assert len(post) == len(pre) + len(payload)
assert post.count(ANCHOR) == 1 and post.count(payload) == 1
open(os.path.join(HERE, 'payload_appH_r1.crlf.tex'), 'wb').write(payload)
open(os.path.join(HERE, 'appH-microscopic-proofs-spliced-r1.tex'), 'wb').write(post)
print('INS %s %d B' % (pk.sha1(payload), len(payload)))
print('POST %s %d B (= PRE + INS, recomputed by slicing)' % (pk.sha1(pre[:i] + payload + pre[i:]),
                                                            len(pre[:i] + payload + pre[i:])))
assert pk.sha1(post) == pk.sha1(pre[:i] + payload + pre[i:])
print('insertion line %d' % pk.line_of(post, i))
