#!/usr/bin/env python3
"""Package 306 r2: apply the three review-r1 F1 replacements (each exactly once) to payload_src_appH_r1.tex,
write payload_src_appH_r2.tex, build the appH payload, run kit guards + positive controls,
backslash survival, own guards, splice before A's Missing step, write POST.
Run from the repository root:  python proposals/306-a-matrix-reflection-positivity/make_payload_r2.py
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

src1 = open(os.path.join(D, 'payload_src_appH_r1.tex'), 'rb').read()
F1 = [
    (rb'More generally, let \(A\) be an affine isometry of \(G^{-1}\) mapping an open half-space \(\mathsf H\) onto the interior of its complement.',
     rb'More generally, let \(A\) be an affine map of \(\mathbb R^4\) with \(S_2(f\circ A)=S_2(f)\) for all \(f\), hence an isometry of the metric of \(S_2\), which restricts to \(G^{-1}\) on \(\Pi\), mapping an open half-space \(\mathsf H\) onto the interior of its complement.'),
    (rb'so none of them, the inner rotation composed with conjugation and the transpose in the number bases of both pairs among them, makes',
     rb'so none of them that leaves \(S_2\) invariant, the inner rotation composed with conjugation and the transpose in the number bases of both pairs among them, makes'),
    (rb'So in this class no map is both a reflection positive pairing',
     rb'So in this class no map that leaves \(S_2\) invariant is both a reflection positive pairing'),
]
src = src1
for k, (old, new) in enumerate(F1, 1):
    src = pk.replace_once(src, old, new)
    print('F1 replacement %d applied exactly once (+%d B)' % (k, len(new) - len(old)))
assert len(src) == len(src1) + sum(len(n) - len(o) for o, n in F1)
open(os.path.join(D, 'payload_src_appH_r2.tex'), 'wb').write(src)
print('payload_src_appH_r2.tex: sha1 %s  %d B' % (pk.sha1(src), len(src)))
payload = pk.to_crlf_payload(src)
CITES = {b'OsterwalderSchrader1973', b'OsterwalderSchrader1975', b'GomisMehen2000'}
PINS = {b'\\varrho': 14, b'\\theta': 9, b'\\Theta': 5, b'\\mathrm': 30,
        b'\\mathbb': 1, b'S_2': 11, b'\\circ': 8, b'\\Pi': 2}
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

# r2 guard: F1 hypothesis phrases with exact counts
REQ = {rb'leaves \(S_2\) invariant': 2, rb'S_2(f\circ A)=S_2(f)': 1}
def req_guard(p):
    return all(p.count(m) == n for m, n in REQ.items())
assert req_guard(payload); print('guard F1-hypothesis phrases: CLEAN %s' % {m.decode(): n for m, n in REQ.items()})
for m in REQ:
    assert not req_guard(payload.replace(m, b'XX', 1)), m
    print('CTRL-FIRED F1-phrase removed: %s' % m.decode())
assert not req_guard(payload + rb'leaves \(S_2\) invariant'); print('CTRL-FIRED F1-phrase extra occurrence')
for k, (o, n) in enumerate(F1, 1):
    assert not req_guard(payload.replace(n, o, 1)), k
    print('CTRL-FIRED F1-phrase: replacement %d reverted to r1 wording' % k)
for o, n in F1:
    assert o not in payload, 'r1 wording survived'
print('guard r1 F1 wording absent: CLEAN')

post = pk.splice_before(pre, ANCHOR, payload)
i = pre.index(ANCHOR)
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:]
open(os.path.join(D, 'payload_appH_r2.crlf.tex'), 'wb').write(payload)
open(os.path.join(D, 'appH-microscopic-proofs-spliced-r2.tex'), 'wb').write(post)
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
