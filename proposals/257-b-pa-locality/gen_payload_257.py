#!/usr/bin/env python3
"""Item 257 generator, round 1: one insertion into chapters/appH-microscopic-proofs.tex.

  E1 payload_src_r1.tex (LF source -> CRLF) spliced immediately before the unique anchor line
     \\paragraph{The interface-deformed cone operator (model classification; not closure).}
     i.e. directly after the item-256 paragraph (small balls in a reflection plane ...).
No bib change (only Solodukhin2011, already in bib/namcg.bib, is cited).
Writes payload_r1_crlf.tex and appH-spliced-r1.tex into the proposal folder only.
Run from the repository root:  python proposals/257-b-pa-locality/gen_payload_257.py
"""
import re
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk

DIR = 'proposals/257-b-pa-locality/'
PRE_SHA1 = '9cc220aa4c961c1c066ee8fdd0978850ecbeb43c'
PRE_LEN = 1441707
ANCHOR = b'\\paragraph{The interface-deformed cone operator (model classification; not closure).}'
PREV = b'\\paragraph{Small balls in a reflection plane: the fixed-volume area change and the linearised tree-level equation'

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)
print('PRE   sha1 %s  %d B' % (pk.sha1(pre), len(pre)))
assert pre.count(ANCHOR) == 1 and pre.count(PREV) == 1
i_prev, i_anc = pre.index(PREV), pre.index(ANCHOR)
assert i_prev < i_anc and pre[i_prev:i_anc].count(b'\\paragraph{') == 1, 'anchor must directly follow the item-256 paragraph'
print('anchor unique at PRE L%d; directly preceded by the item-256 paragraph (PRE L%d)' %
      (pk.line_of(pre, i_anc), pk.line_of(pre, i_prev)))

bib = open('bib/namcg.bib', 'rb').read()
keys = pk.bib_keys(bib)
assert b'Solodukhin2011' in keys
labels = pk.chapter_labels()
USED = (b'ass:EE', b'ass:dictionary', b'ass:emergent-op', b'ass:lorentzian', b'eq:LUV-def')
for lab in USED:
    assert lab in labels, lab
print('labels verified: ' + ' '.join(l.decode() for l in USED) + '; cite key verified: Solodukhin2011')

src = open(DIR + 'payload_src_r1.tex', 'rb').read()
assert b'\r' not in src, 'payload source must be LF'
payload = pk.to_crlf_payload(src)
cfg = pk.GuardConfig(closer=b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n',
                     closer_token=b'Problem~B remains open', labels=labels, cite_keys=keys)
print('[E1] kit guards')
pk.check_payload(payload, cfg)

# ---------------- extra guards, each with an injected positive control ----------------
def extra(p):
    bad = []
    d = pk.escape_survival(src, p)
    if d: bad.append('backslash-survival')
    # numbers quoted in the payload must be exactly the machine-checked set
    nums = sorted(set(re.findall(rb'(?<![A-Za-z_\\{])-?\d+\.\d+', p)))
    if nums != [b'-0.0108']: bad.append('quoted-decimals:%r' % nums)
    for need in NEED:
        if p.count(need) < 1: bad.append('missing:' + need.decode())
    for forb in FORBID:
        if re.search(forb, p): bad.append('forbidden:' + forb.decode())
    return bad

NEED = [b'\\frac1{12}\\Bigl(\\frac1n-n\\Bigr)\\frac{A_G(\\partial D)}{4\\pi s}',
        b'\\frac{A_G(\\partial D)}{48\\pi}\\sum_sw_s\\operatorname{tr}\\mathbb I_s\\,\\Lambda_{\\mathrm{UV},s}^2',
        b'E=\\tfrac12\\nabla_G^2\\sigma+\\tfrac14\\lvert\\mathrm d\\sigma\\rvert_G^2',
        b'\\sigma=\\ln(\\rho/\\sqrt G)', b'\\omega=\\tfrac12\\mathrm d\\sigma',
        b'2\\varepsilon\\,\\theta_1F_{12}(\\theta_1^2-\\theta_2^2)', b'2\\varepsilon(\\theta_1^2-\\theta_2^2)',
        b'(2\\pi)^2\\rho', b'-(1-n)\\operatorname{tr}Q_s\\,A_G(\\partial D)/(4\\pi s)',
        b'\\tfrac{\\ell^2}{12}\\sum_sw_s', b'-0.0108', b'n=2,3', b'-\\tfrac18']
FORBID = [rb'(?i)\bbreakthrough\b', rb'(?i)\bP_A\b', rb'(?i)premise P', rb'(?i)\bitem\b', rb'(?i)\bscout\b']
bad = extra(payload)
print('extra guards: ' + ('CLEAN' if not bad else repr(bad)))
assert not bad
controls = {
    'backslash-survival': payload.replace(b'\\rho', b'\rho', 1),          # the item-144 corruption
    'quoted-decimals': payload.replace(b'-0.0108', b'-0.0109', 1),
    'missing:' + NEED[0].decode(): payload.replace(NEED[0], b'X', 1),
    'forbidden:' + FORBID[1].decode(): payload.replace(b'Gauge sector.', b'Gauge sector P_A.', 1),
}
for name, mut in controls.items():
    fired = any(b_.startswith(name.split(':')[0]) and (':' not in name or b_ == name or name.startswith('quoted'))
                for b_ in extra(mut))
    print('XCTRL-%s %s' % ('FIRED' if fired else 'DEAD', name))
    assert fired, name

post = pk.splice_before(pre, ANCHOR, payload)
post2 = pre[:i_anc] + payload + pre[i_anc:]
assert post == post2 and len(post) == len(pre) + len(payload)
print('POST recomputed independently by slicing: equal')
assert post.count(b'\\label{') == pre.count(b'\\label{')
for tag in (b'Status: OPEN', b'Priority:', b'Completion:'):
    assert post.count(tag) == pre.count(tag), tag
print('labels / Status / Priority / Completion counts unchanged: %d / %d / %d / %d' %
      (post.count(b'\\label{'), post.count(b'Status: OPEN'), post.count(b'Priority:'), post.count(b'Completion:')))
pk.splice_report(pre, payload, post, ANCHOR)
open(DIR + 'payload_r1_crlf.tex', 'wb').write(payload)
open(DIR + 'appH-spliced-r1.tex', 'wb').write(post)
print('wrote payload_r1_crlf.tex, appH-spliced-r1.tex')
