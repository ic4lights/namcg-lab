"""Package 308 r2: derive payload_src_appH_r2.tex from the r1 source by applying review-r1 snippets C1-C4
verbatim (each anchor must occur exactly once), and write widder.bib.  Run from the repository root."""
import os
D = 'proposals/308-a-slice-relative-bound'
src = open(os.path.join(D, 'payload_src_appH_r1.tex'), 'rb').read()
SNIPS = [
 ('C1', rb'With \(c\) taken as a finite local constant and absorbed with \(m^2\) into a constant \(\mu^2\ge0\), the two-point function',
        rb'Since \(\varphi(s)\) grows without bound as \(s\) tends to zero for every \(m\), this multiplier is nonnegative only for the infinite coincident value of the unregularised covariance.' + b'\n' +
        rb'With \(c\) instead taken as a finite local constant, under which the multiplier is negative at small \(\lvert p\rvert\), and absorbed with \(m^2\) into a constant \(\mu^2\ge0\), the two-point function'),
 ('C2', rb"By Bernstein's theorem on exponentially convex functions~\cite{Bernstein1929}, a continuous",
        rb'By the representation theorem for continuous functions \(w\) on an interval with \(w(s+t)\) a kernel of positive type~\cite[Chapter~VI, Theorem~21]{Widder1941}, a continuous'),
 ('C3', rb'this ratio increases with the distance and its largest value increases with \(N\) for the orders computed.',
        rb'for the orders computed this ratio increases with the distance and its largest value increases with \(N\).'),
 ('C4', rb'take two real scalar components \(u\) and \(v\) there, both with',
        rb'take two real scalar components \(u\) and \(v\) there, outside the connection sector, both with'),
]
for name, old, new in SNIPS:
    n = src.count(old)
    assert n == 1, (name, n)
    src = src.replace(old, new, 1)
    print('%s applied (anchor count 1)' % name)
assert b'\r' not in src
open(os.path.join(D, 'payload_src_appH_r2.tex'), 'wb').write(src)
bib = (b'@book{Widder1941,\n'
       b'  author    = {Widder, David Vernon},\n'
       b'  title     = {The {L}aplace Transform},\n'
       b'  publisher = {Princeton University Press},\n'
       b'  address   = {Princeton},\n'
       b'  year      = {1941}\n'
       b'}\n')
open(os.path.join(D, 'widder.bib'), 'wb').write(bib)
import hashlib
print('payload_src_appH_r2.tex sha1 %s %d B' % (hashlib.sha1(src).hexdigest(), len(src)))
print('widder.bib sha1 %s %d B' % (hashlib.sha1(bib).hexdigest(), len(bib)))
