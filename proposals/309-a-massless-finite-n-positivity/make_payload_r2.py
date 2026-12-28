#!/usr/bin/env python3
"""Package 309 r2: build the appH payload from payload_src_appH_r2.tex (r1 + review-r1 snippets M1, m1, m2 verbatim), run kit guards + positive controls,
backslash survival, own guards, splice before A's Missing step (after the item-220 paragraph), write POST.
Run from the repository root:  python proposals/309-a-massless-finite-n-positivity/make_payload_r2.py
Writes only inside proposals/309-a-massless-finite-n-positivity/. No bib change."""
import os, re, sys, io, contextlib
sys.path.insert(0, 'scripts')
import payload_kit as pk

D = 'proposals/309-a-massless-finite-n-positivity'
PRE_SHA1, PRE_LEN = 'bbe1824ddc10b4cbc24a05b9b845af2fa997821b', 1754872
ANCHOR = (b'\\paragraph{Missing step.}\r\nEither route of the Problem~A item of '
          b'Section~\\ref{sec:ch17-done}:')

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)   # re-hash PRE first
print('PRE re-hash: OK (%s / %d)' % (PRE_SHA1, PRE_LEN))
assert pre.count(ANCHOR) == 1, 'anchor count %d' % pre.count(ANCHOR)
print('full anchor occurrences in PRE: 1')
i220 = pre.index(b'\\paragraph{Rotation positivity of the one-loop two-point function on the time-zero fields at the constant block')
ianc = pre.index(ANCHOR)
assert i220 < ianc and pre.count(b'\\paragraph{', i220 + 1, ianc) == 0
print('anchor is the first paragraph after the item-220 paragraph: OK')

BIB_SHA1, BIB_LEN = '6a035774a5b604ba35f4a6c2404a026abdbab0d7', 46513
bib = pk.read('bib/namcg.bib', sha1=BIB_SHA1, length=BIB_LEN)
print('BIB re-hash (unchanged by this package): OK (%s / %d)' % (BIB_SHA1, BIB_LEN))
keys = pk.bib_keys(bib)

src = open(os.path.join(D, 'payload_src_appH_r2.tex'), 'rb').read()
payload = pk.to_crlf_payload(src)
PINS = {b'\\Lambda': 10, b'\\kappa': 16, b'\\theta_1': 4, b'\\epsilon': 3, b'\\omega': 2, b'\\sigma': 3, b'G_N': 9}
cfg = pk.GuardConfig(closer=b'this paragraph does not close Problem~A.\r\n\r\n',
                     closer_token=b'does not close Problem~A',
                     cite_keys=keys, token_counts=PINS)
pk.check_payload(payload, cfg)
assert b'\\cite' not in payload; print('citations in payload: none')
ctrl = payload.replace(b'Hadamard', b'Hadamard~\\cite{X}', 1)
assert b'\\cite' in ctrl; print('CTRL-FIRED no-cite')

diff = pk.escape_survival(src, payload)
print('escape-survival: ' + ('CLEAN' if not diff else repr(diff)))
assert not diff
for tok in (b'\\theta_1', b'\\tau_i', b'\\varphi' if b'\\varphi' in payload else b'\\theta_2', b'\\rvert'):
    rep = {b'\\t': b'\x09', b'\\v': b'\x0b', b'\\r': b'\x0d'}[tok[:2]]
    eaten = payload.replace(tok, rep + tok[2:], 1)
    fired = bool(pk.escape_survival(src, eaten))
    print('CTRL-%s escape-survival %s' % ('FIRED' if fired else 'DEAD', tok.decode()))
    assert fired

NO_LABEL = rb'CRITICAL PATH|PROGRAMME CONDITIONAL|\bDERIVED\b|\bis closed\b|\bcloses Problem'
assert not re.search(NO_LABEL, payload), 'label wording present'
print('guard no-label-wording: CLEAN')
c2 = payload.replace(b'does not close Problem~A.', b'does not close Problem~A, which is DERIVED.', 1)
assert re.search(NO_LABEL, c2); print('CTRL-FIRED no-label-wording')

MUST = [b'with equality only at \\(p=0\\), the trace, which does not enter \\(V\\) (exact).',
        b'has no counterpart at any \\(q\\), \\(q=0\\) included, and at any coupling (exact).',
        b'\\(G_N(0)-G_N(e_1)=(N^4-1)/(8\\kappa)\\) (exact).',
        b'For \\(g_{\\mathrm{YM}}>0\\) no proof is given here.',
        b'one or two couplings and pairs of weights for each odd \\(N\\) from \\(9\\) to \\(27\\), the form is positive semidefinite at every \\(q\\neq0\\).',
        b'negative on some of those with \\(N\\ge19\\), among them \\(g_{\\mathrm{YM}}^2N^2=10\\) at \\(N=19\\), \\(21\\), \\(23\\), \\(25\\) and \\(27\\).',
        b'where the form is not nonnegative at every coupling.',
        b'is not a kernel of positive type on the orders computed',
        b'so the positivity found does not follow from \\(M_N\\ge0\\) alone.',
        b'at every \\(q\\neq0\\) (exact).',
        b'for every \\(\\epsilon>0\\) (exact).',
        b'neither regularisation is derived from the matrix model.',
        b'a term that the quadratic part of \\(S_{\\mathrm E}\\) does not contain',
        b'use the standard asymptotics of the lattice Green function, checked numerically',
        b'the cubic coupling to the connection fluctuations, the four-leg term of \\(V\\), the time-zero momenta and the higher chaoses are not treated',
        b'They do not construct an interacting state space',
        b'does not give the positivity of the interacting measure',
        b'beyond the Gaussian order the reconstruction remains an input',
        b'They do not derive Assumption~\\ref{ass:dictionary}',
        b'For \\(\\kappa_{12}=\\kappa_{34}=1\\) and \\(1\\ll\\lvert p\\rvert\\ll N\\) the function',
        b'to the left of all of them and to the right of all of them, and is positive at \\(z=0\\); since \\(D\\) times the product of the factors \\(z+\\lvert q\\rvert^2+t_j\\) is a polynomial of degree one more than the number of poles, its zeros are real',
        b'At fixed \\(g_{\\mathrm{YM}}^2N^2\\) the planar part therefore dominates']
MUSTNOT = [b'interacting measure is reflection positive', b'the reconstruction is matrix-derived beyond',
           b'derives Assumption', b'discharges Assumption', b'state space is constructed',
           b'for all families', b'for every \\(N\\)', b'for all \\(N\\)', b'uniformly in \\(N\\)', b'between about',
           b'on the class', b'positivity survives', b'Stieltjes', b'complete Bernstein',
           b'At fixed coupling', b'and also to the left of all of them', b'its zeros are therefore real',
           b'For \\(1\\ll\\lvert p\\rvert\\ll N\\)']
def own_guard(p):
    return all(p.count(m) == 1 for m in MUST) and not any(m in p for m in MUSTNOT)
assert own_guard(payload)
print('guard scope-content: CLEAN (%d required, %d forbidden)' % (len(MUST), len(MUSTNOT)))
for m in MUST:
    assert not own_guard(payload.replace(m, b'XX', 1))
print('CTRL-FIRED scope-content required x%d' % len(MUST))
for m in MUSTNOT:
    assert not own_guard(payload + m)
print('CTRL-FIRED scope-content forbidden x%d' % len(MUSTNOT))

REQ = b'At fixed \\(g_{\\mathrm{YM}}^2N^2\\)'
assert payload.count(REQ) == 1, 'required phrase count %d' % payload.count(REQ)
print('guard required-phrase %s: CLEAN (count 1)' % REQ.decode())
c3 = payload.replace(REQ, b'At fixed coupling', 1)
assert c3.count(REQ) != 1; print('CTRL-FIRED required-phrase (reverted to "At fixed coupling")')
c4 = payload.replace(b'dominates at every fixed nonzero momentum', b'dominates at every fixed nonzero momentum (' + REQ + b')', 1)
assert c4.count(REQ) != 1; print('CTRL-FIRED required-phrase (duplicated)')

DEC = rb'\d\.\d'
assert not re.search(DEC, payload); print('guard no-decimal-numbers: CLEAN')
assert re.search(DEC, payload + b' 0.15 '); print('CTRL-FIRED no-decimal-numbers')

REFS = set(re.findall(rb'\\ref\{([^}]*)\}', payload))
assert REFS == {b'ass:dictionary'}, REFS
print('refs: %s' % sorted(r.decode() for r in REFS))
assert b'\\label{' not in payload; print('no new labels: OK')

post = pk.splice_before(pre, ANCHOR, payload)
i = pre.index(ANCHOR)
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:]
assert post[i - 5:i] == b'.\r\n\r\n', 'payload must follow the item-220 closing sentence and a blank line'
assert pre[:i].endswith(b'and this paragraph does not close Problem~A.\r\n\r\n')
open(os.path.join(D, 'payload_appH_r2.crlf.tex'), 'wb').write(payload)
open(os.path.join(D, 'appH-microscopic-proofs-spliced-r2.tex'), 'wb').write(post)
pk.splice_report(pre, payload, post, ANCHOR)
alt = pre[:i] + payload + pre[i:]
print('POST recomputed by slicing: sha1 %s  %d B  equal=%s' % (pk.sha1(alt), len(alt), alt == post))


def pin_passes(tok, n):
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            pk.check_payload(payload, pk.GuardConfig(closer=cfg.closer, closer_token=cfg.closer_token,
                                                     cite_keys=keys, token_counts={tok: n}))
        return True
    except BaseException:
        return False


for tok, n in PINS.items():
    assert pin_passes(tok, n), 'true pin rejected %r' % tok
    for wrong in (n - 1, n + 1):
        ok = pin_passes(tok, wrong)
        print('CTRL-%s token-count:%s=%d %s' % ('DEAD' if ok else 'FIRED', tok.decode(), wrong,
                                                'accepted' if ok else 'rejected'))
        assert not ok
print('token pins accepted: %s' % {k.decode(): v for k, v in PINS.items()})
