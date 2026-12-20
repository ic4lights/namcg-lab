r"""Item 241 round r2 -- corrected-snippet identity check (gatekeeper instruction 1).

Confirms mechanically that the two regime sentences in payload_241_r2_canonical.tex
are the gatekeeper's corrected snippets from review-r1.md, character for character,
with U+2014 EM DASH converted to the ASCII TeX em dash --- and with nothing else
changed; and that the two "from" texts quoted by the review are exact substrings
of the frozen r1 payload.

Run:  python -I snippetcheck241_r2.py
"""
import sys

HERE = __import__('os').path.dirname(__import__('os').path.abspath(__file__))


def main():
    rev = open(HERE + '/review-r1.md', 'rb').read().decode('utf-8').split('\n')
    pay = open(HERE + '/payload_241_r2_canonical.tex', 'rb').read().decode('utf-8')
    r1 = open(HERE + '/payload_241_r1.tex', 'rb').read().decode('utf-8')

    def line(n):                       # 1-based
        return rev[n - 1].strip()

    pairs = [('E1 / payload line 8', 102, 98), ('E2 / payload line 13', 111, 107)]
    for name, to_ln, from_ln in pairs:
        snip, frm = line(to_ln), line(from_ln)
        ascii_tex = snip.replace('—', '---')
        print('%s: review L%d -> L%d' % (name, to_ln, from_ln))
        print('   snippet %d chars, %d U+2014' % (len(snip), snip.count('—')))
        ok_to = ascii_tex in pay and snip not in pay
        ok_from = frm in r1
        print('   ASCII-converted snippet verbatim in the canonical payload: %s' % ok_to)
        print('   unconverted snippet (U+2014) absent from the payload:      %s' % (snip not in pay))
        print('   the review\'s "from" text is a substring of the r1 payload: %s' % ok_from)
        assert ok_to and ok_from
    print('SNIPPET IDENTITY CHECK PASS')
    return 0


if __name__ == '__main__':
    sys.exit(main())