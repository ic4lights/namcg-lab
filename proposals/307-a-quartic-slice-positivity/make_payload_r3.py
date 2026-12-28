#!/usr/bin/env python3
"""Package 307 r3: build the appH payload from payload_src_appH_r3.tex (review-r1 findings 1-4 and review-r2 finding 1 applied, plus the r3 off-slice band), run kit guards + positive controls,
backslash survival, own guards, splice before A's Missing step (after the item-219 paragraph), write POST.
Run from the repository root:  python proposals/307-a-quartic-slice-positivity/make_payload_r3.py
Writes only inside proposals/307-a-quartic-slice-positivity/."""
import os, re, sys, io, contextlib
sys.path.insert(0, 'scripts')
import payload_kit as pk

D = 'proposals/307-a-quartic-slice-positivity'
PRE_SHA1, PRE_LEN = 'decfa75a5483b5e92ddf2d13548afbfe735cafbd', 1746776
ANCHOR = (b'\\paragraph{Missing step.}\r\nEither route of the Problem~A item of '
          b'Section~\\ref{sec:ch17-done}:')

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)
print('PRE re-hash: OK (%s / %d)' % (PRE_SHA1, PRE_LEN))
assert pre.count(ANCHOR) == 1, 'anchor count %d' % pre.count(ANCHOR)
print('full anchor occurrences in PRE: 1')
i219 = pre.index(b'\\paragraph{A reflection of the Gaussian fluctuation measure built from the coordinate matrices')
ianc = pre.index(ANCHOR)
assert i219 < ianc and pre.count(b'\\paragraph{', i219 + 1, ianc) == 0
print('anchor is the first paragraph after the item-219 paragraph: OK')

src = open(os.path.join(D, 'payload_src_appH_r3.tex'), 'rb').read()
payload = pk.to_crlf_payload(src)
CITES = set()
PINS = {b'\\varrho': 12, b'\\sigma_1': 16, b'\\theta_1': 7, b'\\theta_2': 4, b'\\Theta': 3,
        b'\\mathrm': 11, b'\\mu_s': 5}
cfg = pk.GuardConfig(closer=b'this paragraph does not close Problem~A.\r\n\r\n',
                     closer_token=b'does not close Problem~A',
                     cite_keys=CITES, token_counts=PINS)
pk.check_payload(payload, cfg)
assert b'\\cite' not in payload
print('no citations in payload: OK')

diff = pk.escape_survival(src, payload)
print('escape-survival: ' + ('CLEAN' if not diff else repr(diff)))
assert not diff
for tok in (b'\\varrho', b'\\theta_1', b'\\sigma_1', b'\\mu_s'):
    eaten = payload.replace(tok, (b'\x09' if tok.startswith(b'\\t') else b'\x08') + tok[2:], 1)
    fired = bool(pk.escape_survival(src, eaten))
    print('CTRL-%s escape-survival %s' % ('FIRED' if fired else 'DEAD', tok.decode()))
    assert fired

NO_LABEL = rb'CRITICAL PATH|PROGRAMME CONDITIONAL|\bDERIVED\b|\bis closed\b|\bcloses Problem'
assert not re.search(NO_LABEL, payload), 'label wording present'
print('guard no-label-wording: CLEAN')
ctrl = payload.replace(b'does not close Problem~A.', b'does not close Problem~A, which is DERIVED.', 1)
assert re.search(NO_LABEL, ctrl); print('CTRL-FIRED no-label-wording')

# own guard: scope content required exactly once, overclaims forbidden
MUST = [b'and \\(R^2=1\\) (exact).', b'fails at first order on this class (exact).',
        b'the positivity of the rotation form on that class at fixed coupling is not decided here',
        b'for the constant block this is a numerical statement',
        b'the statement on the four-leg term is exact in each regularisation and numerical as to the constant block',
        b'and not the cubic coupling to the connection fluctuations',
        b'They do not construct an interacting state space',
        b'beyond the Gaussian order the reconstruction remains an input',
        b'leave the equality of the time-zero and wedge algebras an input',
        b'They do not derive Assumption~\\ref{ass:dictionary}',
        b'so the obstruction does not need \\(m>0\\)']
MUSTNOT = [b'interacting measure is reflection positive', b'the reconstruction is matrix-derived beyond',
           b'derives Assumption', b'discharges Assumption', b'state space is constructed',
           b'fails for the constant block', b'is reflection positive at all orders']
def own_guard(p):
    return all(p.count(m) == 1 for m in MUST) and not any(m in p for m in MUSTNOT)
assert own_guard(payload); print('guard scope-content: CLEAN (%d required, %d forbidden)' % (len(MUST), len(MUSTNOT)))
for m in MUST:
    assert not own_guard(payload.replace(m, b'XX', 1))
print('CTRL-FIRED scope-content required x%d' % len(MUST))
for m in MUSTNOT:
    assert not own_guard(payload + m)
print('CTRL-FIRED scope-content forbidden x%d' % len(MUSTNOT))

# own guard (r2): required phrases from review-r1 findings 1 and 4, each with a positive control
REQ = {b'only formally': 1, b'time-zero fields': 3}
FORBID_R2 = [b'time-zero data', b'so its rotation form is positive on']
def r2_guard(p):
    return all(p.count(k) == n for k, n in REQ.items()) and not any(m in p for m in FORBID_R2)
assert r2_guard(payload); print('guard r2-required-phrases: CLEAN (%s; forbidden %d)' % (
    ', '.join('%s x%d' % (k.decode(), n) for k, n in REQ.items()), len(FORBID_R2)))
for k in REQ:
    assert not r2_guard(payload.replace(k, b'XX', 1)); print('CTRL-FIRED required-phrase %r removed' % k.decode())
for m in FORBID_R2:
    assert not r2_guard(payload + m); print('CTRL-FIRED forbidden-phrase %r injected' % m.decode())

# own guard: refs only to verified labels
REFS = set(re.findall(rb'\\ref\{([^}]*)\}', payload))
assert REFS == {b'def:matrix-coords-ext', b'ass:dictionary'}, REFS
print('refs: %s' % sorted(r.decode() for r in REFS))
assert b'\\label{' not in payload; print('no new labels: OK')

# own guard (r3): review-r2 finding 1 -- the false bands must be absent, the corrected snippet present once
REQ3 = [rb'and for families on it it is negative with a magnitude that varies irregularly with \(N\), the mass and the lattice positions of the sources, from below \(10^{-3}\) to about \(0.4\).',
        rb'lies between about \(-1.4\) and \(-0.1\) for families off the slice,',
        rb'clock and shift matrices of odd order \(N\)']
FORBID_R3 = [rb'-3\times10^{-3}', rb'3\times10^{-3}', rb'\(-0.75\)', rb'between \(-10^{-1}\)']
def r3_guard(p):
    return all(p.count(k) == 1 for k in REQ3) and not any(m in p for m in FORBID_R3)
assert r3_guard(payload); print('guard r3-bands: CLEAN (required %d, forbidden %d)' % (len(REQ3), len(FORBID_R3)))
for k in REQ3:
    assert not r3_guard(payload.replace(k, b'XX', 1)); print('CTRL-FIRED r3 required removed: %r' % k[:40].decode())
for m in FORBID_R3:
    assert not r3_guard(payload + m); print('CTRL-FIRED r3 forbidden-phrase %r injected' % m.decode())
ctrl3 = payload.replace(rb'from below \(10^{-3}\) to about \(0.4\)', rb'between \(-10^{-1}\) and \(-3\times10^{-3}\)', 1)
assert ctrl3 != payload and not r3_guard(ctrl3); print('CTRL-FIRED r3 r2-band reinserted in place')

post = pk.splice_before(pre, ANCHOR, payload)
i = pre.index(ANCHOR)
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:]
open(os.path.join(D, 'payload_appH_r3.crlf.tex'), 'wb').write(payload)
open(os.path.join(D, 'appH-microscopic-proofs-spliced-r3.tex'), 'wb').write(post)
pk.splice_report(pre, payload, post, ANCHOR)
alt = pre[:i] + payload + pre[i:]
print('POST recomputed by slicing: sha1 %s  %d B  equal=%s' % (pk.sha1(alt), len(alt), alt == post))


def pin_passes(tok, n):
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            pk.check_payload(payload, pk.GuardConfig(closer=cfg.closer, closer_token=cfg.closer_token,
                                                     cite_keys=CITES, token_counts={tok: n}))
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
