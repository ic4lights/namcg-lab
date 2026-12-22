"""Item 253 r3 (review-r2 N1): every numerical invariant quoted in proposal-r3.md must equal the stored script
output to the quoted precision; superseded r2 figures must be absent; quoted file hashes must match the files.

Positive controls (each must fire): a perturbed quote, an injected stale r2 figure, a wrong hash.
Run:  python proposals/253-b-trace-bgp-on-shell/check_quoted_r3.py
"""
import hashlib
import os
import re
import sys

D = os.path.dirname(os.path.abspath(__file__))
PROP = open(os.path.join(D, 'proposal-r3.md'), encoding='utf-8').read()
O2 = open(os.path.join(D, 'verify253_r2_output.txt'), encoding='utf-8').read()
O3 = open(os.path.join(D, 'verify253_r3_output.txt'), encoding='utf-8').read()


def vals(out, pat):
    return [float(m) for m in re.findall(pat, out)]


def decimals(q):
    m = re.fullmatch(r'-?\d+(?:\.(\d+))?(?:e([+-]\d+))?', q)
    d = len(m.group(1) or '')
    e = int(m.group(2) or 0)
    return 10.0 ** (e - d)


# (quoted token, stored value, description)
nonsym = vals(O2, r'non-symmetry tree zero mode gives S_D != 0 N=\d \w+\s+S_D=(\S+)')
teeth = [abs(x) for x in vals(O2, r'generic u at the solution gives S_D != 0 N=\d \w+\s+S_D=(\S+)')]
nsol = vals(O2, r'\|HS u\|/\|u\|=(\S+)')
r1c = vals(O2, r'Euclidean conn N=\d\s+min eig of the form on \(ker DA\)\^perp=(\S+),')
r1l = vals(O2, r'Lorentzian scalar N=\d\s+min eig of form=(\S+),')
r3teeth_ii = vals(O3, r'tooth \(ii\).*?S_D=(\S+)')
r3teeth_i = vals(O3, r'tooth \(i\):.*?S_D=(\S+)')
r3teeth_iii = vals(O3, r'tooth \(iii\).*?S_D=(\S+)')
r3lor = vals(O3, r'Euclidean \(0,1\) rotation.*?S_D=(\S+)')
r3zero = [abs(x) for x in vals(O3, r'rotation mode gives S_D = 0 N=\d kappa=0 \w+\s+S_D=(\S+)')]
r3boost = [abs(x) for x in vals(O3, r'boost mode gives S_D = 0 N=\d\s+S_D=(\S+)')]
assert len(nonsym) == 4 and len(teeth) == 6 and len(nsol) == 2 and len(r1c) == 2 and len(r1l) == 2
assert len(r3teeth_ii) == 3 and len(r3teeth_i) == 3 and len(r3teeth_iii) == 3 and len(r3lor) == 3
assert len(r3zero) == 9 and len(r3boost) == 3

QUOTES = [('-5.5007', nonsym[0]), ('-22.649', nonsym[1]), ('-3.6191', nonsym[2]), ('-14.214', nonsym[3]),
          ('0.349', min(teeth)), ('14.43', max(teeth)), ('9.78', nsol[0]), ('10.3', nsol[1]),
          ('-2.490', r1c[0]), ('-175.8', r1c[1]), ('-1.146', r1l[0]), ('-4.868', r1l[1]),
          ('5.1382e-02', r3teeth_ii[0]), ('4.1609e-01', r3teeth_ii[1]), ('-2.0299e-01', r3teeth_ii[2]),
          ('1.3396', r3teeth_i[0]), ('1.9937', r3teeth_i[1]), ('-5.6022', r3teeth_i[2]),
          ('1.8587', r3teeth_iii[0]), ('-2.7247', r3teeth_iii[1]), ('-9.9234', r3teeth_iii[2]),
          ('-1.9604e-01', r3lor[0]), ('-1.5949e+01', r3lor[1]), ('7.5700e+00', r3lor[2])]
TEETH6 = ['-0.8391', '14.43', '-1.173', '2.430', '-11.50', '0.3491']
teeth_signed = vals(O2, r'generic u at the solution gives S_D != 0 N=\d \w+\s+S_D=(\S+)')
QUOTES += list(zip(TEETH6, teeth_signed))
BOUNDS = [('5.9e-15', max(r3zero)), ('1.4e-15', max(r3boost))]          # quoted upper bounds
STALE = ['-0.8957', '-3.7118', '-8.1828', '-34.473', '7.85', '15.2', '0.22-34.5', '-0.896', '-3.71', '-8.18']
COUNTS = [('ALL R2 CHECKS PASSED (42 checks, 12 controls fired)', O2),
          ('ALL R3 CHECKS PASSED (21 checks, 12 controls fired)', O3)]


def present(tok, text):
    return re.search(r'(?<![\d.\-+e])' + re.escape(tok) + r'(?![\d])', text) is not None


def run(prop, hash_override=None, quotes=None):
    bad = []
    for q, val in (QUOTES if quotes is None else quotes):
        if not present(q, prop):
            bad.append('quote missing: ' + q)
        elif abs(float(q) - val) > 0.5 * decimals(q) * 1.0001:
            bad.append('quote %s != stored %r' % (q, val))
    for q, val in BOUNDS:
        if not present(q, prop) or not (val <= float(q)):
            bad.append('bound %s vs stored max %r' % (q, val))
    for s in STALE:
        if present(s, prop):
            bad.append('stale r2 figure present: ' + s)
    for line, out in COUNTS:
        if line not in out or line not in prop:
            bad.append('summary line mismatch: ' + line)
    # quoted sha1 | size rows of the verification table
    for m in re.finditer(r'^\| `([^`]+)`[^|]*\| ([0-9a-f]{40}) \| ([\d,]+) B', prop, re.M):
        fn, h, size = m.group(1), m.group(2), int(m.group(3).replace(',', ''))
        b = open(os.path.join(D, fn), 'rb').read()
        actual = hash_override.get(fn) if hash_override and fn in hash_override else hashlib.sha1(b).hexdigest()
        if actual != h or len(b) != size:
            bad.append('hash/size mismatch: %s' % fn)
    return bad


bad = run(PROP)
for b in bad:
    print('FAIL', b)
print('checked %d quotes, %d bounds, %d stale tokens, %d summary lines, %d hashed files'
      % (len(QUOTES), len(BOUNDS), len(STALE), len(COUNTS),
         len(re.findall(r'^\| `[^`]+`[^|]*\| [0-9a-f]{40} \|', PROP, re.M))))
c1 = run(PROP.replace('-22.649', '-22.659'))
c2 = run(PROP + '\nS_D = -0.8957\n')
c3 = run(PROP, hash_override={'verify253_r3.py': '0' * 40})
c4 = run(PROP.replace('9.78', '7.85'))
c5 = run(PROP.replace('-22.649', '-22.66'), quotes=[('-22.66', nonsym[1])])   # value path
for name, c in (('perturbed quote', c1), ('stale r2 figure', c2), ('wrong hash', c3), ('r2 value swapped in', c4),
                ('quoted value off by 1e-2 (value comparison)', c5)):
    print(('CTRL-FIRED ' if c else 'CTRL-SILENT ') + name + ('  (%s)' % c[0] if c else ''))
if bad or not (c1 and c2 and c3 and c4 and c5):
    print('QUOTE CHECK FAILED')
    sys.exit(1)
print('ALL QUOTES MATCH STORED OUTPUT; controls fired (perturbed quote, stale r2 figure, wrong hash)')
