#!/usr/bin/env python3
"""Package 296 r2 payload generator (Fixes A-D of review-r1.md applied by fix_r2.py).  Run from the repository root:
    python proposals/296-a-hs-proper-time-replica/make_payload_r2.py
Pins the live appH PRE, loads the LF payload source, converts it to CRLF, runs the payload_kit guards with every
positive control plus a backslash-survival guard, a status-token guard and a number-provenance guard (each with its
own positive control), splices the paragraph before the full unique Missing-step anchor of Problem A (directly after
the item-209 paragraph), and writes the CRLF payload and the spliced copy into this folder only.
"""
import hashlib
import os
import re
import sys
sys.path.insert(0, 'scripts')
import payload_kit as pk  # noqa: E402

HERE = 'proposals/296-a-hs-proper-time-replica'
APPH = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1, PRE_LEN = '68740cdb593d055063229cec06e52f3684db9b3a', 1670064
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
prev = pre[:i].rstrip(b'\r\n')
assert prev.endswith(b'derive the dictionary assumption, and close nothing in Problem~A.')
assert b'\\paragraph{The projection \\(P_\\omega\\) at first order about the constant block' in pre[i - 20000:i]
print('anchor context: preceded directly by the item-209 paragraph closer')

src = open(os.path.join(HERE, 'payload_src_appH_r2.tex'), 'rb').read()
assert b'\r' not in src
payload = pk.to_crlf_payload(src)

TOKENS = {b'\\ref': 3, b'\\eqref': 1, b'\\cite': 1, b'\\Lambda': 21, b'\\kappa': 5}
cfg = pk.GuardConfig(closer=b'close nothing in Problem~A.\r\n\r\n',
                     closer_token=b'close nothing in Problem~A',
                     cite_keys={b'BisognanoWichmann1976'},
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
                        b'Chapter 1', b'Appendix~H', b'DERIVED') if t in p]


assert not label_tokens(payload)
print('status/hard-number tokens: CLEAN')
fired = bool(label_tokens(payload.replace(b'close nothing', b'CRITICAL PATH close nothing', 1)))
print('CTRL-%s status-tokens' % ('FIRED' if fired else 'DEAD'))
assert fired

# number provenance: every bare number in the payload text must be one recorded in verify_296.out / offdef.out
# or a structural constant of the formulas
ALLOWED = {b'1', b'2', b'3', b'4', b'6', b'7', b'12', b'48', b'0', b'10', b'0.1'}


def numbers(p):
    t = re.sub(rb'\\(?:cite|ref|eqref)\{[^}]*\}', b'', p)
    t = re.sub(rb'\\[a-zA-Z]+', b'', t)
    return set(re.findall(rb'(?<![A-Za-z_^])\d+(?:\.\d+)?', t))


extra = numbers(payload) - ALLOWED
print('numbers in payload: %s ; unlisted: %s' % (sorted(numbers(payload)), sorted(extra)))
assert not extra
fired = bool(numbers(payload.replace(b'per cent at \\(7\\)', b'per cent at \\(9.5\\)', 1)) - ALLOWED)
print('CTRL-%s number-provenance' % ('FIRED' if fired else 'DEAD'))
assert fired
out = open(os.path.join(HERE, 'verify_296.out'), 'rb').read() + open(os.path.join(HERE, 'verify_296_offdef.out'), 'rb').read()
for need in (b'end-ratio 1.120', b'end-ratio 1.036', b'end-ratio 1.001', b'rel 1.0e-06', b'ALL CHECKS PASS (40)',
             b'ALL CHECKS PASS (38)'):
    assert need in out, need
print('sourced numerics: 12%% (1.120 at b.n=4), 4%% (1.036 at b.n=7), 0.1%% (1.001 with b_par=b_n), 1e-6 present in outputs')

post = pk.splice_before(pre, ANCHOR, payload)
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:]
assert post[i - 4:i] == b'\r\n\r\n' and post[i + len(payload) - 4:i + len(payload)] == b'\r\n\r\n'
assert post.count(ANCHOR) == 1
print('INS %s %d B %d CRLF' % (h(payload), len(payload), payload.count(b'\r\n')))
print('POST %s %d B (= PRE + INS: %s)' % (h(post), len(post), len(post) == len(pre) + len(payload)))
print('insert at PRE line %d (before the Missing step of Problem A)' % (pre[:i].count(b'\n') + 1))
open(os.path.join(HERE, 'payload_appH_r2.crlf.tex'), 'wb').write(payload)
open(os.path.join(HERE, 'appH-microscopic-proofs-spliced-r2.tex'), 'wb').write(post)
print('wrote payload_appH_r2.crlf.tex and appH-microscopic-proofs-spliced-r2.tex')
# r2 wording guards (Fixes A-D present, superseded r1 wording absent), each with a positive control
FIX_NEW = (rb'This is an identity of restricted states; the regularised replica data along \(\hat P_\epsilon\)',
           rb'takes the place of the slow-variation input of item~(vi) of the preceding paragraph',
           rb'and not at the relative order \(\lvert b\rvert^2\) found there under slow variation.',
           rb'the trace of the second fundamental form of \(\partial R\) in \(\Pi\)',
           rb'the nonnegative Laplacian of \(\Pi\).')
FIX_OLD = (rb'the mean curvature of', rb'is thereby replaced by', rb'with \(\Delta_\Pi\) the Laplacian of')


def fixes_ok(p):
    return all(p.count(s) == 1 for s in FIX_NEW) and not any(s in p for s in FIX_OLD)


assert fixes_ok(payload)
print('r2 fixes A-D: PRESENT, r1 wording: ABSENT')
fired = not fixes_ok(payload.replace(b'nonnegative Laplacian', b'Laplacian', 1))
print('CTRL-%s r2-fixes' % ('FIRED' if fired else 'DEAD'))
assert fired
