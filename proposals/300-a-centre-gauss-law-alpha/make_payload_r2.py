#!/usr/bin/env python3
"""Package 300 r2 payload generator (review-r1 snippets 1-4 applied; sign of delta A pinned).  Run from the repository root:
    python proposals/300-a-centre-gauss-law-alpha/make_payload_r2.py
Pins the live appH PRE, converts the LF source payload_src_appH_r2.tex to the CRLF payload, runs the payload_kit
guards with every positive control plus backslash-survival, status/process-token, number-provenance, verify-output
and anchor-context guards (each with its own positive control), and splices before the full unique Missing-step
anchor of Problem A (directly after the item-213 tangency paragraph).  Writes only into this folder.
"""
import os
import re
import sys
sys.path.insert(0, 'scripts')
import payload_kit as pk  # noqa: E402

HERE = 'proposals/300-a-centre-gauss-law-alpha'
APPH = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1, PRE_LEN = '2cdae0f3bd229fb73a6650e369f64aed6dbcd0ab', 1708800
ANCHOR = (b'\\paragraph{Missing step.}\r\n'
          b'Either route of the Problem~A item of Section~\\ref{sec:ch17-done}:')

src = open(os.path.join(HERE, 'payload_src_appH_r2.tex'), 'rb').read()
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
T213 = b'\\paragraph{The points where \\(b\\) is tangent to \\(\\partial R\\) in the first-order change of \\(P_\\omega\\)'


def context_ok(data, j):
    prev = data[:j].rstrip(b'\r\n')
    win = data[j - 16000:j]
    return (prev.endswith(b'derive the dictionary assumption, and close nothing in Problem~A.')
            and T213 in win and win[win.index(T213):].count(b'\\paragraph{') == 1)


assert context_ok(pre, i)
print('anchor context: preceded directly by the item-213 tangency paragraph (no other paragraph in between)')
fired = not context_ok(pre.replace(b'The points where \\(b\\) is tangent', b'The point where \\(b\\) is tangent', 1), i)
print('CTRL-%s anchor-context' % ('FIRED' if fired else 'DEAD'))
assert fired

# ---- payload guards ---------------------------------------------------------------------------------------------
payload = pk.to_crlf_payload(src)
TOKENS = {b'\\ref': 4, b'\\eqref': 0, b'\\cite': 0, b'\\Xi': src.count(b'\\Xi'), b'\\partial': src.count(b'\\partial'),
          b'\\alpha': src.count(b'\\alpha'), b'\\kappa': src.count(b'\\kappa')}
print('pinned token counts: ' + ', '.join('%s=%d' % (k.decode(), v) for k, v in TOKENS.items()))
assert TOKENS[b'\\Xi'] > 10 and TOKENS[b'\\kappa'] == 2
cfg = pk.GuardConfig(closer=b'close nothing in Problem~A.\r\n\r\n',
                     closer_token=b'close nothing in Problem~A',
                     cite_keys=set(),
                     token_counts=TOKENS)
pk.check_payload(payload, cfg)
for lab in (b'sec:status-B', b'ass:emergent-op'):
    assert (b'\\ref{' + lab + b'}') in payload
print('refs: sec:status-B (x3), ass:emergent-op (x1); labels verified by the kit label guard')

d = pk.escape_survival(src, payload)
print('backslash-survival: ' + ('CLEAN' if not d else repr(d)))
assert not d
fired = bool(pk.escape_survival(src, payload.replace(b'\\partial R', b'partial R', 1)))
print('CTRL-%s backslash-survival' % ('FIRED' if fired else 'DEAD'))
assert fired
for cmd in (b'\\rho', b'\\nu', b'\\tilde', b'\\theta', b'\\lvert', b'\\rvert', b'\\wedge', b'\\Delta', b'\\epsilon'):
    assert payload.count(cmd) == src.count(cmd) > 0, cmd
fired = payload.replace(b'\\rho', b'\rho', 1).count(b'\\rho') == src.count(b'\\rho')
print('escape-prone commands survive; CTRL-%s escape-prone' % ('DEAD' if fired else 'FIRED'))
assert not fired


def label_tokens(p):
    return [t for t in (rb'Status:', rb'CRITICAL PATH', rb'PROGRAMME CONDITIONAL', rb'Chapter~\d', rb'Chapter \d',
                        rb'Appendix~H', rb'DERIVED', rb'(?i)breakthrough', rb'(?i)milestone', rb'(?i)\bswarm',
                        rb'(?i)\bscout', rb'(?i)\bauthor', rb'(?i)\bproposal', rb'(?i)\bfigure')
            if re.search(t, p)]


assert not label_tokens(payload)
print('status/process tokens: CLEAN')
fired = bool(label_tokens(payload.replace(b'close nothing', b'CRITICAL PATH close nothing', 1)))
print('CTRL-%s status-tokens' % ('FIRED' if fired else 'DEAD'))
assert fired
fired = bool(label_tokens(payload.replace(b'close nothing', b'the scout route close nothing', 1)))
print('CTRL-%s process-tokens' % ('FIRED' if fired else 'DEAD'))
assert fired

ALLOWED = {b'0', b'1', b'2', b'3', b'4'}


def numbers(p):
    t = re.sub(rb'\\(?:cite|ref|eqref)\{[^}]*\}', b'', p)
    t = re.sub(rb'\\[a-zA-Z]+', b'', t)
    return set(re.findall(rb'(?<![A-Za-z_^])\d+(?:\.\d+)?', t))


extra = numbers(payload) - ALLOWED
print('numbers in payload: %s ; unlisted: %s' % (sorted(numbers(payload)), sorted(extra)))
assert not extra
fired = bool(numbers(payload.replace(b'below \\(2', b'below \\(2.5', 1)) - ALLOWED)
print('CTRL-%s number-provenance' % ('FIRED' if fired else 'DEAD'))
assert fired

# ---- verify outputs the payload relies on ---------------------------------------------------------------------
for f in ('verify_300_r2.out', 'verify_300_r2_offdef.out'):
    o = open(os.path.join(HERE, f), 'rb').read()
    assert o.count(b'SUMMARY: 0 FAIL') == 1 and b'CTRL-DEAD' not in o and b'\nFAIL' not in o, f
    for need in (b'PASS A2 ', b'PASS A3 ', b'PASS A4 ', b'PASS A5 ', b'PASS A6 ', b'PASS A7c ', b'PASS A7d ',
                 b'PASS B1 ', b'PASS B3 ', b'PASS B4 ', b'PASS B7 ', b'PASS C1 ', b'PASS C2 electric-only',
                 b'PASS D1 ', b'PASS D2 ', b'PASS D3 ', b'PASS D4 ', b'PASS A8a ', b'PASS A8b ',
                 b'PASS A8c delta A_nu = +(d_nu lam + eps a_nu Xi_sin lam)'):
        assert need in o, (f, need)
print('verify outputs (default, off-default): 0 FAIL, no dead control, every PASS line the payload relies on present')
fired = b'SUMMARY: 0 FAIL' in b'SUMMARY: 1 FAIL'
print('CTRL-%s verify-output' % ('DEAD' if fired else 'FIRED'))
assert not fired

# ---- sign of the gauge action (review-r1 M1): delta A = +D_eps lambda, pinned by verify A8 -----------------------
PLUS, MINUS = b'\\(\\delta A=D_\\epsilon\\lambda\\)', b'-D_\\epsilon'


def sign_ok(p):
    return p.count(PLUS) == 1 and MINUS not in p


assert sign_ok(payload)
print('sign guard: payload states \\(\\delta A=D_\\epsilon\\lambda\\) once and contains no -D_\\epsilon')
fired = not sign_ok(payload.replace(PLUS, b'\\(\\delta A=-D_\\epsilon\\lambda\\)', 1))
print('CTRL-%s sign-guard' % ('FIRED' if fired else 'DEAD'))
assert fired
for snip in (b'which are formally, modulo the generators', b'but for \\(q_S\\wedge a_S\\neq0\\), by the argument above,',
             b'the decomposition of that split needs a third term'):
    assert payload.count(snip) == 1, snip
assert b'the split acquires a third term' not in payload
print('review-r1 snippets 2-4 present exactly once; old m3 wording absent')

# ---- splice -----------------------------------------------------------------------------------------------------
post = pk.splice_before(pre, ANCHOR, payload)
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:]
assert post[i - 4:i] == b'\r\n\r\n' and post[i + len(payload) - 4:i + len(payload)] == b'\r\n\r\n'
assert len(post) == len(pre) + len(payload)
assert post.count(ANCHOR) == 1 and post.count(payload) == 1
open(os.path.join(HERE, 'payload_appH_r2.crlf.tex'), 'wb').write(payload)
open(os.path.join(HERE, 'appH-microscopic-proofs-spliced-r2.tex'), 'wb').write(post)
print('INS %s %d B' % (pk.sha1(payload), len(payload)))
print('POST %s %d B (= PRE + INS, recomputed by slicing)' % (pk.sha1(pre[:i] + payload + pre[i:]),
                                                            len(pre[:i] + payload + pre[i:])))
assert pk.sha1(post) == pk.sha1(pre[:i] + payload + pre[i:])
print('insertion line %d' % pk.line_of(post, i))
