#!/usr/bin/env python3
"""Item 258 generator, round 1.
  E1 payload_src_r1.tex (LF -> CRLF) spliced immediately before the unique anchor line
     \\paragraph{The interface-deformed cone operator (model classification; not closure).}
     i.e. directly after the item-257 paragraph (locality of the LUV^2 term for bounded regions ...).
  E2 bib-insert-r1.bib appended to bib/namcg.bib as old + CRLF + entry.
Writes payload_r1_crlf.tex, appH-spliced-r1.tex, bib-insert-r1-crlf.bib, namcg-spliced-r1.bib into the proposal
folder only.  Run from the repository root:  python proposals/258-b-relational-wedge/gen_payload_258.py
"""
import re, sys
sys.path.insert(0, 'scripts')
import payload_kit as pk

DIR = 'proposals/258-b-relational-wedge/'
PRE_SHA1, PRE_LEN = 'b06c801a20df0400a88c6faff418020fa58f65dc', 1451393
BIB_SHA1, BIB_LEN = '79a2d7dcac7824fde02fadbddb06d0afc9c9e68c', 42924
ANCHOR = b'\\paragraph{The interface-deformed cone operator (model classification; not closure).}'
PREV = b'\\paragraph{Locality of the \\(\\LUV^2\\) term for bounded regions of the slice and the area premise for small balls'

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)
bib = pk.read('bib/namcg.bib', sha1=BIB_SHA1, length=BIB_LEN)
print('PRE   appH sha1 %s  %d B' % (pk.sha1(pre), len(pre)))
print('PRE   bib  sha1 %s  %d B' % (pk.sha1(bib), len(bib)))
assert pre.count(ANCHOR) == 1 and pre.count(PREV) == 1
i_prev, i_anc = pre.index(PREV), pre.index(ANCHOR)
assert i_prev < i_anc and pre[i_prev:i_anc].count(b'\\paragraph{') == 1
print('anchor unique at PRE L%d; directly preceded by the item-257 paragraph (PRE L%d)' %
      (pk.line_of(pre, i_anc), pk.line_of(pre, i_prev)))

# ---------------- bib
ent_src = open(DIR + 'bib-insert-r1.bib', 'rb').read()
assert b'\r' not in ent_src
entry = ent_src.replace(b'\n', b'\r\n')
keys_pre = pk.bib_keys(bib)
pk.check_bib_entry(entry, keys_pre)
bib_post = pk.append_bib(bib, entry)
keys = pk.bib_keys(bib_post)
CITES = (b'FlissFrenkelHartnollSoni2025', b'KarczmarekSabellaGarnier2014')
for c in CITES: assert c in keys, c
assert b'KarczmarekSabellaGarnier2014' not in keys_pre and b'FlissFrenkelHartnollSoni2025' in keys_pre
print('cite keys verified: FlissFrenkelHartnollSoni2025 (existing), KarczmarekSabellaGarnier2014 (new)')

# ---------------- payload
labels = pk.chapter_labels()
USED = (b'ass:EE', b'ass:dictionary', b'ass:emergent-op', b'ass:lorentzian', b'eq:LUV-def',
        b'sec:ch6-modular', b'sec:status-A')
for lab in USED: assert lab in labels, lab
print('labels verified: ' + ' '.join(l.decode() for l in USED))
src = open(DIR + 'payload_src_r1.tex', 'rb').read()
assert b'\r' not in src
payload = pk.to_crlf_payload(src)
cfg = pk.GuardConfig(closer=b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n',
                     closer_token=b'Problem~B remains open', labels=labels, cite_keys=keys)
print('[E1] kit guards')
pk.check_payload(payload, cfg)

NEED = [b'J_\\mu=\\tfrac12\\bigl(L_{X^\\mu}+R_{X^\\mu}\\bigr)',
        b'[J_\\mu,J_\\nu]=\\tfrac14\\,\\mathrm{ad}_{C^{\\mu\\nu}}',
        b'[J_\\mu,\\mathrm{ad}_\\nu]=\\tfrac12\\bigl(L_{C^{\\mu\\nu}}+R_{C^{\\mu\\nu}}\\bigr)',
        b'[\\mathrm{ad}_\\mu,\\mathrm{ad}_\\nu]=\\mathrm{ad}_{C^{\\mu\\nu}}',
        b'\\tfrac12(x^\\mu\\star f+f\\star x^\\mu)=x^\\mu f',
        b'\\mathrm{ad}_1=\\mathrm i\\theta_1\\partial_2',
        b'x^1-c\\,\\theta_1k_2', b'L_{X^3}=x^3-\\tfrac12\\theta_2k_4', b'R_{X^3}=x^3+\\tfrac12\\theta_2k_4',
        b'\\delta+\\theta_2\\lvert k_4\\rvert', b'gf-\\tfrac14\\,\\theta_2^2\\,\\Delta f',
        b'\\frac{A_G(\\partial D)}{48\\pi}\\sum_sw_s\\operatorname{tr}\\mathbb I_s\\,\\Lambda_{\\mathrm{UV},s}^2',
        b'M=16,32,64,128,256', b'\\mu^2=0.01']
FORBID = [rb'(?i)\bbreakthrough\b', rb'(?i)\bitem\b', rb'(?i)\bscout\b', rb'(?i)\bH_loc\b', rb'(?i)\bFFHS\b',
          rb'(?i)\bKSG\b', rb'(?i)premise P', rb'(?i)\bproposal\b']
QUOTED = sorted([b'0.443', b'0.451', b'0.456', b'0.460', b'0.463', b'1.008', b'0.01'])

def extra(p):
    bad = []
    if pk.escape_survival(src, p): bad.append('backslash-survival')
    nums = sorted(set(re.findall(rb'(?<![A-Za-z_\\{])\d+\.\d+', p)))
    if nums != QUOTED: bad.append('quoted-decimals:%r' % nums)
    for need in NEED:
        if p.count(need) < 1: bad.append('missing:' + need.decode())
    for forb in FORBID:
        if re.search(forb, p): bad.append('forbidden:' + forb.decode())
    if p.count(b'\\begin{') != p.count(b'\\end{'): bad.append('env-balance')
    return bad

bad = extra(payload)
print('extra guards: ' + ('CLEAN' if not bad else repr(bad)))
assert not bad
controls = {
    'backslash-survival': payload.replace(b'\\theta_1', b'\theta_1', 1),
    'quoted-decimals': payload.replace(b'0.463', b'0.464', 1),
    'missing': payload.replace(NEED[1], b'X', 1),
    'forbidden': payload.replace(b'\\emph{Slice.}', b'\\emph{Slice item.}', 1),
    'env-balance': payload.replace(b'\\end{', b'\\nd{', 1) if b'\\end{' in payload else payload + b'\\begin{x}',
}
for name, mut in controls.items():
    fired = any(b_.startswith(name) for b_ in extra(mut))
    print('XCTRL-%s %s' % ('FIRED' if fired else 'DEAD', name))
    assert fired, name

post = pk.splice_before(pre, ANCHOR, payload)
assert post == pre[:i_anc] + payload + pre[i_anc:] and len(post) == len(pre) + len(payload)
print('POST recomputed independently by slicing: equal')
assert post.count(b'\\label{') == pre.count(b'\\label{')
for tag in (b'Status: OPEN', b'Priority:', b'Completion:'):
    assert post.count(tag) == pre.count(tag), tag
print('labels / Status / Priority / Completion counts unchanged: %d / %d / %d / %d' %
      (post.count(b'\\label{'), post.count(b'Status: OPEN'), post.count(b'Priority:'), post.count(b'Completion:')))
pk.splice_report(pre, payload, post, ANCHOR)
print('BIB INS sha1 %s %d B ; BIB POST sha1 %s %d B' % (pk.sha1(entry), len(entry), pk.sha1(bib_post), len(bib_post)))
open(DIR + 'payload_r1_crlf.tex', 'wb').write(payload)
open(DIR + 'appH-spliced-r1.tex', 'wb').write(post)
open(DIR + 'bib-insert-r1-crlf.bib', 'wb').write(entry)
open(DIR + 'namcg-spliced-r1.bib', 'wb').write(bib_post)
print('wrote payload_r1_crlf.tex, appH-spliced-r1.tex, bib-insert-r1-crlf.bib, namcg-spliced-r1.bib')
