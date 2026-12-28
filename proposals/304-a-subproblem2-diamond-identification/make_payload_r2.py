#!/usr/bin/env python3
"""Package 304 r2: build the appH payload from payload_src_appH_r2.tex (M1, M2, M3, m3 applied), run kit guards + positive controls,
backslash survival, own guards (no new citation key beyond the two pinned ones; no closure/label wording),
splice before A's Missing step, write POST.
Run from the repository root:  python proposals/304-a-subproblem2-diamond-identification/make_payload_r2.py
Writes only inside proposals/304-a-subproblem2-diamond-identification/."""
import os, re, sys, io, contextlib
sys.path.insert(0, 'scripts')
import payload_kit as pk

D = 'proposals/304-a-subproblem2-diamond-identification'
PRE_SHA1, PRE_LEN = '498748e8d8ced87e355912aeb350528aa39abf5d', 1728213
ANCHOR = (b'\\paragraph{Missing step.}\r\nEither route of the Problem~A item of '
          b'Section~\\ref{sec:ch17-done}:')

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)
print('PRE re-hash: OK (%s / %d)' % (PRE_SHA1, PRE_LEN))
assert pre.count(ANCHOR) == 1, 'anchor count %d' % pre.count(ANCHOR)
print('full anchor occurrences in PRE: 1')
# the paragraph must land right after the item-216 paragraph
i216 = pre.index(b'\\paragraph{Overall sign of the tree-level transfer of the quartic term')
ianc = pre.index(ANCHOR)
assert i216 < ianc and pre.count(b'\\paragraph{', i216 + 1, ianc) == 0
print('anchor is the first paragraph after the item-216 paragraph: OK')

src = open(os.path.join(D, 'payload_src_appH_r2.tex'), 'rb').read()
payload = pk.to_crlf_payload(src)
CITES = {b'BisognanoWichmann1976', b'HislopLongo1982'}
cfg = pk.GuardConfig(closer=b'this paragraph does not close Problem~A.\r\n\r\n',
                     closer_token=b'does not close Problem~A',
                     cite_keys=CITES,
                     token_counts={b'\\theta': 17, b'\\Theta': 11, b'\\mathrm': 22, b'\\partial': 7, b'\\eta': 3})
pk.check_payload(payload, cfg)

# cite keys must exist in bib/namcg.bib (read-only)
bib = open('bib/namcg.bib', 'rb').read()
for k in CITES:
    assert re.search(rb'@\w+\{' + k + rb',', bib), k
print('cite keys present in bib: %s' % sorted(CITES))

# backslash survival: command multiset of source == payload; positive controls must fire
diff = pk.escape_survival(src, payload)
print('escape-survival: ' + ('CLEAN' if not diff else repr(diff)))
assert not diff
for tok in (b'\\theta', b'\\partial', b'\\beta', b'\\Delta'):
    eaten = payload.replace(tok, (b'\x09' if tok == b'\\theta' else b'\x08') + tok[2:], 1)
    fired = bool(pk.escape_survival(src, eaten))
    print('CTRL-%s escape-survival %s' % ('FIRED' if fired else 'DEAD', tok.decode()))
    assert fired

# own guard: no status-label wording (OPEN/CRITICAL PATH/PROGRAMME CONDITIONAL/DERIVED/closed)
NO_LABEL = rb'CRITICAL PATH|PROGRAMME CONDITIONAL|\bDERIVED\b|\bis closed\b|\bcloses Problem'
assert not re.search(NO_LABEL, payload), 'label wording present'
print('guard no-label-wording: CLEAN')
ctrl = payload.replace(b'does not close Problem~A.', b'does not close Problem~A, which is DERIVED.', 1)
assert re.search(NO_LABEL, ctrl); print('CTRL-FIRED no-label-wording')

# own guard: the emergent-metric gates must be named (ass:emergent-op, ass:lorentzian, ass:dictionary)
for lab in (b'ass:emergent-op', b'ass:lorentzian', b'ass:dictionary'):
    assert lab in payload, lab
print('guard gates-named: CLEAN')
ctrl = payload.replace(b'ass:emergent-op', b'ass:EE')
assert b'ass:emergent-op' not in ctrl; print('CTRL-FIRED gates-named (ass:emergent-op removed)')


# r2 own guards: the review's M1/M2/M3 content is present, the r1 mispaired sentence and the insufficient
# "definite" wording are absent; each guard has a positive control.
MUST = [b'the rotation of that pair does not preserve \\(\\eta\\)',
        b'is a multiple of the identity on that pair and does not mix it with the other indices',
        b'this does not extend the Bisognano--Wichmann step beyond the Gaussian order',
        b'an input as in the paragraph on the conjugate of the half-space state in Section~\\ref{sec:status-B}',
        b'is also taken here as an input',
        b'the reconstruction of the free field and the equality of its time-zero and wedge algebras, taken as inputs',
        b'and not the diamond conformal Killing charge',
        b'with \\(\\pi\\) the momentum datum of the cut']
MUSTNOT = [b'or by its boost analogue', b'which in the reconstructed free field', b'definite on that pair']
def r2_guard(p):
    return all(p.count(m) == 1 for m in MUST) and not any(m in p for m in MUSTNOT)
assert r2_guard(payload); print('guard r2-content: CLEAN (%d required, %d forbidden)' % (len(MUST), len(MUSTNOT)))
for k, m in enumerate(MUST):
    assert not r2_guard(payload.replace(m, b'XX', 1))
print('CTRL-FIRED r2-content required x%d' % len(MUST))
for m in MUSTNOT:
    assert not r2_guard(payload + m)
print('CTRL-FIRED r2-content forbidden x%d' % len(MUSTNOT))

post = pk.splice_before(pre, ANCHOR, payload)
i = pre.index(ANCHOR)
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:]
open(os.path.join(D, 'payload_appH_r2.crlf.tex'), 'wb').write(payload)
open(os.path.join(D, 'appH-microscopic-proofs-spliced-r2.tex'), 'wb').write(post)
pk.splice_report(pre, payload, post, ANCHOR)
alt = pre[:i] + payload + pre[i:]
print('POST recomputed by slicing: sha1 %s  %d B  equal=%s' % (pk.sha1(alt), len(alt), alt == post))


def pin_passes(n):
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            pk.check_payload(payload, pk.GuardConfig(closer=cfg.closer, closer_token=cfg.closer_token,
                                                     cite_keys=CITES, token_counts={b'\\theta': n}))
        return True
    except BaseException:
        return False


assert pin_passes(17), 'true pin rejected'
print('token-count:\\theta=17 accepted')
for wrong in (16, 18):
    ok = pin_passes(wrong)
    print('CTRL-%s token-count:\\theta=%d %s' % ('DEAD' if ok else 'FIRED', wrong, 'accepted' if ok else 'rejected'))
    assert not ok
