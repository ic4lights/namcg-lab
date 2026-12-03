# census_162.py -- recorded-content absence census backing the non-consumption claim.
# Run: python -I proposals/162-a-problem-n-sigma-translation-consumption/census_162.py
import hashlib
b = open(r'chapters/appH-microscopic-proofs.tex', 'rb').read()
print('sha1', hashlib.sha1(b).hexdigest(), len(b))


def span(a, c):
    i = b.index(a)
    j = b.index(c, i)
    return b[i:j]


A = span(b'\\section{Problem A', b'\\section{Problem B')
N = span(b'\\section{Problem N', b'\\section{What this appendix does not do}')
print('Problem A section bytes', len(A), 'Problem N section bytes', len(N))
probes_A = [rb'G_{\mathrm{eff}}', rb'\LUV', rb'\LambdaUV', rb'\mathrm i\sigma',
            rb'Ostrogradsky', rb'eq:stelle', rb'eq:W4', rb'ass:EFT-a2',
            rb'\sigma\b', rb'defect', rb'ghost']
for p in probes_A:
    print('A-section %-22r count %d' % (p, A.count(p)))
probes_N = [rb'\mathrm i\sigma', rb'flat-reduced', rb'recorded convention',
            rb'U_{\alpha,n}', rb'sec:status-A', rb'\bdefect\b', rb'defect',
            rb'\bflip\b', rb'Ostrogradsky', rb'\bW_c\b', rb'W_c', rb'\bS_U\b',
            rb'G_{n,j', rb'\bostrog']
for p in probes_N:
    print('N-section %-22r count %d' % (p, N.count(p)))
# rank-4 chart paragraphs range (L146-645 region): sigma usage and alpha usage context
r4 = span(b'\\paragraph{A noncentral rank-\\(4\\) stationary point', b'\\paragraph{Missing step.}')
for p in [rb'G_{\mathrm{eff}}', rb'\LUV', rb'Ostrogradsky', rb'eq:stelle',
          rb'\alpha', rb'\sigma']:
    print('rank4-range %-22r count %d' % (p, r4.count(p)))
# whole-file anchors
for p in [rb'\paragraph{Missing step.}', rb'\paragraph{Induced Weyl term',
          rb'close nothing in Problem~N.', rb'do not close Problem~A.',
          rb'Problems~F and~N remain open.']:
    print('file %-36r count %d' % (p, b.count(p)))
