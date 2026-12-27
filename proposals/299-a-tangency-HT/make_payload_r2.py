#!/usr/bin/env python3
"""Package 299 r2 payload generator.  Run from the repository root:
    python proposals/299-a-tangency-HT/make_payload_r2.py
Builds payload_src_appH_r2.tex from the r1 source by the review-r1 replacements R1, R2 and F3 (each exactly once),
writes diff_r1_r2.txt, then:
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

import difflib
R1SRC_SHA1 = 'd91dfe744a622d44c213961e98c61bf8311ff75e'
src1 = open(os.path.join(HERE, 'payload_src_appH_r1.tex'), 'rb').read()
assert pk.sha1(src1) == R1SRC_SHA1 and b'\r' not in src1
REPL = [
    ('R2a',
     rb"\(f_0\) is proportional to the distance of the line from \(\mathcal T\), and by (i)",
     rb"\(f_0\) vanishes on the lines through the midpoints of the chords of \(\partial R\) parallel to \(b_J\) of length \(\lvert b_J\rvert\), which lie within a distance of order \(\lvert b\rvert^2\) of the point, and is proportional to the distance of the line from them, and by (i)"),
    ('R2b',
     rb"So for every \(b\) the function \(\kappa\) is unbounded on each neighbourhood of the point, integrable there to every power below \(2\), and not square integrable.",
     rb"So for every \(b\) the function \(\kappa\) is unbounded near those midpoints, integrable there to every power below \(2\), and not square integrable."),
    ('R1',
     rb"(iii) \emph{The pairing without the support condition.} If \(\mathcal T\) has measure zero in \(\partial R\), then by (i), for all smooth \(\phi\), \(\psi\) with compact supports,",
     rb"(iii) \emph{The pairing without the support condition.} On a line of (i), \(f_0=0\) exactly when the line passes through the midpoint of a chord of \(\partial R\) parallel to \(b_J\) of length \(\lvert b_J\rvert\), and then no pair on it crosses \(\partial R\) there." + b"\n" +
     rb"If these lines form a set of measure zero, as when the normal curvature of \(\partial R\) along \(b_J\) does not vanish on \(\mathcal T\), then by (i), for all smooth \(\phi\), \(\psi\) with compact supports,"),
    ('F3', b"and the difference between two profiles scale", b"and the difference between two of them scale"),
]
src = src1
for tag, o, n in REPL:
    assert src.count(o) == 1, (tag, src.count(o))
    src = src.replace(o, n)
    assert src.count(n) == 1, tag
    print('replacement %s applied exactly once (%+d B)' % (tag, len(n) - len(o)))
fired = (src1 + REPL[0][1]).count(REPL[0][1]) == 1
print('CTRL-%s replacement-uniqueness' % ('DEAD' if fired else 'FIRED'))
assert not fired
assert b'has measure zero in' not in src and b'on each neighbourhood of the point' not in src
assert b'\r' not in src
open(os.path.join(HERE, 'payload_src_appH_r2.tex'), 'wb').write(src)
diff = difflib.unified_diff(src1.decode('ascii').splitlines(True), src.decode('ascii').splitlines(True),
                            'payload_src_appH_r1.tex', 'payload_src_appH_r2.tex', n=0)
open(os.path.join(HERE, 'diff_r1_r2.txt'), 'w', newline='\n').write(''.join(diff))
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
TOKENS = {b'\\ref': 1, b'\\eqref': 0, b'\\cite': 0, b'\\kappa': 12, b'\\LUV': 2, b'\\mathcal': 25, b'\\Xi': 4}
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
gout = open(os.path.join(HERE, 'verify_299_g.out'), 'rb').read()
assert gout.count(b'SUMMARY: 0 FAIL') == 1 and b'CTRL-DEAD' not in gout and b'\nFAIL' not in gout
for need in (b'PASS G1 ellipse a=1.30 c=0.80 depth = c|b|^2/8a^2', b'PASS G2 oblique b: normal depth',
             b'PASS G3 ellipsoid', b'PASS G4 no crossing pair', b'CTRL-FIRED T1 tent', b'CTRL-FIRED T2', b'CTRL-FIRED T4'):
    assert need in gout, need
print('tier G output: 0 FAIL, chord-midpoint depth O(|b|^2) checks and teeth T1, T2, T4 present')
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
open(os.path.join(HERE, 'payload_appH_r2.crlf.tex'), 'wb').write(payload)
open(os.path.join(HERE, 'appH-microscopic-proofs-spliced-r2.tex'), 'wb').write(post)
print('INS %s %d B' % (pk.sha1(payload), len(payload)))
print('POST %s %d B (= PRE + INS, recomputed by slicing)' % (pk.sha1(pre[:i] + payload + pre[i:]),
                                                            len(pre[:i] + payload + pre[i:])))
assert pk.sha1(post) == pk.sha1(pre[:i] + payload + pre[i:])
print('insertion line %d' % pk.line_of(post, i))
