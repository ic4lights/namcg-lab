#!/usr/bin/env python3
"""Package 303 r2: build the appH payload from payload_src_appH_r2.tex (r1 source + review-r1 snippets m1-m3),
run kit guards + positive controls, backslash survival, no-R1c and no-2303.08012 guards, splice, write POST.
Run from the repository root:  python proposals/303-a-t1-0-sign-s/make_payload_r2.py
Writes only inside proposals/303-a-t1-0-sign-s/."""
import os, re, sys
sys.path.insert(0, 'scripts')
import payload_kit as pk

D = 'proposals/303-a-t1-0-sign-s'
PRE_SHA1, PRE_LEN = 'e23308cfbee821b4166329eeada55eaffda6d512', 1723546
ANCHOR = (b'\\paragraph{Missing step.}\r\nEither route of the Problem~A item of '
          b'Section~\\ref{sec:ch17-done}:')

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)
print('PRE re-hash: OK (%s / %d)' % (PRE_SHA1, PRE_LEN))
assert pre.count(ANCHOR) == 1, 'anchor count %d' % pre.count(ANCHOR)
print('full anchor occurrences in PRE: 1')
src = open(os.path.join(D, 'payload_src_appH_r2.tex'), 'rb').read()
payload = pk.to_crlf_payload(src)

# token pins: \bar 14 -> 16 (snippet m2b adds \bar X^\mu and \bar\Theta), \varphi unchanged, \sigma new (m3a)
cfg = pk.GuardConfig(closer=b'this paragraph does not close Problem~A.\r\n\r\n',
                     closer_token=b'does not close Problem~A',
                     token_counts={b'\\varphi': 12, b'\\bar': 16, b'\\sigma': 6})
pk.check_payload(payload, cfg)

# the four snippets must be present verbatim (CRLF form), and the replaced r1 wording absent
NEW = [b'vanishing in the background.', b'not only for constant \\(\\bar\\Theta\\).',
       b'\\(\\sigma=\\pm1\\)', b'\\(-(8\\pi^2g_{\\mathrm{YM}}^2)^{-1}\\)', b'a negative multiple.',
       b'the weight \\(e^{\\mathrm iS_L}=e^{-S_E}\\)']
OLD = [b'holds on every Hermitian background', b'\\(s\\,K', b'\\(-1\\) times', b'by which the kinetic term']
for t in NEW:
    assert payload.count(t) == 1, t
for t in OLD:
    assert t not in payload, t
print('snippet presence: CLEAN (%d new, %d old absent)' % (len(NEW), len(OLD)))
ctrl = payload.replace(b'a negative multiple.', b'a negative multiple. \\(-1\\) times', 1)
assert any(t in ctrl for t in OLD); print('CTRL-FIRED snippet-old-wording')

# backslash survival: command multiset of source == payload; positive control must fire
diff = pk.escape_survival(src, payload)
print('escape-survival: ' + ('CLEAN' if not diff else repr(diff)))
assert not diff
for tok in (b'\\rho', b'\\sigma', b'\\bar'):
    eaten = payload.replace(tok, b'\r\n' + tok[2:] if tok == b'\\rho' else b'\x07' + tok[2:], 1)
    fired = bool(pk.escape_survival(src, eaten))
    print('CTRL-%s escape-survival %s' % ('FIRED' if fired else 'DEAD', tok.decode()))
    assert fired

# extra guard (own positive control): no scaffold g^(0) := G_rho / R1c wording
NO_R1C = rb'G_\\rho|G_\{\\rho\}|g\^\{\(0\)\}\s*:?=|scaffold'
assert not re.search(NO_R1C, payload), 'R1c wording present'
print('guard no-R1c: CLEAN')
ctrl = payload.replace(b'built on the cone', b'built on G_\\rho the cone', 1)
assert re.search(NO_R1C, ctrl); print('CTRL-FIRED no-R1c')

# extra guard: no citation (in particular not arXiv:2303.08012 / any \cite) for the sign
NO_CITE = rb'\\cite|2303\.08012|Steinacker|Nishimura'
assert not re.search(NO_CITE, payload), 'citation for sign present'
print('guard no-cite-for-sign: CLEAN')
ctrl = payload.replace(b'a negative multiple.', b'a negative multiple~\\cite{x}.', 1)
assert re.search(NO_CITE, ctrl); print('CTRL-FIRED no-cite-for-sign')

post = pk.splice_before(pre, ANCHOR, payload)
i = pre.index(ANCHOR)
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:]
open(os.path.join(D, 'payload_appH_r2.crlf.tex'), 'wb').write(payload)
open(os.path.join(D, 'appH-microscopic-proofs-spliced-r2.tex'), 'wb').write(post)
pk.splice_report(pre, payload, post, ANCHOR)
alt = pre[:i] + payload + pre[i:]
print('POST recomputed by slicing: sha1 %s  %d B  equal=%s' % (pk.sha1(alt), len(alt), alt == post))

# pin teeth: the review's projected '\bar rises by 1' (15) must be rejected by the kit token pin
import io, contextlib
def pin_passes(n):
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            pk.check_payload(payload, pk.GuardConfig(closer=cfg.closer, closer_token=cfg.closer_token,
                                                     token_counts={b'\\bar': n}))
        return True
    except BaseException:
        return False
assert pin_passes(16), 'true pin rejected'
print('token-count:\\bar=16 accepted')
for wrong in (15, 14):
    ok = pin_passes(wrong)
    print('CTRL-%s token-count:\\bar=%d %s' % ('DEAD' if ok else 'FIRED', wrong, 'accepted' if ok else 'rejected'))
    assert not ok
