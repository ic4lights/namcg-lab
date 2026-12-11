# -*- coding: utf-8 -*-
"""Apply gatekeeper findings F1 and F2 (review-r1.md) to the item-191 r1 payload source.

Reads payload_src_r1.tex (read-only; never written), replaces the two flagged
fragments with the corrected text given VERBATIM in the review's "Corrected
snippet" section, and writes payload_src_r2.tex in the same on-disk form
(pure LF, no trailing newline, ASCII only).  Nothing else changes.

Why a fragment replacement and not a whole-line rewrite: the two corrected
sentences differ from the r1 sentences in one fragment each, so a fragment
replacement makes the r1 -> r2 byte diff minimal and exactly auditable.  The
script nevertheless ASSERTS that each resulting line is byte-identical to the
verbatim snippet line extracted from review-r1.md, so the payload carries the
gatekeeper's text exactly, not a paraphrase.

F2 (payload line 8, review-r1.md L100).  "so it selects none." asserted more
than the verified content: it is a conclusion about the modular comparison as a
whole, which would additionally require the right-hand side -ln Delta_M to not
single out a member -- that is claim C9, recorded UNRESOLVED and not claimed.
The corrected tail limits the conclusion to the charge on the left-hand side.

  old: ..., so it selects none.
  new: ..., so the charge on that side selects no member.

F1 (payload line 9, review-r1.md L95).  The subject "a matrix-integral weight
on the fluctuation space" was broader than the verified claim: the Gaussian
weight exp(-c S_2) IS a definable matrix-integral weight, as the payload's own
line 4 says (definable but blind).  The corrected subject matches the
"because" clause, which is about traces of transferred operators.

  old: A matrix-integral weight on the fluctuation space is moreover ...
  new: A matrix-integral weight built from traces of transferred operators is
       moreover ...

Run:  python -X utf8 proposals/191-a-rank4-fluct-weight-selects-j/apply_f1f2_r2.py
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

R1_SHA1 = '1dac1a4ba1696a5ec61f6d72fab953441b66717c'
R1_LEN = 4349
REVIEW_SHA1 = '0b3b2c9307972893a8856ee94a5273fe982d5ea5'

# the two flagged fragments (each occurs exactly once in the r1 source)
F8_OLD = b'so it selects none.'
F8_NEW = b'so the charge on that side selects no member.'
F9_OLD = b'A matrix-integral weight on the fluctuation space'
F9_NEW = b'A matrix-integral weight built from traces of transferred operators'

# verbatim snippet lines in review-r1.md (1-indexed), inside the ```latex fences
SNIPPET_F1_LINE = 95
SNIPPET_F2_LINE = 100


def main():
    src = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
    assert hashlib.sha1(src).hexdigest() == R1_SHA1, 'r1 source pin mismatch'
    assert len(src) == R1_LEN, 'r1 source length mismatch: %d' % len(src)

    rev = open(os.path.join(HERE, 'review-r1.md'), 'rb').read()
    assert hashlib.sha1(rev).hexdigest() == REVIEW_SHA1, 'review-r1.md pin mismatch'
    rl = rev.split(b'\n')
    snip_f1 = rl[SNIPPET_F1_LINE - 1]
    snip_f2 = rl[SNIPPET_F2_LINE - 1]
    assert snip_f1.startswith(b'A matrix-integral weight built from traces of'), 'F1 snippet moved'
    assert snip_f2.startswith(b'The same blindness holds on the comparison side'), 'F2 snippet moved'

    assert src.count(F8_OLD) == 1, 'F2 fragment occurs %d times' % src.count(F8_OLD)
    assert src.count(F9_OLD) == 1, 'F1 fragment occurs %d times' % src.count(F9_OLD)

    out = src.replace(F8_OLD, F8_NEW, 1).replace(F9_OLD, F9_NEW, 1)
    assert len(out) == R1_LEN - len(F8_OLD) - len(F9_OLD) + len(F8_NEW) + len(F9_NEW), \
        'byte accounting failed'

    # the resulting lines must be byte-identical to the gatekeeper's verbatim snippets
    ol = out.split(b'\n')
    sl = src.split(b'\n')
    assert len(ol) == len(sl) == 13, 'line count changed: %d -> %d' % (len(sl), len(ol))
    assert ol[7] == snip_f2, 'line 8 is not the verbatim F2 snippet'
    assert ol[8] == snip_f1, 'line 9 is not the verbatim F1 snippet'
    # every other line byte-identical to r1
    changed = [i + 1 for i in range(13) if ol[i] != sl[i]]
    assert changed == [8, 9], 'unexpected changed lines: %r' % changed

    # form pins: pure LF, no trailing newline, ASCII, no BOM
    assert b'\r' not in out, 'output is not pure LF'
    assert not out.endswith(b'\n'), 'output must not end with a newline (same form as r1)'
    assert not out.startswith(b'\xef\xbb\xbf'), 'BOM present'
    assert all(c < 128 for c in out), 'non-ascii byte present'

    # the corrected fragments are present once; the flagged fragments are gone
    assert out.count(F8_NEW) == 1 and out.count(F9_NEW) == 1
    assert out.count(F8_OLD) == 0 and out.count(F9_OLD) == 0
    # the F1 "because" clause and the scoped closer are untouched
    assert out.count(b'which diverges as') == 1
    assert out.count(b'and close nothing in Problem~A.') == 1
    assert out.count(b'the Gaussian weight \\(\\exp(-cS_2)\\)') == 1, 'definable-but-blind line moved'

    dst = os.path.join(HERE, 'payload_src_r2.tex')
    with open(dst, 'wb') as fh:
        fh.write(out)

    print('r1 payload_src  sha1 %s  %d B  13 lines' % (R1_SHA1, R1_LEN))
    print('r2 payload_src  sha1 %s  %d B  13 lines' % (hashlib.sha1(out).hexdigest(), len(out)))
    print('delta %+d B  (F2 %+d, F1 %+d); changed lines %r only'
          % (len(out) - R1_LEN, len(F8_NEW) - len(F8_OLD), len(F9_NEW) - len(F9_OLD), changed))
    print('line 8 == verbatim F2 snippet (review-r1.md L%d): yes' % SNIPPET_F2_LINE)
    print('line 9 == verbatim F1 snippet (review-r1.md L%d): yes' % SNIPPET_F1_LINE)
    print('-> payload_src_r2.tex written (r1 file not written)')
    return 0


if __name__ == '__main__':
    sys.exit(main())