#!/usr/bin/env python
"""Generator for item 139 r2 (copy of make_139_r1.py with r2 file names): CRLF payload, hygiene guards with injected positive controls, canonical splice,
pinned bib payload.

Run from the repo root:  python proposals/139-b-trrho-replica/make_139_r2.py
Writes (inside the proposal folder only): insert-r2.tex, appH-spliced-139-r2.tex, bib-insert-r2.bib, namcg-spliced-139-r2.bib
"""
import hashlib, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
APPH = os.path.join(ROOT, 'chapters', 'appH-microscopic-proofs.tex')
BIB = os.path.join(ROOT, 'bib', 'namcg.bib')
PRE_SHA1 = '90412cc2ab5863e3d59267b835f9e3d24930c237'
PRE_LEN = 922920
BIB_PRE_SHA1 = '144d0d9b36aa1737a0dd84af5510c4c3ce602294'
ANCHOR = b'\\paragraph{Nearest published statements and the reduced-action charge mechanism'
CLOSER = b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n'
NEWKEY = b'GomisMehen2000'
BIBENTRY = (b'@article{GomisMehen2000,\r\n'
            b'  author  = {Gomis, Jaume and Mehen, Thomas},\r\n'
            b'  title   = {Space-Time Noncommutative Field Theories and Unitarity},\r\n'
            b'  journal = {Nucl. Phys. B},\r\n'
            b'  volume  = {591},\r\n'
            b'  pages   = {265--276},\r\n'
            b'  year    = {2000},\r\n'
            b'  doi     = {10.1016/S0550-3213(00)00525-3},\r\n'
            b'  eprint  = {hep-th/0005129},\r\n'
            b'  archivePrefix = {arXiv}\r\n'
            b'}\r\n')
sha1 = lambda b: hashlib.sha1(b).hexdigest()

def guards(p, labels_ok, keys_ok):
    """Return list of failed guard names for payload bytes p."""
    bad = []
    if p.startswith(b'\xef\xbb\xbf'): bad.append('bom')
    if any(c > 127 for c in p): bad.append('non-ascii')
    if re.search(rb'(?<!\r)\n', p): bad.append('bare-lf')
    if re.search(rb'\r(?!\n)', p): bad.append('bare-cr')
    if any((c < 32 and c not in (10, 13)) or c == 127 for c in p): bad.append('control-byte')
    if not p.startswith(b'\\paragraph{'): bad.append('start')
    if not p.endswith(CLOSER): bad.append('closer')
    if p.count(b'Problem~B remains open') != 1: bad.append('closer-count')
    if re.search(rb'\r\n\r\n\r\n', p): bad.append('double-blank')
    if re.search(rb'(?i)\b(researcher|gatekeeper|proposal|as proposed|this package|round)\b', p): bad.append('process-language')
    for lab in re.findall(rb'\\(?:ref|eqref)\{([^}]*)\}', p):
        if lab not in labels_ok: bad.append('label:' + lab.decode())
    for grp in re.findall(rb'\\cite\{([^}]*)\}', p):
        for key in grp.split(b','):
            if key.strip() not in keys_ok: bad.append('cite:' + key.strip().decode())
    if p.count(b'\\[') != p.count(b'\\]'): bad.append('display-balance')
    if p.count(b'\\(') != p.count(b'\\)'): bad.append('inline-balance')
    if p.count(b'{') != p.count(b'}'): bad.append('brace-balance')
    if re.search(rb'[ \t]\r?\n', p): bad.append('trailing-ws')
    if b'\\label{' in p: bad.append('new-label')
    for mth in re.findall(rb'\\\((.*?)\\\)', p, re.S):
        if len(mth) > 90: bad.append('long-inline')
    return bad

def bib_guards(e, keys_pre):
    bad = []
    if any(c > 127 for c in e): bad.append('bib-non-ascii')
    if re.search(rb'(?<!\r)\n', e): bad.append('bib-bare-lf')
    if re.search(rb'[ \t]\r?\n', e): bad.append('bib-trailing-ws')
    if not e.endswith(b'}\r\n'): bad.append('bib-end')
    k = re.findall(rb'@\w+\{([^,]+),', e)
    if len(k) != 1 or k[0] in keys_pre: bad.append('bib-key')
    if e.count(b'{') != e.count(b'}'): bad.append('bib-brace')
    return bad

def main():
    # self-test of the trailing-whitespace guard before the payload is examined
    assert 'trailing-ws' in guards(b'x \r\n', set(), set()) and 'trailing-ws' in guards(b'x\t\n', set(), set())
    assert 'trailing-ws' not in guards(b'x\r\n', set(), set())
    print('SELFTEST trailing-ws guard FIRES on x<sp>CRLF and x<tab>LF, silent on xCRLF')
    pre = open(APPH, 'rb').read()
    assert sha1(pre) == PRE_SHA1 and len(pre) == PRE_LEN, 'PRE mismatch: %s %d' % (sha1(pre), len(pre))
    bib = open(BIB, 'rb').read()
    assert sha1(bib) == BIB_PRE_SHA1, 'bib PRE mismatch: %s' % sha1(bib)
    keys_pre = set(re.findall(rb'@\w+\{([^,\s]+),', bib))
    assert NEWKEY not in keys_pre
    keys_ok = keys_pre | {NEWKEY}
    labels = set()
    for dp, _, fs in os.walk(os.path.join(ROOT, 'chapters')):
        for f in fs:
            if f.endswith('.tex'):
                labels.update(re.findall(rb'\\label\{([^}]*)\}', open(os.path.join(dp, f), 'rb').read()))
    src = open(os.path.join(HERE, 'payload_src_r2.tex'), 'rb').read().replace(b'\r\n', b'\n')
    src = src.rstrip(b'\n') + b'\n\n'
    payload = src.replace(b'\n', b'\r\n')
    bad = guards(payload, labels, keys_ok)
    print('payload guards:', 'CLEAN' if not bad else bad)
    assert not bad
    used_refs = sorted(set(re.findall(rb'\\(?:ref|eqref)\{([^}]*)\}', payload)))
    used_cites = sorted(set(k.strip() for g in re.findall(rb'\\cite\{([^}]*)\}', payload) for k in g.split(b',')))
    print('refs used:', [r.decode() for r in used_refs], ' cites used:', [c.decode() for c in used_cites])
    controls = {
        'bom': b'\xef\xbb\xbf' + payload,
        'non-ascii': payload.replace(b'Keep', b'K\xc3\xa9ep', 1),
        'bare-lf': payload.replace(b'\r\n', b'\n', 1),
        'bare-cr': payload.replace(b'Keep', b'Ke\rep', 1),
        'control-byte': payload.replace(b'Keep', b'Ke\x07ep', 1),
        'start': b' ' + payload,
        'closer': payload[:-2],
        'closer-count': payload.replace(b'Keep', b'Problem~B remains open. Keep', 1),
        'double-blank': payload.replace(b'\r\n\r\n', b'\r\n\r\n\r\n', 1),
        'process-language': payload.replace(b'Keep', b'As proposed, keep', 1),
        'label:no-such-label': payload.replace(b'Keep', b'\\ref{no-such-label} Keep', 1),
        'cite:NoSuchKey1999': payload.replace(b'Keep', b'\\cite{NoSuchKey1999} Keep', 1),
        'display-balance': payload.replace(b'\\]', b'', 1),
        'inline-balance': payload.replace(b'\\)', b'', 1),
        'brace-balance': payload.replace(b'}', b'', 1),
        'trailing-ws': payload.replace(b'Keep the', b'Keep the \r\nx \r\n', 1),
        'new-label': payload.replace(b'Keep', b'\\label{x}Keep', 1),
        'long-inline': payload.replace(b'Keep', b'\\(' + b'a+' * 50 + b'a\\) Keep', 1),
    }
    fired = 0
    for name, mut in controls.items():
        ok = name in guards(mut, labels, keys_ok)
        fired += ok
        print('CTRL-%s %s' % ('FIRED' if ok else 'DEAD', name))
    assert fired == len(controls)
    bb = bib_guards(BIBENTRY, keys_pre)
    print('bib guards:', 'CLEAN' if not bb else bb)
    assert not bb
    bcontrols = {
        'bib-non-ascii': BIBENTRY.replace(b'Gomis,', b'G\xc3\xb3mis,', 1),
        'bib-bare-lf': BIBENTRY.replace(b'\r\n', b'\n', 1),
        'bib-trailing-ws': BIBENTRY.replace(b'{2000},\r\n', b'{2000}, \r\n', 1),
        'bib-end': BIBENTRY[:-2],
        'bib-key': BIBENTRY.replace(b'GomisMehen2000', b'CasiniHuerta2009', 1),
        'bib-brace': BIBENTRY.replace(b'{591}', b'591}', 1),
    }
    bf = 0
    for name, mut in bcontrols.items():
        ok = name in bib_guards(mut, keys_pre)
        bf += ok
        print('BCTRL-%s %s' % ('FIRED' if ok else 'DEAD', name))
    assert bf == len(bcontrols)
    assert pre.count(ANCHOR) == 1, 'anchor count'
    i = pre.index(ANCHOR)
    assert pre[i - 4:i] == b'\r\n\r\n', 'anchor not preceded by a blank line'
    assert pre.count(payload) == 0
    post = pre.replace(ANCHOR, payload + ANCHOR, 1)
    assert len(post) == len(pre) + len(payload)
    assert post.count(ANCHOR) == 1 and post.count(payload) == 1
    post2 = pre[:i] + payload + pre[i:]
    assert post2 == post
    assert bib.endswith(b'}\r\n')
    bibpost = bib + b'\r\n' + BIBENTRY
    assert len(bibpost) == len(bib) + 2 + len(BIBENTRY)
    open(os.path.join(HERE, 'insert-r2.tex'), 'wb').write(payload)
    open(os.path.join(HERE, 'appH-spliced-139-r2.tex'), 'wb').write(post)
    open(os.path.join(HERE, 'bib-insert-r2.bib'), 'wb').write(BIBENTRY)
    open(os.path.join(HERE, 'namcg-spliced-139-r2.bib'), 'wb').write(bibpost)
    print('PRE      sha1 %s  %d B' % (sha1(pre), len(pre)))
    print('INS      sha1 %s  %d B  CRLF=%d' % (sha1(payload), len(payload), payload.count(b'\r\n')))
    print('POST     sha1 %s  %d B' % (sha1(post), len(post)))
    print('BIB PRE  sha1 %s  %d B' % (sha1(bib), len(bib)))
    print('BIB INS  sha1 %s  %d B' % (sha1(BIBENTRY), len(BIBENTRY)))
    print('BIB POST sha1 %s  %d B' % (sha1(bibpost), len(bibpost)))
    print('anchor PRE line %d, POST line %d' % (pre[:i].count(b'\n') + 1, post[:post.index(ANCHOR)].count(b'\n') + 1))
    print('payload POST lines %d-%d' % (pre[:i].count(b'\n') + 1, pre[:i].count(b'\n') + payload.count(b'\n')))

if __name__ == '__main__':
    main()
