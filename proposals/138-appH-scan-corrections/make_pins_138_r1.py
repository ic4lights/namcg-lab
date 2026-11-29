# Writes the nine OLD/NEW pin files of item 138 r1 (raw bytes, no trailing newline).
import os
D = os.path.dirname(os.path.abspath(__file__))
PAIRS = [
 # s1  item 1 (MAJOR#5): orbit-complement count for SU(4)
 (r"\(\mathrm{U}(1)\) it is \(4\), \(10\), \(15\) respectively.",
  r"\(\mathrm{U}(1)\) it is \(1\), \(10\), \(15\) respectively."),
 # s2  item 2 (FLAG, sec:status-F): stale "not evaluated"
 (r"are not evaluated, so \(\mathcal W_C\)",
  r"are not used here (they are recorded as pointwise identities, with the continuation not fixed, in Section~\ref{sec:status-D}), so \(\mathcal W_C\)"),
 # s3  item 3a (item 134 (iv) closing sentence)
 (r"On backgrounds of full holonomy the six \(\mathcal S_{cd}\) are generated",
  r"On backgrounds whose infinitesimal holonomy algebra is \(\mathfrak{so}(3,1)\) at every point the six \(\mathcal S_{cd}\) are generated"),
 # s4  item 3b (item 134 Bearing paragraph)
 (r"On a supplied background of full holonomy the configuration",
  r"On a supplied background whose infinitesimal holonomy algebra is \(\mathfrak{so}(3,1)\) at every point the configuration"),
 # s5  item 4 (item 136 doublet sum)
 (r"the sum \(\nu_++\nu_-\) has no term of first order in \(n-1\) for any scale of the coupling",
  r"the sum \(\nu_++\nu_-\) differs from \(2\nu_\ell\) only at second order in \(n-1\) for any scale of the coupling"),
 # s6  item 5a: P_2 along the plane-rotation curve (normalization and dummy index)
 (r"\(P_{2}=\sum_{j}\lambda_{j}^{2}-2(\lambda_{i}-\lambda_{j})^{2}\sin^{2}\theta\cos^{2}\theta\)",
  r"\(P_{2}=\tau^{-2}\bigl(\sum_{k}\lambda_{k}^{2}-2(\lambda_{i}-\lambda_{j})^{2}\sin^{2}\theta\cos^{2}\theta\bigr)\)"),
 # s7  item 5b: trace hyperplane of the normalized diagonal
 (r"trace hyperplane \(\sum_{i}d_{i}=\tau\)",
  r"trace hyperplane \(\sum_{i}d_{i}=1\)"),
 # s8  item 5c: Jacobian of (d_1,d_2)
 (r"is \((\lambda_{2}-\lambda_{1})(\lambda_{3}-(\lambda_{1}+\lambda_{2})/2)\) at both angles",
  r"is \(\tau^{-2}(\lambda_{2}-\lambda_{1})(\lambda_{3}-(\lambda_{1}+\lambda_{2})/2)\) at both angles"),
 # s9  item 5d: first diagonal entry as a linear form
 (r"\(G_{11}/\tau=\sum_{j}\lambda_{j}\lvert u_{1j}\rvert^{2}\)",
  r"\(G_{11}/\tau=\sum_{j}(\lambda_{j}/\tau)\lvert u_{1j}\rvert^{2}\)"),
]
if __name__ == '__main__':
    for k,(o,n) in enumerate(PAIRS,1):
        for tag,s in (('old',o),('new',n)):
            b = s.encode('ascii')
            with open(os.path.join(D,f's{k}-{tag}.txt'),'wb') as f: f.write(b)
    print('wrote', len(PAIRS), 'pairs')
