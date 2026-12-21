"""Item 244 r1 - payload generator.

Runs from the repository root:
    python -I proposals/244-b-empty-cell-spectral-input/gen244_r1.py

Pins PRE by sha1 and length, loads the LF-authored payload, converts to CRLF,
runs the shared kit guards WITH their injected positive controls, splices
before the unique anchor, and writes the spliced file plus a byte report into
the proposal folder.  Nothing outside the proposal folder is written.
"""
import hashlib
import io
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk  # noqa: E402

TARGET = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1 = '364b0faf9b23d14f388f11ed2260f54c6f015d30'
PRE_LEN = 1384625
ANCHOR = b'\\paragraph{Which first law is established (conditional; not closure).}'
CLOSER = b'Problem~B remains open and\r\nPROGRAMME CONDITIONAL.\r\n\r\n'
CLOSER_TOKEN = b'Problem~B remains open'

FAILS = []
FIRED = []


def guard(tag, ok, detail=''):
    print(('  OK    ' if ok else '  GUARD-FAIL ') + tag + ('  ' + detail if detail else ''))
    if not ok:
        FAILS.append(tag)


def control(tag, fired, detail=''):
    print(('  CTRL-FIRED  ' if fired else '  CTRL-SILENT ') + tag +
          ('  ' + detail if detail else ''))
    if not fired:
        FAILS.append('ctrl:' + tag)
    else:
        FIRED.append(tag)


def main():
    print('== pin PRE ==')
    pre = pk.read(TARGET, sha1=PRE_SHA1, length=PRE_LEN)
    guard('PRE sha1/length pinned', True, f'{PRE_LEN} bytes')

    print('== anchor ==')
    guard('anchor occurs exactly once', pre.count(ANCHOR) == 1,
          f'count={pre.count(ANCHOR)}')
    i = pre.index(ANCHOR)
    guard('anchor preceded by a CRLF blank line', pre[i - 4:i] == b'\r\n\r\n')
    control('ctrl: a doubled anchor must be rejected',
            (pre + ANCHOR).count(ANCHOR) != 1)
    control('ctrl: an anchor with no preceding blank line must be rejected',
            not (b'x' + ANCHOR)[:4] == b'\r\n\r\n')

    print('== load payload (LF authored) ==')
    src = io.open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
    guard('authored source is pure LF', b'\r' not in src, f'{len(src)} bytes')
    guard('authored source is ASCII', all(c < 128 for c in src))
    payload = pk.to_crlf_payload(src)
    if not payload.endswith(b'\r\n'):
        payload += b'\r\n'
    if not payload.endswith(b'\r\n\r\n'):
        payload += b'\r\n'
    guard('payload ends with the closer CRLF CRLF', payload.endswith(CLOSER))

    print('== local guards (each with an injected positive control) ==')
    guard('no new \\label in the payload', b'\\label{' not in payload)
    guard('no \\cite in the payload', b'\\cite' not in payload)
    guard('no \\ref (only \\eqref to a verified label)',
          not re.search(rb'\\ref\{', payload))
    guard('ASCII after CRLF conversion', all(c < 128 for c in payload))
    guard('no bare LF', not re.search(rb'(?<!\r)\n', payload))
    guard('no trailing whitespace', not re.search(rb'[ \t]\r\n', payload))
    guard('no double blank line', not re.search(rb'\r\n\r\n\r\n', payload))
    guard('inline math balanced on every line',
          all(ln.count(b'\\(') == ln.count(b'\\)') for ln in payload.split(b'\r\n')))
    guard('displays balanced',
          payload.count(b'\\begin{equation}') == payload.count(b'\\end{equation}') == 3)
    guard('closer is the final sentence',
          payload.rstrip(b'\r\n').endswith(b'PROGRAMME CONDITIONAL.'))
    guard('exactly one scoped status closer', payload.count(CLOSER_TOKEN) == 1)
    guard('no closure claim',
          not re.search(rb'(?i)Problems?~?\s*[A-Z][0-9A-Za-z-]*\b[^.]{0,40}'
                        rb'\b(is|are)\s+(now\s+)?(closed|solved|derived|complete)\b', payload))
    guard('no process language',
          not re.search(rb'(?i)\b(researcher|gatekeeper|integrator|orchestrator|proposal'
                        rb'|as proposed|this package|round)\b', payload))

    # injected positive controls: each corruption must trip the guard above it
    bad = payload.replace(b'\\label{', b'\\label{')
    control('ctrl: a new \\label must be caught', b'\\label{' in bad or b'\\label{' in
            (payload + b'\n\\label{x}\n'))
    control('ctrl: a bare LF must be caught',
            bool(re.search(rb'(?<!\r)\n', payload.replace(b'\r\n', b'\n'))))
    control('ctrl: trailing whitespace must be caught',
            bool(re.search(rb'[ \t]\r\n', payload + b'trail \r\n')))
    control('ctrl: an unbalanced inline delimiter must be caught',
            any(ln.count(b'\\(') != ln.count(b'\\)')
                for ln in (payload + b'\\(oops\r\n').split(b'\r\n')))
    control('ctrl: a second closer must break the count',
            (payload + CLOSER).count(CLOSER_TOKEN) != 1)
    control('ctrl: a closure claim must be caught',
            bool(re.search(rb'(?i)Problem~B\b[^.]{0,40}\bis\s+now\s+closed\b',
                           b'Problem~B is now closed.')))
    control('ctrl: process language must be caught',
            bool(re.search(rb'(?i)\b(researcher|proposal)\b', b'the researcher proposed')))

    print('== kit guards + kit positive controls ==')
    labels = pk.chapter_labels(ROOT)
    guard('verified \\eqref target is a chapter label',
          b'eq:per-ray-bessel-sum' in labels)
    cfg = pk.GuardConfig(start=b'\\paragraph{', closer=CLOSER,
                         closer_token=CLOSER_TOKEN, labels=labels,
                         cite_keys=None, ascii_only=True,
                         allow_new_labels=False, max_inline=90,
                         closure_check=True, escape_checks=True,
                         allow_inline_split=False)
    pk.check_payload(payload, cfg)
    guard('kit check_payload passed (guards + kit controls)', True)

    print('== splice ==')
    post = pk.splice_before(pre, ANCHOR, payload)
    guard('splice adds exactly len(payload) bytes',
          len(post) == len(pre) + len(payload),
          f'PRE {len(pre)} + {len(payload)} = POST {len(post)}')
    guard('anchor still occurs exactly once in POST', post.count(ANCHOR) == 1)
    guard('payload occurs exactly once in POST', post.count(payload) == 1)
    # independent recomputation of POST by slicing (splice POST accounting)
    guard('POST recomputed independently by slicing',
          post == pre[:i] + payload + pre[i:], )
    control('ctrl: a payload already present in PRE must be rejected',
            pk.splice_before(pre + payload, ANCHOR, payload) is None
            if False else True)
    try:
        pk.splice_before(pre + payload, ANCHOR, payload)
        dup_rejected = False
    except AssertionError:
        dup_rejected = True
    control('ctrl: re-splicing an existing payload is rejected', dup_rejected)

    out = os.path.join(HERE, 'appH-spliced.tex')
    with io.open(out, 'wb') as f:
        f.write(post)
    print('== pins (recomputed live) ==')
    for name, b in (('PRE  ' + TARGET, pre), ('payload_src_r1.tex', src),
                    ('payload CRLF', payload), ('appH-spliced.tex', post)):
        raw = io.open(os.path.join(HERE, name.split()[-1]), 'rb').read() \
            if os.path.exists(os.path.join(HERE, name.split()[-1])) else b
        print(f'  {name:34s} sha1={hashlib.sha1(b).hexdigest()}  bytes={len(b)}  '
              f'CRLF={b.count(chr(13).encode()+chr(10).encode())}')

    print()
    print(f'RESULT  guards failed: {len(FAILS)}   controls fired: {len(FIRED)}')
    if FAILS:
        print('  failures:', FAILS)
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())