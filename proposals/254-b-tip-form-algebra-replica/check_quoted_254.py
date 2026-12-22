#!/usr/bin/env python3
"""Quote check for item 254: every decimal in the payload is matched to the actual verify254 output.
Run from the repository root:  python proposals/254-b-tip-form-algebra-replica/check_quoted_254.py"""
import re, sys, hashlib
D = 'proposals/254-b-tip-form-algebra-replica/'
out = open(D + 'verify254_output.txt', encoding='utf-8').read()
pay = open(D + 'payload_r1_crlf.tex', 'rb').read().decode('ascii')
scr = open(D + 'verify254.py', encoding='utf-8').read()

def line(prefix):
    m = [l for l in out.splitlines() if l.startswith(prefix)]
    assert len(m) == 1, (prefix, len(m)); return m[0]
def floats(s): return [float(x) for x in re.findall(r'-?\d+\.\d+', s)]

def table(out):
    c2a = re.search(r'C2 a=0\.25 first-order.*?slope per ln M: (\S+) (\S+) ; predicted -a\^2/4=(\S+)', out)
    c2b = re.search(r'C2 a=0\.50 first-order.*?slope per ln M: (\S+) (\S+) ; predicted -a\^2/4=(\S+)', out)
    c5 = re.search(r'C5 second a-derivative .*?t=5,20,80: (\S+) (\S+) (\S+) ;', out)
    c1 = [float(re.search(r'C1 a=%s transported .*?320: \S+ \S+ \S+ (\S+) ;' % a, out).group(1)) for a in ('0.25', '0.50', '0.75')]
    return {
        '-0.0157': float(c2a.group(2)), '-0.0156': float(c2a.group(3)),
        '-0.0636': float(c2b.group(2)), '-0.0625': float(c2b.group(3)),
        '-0.297': float(c5.group(1)), '-0.701': float(c5.group(2)), '-1.292': float(c5.group(3)),
        'bound 0.004': max(abs(x) for x in c1)}

def verify(out, pay):
    T = table(out); bad = []
    for q, v in T.items():
        if q.startswith('bound'):
            if not v < 0.004: bad.append((q, v))
            continue
        dp = len(q.split('.')[1])
        if round(v, dp) != float(q) or q not in pay: bad.append((q, v))
    nums = set(re.findall(r'-?\d+\.\d+', pay))
    unq = nums - {k for k in T if not k.startswith('bound')} - {'0.004'}
    if unq: bad.append(('unpinned', unq))
    return bad

bad = verify(out, pay)
print('quotes checked:', len(table(out)), 'bad:', bad)
assert bad == []
# integer parameters quoted in the payload against the script
assert 'run(1000, [0.25, 0.5, 0.75], ts, 200)' in scr and 'for Mv in (400, 800, 1600)' in scr
assert 'run(800, [-h, 0.0, h], ts3, 200' in scr and 'ts = np.array([5., 20., 80., 320.])' in scr
for tok in [r'\lvert\ell\rvert\le200', r'K\le1600', r't=320', r't=5,20,80', r'a=\tfrac14,\tfrac12,\tfrac34']:
    assert tok in pay, tok
print('parameter tokens pinned: |l|<=200, K<=1600, t=320, t=5,20,80, a=1/4,1/2,3/4')
# controls
assert verify(out.replace('-0.01570 ; predicted', '-0.01590 ; predicted'), pay) != []; print('CTRL perturbed slope FIRED')
assert verify(out, pay.replace('-1.292', '-1.293')) != []; print('CTRL perturbed quote FIRED')
assert verify(out, pay + ' 3.1416') != []; print('CTRL unpinned number FIRED')
assert verify(out.replace('320: -0.1553 -0.0399 -0.0106 -0.0030', '320: -0.1553 -0.0399 -0.0106 -0.0050'), pay) != []
print('CTRL bound violation FIRED')
for f in ['verify254.py', 'verify254_output.txt', 'payload_src_r1.tex', 'payload_r1_crlf.tex', 'gen_payload_254.py',
          'appH-spliced-r1.tex']:
    b = open(D + f, 'rb').read(); print('%-24s %s %d B' % (f, hashlib.sha1(b).hexdigest(), len(b)))
print('QUOTE CHECK PASS')
