#!/usr/bin/env python
"""Generator for item 137 r2 (make_137_r1.py plus a trailing-whitespace guard): CRLF payload, hygiene guards with injected positive controls, canonical splice.

Run from the repo root:  python proposals/137-b-ncone-dirac/make_137_r2.py
Writes (inside the proposal folder only): insert-r2.tex, appH-spliced-137-r2.tex
"""
import hashlib, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
APPH = os.path.join(ROOT, 'chapters', 'appH-microscopic-proofs.tex')
PRE_SHA1 = '2ec9de7d8bfc50958bd0c263f109155c411f77a8'
PRE_LEN = 917766
ANCHOR = b'\\paragraph{Nearest published statements and the reduced-action charge mechanism'
CLOSER = b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n'
sha1 = lambda b: hashlib.sha1(b).hexdigest()

def guards(p, labels_ok):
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
    if re.search(rb'(?i)\b(researcher|gatekeeper|proposal|as proposed|this package)\b', p): bad.append('process-language')
    for lab in re.findall(rb'\\(?:ref|eqref)\{([^}]*)\}', p):
        if lab not in labels_ok: bad.append('label:' + lab.decode())
    if p.count(b'\\[') != p.count(b'\\]'): bad.append('display-balance')
    if p.count(b'\\(') != p.count(b'\\)'): bad.append('inline-balance')
    if p.count(b'{') != p.count(b'}'): bad.append('brace-balance')
    if re.search(rb'[ \t]\r?\n', p): bad.append('trailing-ws')
    if b'\\label{' in p: bad.append('new-label')
    for mth in re.findall(rb'\\\((.*?)\\\)', p, re.S):
        if len(mth) > 90: bad.append('long-inline')
    return bad

def main():
    # self-test before the payload: the trailing-whitespace guard must fire on 'x<space>CRLF' and 'x<tab>LF' and stay silent on 'xCRLF'
    assert 'trailing-ws' in guards(b'x \r\n', set()) and 'trailing-ws' in guards(b'x\t\n', set())
    assert 'trailing-ws' not in guards(b'x\r\n', set())
    print('SELFTEST trailing-ws guard FIRES on x<sp>CRLF and x<tab>LF, silent on xCRLF')
    pre = open(APPH, 'rb').read()
    assert sha1(pre) == PRE_SHA1 and len(pre) == PRE_LEN, 'PRE mismatch: %s %d' % (sha1(pre), len(pre))
    # label inventory over all chapters
    labels = set()
    for dp, _, fs in os.walk(os.path.join(ROOT, 'chapters')):
        for f in fs:
            if f.endswith('.tex'):
                labels.update(re.findall(rb'\\label\{([^}]*)\}', open(os.path.join(dp, f), 'rb').read()))
    src = open(os.path.join(HERE, 'payload_src_r2.tex'), 'rb').read().replace(b'\r\n', b'\n')
    src = src.rstrip(b'\n') + b'\n\n'
    payload = src.replace(b'\n', b'\r\n')
    bad = guards(payload, labels)
    print('payload guards:', 'CLEAN' if not bad else bad)
    assert not bad
    # injected positive controls: every guard must fire on a mutated copy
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
        'display-balance': payload.replace(b'\\]', b'', 1),
        'inline-balance': payload.replace(b'\\)', b'', 1),
        'brace-balance': payload.replace(b'}', b'', 1),
        'trailing-ws': payload.replace(b'Keep the', b'Keep the \r\nx \r\n', 1),
        'new-label': payload.replace(b'Keep', b'\\label{x}Keep', 1),
        'long-inline': payload.replace(b'Keep', b'\\(' + b'a+' * 50 + b'a\\) Keep', 1),
    }
    fired = 0
    for name, mut in controls.items():
        got = guards(mut, labels)
        ok = name in got
        fired += ok
        print('CTRL-%s %s' % ('FIRED' if ok else 'DEAD', name))
    assert fired == len(controls)
    # anchor checks
    assert pre.count(ANCHOR) == 1, 'anchor count'
    i = pre.index(ANCHOR)
    assert pre[i - 4:i] == b'\r\n\r\n', 'anchor not preceded by blank line'
    assert pre.count(payload) == 0
    post = pre.replace(ANCHOR, payload + ANCHOR, 1)
    assert len(post) == len(pre) + len(payload)
    assert post.count(ANCHOR) == 1 and post.count(payload) == 1
    # POST recomputed independently by slicing
    post2 = pre[:i] + payload + pre[i:]
    assert post2 == post
    open(os.path.join(HERE, 'insert-r2.tex'), 'wb').write(payload)
    open(os.path.join(HERE, 'appH-spliced-137-r2.tex'), 'wb').write(post)
    print('PRE   sha1 %s  %d B' % (sha1(pre), len(pre)))
    print('INS   sha1 %s  %d B  CRLF=%d' % (sha1(payload), len(payload), payload.count(b'\r\n')))
    print('POST  sha1 %s  %d B' % (sha1(post), len(post)))
    print('anchor PRE line %d, POST line %d' % (pre[:i].count(b'\n') + 1, post[:post.index(ANCHOR)].count(b'\n') + 1))
    print('payload POST lines %d-%d' % (pre[:i].count(b'\n') + 1, pre[:i].count(b'\n') + payload.count(b'\n')))

if __name__ == '__main__':
    main()
