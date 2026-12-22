#!/usr/bin/env python3
"""Item 255 quote check, round 2 (payload_r2_crlf.tex; claims repinned to the F1-F5 wording): every quantitative statement of the payload is backed by a PASS/CTRL line of the pinned
verify outputs, and every numeric token of the payload is one of the parameters actually used. Controls inject a
wrong number, a missing PASS line and a FAIL line, and each must make the check fail.

    python proposals/255-b-w-relative-twist-response/check_quoted_255_r2.py
"""
import re
import sys

DIR = 'proposals/255-b-w-relative-twist-response/'
OUT = {k: open(DIR + 'verify255_%s_output.txt' % k, encoding='utf-8').read() for k in ('A', 'B1', 'B2', 'C', 'E')}
SRC = open(DIR + 'verify255.py', encoding='utf-8').read()
PAY = open(DIR + 'payload_r2_crlf.tex', 'rb').read().decode('ascii')
PAYN = ' '.join(PAY.split())

# (payload phrase, output part, regex that must match in that output) -- the claim and its backing line(s)
CLAIMS = [
    (r'gives exactly \(-vt(1+t)^{-1-\alpha}\)', 'A', r'PASS A1 alpha=0\.00 tip potential'),
    (r'a constant \(-v\) for \(\alpha=0\)', 'A', r'CTRL A1 teeth: alpha=0 .* FIRED'),
    (r'decay as \(t^{-\alpha}\) for \(\alpha>0\)', 'A', r'PASS A1 alpha=0\.75 decays as t\^-alpha'),
    (r'this matrix with \(\alpha=a=s/n\) minus \(a/2\) at the tip site', 'A', r'PASS A3 n=4 s=3 block \(0,s\) l=0 = Laguerre'),
    (r'\(4\lambda^a/\Gamma(1+a)\) to leading order', 'A', r'PASS A4 a=0\.500 .*-> -4'),
    (r'\(\rho_V(\lambda)=O(\lambda^2)\)', 'A', r'PASS A2 alpha=0 adjoint perturbation: response = -2 t/\(1\+t\)\^3'),
    (r'with up to \(2\times10^5\) sites', 'B1', r'\(M=200000\)'),
    (r'for \(n=2,3,4\) with \(g=(x+1)e^{-x/8}\)', 'B1', r'PASS B n=4 \(2,3\) l=-1 \|L\|=0\.750 gB'),
    (r'for \(n=3\) with \(g\) of finite support', 'B2', r'PASS B n=3 \(1,2\) l=-1 \|L\|=0\.667 gA'),
    (r'decays as \(t^{-\lvert L\rvert}\) between \(t=3\times10^3\) and \(3\times10^4\)', 'B1', r'R\(3e4\)/R\(3e3\) = 10\^-\|L\|'),
    (r'\(g=(x+1)^{-3/2}\)', 'B2', r'PASS B n=3 \(1,2\) l=-1 \|L\|=0\.667 gD'),
    (r'a bump at \(x=20\)', 'B2', r'PASS B n=3 \(0,1\) l=0 \|L\|=0\.333 gC'),
    (r'for \(g=(x+1)e^{-x/8}\) the diagonal blocks decay as \(t^{-2}\)', 'B2', r'PASS B2 diagonal block n=3 \(2,2\) l=0 gB: decays as t\^-2'),
    (r'doubled from \(1500\)', 'C', r'PASS C2 n=3 \(1,2\) gB: \|l\|<=40 response independent of the sites kept \(1500 vs 3000\)'),
    (r'Summed over \(\lvert\ell\rvert\le40\) at \(t\le320\), the response to \(g=(x+1)e^{-x/8}\)', 'C', r'PASS C2 n=2 \(0,1\) gB'),
    (r'For \(g\) of finite support the block with \(r=s=0\)', 'C', r'PASS C1 gA n=1 block'),
    (r'has no first-order response at any \(t\)', 'C', r'PASS C1 gA n=1 block'),
    (r'for \(g=(x+1)e^{-x/8}\) it vanishes within these checks', 'C', r'PASS C1 gB n=1 block'),
    (r'the change of each chain is the chain itself', 'C', r'PASS C5 n=3 \(1,2\) pull-back of the rescaling'),
    (r'A common shift \(g=1\) leaves \(L\) unchanged, and for \(n=2,3\) its responses decay', 'B2', r'PASS B2 common shift \(pull-back of g=1\) n=2 \(0,1\) l=0'),
    (r'and for \(n=2,3\) its responses decay', 'B2', r'PASS B2 common shift \(pull-back of g=1\) n=3 \(1,2\) l=-1'),
    (r'applied to the classes \(s\) alone changes \(L\) and leaves a constant', 'B2', r'CTRL B2 teeth: right-only shift n=3 \(0,2\) l=0 keeps a constant'),
    (r'\delta A_G(\Sigma)=-\frac2{\theta_2}\int_\Sigma\iota^*\delta\omega', 'E', r'PASS E1 generic first-order deformation: .*dens1 = -2\*w34/theta2'),
    (r'\(\delta\rho\) is proportional to', 'E', r'PASS E2 first-order density'),
    (r'has \(\delta\rho=0\), \(\delta\omega_{34}|_\Sigma=k\) and \(\int_\Sigma k\,\mathrm d^2x=0\)', 'E', r'PASS E3 example: flux of delta omega through Sigma = 0'),
    (r'carries the flux \(\delta\omega_{34}\) per unit coordinate area', 'E', r'CTRL E-T1 teeth: constant relative rescaling carries flux'),
    (r'decays as \(1/R\) carries a finite flux', 'E', r'CTRL E-T2 teeth: .*flux 2 pi'),
    (r'\(\int\delta\rho\,\mathrm d^4x\) also vanishes', 'E', r'PASS E5 generic Schwartz varpi'),
]
# parameters of the payload's numeric tokens, as used in verify255.py
PARAMS = {'2\\times10^5': r'M = 200000', '3\\times10^3': r'ts = np\.array\(\[3e2, 3e3, 3e4\]\)',
          '3\\times10^4': r'ts = np\.array\(\[3e2, 3e3, 3e4\]\)', '1500': r'block_all\(n, r, s, gB, 1500, ls\)',
          '320': r'ts = np\.array\(\[5\., 20\., 80\., 320\.\]\)', '40': r'Lc = 40',
          '20': r'gC = lambda x: 3\.0 \* np\.exp\(-\(\(x - 20\.0\)'}


def run(pay, out):
    bad = []
    payn = ' '.join(pay.split())
    for k, o in out.items():
        if re.search(r'^FAIL', o, re.M): bad.append('FAIL line in output ' + k)
        if not re.search(r'^ALL 255 PART %s CHECKS PASSED' % k, o, re.M): bad.append('no ALL-PASSED line in ' + k)
    for phrase, part, rx in CLAIMS:
        if ' '.join(phrase.split()) not in payn: bad.append('phrase not in payload: ' + phrase)
        if not re.search(rx, out[part]): bad.append('no backing line for: ' + phrase)
    for tok, rx in PARAMS.items():
        if tok not in pay: bad.append('numeric token absent from payload: ' + tok)
        if not re.search(rx, SRC): bad.append('parameter not in verify255.py: ' + tok)
    sci = re.findall(r'\d+\\times10\^\d+', pay)
    rest = re.sub(r'\d+\\times10\^\d+|\\tfrac\d\d|\\tfrac\d\{\d+\}', '', pay)
    toks = set(sci + re.findall(r'(?<![\d^{_])\d{2,}(?![\d}])', rest))
    extra = toks - set(PARAMS)
    if extra: bad.append('unpinned numeric tokens: %s' % sorted(extra))
    return bad


bad = run(PAY, OUT)
print('claims checked: %d, numeric tokens pinned: %d' % (len(CLAIMS), len(PARAMS)))
for b in bad: print('MISMATCH', b)
ok = not bad
c1 = run(PAY.replace('2\\times10^5', '4\\times10^5'), OUT)
print('CTRL wrong-number', 'FIRED' if c1 else 'DEAD')
o2 = dict(OUT); o2['C'] = o2['C'].replace('PASS C1 gB n=1 block', 'PASS C1 gX n=1 block')
c2 = run(PAY, o2)
print('CTRL missing-PASS-line', 'FIRED' if c2 else 'DEAD')
o3 = dict(OUT); o3['E'] = o3['E'] + '\nFAIL injected\n'
c3 = run(PAY, o3)
print('CTRL FAIL-line', 'FIRED' if c3 else 'DEAD')
c4 = run(PAY + ' at \\(t\\le640\\)', OUT)
print('CTRL unpinned-token', 'FIRED' if c4 else 'DEAD')
ok = ok and all((c1, c2, c3, c4))
print('QUOTE CHECK', 'PASS' if ok else 'FAIL')
sys.exit(0 if ok else 1)
