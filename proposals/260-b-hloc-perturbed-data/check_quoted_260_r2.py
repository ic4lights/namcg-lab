"""Item 260 quote-check: every number quoted in proposal-r2.md (round 2) is found verbatim in a saved output, and the kink
predictions are recomputed from closed forms. Controls: CTRL1 (absent token must be reported), CTRL2 (a wrong
closed form must mismatch), CTRL3 (the payload carries no decimal number).
Run (from the proposal folder): python check_quoted_260_r2.py
"""
import math, re
ok = True
QUOTES = [  # (token, file)
    ('-0.125000000', 'verify_260_moments.out'), ('-0.222222222', 'verify_260_moments.out'),
    ('+0.105681818', 'verify_260_moments.out'), ('-1.95e-13', 'verify_260_moments.out'),
    ('-0.062500', 'verify_260_moments.out'), ('+0.062500', 'verify_260_moments.out'),
    ('CTRL-Q FIRED', 'verify_260_moments.out'), ('ALL PASS', 'verify_260_moments.out'),
    ('[0.1629 0.1638 0.1642 0.164  0.1632]', 'fem_summary_260.out'),
    ('[-0.0158 -0.016  -0.0161 -0.0161 -0.016 ]', 'fem_summary_260.out'),
    ('[0.0013 0.0007 0.0004 0.0002 0.0001]', 'fem_summary_260.out'),
    ('[1.974 1.599 1.374 1.105 0.941]', 'fem_summary_260.out'),
    ('[1.0011 1.0017 1.0023 1.0033 1.0044]', 'fem_summary_260.out'),
    ('[-0.1962 -0.1979 -0.1984 -0.1981 -0.1972]', 'fem_summary_260.out'),
    ('[-0.0833 -0.0902 -0.0938 -0.0976 -0.0995]', 'fem_summary_260.out'),
    ('[-0.0944 -0.0985 -0.1006 -0.1027 -0.1037]', 'fem_summary_260.out'),
    ('[-0.0964 -0.0983 -0.0989 -0.0988 -0.0979]', 'fem_summary_260.out'),
    ('[-0.1014 -0.1023 -0.1024 -0.1015 -0.1002]', 'fem_summary_260.out'),
    ('-0.1187', 'fem_summary_260.out'), ('-0.1115', 'fem_summary_260.out'),
    ('pred -0.2155', 'fem_summary_260.out'), ('pred -0.1197', 'fem_summary_260.out'),
    ('ALL PASS', 'fem_summary_260.out'), ('[0.1648 0.1655 0.1656 0.1651 0.1641]', 'fem_summary_260.out'),
    ('-4.05e-13', 'verify_260_moments_offdefault.out'), ('ALL PASS', 'verify_260_moments_offdefault.out'),
    ('[-0.3253 -0.3371 -0.3434 -0.3501 -0.3536]', 'fem_sphere_260_base.out'),
    ('Output written: 611 pages', 'cert_260_r2_output.txt'), ('CERT PASS', 'cert_260_r2_output.txt'),
    ('Overfull hbox: total 0, > 2.0pt 0, max 0.000pt', 'cert_260_r2_output.txt'),
    ('undefined citations: 0, undefined references: 0, multiply defined: 0', 'cert_260_r2_output.txt'),
    ('4da99e2b7bcf311439c8d0853b28e1a3f3f15f12 chapters/appH-microscopic-proofs.tex (1478911 B)', 'cert_260_r2_output.txt'),
    ('INS   sha1 9f35d138f1047579a7e900541e88ce900fbbd4a7  8271 B  CRLF=93', 'gen_output_r2.txt'),
    ('POST  sha1 4da99e2b7bcf311439c8d0853b28e1a3f3f15f12  1478911 B', 'gen_output_r2.txt'),
    ('labels verified: ass:EE ass:emergent-op ass:lorentzian ass:dictionary', 'gen_output_r2.txt'),
    ('POST (independent slice) sha1 4da99e2b7bcf311439c8d0853b28e1a3f3f15f12 1478911 == spliced file: True', 'post_recompute_r2.txt'),
    ('INS sha1 9f35d138f1047579a7e900541e88ce900fbbd4a7 8271 B CRLF 93 bareLF 0 bareCR 0 nonascii 0 BOM False backslashes 391', 'post_recompute_r2.txt'),
    ('snippet D  verbatim (whitespace-normalised) count 1', 'make_src_r2.out'),
    ('reflow of edited runs: whitespace-only change verified', 'make_src_r2.out'),
]
for tok, f in QUOTES:
    found = tok in open(f, encoding='utf-8', errors='replace').read()
    print(('OK   ' if found else 'MISS ') + f'{tok!r} in {f}')
    ok = ok and found
# CTRL1
ctrl = '[0.1629 0.1638 0.1642 0.1640 0.1632]' in open('fem_summary_260.out').read()
print('CTRL1 FIRED (absent token reported)' if not ctrl else 'CTRL1 DEAD'); ok = ok and not ctrl
# closed-form predictions at n = 2 (item-259 functional; m_0 = -1/8, m_1 = -1/(6 sqrt pi), m_{-1} = -1/(2 sqrt pi))
m0, m1, mm1 = -1/8, -1/(6*math.sqrt(math.pi)), -1/(2*math.sqrt(math.pi))
preds = {'w': -mm1*0.3/(math.pi*m0), 'f': (2*m1 - mm1)*0.5/(math.pi*m0), 'b': -2*m1*0.25/(math.pi*m0),
         'w04': -mm1*0.12/(math.pi*m0)}
quoted = {'w': -0.2155, 'f': -0.1197, 'b': -0.1197, 'w04': -0.0862}
for k in preds:
    good = abs(preds[k] - quoted[k]) < 6e-5
    print(('OK   ' if good else 'BAD  ') + f'pred {k}: closed form {preds[k]:+.5f} quoted {quoted[k]:+.4f}')
    ok = ok and good
bad = -2*m1*0.5/(math.pi*m0)   # CTRL2: k_nunu = b instead of b/2
print('CTRL2 FIRED (wrong closed form mismatches)' if abs(bad - quoted['b']) > 1e-3 else 'CTRL2 DEAD')
ok = ok and abs(bad - quoted['b']) > 1e-3
pay = open('payload_r2_crlf.tex', 'rb').read()
nums = re.findall(rb'(?<![A-Za-z_\\{])\d+\.\d+', pay)
print('CTRL3 payload decimals:', nums, '(expected none)'); ok = ok and not nums
print('QUOTE-CHECK ALL OK' if ok else 'QUOTE-CHECK FAIL')
