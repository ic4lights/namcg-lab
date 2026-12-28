#!/usr/bin/env python3
"""Package 306 r1: build the appH payload from payload_src_appH_r1.tex, run kit guards + positive controls,
backslash survival, own guards, splice before A's Missing step, write POST.
Run from the repository root:  python proposals/306-a-matrix-reflection-positivity/make_payload_r1.py
Writes only inside proposals/306-a-matrix-reflection-positivity/."""
import os, re, sys, io, contextlib
sys.path.insert(0, 'scripts')
import payload_kit as pk

D = 'proposals/306-a-matrix-reflection-positivity'
PRE_SHA1, PRE_LEN = '29a4deabb3974a59be67bb13c6a679c756ceb59c', 1737225
ANCHOR = (b'\\paragraph{Missing step.}\r\nEither route of the Problem~A item of '
          b'Section~\\ref{sec:ch17-done}:')

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)
print('PRE re-hash: OK (%s / %d)' % (PRE_SHA1, PRE_LEN))
assert pre.count(ANCHOR) == 1, 'anchor count %d' % pre.count(ANCHOR)
print('full anchor occurrences in PRE: 1')
i217 = pre.index(b'\\paragraph{The modular group of the Jordan-cut algebra of a half-space at the constant block')
ianc = pre.index(ANCHOR)
assert i217 < ianc and pre.count(b'\\paragraph{', i217 + 1, ianc) == 0
print('anchor is the first paragraph after the item-217 paragraph: OK')

src = open(os.path.join(D, 'payload_src_appH_r1.tex'), 'rb').read()
payload = pk.to_crlf_payload(src)
CITES = {b'OsterwalderSchrader1973', b'OsterwalderSchrader1975', b'GomisMehen2000'}
PINS = {b'\\varrho': 14, b'\\theta': 9, b'\\Theta': 5, b'\\mathrm': 30}
cfg = pk.GuardConfig(closer=b'this paragraph does not close Problem~A.\r\n\r\n',
                     closer_token=b'does not close Problem~A',
                     cite_keys=CITES, token_counts=PINS)
pk.check_payload(payload, cfg)

bib = open('bib/namcg.bib', 'rb').read()
for k in CITES:
    assert re.search(rb'@\w+\{' + k + rb',', bib), k
print('cite keys present in bib: %s' % sorted(k.decode() for k in CITES))

diff = pk.escape_survival(src, payload)
print('escape-survival: ' + ('CLEAN' if not diff else repr(diff)))
assert not diff
for tok in (b'\\varrho', b'\\theta', b'\\bar', b'\\Delta'):
    eaten = payload.replace(tok, (b'\x09' if tok == b'\\theta' else b'\x08') + tok[2:], 1)
    fired = bool(pk.escape_survival(src, eaten))
    print('CTRL-%s escape-survival %s' % ('FIRED' if fired else 'DEAD', tok.decode()))
    assert fired

NO_LABEL = rb'CRITICAL PATH|PROGRAMME CONDITIONAL|\bDERIVED\b|\bis closed\b|\bcloses Problem'
assert not re.search(NO_LABEL, payload), 'label wording present'
print('guard no-label-wording: CLEAN')
ctrl = payload.replace(b'does not close Problem~A.', b'does not close Problem~A, which is DERIVED.', 1)
assert re.search(NO_LABEL, ctrl); print('CTRL-FIRED no-label-wording')

# own guard: scope content that must be present exactly once, and overclaims that must be absent
MUST = [b'the equality of the time-zero and wedge algebras remains an input',
        b'beyond the Gaussian order the reconstruction remains an input',
        b'is not decided here',
        b'does not apply to it',
        b'and it does not construct the state space',
        b'the constant block is not a configuration of finite matrices, and that passage is not made here',
        b'Assumption~\\ref{ass:lorentzian} is not discharged',
        b'uses Assumption~\\ref{ass:emergent-op}',
        b'They do not derive Assumption~\\ref{ass:dictionary}']
MUSTNOT = [b'reflection positive for the quartic', b'interacting measure is reflection positive',
           b'derives Assumption', b'discharges Assumption', b'is a symmetry of the quartic']
def own_guard(p):
    return all(p.count(m) == 1 for m in MUST) and not any(m in p for m in MUSTNOT)
assert own_guard(payload); print('guard scope-content: CLEAN (%d required, %d forbidden)' % (len(MUST), len(MUSTNOT)))
for m in MUST:
    assert not own_guard(payload.replace(m, b'XX', 1))
print('CTRL-FIRED scope-content required x%d' % len(MUST))
for m in MUSTNOT:
    assert not own_guard(payload + m)
print('CTRL-FIRED scope-content forbidden x%d' % len(MUSTNOT))

post = pk.splice_before(pre, ANCHOR, payload)
i = pre.index(ANCHOR)
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:]
open(os.path.join(D, 'payload_appH_r1.crlf.tex'), 'wb').write(payload)
open(os.path.join(D, 'appH-microscopic-proofs-spliced-r1.tex'), 'wb').write(post)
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
