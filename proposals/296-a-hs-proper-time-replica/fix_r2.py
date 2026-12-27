# Applies gatekeeper Fixes A-D (review-r1.md) verbatim to the r1 LF payload source -> payload_src_appH_r2.tex
src = open('payload_src_appH_r1.tex', 'rb').read()
A_old = rb"That operator acts at fixed \(x^2\), so within each sheet of the cover, and the change of the cut is a change of the operator at the fixed Jordan cut \(1_R(J)\), inside the cover construction of Section~\ref{sec:status-B}."
A_new = A_old + b"\n" + rb"This is an identity of restricted states; the regularised replica data along \(\hat P_\epsilon\) are taken to be the cover integrals of this operator with the same proper-time limits, and under the input of item~(vi) of the preceding paragraph, that the first-order change with the cut is the pairing of its derivative with a kernel, they change at first order as those of \(P_\omega\) when \(T=\dot P_\omega\)."
B_old = rb"The slow-variation input of item (vi) is thereby replaced by this assumption on the kernel of the Jordan cut alone, which does not involve \(\omega\)."
B_new = rb"This assumption on the kernel of the Jordan cut alone, which does not involve \(\omega\), takes the place of the slow-variation input of item~(vi) of the preceding paragraph; it does not require the half-space kernel to vary slowly on the scale \(\lvert b\rvert\), and \(\omega\) then enters at first order in \(\lvert b\rvert\), through the odd part of that kernel, and not at the relative order \(\lvert b\rvert^2\) found there under slow variation."
C_old = rb"with \(H\) the mean curvature of \(\partial R\) for the outward normal,"
C_new = rb"with \(H\) the trace of the second fundamental form of \(\partial R\) in \(\Pi\) for the outward normal,"
D_old = rb"with \(\Delta_\Pi\) the Laplacian of \(\Pi\)."
D_new = rb"with \(\Delta_\Pi\) the nonnegative Laplacian of \(\Pi\)."
for name, o, n in (('A', A_old, A_new), ('B', B_old, B_new), ('C', C_old, C_new), ('D', D_old, D_new)):
    assert src.count(o) == 1, (name, src.count(o))
    src = src.replace(o, n, 1)
    print('Fix %s applied (anchor count 1)' % name)
open('payload_src_appH_r2.tex', 'wb').write(src)
print('wrote payload_src_appH_r2.tex %d B' % len(src))
