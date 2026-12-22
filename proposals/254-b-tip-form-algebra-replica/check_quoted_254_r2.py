#!/usr/bin/env python3
"""Quote check for item 254, round 2. Run from the repository root:
    python proposals/254-b-tip-form-algebra-replica/check_quoted_254_r2.py
(1) every decimal in payload_r2_crlf.tex is matched to the pinned verify254 r1 output (verify254.py unchanged);
(2) every new exact coefficient of the r2 payload (F8 sentence) is matched to a PASS line of verify254_r2_output.txt;
(3) POST is recomputed independently from the live appH (sha1 pinned) and compared with appH-spliced-r2.tex.
Each part has a positive control."""
import re, hashlib
D = 'proposals/254-b-tip-form-algebra-replica/'
sha = lambda b: hashlib.sha1(b).hexdigest()
out1 = open(D + 'verify254_output.txt', encoding='utf-8').read()
out2 = open(D + 'verify254_r2_output.txt', encoding='utf-8').read()
pay = open(D + 'payload_r2_crlf.tex', 'rb').read().decode('ascii')
scr = open(D + 'verify254.py', 'rb').read()
assert sha(scr) == '1fe292af9b6e98db4ff6ed85b84dbf7f501c8f8e', 'verify254.py changed since r1'
assert sha(open(D + 'verify254_output.txt', 'rb').read()) == 'e63a21c9583a9cd10a4fe0f6a8b1eb0807d3fa98'
print('verify254.py and verify254_output.txt unchanged since r1 (sha1 pinned)')

# ---- (1) decimals (same table as r1)
def table(out):
    c2a = re.search(r'C2 a=0\.25 first-order.*?slope per ln M: (\S+) (\S+) ; predicted -a\^2/4=(\S+)', out)
    c2b = re.search(r'C2 a=0\.50 first-order.*?slope per ln M: (\S+) (\S+) ; predicted -a\^2/4=(\S+)', out)
    c5 = re.search(r'C5 second a-derivative .*?t=5,20,80: (\S+) (\S+) (\S+) ;', out)
    c1 = [float(re.search(r'C1 a=%s transported .*?320: \S+ \S+ \S+ (\S+) ;' % a, out).group(1))
          for a in ('0.25', '0.50', '0.75')]
    return {'-0.0157': float(c2a.group(2)), '-0.0156': float(c2a.group(3)),
            '-0.0636': float(c2b.group(2)), '-0.0625': float(c2b.group(3)),
            '-0.297': float(c5.group(1)), '-0.701': float(c5.group(2)), '-1.292': float(c5.group(3)),
            'bound 0.004': max(abs(x) for x in c1)}
def verify_dec(out, pay):
    T = table(out); bad = []
    for q, v in T.items():
        if q.startswith('bound'):
            if not v < 0.004: bad.append((q, v))
            continue
        if round(v, len(q.split('.')[1])) != float(q) or q not in pay: bad.append((q, v))
    unq = set(re.findall(r'-?\d+\.\d+', pay)) - {k for k in T if not k.startswith('bound')} - {'0.004'}
    if unq: bad.append(('unpinned', unq))
    return bad
b1 = verify_dec(out1, pay); print('(1) decimals checked:', len(table(out1)), 'bad:', b1); assert b1 == []
assert verify_dec(out1, pay.replace('-0.701', '-0.702')) != []; print('CTRL (1) perturbed decimal FIRED')

# ---- (2) exact coefficients of the F8 sentence
PAIRS = [  # payload token, required PASS line prefix in verify254_r2_output
    (r'\tfrac1{24}(\tfrac1n-n)\ln K', 'PASS F1 per column (1/n) sum_{r,s} -((s-r)/n)^2/4 = (1/24)(1/n - n)'),
    (r'\tfrac1{12}\ln K', 'PASS F2 (1 - n d_n) at n=1 of (1/24)(1/n - n) = +1/12'),
    (r'\(\tfrac16\neq0\)', 'PASS F4 (1 - n d_n) at n=1 of the column sum = 1/6'),
    (r'\(-(c_s-c_r)^2/4\)', 'PASS T (0.25,0.75) last-doubling slope within 4% of -(c_s-c_r)^2/4'),
    (r'\(-(c_s-c_r)^2/4\)', 'PASS T (0.10,0.60) last-doubling slope within 4% of -(c_s-c_r)^2/4'),
    (r'\(-(c_s-c_r)^2/4\)', 'PASS T (0.60,0.60) adjoint block'),
    (r'\(-(c_s-c_r)^2/4\)', 'PASS T the slope depends on c_s - c_r only'),
    (r'Within these checks the exact difference converges', 'PASS T (0.25,0.75) exact difference converges'),
]
def verify_exact(out, pay):
    flat = ' '.join(pay.split())
    return [(t, l) for t, l in PAIRS if t not in flat or not any(x.startswith(l) for x in out.splitlines())]
b2 = verify_exact(out2, pay); print('(2) exact coefficients checked:', len(PAIRS), 'bad:', b2); assert b2 == []
assert 'SUMMARY: ' in out2 and ' 0 FAIL' in out2 and 'ALL 254 r2 CHECKS PASSED' in out2
print('verify254_r2 summary line:', [l for l in out2.splitlines() if l.startswith('SUMMARY')][0])
assert verify_exact(out2.replace('PASS F2', 'FAIL F2'), pay) != []; print('CTRL (2) failed F2 line FIRED')
assert verify_exact(out2, pay.replace(r'\tfrac1{24}', r'\tfrac1{12}')) != []; print('CTRL (2) wrong coefficient FIRED')

# ---- (3) independent POST
pre = open('chapters/appH-microscopic-proofs.tex', 'rb').read()
assert sha(pre) == '7aaf68cbafba727cf8f28688b60cfb18a9e159e7' and len(pre) == 1415604
ANCHOR = b'\\paragraph{The interface-deformed cone operator (model classification; not closure).}'
assert pre.count(ANCHOR) == 1
i = pre.index(ANCHOR); payb = pay.encode('ascii')
post = pre[:i] + payb + pre[i:]
spl = open(D + 'appH-spliced-r2.tex', 'rb').read()
assert post == spl and len(post) == len(pre) + len(payb)
assert payb.count(b'\r\n') == payb.count(b'\n') and not payb.startswith(b'\xef\xbb\xbf')
print('(3) POST recomputed: sha1 %s %d B (= PRE %d + INS %d)' % (sha(post), len(post), len(pre), len(payb)))
assert (pre[:i] + payb[:-2] + pre[i:]) != spl; print('CTRL (3) truncated payload splice differs FIRED')
for f in ['verify254_r2.py', 'verify254_r2_output.txt', 'make_src_r2.py', 'reflow_src_r2.py', 'payload_src_r2.tex',
          'payload_r2_crlf.tex', 'gen_payload_254_r2.py', 'appH-spliced-r2.tex']:
    b = open(D + f, 'rb').read(); print('%-26s %s %d B' % (f, sha(b), len(b)))
print('QUOTE CHECK r2 PASS')
