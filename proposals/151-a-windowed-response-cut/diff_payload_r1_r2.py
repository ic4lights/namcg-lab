# -*- coding: ascii -*-
# Item 151 r2: mechanical confirmation of the r1 -> r2 payload diff.
# The r1 payload bytes are recovered from the fenced latex block of
# proposal-r1.md (between the '```latex' and '```' markers), so the diff below
# is against the exact bytes review-r1 examined. Verifies that the only r2
# changes are (a) the mandated Gaussian-profile sentence, (b) the R_theta
# naming clause, and that everything else is byte-identical; prints a unified
# diff plus byte counts.
# Re-run (repo root): python -I proposals/151-a-windowed-response-cut/diff_payload_r1_r2.py
import difflib

HERE = 'C:/Users/redgi/Projects/namcg-lab@gpu/proposals/151-a-windowed-response-cut/'
md = open(HERE + 'proposal-r1.md', 'rb').read().decode('utf-8').replace('\r\n', '\n')
a = md.split('```latex\n')[1].split('\n```\n')[0] + '\n'
b = open(HERE + 'payload_src_r1.tex', 'rb').read().decode('utf-8').replace('\r\n', '\n')
ok = True
def say(name, passed, detail=''):
    global ok
    ok = ok and passed
    print('%-58s %s  %s' % (name, 'PASS' if passed else 'FAIL', detail))

say('recovered r1 block ends with the closer',
    a.rstrip().endswith('and they do not close Problem~A.'), '%d B (LF)' % len(a.encode()))
print('r2 payload bytes: %d (delta %+d B, LF form; CRLF INS delta %+d)'
      % (len(b.encode()), len(b.encode()) - len(a.encode()), 3198 - 3015))
print(''.join(difflib.unified_diff(a.splitlines(True), b.splitlines(True),
                                   fromfile='payload_r1', tofile='payload_r2', n=1)))
# (1) prefix up to the law sentence: identical after undoing the R_theta
# naming in r2
pre_a = a.split('For the product-Gaussian')[0]
pre_b = b.split('For the Gaussian window')[0]
b_norm = pre_b.replace('\\(N(\\psi;\\chi\\circ R_\\theta)=N(\\psi+\\theta;\\chi)\\), where\n'
                       '\\(R_\\theta\\) is the rotation of \\(V\\) through \\(\\theta\\), matching\n',
                       '\\(N(\\psi;\\chi\\circ R_\\theta)=N(\\psi+\\theta;\\chi)\\), matching\n')
say('prefix byte-identical modulo the R_theta naming', pre_a == b_norm)
# (2) suffix from the law display to the closer: byte-identical
suf_a = a.split('from\nthe centre,\n', 1)[1]
suf_b = b.split('from the centre,\n', 1)[1]
say('suffix (law display through closer) byte-identical', suf_a == suf_b)
# (3) mandated content present, ambiguous phrase absent
say('mandated profile formula present (both factors)',
    '\\chi=\\exp\\bigl(-((x_2-r_*)^2+x_3^2)/(2s^2)\\bigr)' in b
    and '\\exp\\bigl(-(x_0^2+x_1^2)/(2t^2)\\bigr)' in b)
say('mandated wording present (circle point / rotated by covariance)',
    'circle point' in b and 'rotated by covariance' in b)
say('R_theta naming present', 'R_\\theta\\) is the rotation of \\(V\\) through' in b)
say('ambiguous product-Gaussian phrase absent', 'product-Gaussian' not in b)
print('ALL CHECKS PASS' if ok else 'CHECKS FAILED')
raise SystemExit(0 if ok else 1)
