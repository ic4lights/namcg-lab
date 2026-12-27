#!/usr/bin/env python3
"""Package 295 r2 payload generator.  Run from the repository root:
    python proposals/295-a-pomega-first-order/make_payload_r2.py
Pins the live appH PRE, loads the LF payload source, converts it to CRLF, runs the payload_kit guards with every
positive control plus a backslash-survival guard, a token-count guard and a status-token guard (each with its own
positive control), splices the paragraph before the full unique Missing-step anchor of Problem A, writes the CRLF
payload and the spliced copy into this folder only, and writes diff_r1_r2.txt, the exact sentence-level diff of the
LF payload source between rounds 1 and 2 (one sentence per source line).
"""
import difflib
import hashlib
import os
import sys
sys.path.insert(0, 'scripts')
import payload_kit as pk  # noqa: E402

HERE = 'proposals/295-a-pomega-first-order'
APPH = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1, PRE_LEN = 'c851444e9f6998acf16374447aeef9613ace8b32', 1656708
R1_SRC_SHA1 = '182e1ee0'
ANCHOR = (b'\\paragraph{Missing step.}\r\n'
          b'Either route of the Problem~A item of Section~\\ref{sec:ch17-done}:')


def h(b):
    return hashlib.sha1(b).hexdigest()


pre = pk.read(APPH, sha1=PRE_SHA1, length=PRE_LEN)
print('PRE %s %d B' % (h(pre), len(pre)))
assert pre.count(ANCHOR) == 1, 'anchor count %d' % pre.count(ANCHOR)
assert pre.count(b'\\paragraph{Missing step.}') == 9      # the short anchor alone is NOT unique
print('anchor: full Missing-step anchor occurs exactly once (short form occurs 9 times)')

src = open(os.path.join(HERE, 'payload_src_appH_r2.tex'), 'rb').read()
assert b'\r' not in src
payload = pk.to_crlf_payload(src)

TOKENS = {b'\\LUV': 7, b'\\ref': 4, b'\\eqref': 1, b'\\kappa': 8, b'\\dot': 4}
cfg = pk.GuardConfig(closer=b'close nothing in Problem~A.\r\n\r\n',
                     closer_token=b'close nothing in Problem~A',
                     token_counts=TOKENS)
pk.check_payload(payload, cfg)

# backslash survival (source -> payload) with a positive control
diff = pk.escape_survival(src, payload)
print('backslash-survival: ' + ('CLEAN' if not diff else repr(diff)))
assert not diff
ctrl = payload.replace(b'\\rvert', b'rvert', 1)
fired = bool(pk.escape_survival(src, ctrl))
print('CTRL-%s backslash-survival' % ('FIRED' if fired else 'DEAD'))
assert fired


# no status-label tokens and no hard-coded chapter numbers in the payload (own guard + control)
def label_tokens(p):
    return [t for t in (b'Status:', b'CRITICAL PATH', b'PROGRAMME CONDITIONAL', b'Chapter~1', b'Chapter~2',
                        b'Chapter 1', b'Appendix~H') if t in p]


assert not label_tokens(payload)
print('status/hard-number tokens: CLEAN')
fired = bool(label_tokens(payload.replace(b'close nothing', b'CRITICAL PATH close nothing', 1)))
print('CTRL-%s status-tokens' % ('FIRED' if fired else 'DEAD'))
assert fired

# the four-coordinate gauge criterion must not be restated for the slice tuple (F1): own guard + control
BAD = b'If \\(\\zeta\\) is not parallel to \\(b\\), so that \\(F\\neq0\\)'
assert BAD not in payload
ctrl = payload.replace(b'If \\(\\zeta_J\\) is not parallel to \\(b_J\\),', BAD + b',', 1)
print('r1 gauge-criterion sentence absent: CLEAN ; CTRL-%s' % ('FIRED' if BAD in ctrl else 'DEAD'))
assert BAD in ctrl

post = pk.splice_before(pre, ANCHOR, payload)
i = pre.index(ANCHOR)
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:]
assert post[i - 4:i] == b'\r\n\r\n' and post[i + len(payload) - 4:i + len(payload)] == b'\r\n\r\n'
print('INS %s %d B %d CRLF' % (h(payload), len(payload), payload.count(b'\r\n')))
print('POST %s %d B (= PRE + INS: %s)' % (h(post), len(post), len(post) == len(pre) + len(payload)))
print('insert at PRE line %d (before the Missing step of Problem A)' % (pre[:i].count(b'\n') + 1))
open(os.path.join(HERE, 'payload_appH_r2.crlf.tex'), 'wb').write(payload)
open(os.path.join(HERE, 'appH-microscopic-proofs-spliced-r2.tex'), 'wb').write(post)
print('wrote payload_appH_r2.crlf.tex and appH-microscopic-proofs-spliced-r2.tex')

# diff_r1_r2: exact record of the source changes between rounds
r1 = open(os.path.join(HERE, 'payload_src_appH_r1.tex'), 'rb').read()
assert h(r1).startswith(R1_SRC_SHA1), 'r1 source moved'
a = r1.decode('ascii').split('\n')
b = src.decode('ascii').split('\n')
ud = list(difflib.unified_diff(a, b, 'payload_src_appH_r1.tex', 'payload_src_appH_r2.tex', lineterm='', n=0))
txt = '\n'.join(ud) + '\n'
open(os.path.join(HERE, 'diff_r1_r2.txt'), 'w', newline='\n').write(txt)
nminus = sum(1 for l in ud if l.startswith('-') and not l.startswith('---'))
nplus = sum(1 for l in ud if l.startswith('+') and not l.startswith('+++'))
same = len(set(a) & set(b))
print('diff_r1_r2.txt %s: %d source lines removed, %d added, %d unchanged (r1 %d lines, r2 %d lines)'
      % (h(txt.encode())[:12], nminus, nplus, same, len(a), len(b)))
