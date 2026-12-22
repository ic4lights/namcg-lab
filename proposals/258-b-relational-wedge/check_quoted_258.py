"""Quote-check: every decimal quoted in the payload is recomputed from disc_block_258.out (with a control)."""
import re, sys
D = 'proposals/258-b-relational-wedge/'
out = open(D + 'disc_block_258.out').read()
pay = open(D + 'payload_src_r1.tex', encoding='utf-8').read()
def derive(out):
    hdr = re.search(r'mu=([\d.]+) ktr=(\d+)', out)
    rows = re.findall(r'M=\s*(\d+)\s+R=\s*[\d.]+\s+S_inin=\s*[\d.]+\s+S/M=\s*([\d.]+)', out)
    slopes = re.findall(r'slope dlnS/dlnM \((\d+)->(\d+)\) = ([\d.]+)', out)
    d = {'mu2': '%.2f' % float(hdr.group(1))**2, 'ktr': hdr.group(2),
         'SM': ['%.3f' % float(v) for _, v in rows], 'M': [m for m, _ in rows], 'slope_last': '%.3f' % float(slopes[-1][2])}
    return d
def check(pay, d):
    bad = []
    if '\\mu^2=%s' % d['mu2'] not in pay: bad.append('mu2')
    if '\\(%s\\) sites' % d['ktr'] not in pay: bad.append('ktr')
    if 'M=%s' % ','.join(d['M']) not in pay: bad.append('Mlist')
    q = re.search(r'S/M=(.*?) for', pay, re.S).group(1)
    got = re.findall(r'(\d\.\d{3})', q)
    if got != d['SM']: bad.append('S/M %r vs %r' % (got, d['SM']))
    if 'is \\(%s\\) at the last doubling' % d['slope_last'] not in pay: bad.append('slope')
    return bad
d = derive(out); bad = check(pay, d)
for k, v in d.items(): print('derived %s = %s' % (k, v))
print('QUOTE-CHECK ' + ('ALL OK' if not bad else 'FAIL %r' % bad))
ctrl = check(pay.replace('0.463', '0.464', 1), d)
print('CTRL ' + ('FIRED' if ctrl else 'DEAD'))
ctrl2 = check(pay, dict(d, slope_last='1.009'))
print('CTRL2 ' + ('FIRED' if ctrl2 else 'DEAD'))
sys.exit(0 if (not bad and ctrl and ctrl2) else 1)
