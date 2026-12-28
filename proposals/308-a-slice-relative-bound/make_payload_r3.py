#!/usr/bin/env python3
"""Package 308 r3: build the appH payload from payload_src_appH_r3.tex (r2 source + review-r2 n1 locator),
run kit guards + positive controls, backslash survival, own guards, splice before A's Missing step (after the
item-219 paragraph), build the spliced bib with Widder1941 (replacing r1's Bernstein1929), write POST files.
Run from the repository root:  python proposals/308-a-slice-relative-bound/make_payload_r3.py
Writes only inside proposals/308-a-slice-relative-bound/."""
import os, re, sys, io, contextlib
sys.path.insert(0, 'scripts')
import payload_kit as pk

D = 'proposals/308-a-slice-relative-bound'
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

BIB_PRE_SHA1, BIB_PRE_LEN = '44e884dbf55a1a2322a301abf0f654522bcb2c05', 46313
bib_pre = pk.read('bib/namcg.bib', sha1=BIB_PRE_SHA1, length=BIB_PRE_LEN)
print('BIB PRE re-hash: OK (%s / %d)' % (BIB_PRE_SHA1, BIB_PRE_LEN))
keys_pre = pk.bib_keys(bib_pre)
assert b'Widder1941' not in keys_pre and b'Bernstein1929' not in keys_pre
entry = pk.to_crlf_payload(open(os.path.join(D, 'widder.bib'), 'rb').read()).rstrip(b'\r\n') + b'\r\n'
assert entry.startswith(b'@book{Widder1941,\r\n') and b'Bernstein' not in entry
pk.check_bib_entry(entry, keys_pre)
bib_post = pk.append_bib(bib_pre, entry)
assert bib_post[:len(bib_pre)] == bib_pre and bib_post[len(bib_pre):] == b'\r\n' + entry
assert b'Bernstein1929' not in bib_post and bib_post.count(b'@book{Widder1941,') == 1
print('bib append: PRE prefix intact, appended = CRLF + entry, no Bernstein1929: OK')
print('BIB PRE sha1 %s %d B; ENTRY %d B; BIB POST sha1 %s %d B' % (pk.sha1(bib_pre), len(bib_pre), len(entry),
                                                                  pk.sha1(bib_post), len(bib_post)))

src = open(os.path.join(D, 'payload_src_appH_r3.tex'), 'rb').read()
payload = pk.to_crlf_payload(src)
CITES = keys_pre | {b'Widder1941'}
PINS = {b'\\theta_1': 11, b'\\theta_2': 4, b'\\Theta': 6, b'\\epsilon': 9, b'\\varphi': 6, b'\\tau_q': 10,
        b'\\omega_q': 11, b'J_1': 9}
cfg = pk.GuardConfig(closer=b'this paragraph does not close Problem~A.\r\n\r\n',
                     closer_token=b'does not close Problem~A',
                     cite_keys=CITES, token_counts=PINS)
pk.check_payload(payload, cfg)
CITE_RE = rb'\\cite[tp]?\*?(?:\[[^\]]*\])*\{([^}]*)\}'
assert set(re.findall(CITE_RE, payload)) == {b'Widder1941'}
assert payload.count(b'\\cite[Chapter~VI, Theorem~21 and the closing remark of \\S21]{Widder1941}') == 1 and payload.count(b'\\cite') == 1
assert b'\\cite[Chapter~VI, Theorem~21]{Widder1941}' not in payload
print('citations in payload: Widder1941 only, once, with [Chapter~VI, Theorem~21 and the closing remark of \\S21] (new bib entry)')
ctrl_cite = payload.replace(b'{Widder1941}', b'{Bernstein1929}', 1)
assert set(re.findall(CITE_RE, ctrl_cite)) != {b'Widder1941'}
print('CTRL-FIRED citation-set (Widder1941 -> Bernstein1929)')
try:
    with contextlib.redirect_stdout(io.StringIO()):
        pk.check_payload(ctrl_cite, cfg)
    kit_fired = False
except BaseException:
    kit_fired = True
assert kit_fired
print('CTRL-FIRED kit cite-key rejects Bernstein1929 (not in bib PRE + Widder1941)')

diff = pk.escape_survival(src, payload)
print('escape-survival: ' + ('CLEAN' if not diff else repr(diff)))
assert not diff
for tok in (b'\\theta_1', b'\\tau_q', b'\\varphi', b'\\beta'):
    rep = {b'\\t': b'\x09', b'\\v': b'\x0b', b'\\b': b'\x08'}[tok[:2]]
    eaten = payload.replace(tok, rep + tok[2:], 1)
    fired = bool(pk.escape_survival(src, eaten))
    print('CTRL-%s escape-survival %s' % ('FIRED' if fired else 'DEAD', tok.decode()))
    assert fired
# r3 control: the new \S command must be counted by escape-survival (backslash loss must fire)
assert payload.count(b'\\S21') == 1
fired = bool(pk.escape_survival(src, payload.replace(b'\\S21', b'S21', 1)))
print('CTRL-%s escape-survival \\S (backslash dropped)' % ('FIRED' if fired else 'DEAD'))
assert fired

NO_LABEL = rb'CRITICAL PATH|PROGRAMME CONDITIONAL|\bDERIVED\b|\bis closed\b|\bcloses Problem'
assert not re.search(NO_LABEL, payload), 'label wording present'
print('guard no-label-wording: CLEAN')
ctrl = payload.replace(b'does not close Problem~A.', b'does not close Problem~A, which is DERIVED.', 1)
assert re.search(NO_LABEL, ctrl); print('CTRL-FIRED no-label-wording')

# own guard: scope content required exactly once, overclaims and numerical envelopes forbidden
MUST = [b'the integral representation is exact.',
        b'no bound of the first-order term below by a multiple of the Gaussian form holds on the time-zero fields (exact).',
        b'is not nonnegative on the time-zero fields (exact).',
        b'is nonnegative on the time-zero fields at this \\(q\\) (exact)',
        b'for the orders computed this ratio increases with the distance and its largest value increases with \\(N\\).',
        b'this multiplier is nonnegative only for the infinite coincident value of the unregularised covariance.',
        b'under which the multiplier is negative at small \\(\\lvert p\\rvert\\)',
        b'outside the connection sector',
        b'a kernel of positive type~\\cite[Chapter~VI, Theorem~21 and the closing remark of \\S21]{Widder1941}',
        b'the four-leg term of \\(V\\) on the time-zero fields, the time-zero momenta and the higher chaoses are not treated',
        b'a consistent regularisation of \\(c\\) and \\(C_v\\) is not given',
        b'They do not construct an interacting state space',
        b'does not give the positivity of the interacting measure',
        b'beyond the Gaussian order the reconstruction remains an input',
        b'They do not derive Assumption~\\ref{ass:dictionary}']
MUSTNOT = [b'interacting measure is reflection positive', b'the reconstruction is matrix-derived beyond',
           b'derives Assumption', b'discharges Assumption', b'state space is constructed',
           b'for all families', b'between about', b'on the class', b'uniformly in \\(N\\)',
           b'Bernstein1929', b'Bernstein', b'exponentially convex']
def own_guard(p):
    return all(p.count(m) == 1 for m in MUST) and not any(m in p for m in MUSTNOT)
assert own_guard(payload)
# r2 guards: required phrase 'infinite coincident value' (review M1); forbidden phrase 'Bernstein1929' (review M2)
assert payload.count(b'infinite coincident value') == 1
print('guard required-phrase infinite coincident value: CLEAN')
assert payload.replace(b'infinite coincident value', b'XX', 1).count(b'infinite coincident value') != 1
print('CTRL-FIRED required-phrase infinite coincident value')
assert b'Bernstein1929' not in payload
print('guard forbidden-phrase Bernstein1929: CLEAN')
assert b'Bernstein1929' in ctrl_cite and not own_guard(ctrl_cite)
print('CTRL-FIRED forbidden-phrase Bernstein1929')
print('guard scope-content: CLEAN (%d required, %d forbidden)' % (len(MUST), len(MUSTNOT)))
for m in MUST:
    assert not own_guard(payload.replace(m, b'XX', 1))
print('CTRL-FIRED scope-content required x%d' % len(MUST))
for m in MUSTNOT:
    assert not own_guard(payload + m)
print('CTRL-FIRED scope-content forbidden x%d' % len(MUSTNOT))

# own guard: no decimal numbers in the payload (exact statements only; lattice values stay in the proposal)
DEC = rb'\d\.\d'
assert not re.search(DEC, payload); print('guard no-decimal-numbers: CLEAN')
assert re.search(DEC, payload + b' 0.36 '); print('CTRL-FIRED no-decimal-numbers')

REFS = set(re.findall(rb'\\ref\{([^}]*)\}', payload))
assert REFS == {b'ass:dictionary'}, REFS
print('refs: %s' % sorted(r.decode() for r in REFS))
assert b'\\label{' not in payload; print('no new labels: OK')

post = pk.splice_before(pre, ANCHOR, payload)
i = pre.index(ANCHOR)
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:]
assert post[i - 5:i] == b'.\r\n\r\n', 'payload must follow the item-219 closing sentence and a blank line'
open(os.path.join(D, 'payload_appH_r3.crlf.tex'), 'wb').write(payload)
open(os.path.join(D, 'appH-microscopic-proofs-spliced-r3.tex'), 'wb').write(post)
open(os.path.join(D, 'namcg-spliced-r3.bib'), 'wb').write(bib_post)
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
