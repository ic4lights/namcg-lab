r"""Item 242 round r2 -- fence / snippet byte identity.

Two identities must hold for the revision to be trustworthy:

  (F1) the ```latex fence in proposal-r2.md, after EOL normalization
       (the proposal is an LF markdown file, the payload is CRLF), equals
       payload_242_r2_canonical.tex BYTE FOR BYTE;

  (F2) the sentence the fence carries in place of the r1 kinetic-energy
       sentence equals, byte for byte, the corrected snippet inside the
       ```latex fence of review-r1.md (and hence snippet_242_r2.txt, which
       gen242_r2.py re-extracts and pins).

Splice mode: proposal-r2.md is written with the single marker line
"@@FENCE@@" where the fence goes; this script replaces that marker with the
fence built from the canonical payload, so the fence bytes are never
transcribed by hand. The marker is consumed; re-running is idempotent (it then
only verifies).

Every identity check carries an injected positive control that must FIRE, so a
vacuous comparison cannot pass.

Run:  python -I fence242_r2.py
Exit 0 iff every identity holds and every control fires.
"""
import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROP = os.path.join(HERE, 'proposal-r2.md')
PAYLOAD = os.path.join(HERE, 'payload_242_r2_canonical.tex')
SNIPPET = os.path.join(HERE, 'snippet_242_r2.txt')
REVIEW = os.path.join(HERE, 'review-r1.md')
MARKER = '@@FENCE@@'

PAYLOAD_SHA = '918acc9a77857d4805090adc4e286ef8f680a193'
PAYLOAD_LEN = 3441
SNIPPET_SHA = '636e914b648c2c1fb71d50a98cf9b6fa66ae350c'
SNIPPET_LEN = 419

OK, BAD = [], []


def sha1(b):
    return hashlib.sha1(b).hexdigest()


def report(name, ok, detail=''):
    (OK if ok else BAD).append(name)
    print('%-6s %s%s' % ('PASS' if ok else 'FAIL', name, ('  -- ' + detail) if detail else ''))


def control(name, fired, detail=''):
    report('CTRL ' + name, fired, detail)


def read(p):
    with open(p, 'rb') as fh:
        return fh.read()


def fences(text, lang=None):
    """Return the inner text of every ```lang ... ``` block, in order."""
    out = []
    pat = re.compile(r'^```' + (lang + r'\n' if lang else r'\n') + r'(.*?)^```$',
                     re.M | re.S)
    for m in pat.finditer(text):
        out.append(m.group(1))
    return out


def main():
    payload = read(PAYLOAD)
    assert sha1(payload) == PAYLOAD_SHA and len(payload) == PAYLOAD_LEN, 'payload pin broken'
    print('payload  sha1 %s  %d B  CRLF=%d' % (PAYLOAD_SHA, len(payload), payload.count(b'\r\n')))

    prop = read(PROP).decode('utf-8')
    assert '\r' not in prop, 'proposal-r2.md must be an LF file (markdown), got CR'

    # ---- splice mode -------------------------------------------------------
    if MARKER in prop:
        assert prop.count(MARKER) == 1, 'marker must occur exactly once'
        payload_lf = payload.replace(b'\r\n', b'\n')
        assert payload_lf.endswith(b'\n') and not payload_lf.endswith(b'\n\n\n')
        block = '```latex\n' + payload_lf.decode('utf-8') + '```\n'
        # the payload already ends with its trailing blank line, so the fence
        # closes on the line after it -- exactly the r1 fence layout.
        prop2 = prop.replace(MARKER, block)
        assert MARKER not in prop2
        with open(PROP, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(prop2)
        print('spliced the fence into proposal-r2.md (marker consumed); %d B -> %d B'
              % (len(prop), len(prop2)))
        prop = prop2

    # ---- F1: fence identity ------------------------------------------------
    fl = fences(prop, 'latex')
    report('F1a exactly one ```latex fence in proposal-r2.md', len(fl) == 1,
           'found %d' % len(fl))
    if not fl:
        return 1
    inner = fl[0]
    cand = inner.replace('\n', '\r\n').encode('utf-8')
    report('F1b fence == payload byte-for-byte after LF->CRLF', cand == payload,
           'fence %d B vs payload %d B; sha1 %s vs %s' % (len(cand), len(payload),
                                                          sha1(cand)[:16], PAYLOAD_SHA[:16]))
    if cand != payload:
        for i, (a, b) in enumerate(zip(cand.split(b'\r\n'), payload.split(b'\r\n'))):
            if a != b:
                print('   first difference at line %d:\n     fence  : %r\n     payload: %r'
                      % (i, a[:120], b[:120]))
                break
    # trailing structure: the fence must end with the payload's trailing blank line
    report('F1c fence inner ends with a blank line (splice convention)',
           inner.endswith('\n\n'), repr(inner[-12:]))

    # F1 controls
    control('F1-ctrl a one-byte mutation of the payload breaks F1b',
            cand.replace(b'\\mu', b'\\nu', 1) != payload)
    control('F1-ctrl the r1 payload does NOT match the r2 fence',
            cand != read(os.path.join(HERE, 'payload_242_r1.tex')))
    trunc = inner[:-40].replace('\n', '\r\n').encode('utf-8')
    control('F1-ctrl a truncated fence breaks F1b', trunc != payload)
    # teeth for F1c: a fence WITHOUT the embedded trailing blank line must differ
    no_blank = inner.rstrip('\n') + '\n'
    control('F1-ctrl dropping the embedded blank line breaks the byte identity',
            no_blank.replace('\n', '\r\n').encode('utf-8') != payload)

    # ---- F2: snippet identity ---------------------------------------------
    snippet = read(SNIPPET)
    assert sha1(snippet) == SNIPPET_SHA and len(snippet) == SNIPPET_LEN, 'snippet pin broken'
    rev = read(REVIEW).decode('utf-8')
    rf = fences(rev, 'latex')
    report('F2a exactly one ```latex fence in review-r1.md', len(rf) == 1, 'found %d' % len(rf))
    if not rf:
        return 1
    rev_snippet = rf[0].rstrip('\n').encode('utf-8')
    report('F2b review fence == snippet_242_r2.txt byte-for-byte',
           rev_snippet == snippet, '%d B vs %d B' % (len(rev_snippet), len(snippet)))
    report('F2c the snippet occurs exactly once inside the payload',
           payload.count(snippet) == 1, 'count %d' % payload.count(snippet))
    report('F2d the snippet is pure ASCII, no CR, no trailing newline',
           all(c < 128 for c in snippet) and b'\r' not in snippet and not snippet.endswith(b'\n'))
    # the r1 sentence must be gone, and the kinetic-only test must be gone
    old = (b'The kinetic energy \\(\\int_0^1|u\'|^2\\,\\mathrm dr\\) is finite for')
    report('F2e the r1 kinetic-only sentence is absent from the r2 payload',
           old not in payload and old in read(os.path.join(HERE, 'payload_242_r1.tex')),
           'absent in r2: %s ; present in r1: %s'
           % (old not in payload, old in read(os.path.join(HERE, 'payload_242_r1.tex'))))
    control('F2-ctrl a one-byte mutation of the snippet breaks F2c',
            payload.count(snippet[:-1] + b'X') == 0)
    control('F2-ctrl the review fence is not the r1 sentence',
            old not in rev_snippet)

    print()
    print('%d passed, %d failed' % (len(OK), len(BAD)))
    if BAD:
        print('FAILED:', BAD)
        return 1
    print('FENCE IDENTITY PASS')
    return 0


if __name__ == '__main__':
    sys.exit(main())