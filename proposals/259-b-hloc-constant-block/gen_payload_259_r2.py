#!/usr/bin/env python3
"""Item 259 generator, round 2 (r1 file gen_payload_259.py kept unchanged).
  E1 payload_src_r2.tex (LF -> CRLF) spliced immediately before the unique anchor line
     \\paragraph{The interface-deformed cone operator (model classification; not closure).}
     i.e. directly after the item-258 paragraph (a bounded-region subsystem built from the coordinate matrices).
  E2 FU-1 re-tier (replace_once) of the cover heat-trace sentence cited to Solodukhin2011 in the paragraph
     'Order LUV^2: locality of the coupling on the replica cover ...' (PRE L3948).
  E3 bib-insert-r1-crlf.bib appended to bib/namcg.bib as PRE + CRLF + entry.
Writes payload_r2_crlf.tex, appH-spliced-r2.tex, namcg-spliced-r2.bib into the proposal folder only.
Run from the repository root:  python proposals/259-b-hloc-constant-block/gen_payload_259_r2.py
"""
import re, sys
sys.path.insert(0, 'scripts')
import payload_kit as pk

DIR = 'proposals/259-b-hloc-constant-block/'
PRE_SHA1, PRE_LEN = 'd7bb58c25fa587bd7c9a46f5735d19cff76e58ee', 1460721
BIB_SHA1, BIB_LEN = '512f1c1d1c5cf7470142920e3db3db9e0f2f9619', 43314
ANCHOR = b'\\paragraph{The interface-deformed cone operator (model classification; not closure).}'
PREV = b'\\paragraph{A bounded-region subsystem built from the coordinate matrices: the Jordan cut'
FU1_OLD = (b'The relative heat trace is then a sum of terms \\(s^{k-1}\\) times integrals over \\(\\Sigma\\) of '
           b'local invariants of dimension \\(2k\\)~\\cite{Solodukhin2011}.')
FU1_NEW = (b'Assume that the relative heat trace is then a sum of terms \\(s^{k-1}\\) times integrals over '
           b'\\(\\Sigma\\) of local invariants of dimension \\(2k\\), the structure recorded in~\\cite{Solodukhin2011} '
           b'for smooth data; this is the smooth-data case of the local expansion assumed in the paragraph on locality of the \\(\\LUV^2\\) '
           b'term for bounded regions of the slice, derived at the constant block through the order \\(s^{-1/2}\\) '
           b'in the paragraph on the relative heat trace at the constant block.')

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)
bib = pk.read('bib/namcg.bib', sha1=BIB_SHA1, length=BIB_LEN)
print('PRE   appH sha1 %s  %d B' % (pk.sha1(pre), len(pre)))
print('PRE   bib  sha1 %s  %d B' % (pk.sha1(bib), len(bib)))
assert pre.count(ANCHOR) == 1 and pre.count(PREV) == 1 and pre.count(FU1_OLD) == 1
i_prev, i_anc, i_fu = pre.index(PREV), pre.index(ANCHOR), pre.index(FU1_OLD)
assert i_prev < i_anc < i_fu and pre[i_prev:i_anc].count(b'\\paragraph{') == 1
print('anchor unique at PRE L%d, preceded by the item-258 paragraph (PRE L%d); FU-1 sentence unique at PRE L%d'
      % (pk.line_of(pre, i_anc), pk.line_of(pre, i_prev), pk.line_of(pre, i_fu)))

# ---------------- bib
entry = open(DIR + 'bib-insert-r1-crlf.bib', 'rb').read()
assert re.search(rb'(?<!\r)\n', entry) is None
keys_pre = pk.bib_keys(bib)
pk.check_bib_entry(entry, keys_pre)
bib_post = pk.append_bib(bib, entry)
keys = pk.bib_keys(bib_post)
assert b'MazzeoVertman2012' in keys and b'MazzeoVertman2012' not in keys_pre and b'Solodukhin2011' in keys_pre
print('cite keys verified: MazzeoVertman2012 (new), Solodukhin2011 (existing)')

# ---------------- payload
labels = pk.chapter_labels()
USED = (b'ass:EE', b'ass:emergent-op', b'ass:lorentzian')
for lab in USED: assert lab in labels, lab
print('labels verified: ' + ' '.join(l.decode() for l in USED))
src = open(DIR + 'payload_src_r2.tex', 'rb').read()
assert b'\r' not in src
payload = pk.to_crlf_payload(src)
cfg = pk.GuardConfig(closer=b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n',
                     closer_token=b'Problem~B remains open', labels=labels, cite_keys=keys)
print('[E1] kit guards')
pk.check_payload(payload, cfg)
print('[E2] kit guards on the FU-1 replacement sentence (no start/closer)')
cfg2 = pk.GuardConfig(start=None, closer=None, closer_token=None, labels=labels, cite_keys=keys)
pk.check_payload(FU1_NEW + b'\r\n', cfg2)

NEED = [b'T_n(s)=\\frac1{12}\\Bigl(\\frac1n-n\\Bigr)\\frac{A_G(\\partial D)}{4\\pi s}+O(\\lvert\\ln s\\rvert)',
        b'T_n(s)=C_0\\,s^{-1}+G_0\\,s^{-1}\\ln s+C_1\\,s^{-1/2}+O(\\lvert\\ln s\\rvert)',
        b'\\frac{\\sin(\\pi/n)\\,\\cosh^{-2-p}(t/2)}{\\cosh(t/n)-\\cos(\\pi/n)}',
        b'm_1=-1/(6\\sqrt\\pi)', b'm_{-1}=-1/(2\\sqrt\\pi)',
        b'-m_{-1}\\kappa_\\sigma+(2m_1-m_{-1})\\operatorname{tr}k_\\parallel',
        b'-2m_1k_{\\nu\\nu}', b'-\\frac1{256\\sqrt\\pi}', b'4\\kappa_\\sigma+\\operatorname{tr}k_\\parallel+3k_{\\nu\\nu}',
        b'-\\frac{\\sqrt\\pi}{16}', b'\\kappa_\\sigma+\\frac5{12}\\operatorname{tr}k',
        b'\\partial_nm_p(1)=-\\tfrac14\\Gamma(1+p/2)\\int_0^\\infty\\cosh^{-4-p}t\\,\\mathrm dt',
        b'\\cite{MazzeoVertman2012}']
FORBID = [rb'(?i)\bbreakthrough\b', rb'(?i)\bitem\b', rb'(?i)\bscout\b', rb'(?i)\bH_loc\b', rb'(?i)\bH_\\Lambda\b',
          rb'(?i)\bFU-1\b', rb'(?i)\bproposal\b']
QUOTED = []   # no decimal numbers are quoted in the payload

# --- r2 (review-r1 F1-F4): snippet phrases must be present (whitespace-normalised), r1 wordings absent
def norm(b): return re.sub(rb'\s+', b' ', b)
NEED_NORM = [
  b'term of the replica entropy of small balls, for the readings of the paragraph on locality of the \\(\\LUV^2\\) '
  b'term with the doubled data of one half-space, is therefore stationary',                                   # F1 (a)
  b'At first order this mean is also the replica of the transition matrix of \\(\\Psi_-\\) and \\(\\Psi_+\\) of that '
  b'paragraph: its data differ from the mean by a part that is odd under \\(P\\) and smooth across \\(\\Pi\\), whose '
  b'first-order contribution vanishes since \\(P\\) lifts to an isometry of the cover at the constant block.',  # F1 (a')
  b'The existence of the expansion is taken from~\\cite{MazzeoVertman2012}; the values of \\(C_0\\), \\(G_0\\) and '
  b'\\(C_1\\), and the reduction of the term in \\(s^{-1/2}\\) of the kinked data to the cone, use the localisation '
  b'of the trace at \\(\\partial D\\) and the parametrix about the frozen model at zeroth and first order.',    # F2 (b)
  b'for the normal pointing into \\(H_+\\), the extrinsic curvature being half the normal derivative of the induced '
  b'metric, and let',                                                                                          # F4 (d)
]
FORBID_NORM = [
  b'small balls is therefore stationary',                                                     # r1 unscoped (F1)
  b'and \\(C_1=0\\) uses the first-order term of the parametrix about the frozen model',      # r1 scope sentence (F2)
]
FU1_NEED = b'this is the smooth-data case of the local expansion assumed in'                  # F3 (c)
FU1_FORBID = b'; this is the local expansion assumed in'                                      # r1 E2 wording
assert FU1_NEW.count(FU1_NEED) == 1 and FU1_NEW.count(FU1_FORBID) == 0
_ctrl_fu1 = FU1_NEW.replace(b'smooth-data case of the ', b'', 1)
assert _ctrl_fu1.count(FU1_FORBID) == 1 and _ctrl_fu1.count(FU1_NEED) == 0
print('XCTRL-FIRED fu1-r1-wording (E2 guard rejects the r1 sentence)')

def extra2(p):
    bad = []
    q = norm(p)
    for need in NEED_NORM:
        if q.count(need) != 1: bad.append('r2need:' + need[:40].decode())
    for forb in FORBID_NORM:
        if q.count(forb): bad.append('r2forbid:' + forb[:40].decode())
    return bad

def extra(p, s=src):
    bad = []
    if pk.escape_survival(s, p): bad.append('backslash-survival')
    nums = sorted(set(re.findall(rb'(?<![A-Za-z_\\{])\d+\.\d+', p)))
    if nums != QUOTED: bad.append('quoted-decimals:%r' % nums)
    for need in NEED:
        if p.count(need) < 1: bad.append('missing:' + need.decode())
    for forb in FORBID:
        if re.search(forb, p): bad.append('forbidden:' + forb.decode())
    if p.count(b'\\begin{') != p.count(b'\\end{'): bad.append('env-balance')
    if re.search(rb'\\\\(?=[A-Za-z])', p): bad.append('doubled-backslash')
    bad += extra2(p)
    return bad

bad = extra(payload)
print('extra guards: ' + ('CLEAN' if not bad else repr(bad)))
assert not bad
controls = {
    'backslash-survival': payload.replace(b'\\kappa_\\sigma', b'\x0bappa_\\sigma', 1),  # escape eaten
    'quoted-decimals': payload.replace(b'\\(n=2\\)', b'\\(n=2.0\\)', 1),
    'missing': payload.replace(NEED[0], b'X', 1),
    'forbidden': payload.replace(b'\\emph{Expansion.}', b'\\emph{Expansion item.}', 1),
    'env-balance': payload + b'\\begin{x}',
    'doubled-backslash': payload.replace(b'\\Sigma', b'\\\\Sigma', 1),
    'r2need': payload.replace(b'one half-space', b'one half space', 1),
    'r2forbid': payload.replace(b'small balls, for the readings', b'small balls is therefore stationary, for the readings', 1),
}
for name, mut in controls.items():
    fired = any(b_.startswith(name) for b_ in extra(mut))
    print('XCTRL-%s %s' % ('FIRED' if fired else 'DEAD', name))
    assert fired, name
# FU-1 sentence: backslash survival vs its own literal, and the old wording must be gone
assert not pk.escape_survival(FU1_NEW, FU1_NEW)

post1 = pk.replace_once(pre, FU1_OLD, FU1_NEW)
post = pk.splice_before(post1, ANCHOR, payload)
# independent recomputation of POST by slicing PRE
post_ind = pre[:i_anc] + payload + pre[i_anc:i_fu] + FU1_NEW + pre[i_fu + len(FU1_OLD):]
assert post == post_ind and len(post) == len(pre) + len(payload) - len(FU1_OLD) + len(FU1_NEW)
print('POST recomputed independently by slicing: equal')
assert post.count(FU1_OLD) == 0 and post.count(FU1_NEW) == 1
assert post.count(b'\\label{') == pre.count(b'\\label{')
for tag in (b'Status: OPEN', b'Priority:', b'Completion:'):
    assert post.count(tag) == pre.count(tag), tag
print('labels / Status / Priority / Completion counts unchanged: %d / %d / %d / %d' %
      (post.count(b'\\label{'), post.count(b'Status: OPEN'), post.count(b'Priority:'), post.count(b'Completion:')))
pk.splice_report(post1, payload, post, ANCHOR)
print('FU-1: OLD %d B -> NEW %d B (delta %+d B); POST line %d' %
      (len(FU1_OLD), len(FU1_NEW), len(FU1_NEW) - len(FU1_OLD), pk.line_of(post, post.index(FU1_NEW))))
print('APPH  PRE sha1 %s %d B -> POST sha1 %s %d B' % (pk.sha1(pre), len(pre), pk.sha1(post), len(post)))
print('BIB INS sha1 %s %d B ; BIB POST sha1 %s %d B' % (pk.sha1(entry), len(entry), pk.sha1(bib_post), len(bib_post)))
open(DIR + 'payload_r2_crlf.tex', 'wb').write(payload)
open(DIR + 'appH-spliced-r2.tex', 'wb').write(post)
open(DIR + 'namcg-spliced-r2.bib', 'wb').write(bib_post)
print('wrote payload_r2_crlf.tex, appH-spliced-r2.tex, namcg-spliced-r2.bib')
