"""Package 308 r3: derive payload_src_appH_r3.tex from the r2 source by the single review-r2 n1 locator change
(anchor must occur exactly once).  Run from the repository root."""
import os, hashlib
D = 'proposals/308-a-slice-relative-bound'
src = open(os.path.join(D, 'payload_src_appH_r2.tex'), 'rb').read()
OLD = rb'a kernel of positive type~\cite[Chapter~VI, Theorem~21]{Widder1941}, a continuous'
NEW = rb'a kernel of positive type~\cite[Chapter~VI, Theorem~21 and the closing remark of \S21]{Widder1941}, a continuous'
assert src.count(OLD) == 1, src.count(OLD)
out = src.replace(OLD, NEW, 1)
assert b'\r' not in out and len(out) - len(src) == len(NEW) - len(OLD)
open(os.path.join(D, 'payload_src_appH_r3.tex'), 'wb').write(out)
print('n1 applied (anchor count 1); delta %d B' % (len(out) - len(src)))
print('payload_src_appH_r3.tex sha1 %s %d B' % (hashlib.sha1(out).hexdigest(), len(out)))
