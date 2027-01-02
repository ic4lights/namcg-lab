"""One-shot patcher for citations_355.py PART 4 (regex -> literal substring tests).

Run from the repository root:
    python -I proposals/355-ch10-diagonal-stabilizer-vfactor/patch_citations_355.py
Writes only inside proposals/355-ch10-diagonal-stabilizer-vfactor/.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.join(HERE, 'citations_355.py')

OLD_BLOCK = """ONCE_SUBSTRINGS = [
    ('chapters/ch10-lorentz-locking.tex', r'=\\\\-,v\\^\\{-1\\}\\\\delta\\^I\\{\\}_B', 1),
    ('chapters/ch10-lorentz-locking.tex', r'\\\\label\\{eq:diagonal\\}', 1),
    ('chapters/ch10-lorentz-locking.tex', r'\\\\label\\{eq:vac-lock\\}', 1),
]"""

NEW_BLOCK = """ONCE_SUBSTRINGS = [
    ('chapters/ch10-lorentz-locking.tex', r'=-\\,v^{-1}\\delta^I{}_B', 1),
    ('chapters/ch10-lorentz-locking.tex', r'=-\\,\\delta^I{}_B\\,\\beta^B{}_C\\,\\delta^C{}_J', 0),
    ('chapters/ch10-lorentz-locking.tex', r'\\label{eq:diagonal}', 1),
    ('chapters/ch10-lorentz-locking.tex', r'\\label{eq:vac-lock}', 1),
    ('chapters/ch10-lorentz-locking.tex', r'\\alpha^I{}_J', 2),
    ('chapters/ch10-lorentz-locking.tex', r'\\delta\\Phi^I{}_A', 1),
    ('chapters/ch10-lorentz-locking.tex', r'by \\(v\\beta^I{}_A\\)', 1),
    ('chapters/ch10-lorentz-locking.tex', r'\\Big|_{\\text{locked', 1),
]"""

OLD_LOOP = """    for rel, pat, expect in ONCE_SUBSTRINGS:
        t = read_bytes(rel).decode('utf-8')
        got = len(re.findall(pat, t))
        ok = got == expect
        print('%s %-40s %-52s got %d expect %d'
              % ('OK ' if ok else 'BAD', rel, pat, got, expect))
        if not ok:
            fails.append('substring %s in %s: got %d expect %d' % (pat, rel, got, expect))"""

NEW_LOOP = """    for rel, sub, expect in ONCE_SUBSTRINGS:
        t = read_bytes(rel).decode('utf-8')
        got = t.count(sub)
        ok = got == expect
        print('%s %-40s %-50s got %d expect %d'
              % ('OK ' if ok else 'BAD', rel, sub, got, expect))
        if not ok:
            fails.append('literal %r in %s: got %d expect %d' % (sub, rel, got, expect))"""


def main():
    with open(TARGET, 'rb') as fh:
        s = fh.read().decode('utf-8')
    n1 = s.count(OLD_BLOCK)
    n2 = s.count(OLD_LOOP)
    print('OLD_BLOCK occurrences: %d   OLD_LOOP occurrences: %d' % (n1, n2))
    assert n1 == 1 and n2 == 1, 'anchor count unexpected; refusing to patch'
    s = s.replace(OLD_BLOCK, NEW_BLOCK).replace(OLD_LOOP, NEW_LOOP)
    with open(TARGET, 'wb') as fh:
        fh.write(s.encode('utf-8'))
    print('patched %s' % TARGET)


if __name__ == '__main__':
    main()