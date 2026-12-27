#!/usr/bin/env python3
"""Package 297 r2 payload generator.  Run from the repository root:
    python proposals/297-a-hs-prime-frozen-cone/make_payload_r2.py
Applies the gatekeeper corrections R1-R5 of review-r1.md verbatim to the r1 LF source (each old string must occur
exactly once, each new string exactly once afterwards), writes payload_src_appH_r2.tex and diff_r1_r2.txt, re-pins
the live appH PRE, runs the payload_kit guards with every positive control plus backslash-survival, status-token,
number-provenance and anchor-context guards (each with its own positive control), and splices before the full
unique Missing-step anchor of Problem A.  Writes only into this folder.
"""
import difflib
import hashlib
import os
import re
import sys
sys.path.insert(0, 'scripts')
import payload_kit as pk  # noqa: E402

HERE = 'proposals/297-a-hs-prime-frozen-cone'
APPH = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1, PRE_LEN = '59c058c91ba33917e3c1006ea6f0ef8bf90e58a1', 1679841
R1_SRC_SHA1 = None  # recorded on output, compared below with r1 INS via to_crlf_payload
R1_INS_SHA1 = '467deec299c7de34a6a545e8bf093ba7212bf65d'
ANCHOR = (b'\\paragraph{Missing step.}\r\n'
          b'Either route of the Problem~A item of Section~\\ref{sec:ch17-done}:')

CORR = [
    ('R1',
     r"At \(z\in\partial R\) write \(b_n=b\cdot n\) and \(b_\parallel=b-b_nn\).",
     r"At \(z\in\partial R\), with \(n\) the outward normal, write \(b_n=b\cdot n\), \(b_\parallel=b-b_nn\) and "
     r"\(\partial_nh=n\cdot\partial h\); as a subscript of \(C_n\), \(\Upsilon_n\), \(k_n\) and \(K_n\), \(n\) is "
     r"the replica index."),
    ('R2',
     r"  \partial_n\Upsilon_n(\beta)\big|_{n=1}=-\frac16\Bigl(1+\frac{\beta^2}4\Bigr)e^{-\beta^2/4}",
     r"  \frac{\mathrm d}{\mathrm dn}\Upsilon_n(\beta)\Big|_{n=1}=-\frac16\Bigl(1+\frac{\beta^2}4\Bigr)e^{-\beta^2/4}"),
    ('R3',
     r"to within \(10^{-12}\) by quadrature for \(\beta\) between \(0.05\) and \(6\),",
     r"to within \(10^{-12}\) by quadrature at thirteen values of \(\beta\) between \(0.05\) and \(6\),"),
    ('R4',
     r"and since \(\Upsilon_n''(0)=0\) below,",
     r"and since \(\Upsilon_n''(0)=0\) by the vanishing of the integrated normal components of \(D\) in the "
     r"paragraph on the relative heat trace for data perturbed at first order,"),
    ('R5',
     r"\((\lvert b\rvert\Lambda)^{2/n}\ell/\ell_\omega\) for the replica index \(n>1\), without the assumption on "
     r"the kernel made there.",
     r"\((\lvert b\rvert\Lambda)^{2/n}\ell/\ell_\omega\) for the replica indices \(n=2,3,4\) computed above, without "
     r"the assumption on the kernel made there; for the entropy this is one power of \(\lvert b\rvert\Lambda\) below "
     r"the order \(\lvert b\rvert\Lambda\,\ell/\ell_\omega\) obtained there under that assumption, since the moment "
     r"above is smaller than its bound by \(\lvert b\rvert\Lambda\)."),
]


def h(b):
    return hashlib.sha1(b).hexdigest()


# ---- r1 -> r2 source -------------------------------------------------------------------------------------------
src1 = open(os.path.join(HERE, 'payload_src_appH_r1.tex'), 'rb').read()
assert h(pk.to_crlf_payload(src1)) == R1_INS_SHA1, 'r1 source does not reproduce the r1 INS'
print('r1 source %s %d B reproduces r1 INS %s' % (h(src1), len(src1), R1_INS_SHA1))
s = src1.decode('ascii')
for tag, old, new in CORR:
    assert s.count(old) == 1, (tag, 'old', s.count(old))
    assert s.count(new) == 0, (tag, 'new pre-exists')
    s = s.replace(old, new, 1)
    assert s.count(new) == 1 and s.count(old) == 0, (tag, 'post')
    print('%s applied verbatim (old 1 -> 0, new 0 -> 1)' % tag)
# positive control for the verbatim-application guard: a non-matching old string must be rejected
fired = src1.decode('ascii').count(CORR[0][1].replace('write', 'put')) != 1
print('CTRL-%s correction-anchor' % ('FIRED' if fired else 'DEAD'))
assert fired
src = s.encode('ascii')
open(os.path.join(HERE, 'payload_src_appH_r2.tex'), 'wb').write(src)
print('r2 source %s %d B' % (h(src), len(src)))

a = src1.decode('ascii').splitlines(keepends=True)
b = s.splitlines(keepends=True)
diff = list(difflib.unified_diff(a, b, 'payload_src_appH_r1.tex', 'payload_src_appH_r2.tex', n=0))
hunks = [d for d in diff if d.startswith('@@')]
minus = [d for d in diff if d.startswith('-') and not d.startswith('---')]
plus = [d for d in diff if d.startswith('+') and not d.startswith('+++')]
assert len(hunks) == 5 and len(minus) == 5 and len(plus) == 5, (len(hunks), len(minus), len(plus))
# each changed line pair carries exactly one correction
order = []
for m, p in zip(minus, plus):
    tags = [t for t, o, n in CORR if o in m and n in p and m[1:].replace(o, n) == p[1:]]
    assert len(tags) == 1, tags
    order.append(tags[0])
assert sorted(order) == ['R1', 'R2', 'R3', 'R4', 'R5'], order
print('hunk order (by line): ' + ' '.join(order))
hdr = ('diff_r1_r2.txt: package 297, payload source r1 -> r2.  Exactly five changed lines, one per gatekeeper\n'
       'correction R1..R5 of review-r1.md, applied verbatim; no other byte differs.\n'
       'Mapping (hunk order R1, R4, R2, R3, R5 by line): R1 notation of n (finding 4); R2 d/dn at n=1 (finding 4);\n'
       'R3 thirteen values (finding 5); R4 source of Upsilon_n\'\'(0)=0 (finding 3); R5 n=2,3,4 and reconciliation with 210 (iv)\n'
       '(findings 1 and 2).\n\n')
open(os.path.join(HERE, 'diff_r1_r2.txt'), 'w', newline='\n').write(hdr + ''.join(diff))
print('diff_r1_r2.txt: %d hunks, %d lines removed, %d added; each pair = exactly one correction' %
      (len(hunks), len(minus), len(plus)))
assert len(a) == len(b)

# ---- PRE and anchor ---------------------------------------------------------------------------------------------
pre = pk.read(APPH, sha1=PRE_SHA1, length=PRE_LEN)
print('PRE %s %d B' % (h(pre), len(pre)))
assert pre.count(ANCHOR) == 1, 'anchor count %d' % pre.count(ANCHOR)
print('anchor: full Missing-step anchor occurs exactly once (short form occurs %d times)'
      % pre.count(b'\\paragraph{Missing step.}'))
fired = (pre + ANCHOR).count(ANCHOR) != 1
print('CTRL-%s anchor-uniqueness' % ('FIRED' if fired else 'DEAD'))
assert fired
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

# ---- payload guards ---------------------------------------------------------------------------------------------
assert b'\r' not in src
payload = pk.to_crlf_payload(src)
TOKENS = {b'\\ref': 3, b'\\eqref': 0, b'\\cite': 0, b'\\Upsilon': 11, b'\\Xi': 15, b'\\LUV': 3, b'\\kappa': 2}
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
# every backslash command of each R-replacement string survives in the CRLF payload
for tag, old, new in CORR:
    assert new.replace('\n', '\r\n').encode('ascii') in payload, tag
fired = CORR[1][2].replace('\\mathrm', 'mathrm').encode('ascii') in payload
print('R1-R5 strings present byte-exact in CRLF payload; CTRL-%s r-string-survival' % ('DEAD' if fired else 'FIRED'))
assert not fired


def label_tokens(p):
    return [t for t in (b'Status:', b'CRITICAL PATH', b'PROGRAMME CONDITIONAL', b'Chapter~1', b'Chapter~2',
                        b'Chapter 1', b'Appendix~H', b'DERIVED', b'breakthrough', b'milestone') if t in p]


assert not label_tokens(payload)
print('status/hard-number tokens: CLEAN')
fired = bool(label_tokens(payload.replace(b'close nothing', b'CRITICAL PATH close nothing', 1)))
print('CTRL-%s status-tokens' % ('FIRED' if fired else 'DEAD'))
assert fired

# the Renyi rate must no longer be stated for general n>1
assert b'replica index \\(n>1\\)' not in payload and b'replica indices \\(n=2,3,4\\) computed above' in payload
fired = b'replica index \\(n>1\\)' in src1
print('renyi-scope: no "replica index n>1" claim; CTRL-%s renyi-scope (present in r1)' % ('FIRED' if fired else 'DEAD'))
assert fired

ALLOWED = {b'0', b'1', b'2', b'3', b'4', b'5', b'6', b'12', b'24', b'48', b'96', b'192',
           b'0.05', b'1.5', b'0.2', b'10', b'16'}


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
             b'PASS D1 gauge invariance on lattice cover', b'PASS C5 n=3 exponent', b'PASS C5 n=4 exponent',
             b'PASS C5 n=2 exponent', b'PASS A4 entropy normal remainder'):
    assert need in out, need
u13 = open(os.path.join(HERE, 'run_u13_297.out'), 'rb').read()
bvals = set(float(x) for x in re.findall(rb'PASS (?:C4 |B1 )?u\(([0-9.]+)\)', out + u13))
assert b'SUMMARY: 0 FAIL' in u13 and len(bvals) == 13 and min(bvals) == 0.05 and max(bvals) == 6.0, sorted(bvals)
print('R3 "thirteen values of beta between 0.05 and 6": %d distinct PASS values in verify_297.out (C4, B1) '
      '+ run_u13_297.out: %s' % (len(bvals), ', '.join('%g' % v for v in sorted(bvals))))
fired = len(bvals - {4.0}) != 13
print('CTRL-%s thirteen-count' % ('FIRED' if fired else 'DEAD'))
assert fired

# ---- splice -----------------------------------------------------------------------------------------------------
post = pk.splice_before(pre, ANCHOR, payload)
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:]
assert post[i - 4:i] == b'\r\n\r\n' and post[i + len(payload) - 4:i + len(payload)] == b'\r\n\r\n'
assert post.count(ANCHOR) == 1
assert pre[:i] + payload + pre[i:] == post
print('INS %s %d B %d CRLF' % (h(payload), len(payload), payload.count(b'\r\n')))
print('POST %s %d B (= PRE + INS: %s)' % (h(post), len(post), len(post) == len(pre) + len(payload)))
print('insert at PRE line %d (before the Missing step of Problem A)' % (pre[:i].count(b'\n') + 1))
open(os.path.join(HERE, 'payload_appH_r2.crlf.tex'), 'wb').write(payload)
open(os.path.join(HERE, 'appH-microscopic-proofs-spliced-r2.tex'), 'wb').write(post)
print('wrote payload_src_appH_r2.tex, diff_r1_r2.txt, payload_appH_r2.crlf.tex, appH-microscopic-proofs-spliced-r2.tex')
