# -*- coding: utf-8 -*-
"""Byte-level r1 -> r2 payload edit for proposal 211 (review-r1 Findings 1, 2, 3).

Backslash safety: every TeX string below is written with '@' standing for the backslash and converted
with .replace(b'@', bytes([92])); the r1 source contains no '@'. No Python escape sequence touches TeX.
Writes payload_src_r2.tex (LF) and payload_r1_r2.diff; asserts control bytes and command counts.
"""
import difflib, hashlib, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
BS = bytes([92])
T = lambda s: s.encode('ascii').replace(b'@', BS)

r1 = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
assert hashlib.sha1(r1).hexdigest() == '42c2ae4e6690cb8f3b1d886a2071e5931c87ef8a' and len(r1) == 6282
assert b'@' not in r1

EDITS = [
    # Finding 1 (required): the review's Corrected snippet, verbatim
    ('F1',
     'by adding to @(@varpi_2@) the terms that restore @(@delta@rho=0@) has',
     'by adding to @(@varpi_2@) the term that vanishes at @(x^1=0@) and restores @(@delta@rho=0@) has'),
    # Finding 2 (optional): split the weighted-datum display over two aligned lines
    ('F2',
     '@[\n  @mathsf D@Bigl[@sum_iw_i@operatorname{tr}E_i@Bigr]=-4N_{@mathrm{tot}}@frac{F\'(0)}{F(0)^3}@,@delta a'
     '+@frac{N_{@mathrm{tot}}-8@kappa_X}{4}@,@partial_@gamma@ln b@;@partial_@gamma@bigl(@delta a/b^2@bigr)'
     '-N_{@mathrm{tot}}@,@frac{d_4@,@partial_3b-d_3@,@partial_4b}{2F(0)^2},\n@]',
     '@[\n  @begin{aligned}\n  @mathsf D@Bigl[@sum_iw_i@operatorname{tr}E_i@Bigr]={}&-4N_{@mathrm{tot}}@frac{F\'(0)}{F(0)^3}@,@delta a'
     '+@frac{N_{@mathrm{tot}}-8@kappa_X}{4}@,@partial_@gamma@ln b@;@partial_@gamma@bigl(@delta a/b^2@bigr)@@\n'
     '  &-N_{@mathrm{tot}}@,@frac{d_4@,@partial_3b-d_3@,@partial_4b}{2F(0)^2},\n  @end{aligned}\n@]'),
    # Finding 3 (optional): closedness (i,3,4) gives curl d = Delta_perp delta omega_34 on Sigma
    ('F3',
     'The middle term integrates to @(@tfrac18(N_s-6)@int_@Sigma R_@Sigma@,@delta a@,@mathrm d^2x@) at @(n_D=0@).',
     'The middle term integrates to @(@tfrac18(N_s-6)@int_@Sigma R_@Sigma@,@delta a@,@mathrm d^2x@) at @(n_D=0@). '
     'Closedness of @(@delta@omega@) gives @(@partial_i@delta@omega_{34}=@partial_3@delta@omega_{i4}-@partial_4@delta@omega_{i3}@) for @(i=1,2@), '
     'so @(@partial_3d_4-@partial_4d_3=@Delta_@perp@delta@omega_{34}@) on @(@Sigma@), with @(@Delta_@perp=@partial_1^2+@partial_2^2@). '
     'The second integral in the last display therefore equals @(-@int_@Sigma b@,@Delta_@perp@delta@omega_{34}@,@mathrm d^2x@), '
     'a transverse second derivative of @(@delta@omega_{34}@), whereas @(@delta a@) records only the value of @(@delta@omega_{34}@) on @(@Sigma@).'),
]

CMDS = ['rho', 'bar', 'varpi', 'delta', 'omega', 'partial', 'Delta', 'perp', 'kappa', 'begin', 'end', 'frac', 'Sigma',
        'int', 'mathrm', 'gamma', 'ref', 'emph', 'tfrac', 'alpha', 'sqrt', 'ln']
count = lambda b, c: len(re.findall(re.escape(BS + c.encode()) + rb'(?![A-Za-z])', b))
pre_counts = {c: count(r1, c) for c in CMDS}
r2 = r1
expect = {c: 0 for c in CMDS}
for tag, old, new in EDITS:
    o, n = T(old), T(new)
    assert r2.count(o) == 1, (tag, r2.count(o))
    r2 = r2.replace(o, n, 1)
    for c in CMDS:
        expect[c] += count(n, c) - count(o, c)
    print('EDIT %s applied: %d B -> %d B' % (tag, len(o), len(n)))
for c in CMDS:
    assert count(r2, c) == pre_counts[c] + expect[c], c
assert b'@' not in r2
for b_ in r2:
    assert b_ == 10 or 32 <= b_ < 127, 'control/non-ascii byte %d' % b_
for c_ in (b'rho', b'bar', b'varpi', b'delta'):
    print('count %-6s r1 %3d  r2 %3d' % (c_.decode(), count(r1, c_.decode()), count(r2, c_.decode())))
assert count(r2, 'rho') == 12 and count(r2, 'bar') == 4 and count(r2, 'varpi') == count(r1, 'varpi')
print('control bytes in r2 (other than LF): 0; non-ASCII: 0; "@" placeholders left: 0')
open(os.path.join(HERE, 'payload_src_r2.tex'), 'wb').write(r2)
print('payload_src_r2.tex sha1 %s  %d B' % (hashlib.sha1(r2).hexdigest(), len(r2)))
d = difflib.unified_diff(r1.decode('ascii').splitlines(True), r2.decode('ascii').splitlines(True),
                         'payload_src_r1.tex', 'payload_src_r2.tex')
open(os.path.join(HERE, 'payload_r1_r2.diff'), 'w', encoding='ascii', newline='\n').write(''.join(d))
print('diff -> payload_r1_r2.diff')
