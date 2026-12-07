p = 'make182.py'
L = open(p, encoding='utf-8').read().split('\n')
L[109] = '       rb"multiplication by \(-\ell(\zeta_1-\zeta_1\')\)",'
L[110] = '       rb"\(\mathrm d^2\zeta\'=|\zeta-\zeta\'|^2\,\mathrm d^2\mathsf q\)",'
L[111] = '       rb"\bigl(\mathcal Y(\psi\otimes h)\bigr)(\zeta,\zeta\')=\frac{\psi(\zeta-\zeta\')\,h(\mathsf q)}{|\zeta-\zeta\'|}",'
open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(L))
