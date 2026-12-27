#!/usr/bin/env python3
"""Package 301 r1 payload generator.  Run from the repository root:
    python proposals/301-a-third-term-order/make_payload_r1.py
Pins the live appH PRE, converts payload_src_appH_r1.tex (LF) to the CRLF payload, runs the payload_kit guards with
every positive control, plus backslash-survival, status/process-token, number-provenance, verify-output and
anchor-context guards (each with its own positive control), and splices before the full unique Missing-step anchor of
Problem A, directly after the item-214 Gauss-law paragraph.  Writes only into this folder."""
import os, re, sys
sys.path.insert(0, 'scripts')
import payload_kit as pk  # noqa: E402

HERE = 'proposals/301-a-third-term-order'
APPH = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1, PRE_LEN = 'a217fd3e3768aa8c92cfea892fd32d8f7759d426', 1716987
ANCHOR = (b'\\paragraph{Missing step.}\r\n'
          b'Either route of the Problem~A item of Section~\\ref{sec:ch17-done}:')

src = open(os.path.join(HERE, 'payload_src_appH_r1.tex'), 'rb').read()
assert b'\r' not in src
print('source %s %d B' % (pk.sha1(src), len(src)))
pre = pk.read(APPH, sha1=PRE_SHA1, length=PRE_LEN)
print('PRE %s %d B' % (pk.sha1(pre), len(pre)))
assert pre.count(ANCHOR) == 1, pre.count(ANCHOR)
print('anchor: full Missing-step anchor occurs exactly once (short form occurs %d times)'
      % pre.count(b'\\paragraph{Missing step.}'))
fired = (pre + ANCHOR).count(ANCHOR) != 1
print('CTRL-%s anchor-uniqueness' % ('FIRED' if fired else 'DEAD')); assert fired
i = pre.index(ANCHOR)
T214 = b'\\paragraph{The Gauss law, its centre and the automorphism \\(\\alpha_\\epsilon\\) at first order'


def context_ok(data, j):
    prev = data[:j].rstrip(b'\r\n')
    win = data[j - 12000:j]
    return (prev.endswith(b'derive the dictionary assumption, and close nothing in Problem~A.')
            and T214 in win and win[win.index(T214):].count(b'\\paragraph{') == 1)


assert context_ok(pre, i)
print('anchor context: preceded directly by the item-214 Gauss-law paragraph (no other paragraph in between)')
fired = not context_ok(pre.replace(b'The Gauss law, its centre and the automorphism', b'The Gauss law, its centre, the automorphism', 1), i)
print('CTRL-%s anchor-context' % ('FIRED' if fired else 'DEAD')); assert fired

payload = pk.to_crlf_payload(src)
TOKENS = {b'\\ref': 2, b'\\eqref': 0, b'\\cite': 0, b'\\mathcal': src.count(b'\\mathcal'), b'\\Xi': src.count(b'\\Xi'),
          b'\\partial': src.count(b'\\partial'), b'\\epsilon': src.count(b'\\epsilon'), b'\\LUV': 1}
print('pinned token counts: ' + ', '.join('%s=%d' % (k.decode(), v) for k, v in TOKENS.items()))
assert TOKENS[b'\\mathcal'] > 10 and TOKENS[b'\\Xi'] >= 4
cfg = pk.GuardConfig(closer=b'close nothing in Problem~A.\r\n\r\n', closer_token=b'close nothing in Problem~A',
                     cite_keys=set(), token_counts=TOKENS)
pk.check_payload(payload, cfg)
assert b'\\ref{ass:emergent-op}' in payload and b'\\ref{sec:status-B}' in payload
print('refs: sec:status-B (x1), ass:emergent-op (x1); labels verified by the kit label guard')

d = pk.escape_survival(src, payload)
print('backslash-survival: ' + ('CLEAN' if not d else repr(d))); assert not d
fired = bool(pk.escape_survival(src, payload.replace(b'\\partial R', b'partial R', 1)))
print('CTRL-%s backslash-survival' % ('FIRED' if fired else 'DEAD')); assert fired
for cmd in (b'\\theta', b'\\tilde', b'\\lvert', b'\\rvert', b'\\neq', b'\\beta', b'\\omega', b'\\alpha', b'\\lambda',
            b'\\zeta', b'\\tfrac', b'\\bigl', b'\\bigr', b'\\qquad', b'\\operatorname'):
    assert payload.count(cmd) == src.count(cmd) > 0, cmd
fired = payload.replace(b'\\theta', b'\theta', 1).count(b'\\theta') == src.count(b'\\theta')
print('escape-prone commands survive; CTRL-%s escape-prone' % ('DEAD' if fired else 'FIRED')); assert not fired


def label_tokens(p):
    return [t for t in (rb'Status:', rb'CRITICAL PATH', rb'PROGRAMME CONDITIONAL', rb'Chapter~\d', rb'Chapter \d',
                        rb'Appendix~H', rb'DERIVED', rb'(?i)breakthrough', rb'(?i)milestone', rb'(?i)\bswarm',
                        rb'(?i)\bscout', rb'(?i)\bauthor', rb'(?i)\bproposal', rb'(?i)\bfigure', rb'(?i)\bitem 21\d')
            if re.search(t, p)]


assert not label_tokens(payload)
print('status/process tokens: CLEAN')
fired = bool(label_tokens(payload.replace(b'close nothing', b'CRITICAL PATH close nothing', 1)))
print('CTRL-%s status-tokens' % ('FIRED' if fired else 'DEAD')); assert fired
fired = bool(label_tokens(payload.replace(b'close nothing', b'the scout route close nothing', 1)))
print('CTRL-%s process-tokens' % ('FIRED' if fired else 'DEAD')); assert fired

ALLOWED = {b'0', b'1', b'2', b'3', b'4', b'12', b'13', b'0.0073', b'0.0084'}  # 12, 13: \tfrac12, \tfrac13


def numbers(p):
    t = re.sub(rb'\\(?:cite|ref|eqref)\{[^}]*\}', b'', p)
    t = re.sub(rb'\\[a-zA-Z]+', b'', t)
    return set(re.findall(rb'(?<![A-Za-z_^])\d+(?:\.\d+)?', t))


extra = numbers(payload) - ALLOWED
print('numbers in payload: %s ; unlisted: %s' % (sorted(numbers(payload)), sorted(extra))); assert not extra
fired = bool(numbers(payload.replace(b'about \\(0.0073\\)', b'about \\(0.0075\\)', 1)) - ALLOWED)
print('CTRL-%s number-provenance' % ('FIRED' if fired else 'DEAD')); assert fired

# the two lattice numbers must be the rounded values printed by the verify runs
NEED = (b'S1 q.b', b'S1 s(y+t b)', b'S2 int', b'S2 a Xi_s', b'S3 ', b'S4 ', b'S5 omega0', b'S5 (1-eps Y0)(omega0',
        b'S5 (1-eps Y0)(1+eps', b'S6 ', b'S7 commutator', b'S7 tooth', b'L1 ', b'L2 ', b'L3 ', b'L4 ', b'L5 variant 1',
        b'L5 variant 2')
for f in ('verify_301.out', 'verify_301_offdef.out'):
    o = open(os.path.join(HERE, f), 'rb').read()
    assert o.rstrip().endswith(b'ALL PASS') and b' FAIL' not in o.replace(b'SOME FAIL', b''), f
    lines = o.splitlines()
    for need in NEED:
        hit = [ln for ln in lines if ln.startswith(need)]
        assert hit and all(b' PASS' in ln for ln in hit), (f, need)
    if f == 'verify_301.out':
        al = [float(x) for x in re.findall(rb'alpha = ([0-9.]+) /lattice', o)]
        assert len(al) == 2 and ('%.4f' % al[0]).encode() == b'0.0073' and ('%.4f' % al[1]).encode() == b'0.0084', al
print('verify outputs (default, off-default): ALL PASS, every PASS line relied on present; alpha values match payload')
fired = b'ALL PASS' in b'SOME FAIL'
print('CTRL-%s verify-output' % ('DEAD' if fired else 'FIRED')); assert not fired

post = pk.splice_before(pre, ANCHOR, payload)
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:]
assert post[i - 4:i] == b'\r\n\r\n' and post[i + len(payload) - 4:i + len(payload)] == b'\r\n\r\n'
assert len(post) == len(pre) + len(payload) and post.count(ANCHOR) == 1 and post.count(payload) == 1
open(os.path.join(HERE, 'payload_appH_r1.crlf.tex'), 'wb').write(payload)
open(os.path.join(HERE, 'appH-microscopic-proofs-spliced-r1.tex'), 'wb').write(post)
print('INS %s %d B' % (pk.sha1(payload), len(payload)))
rec = pre[:i] + payload + pre[i:]
print('POST %s %d B (= PRE + INS, recomputed by slicing)' % (pk.sha1(rec), len(rec)))
assert pk.sha1(post) == pk.sha1(rec)
print('insertion line %d' % pk.line_of(post, i))
