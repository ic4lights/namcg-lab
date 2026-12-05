# make_payload_r2.py -- item 166 r2 generator: writes payload_src_r2.tex (RAW string,
# item-144 escape trap), runs payload_kit guards + positive controls + r2 finding guards
# (each with an injected positive control shown to fire), splices into a copy of the live
# appH bytes, writes report. Run from the repo root:
#   python -I proposals/166-a-rank4-local-weyl-products/make_payload_r2.py
# r2 changes vs r1 (review-166 findings 1-3): HS display Q_*->Q (one token, the computed
# object is the chart-side Q quantization of the frozen star product); window opener names
# the linearized model window with its recorded weight (finding 2, option i); exactness for
# the model window / leading order in s/r_* for the coordinate window stated at the norm
# assertion; regime chain t >> (ell r_*)^{1/2} >> ell^2 as ell->0 (finding 3).
import sys, os, hashlib
sys.path.insert(0, os.path.join('.', 'scripts'))
import payload_kit as pk

FOLD = 'proposals/166-a-rank4-local-weyl-products'
ANCHOR = b'\\paragraph{Missing step.}\r\nAn error-controlled identification of the algebraic inclusion generated'

PAYLOAD = r'''\paragraph{Products of the frozen local model at the stationary point.} Fix \(y_*=(\zeta_*,p_*)\) with
\(\zeta_*\neq0\), keep \(x_*\) and the pair \(Y_k\) of the preceding paragraph, and set
\(Q_*(h)=W\bigl(h(x_*+Dx(y_*)(y-y_*))\bigr)\). The linear part of
\(y\mapsto x_*+Dx(y_*)(y-y_*)\) pushes the constant bivector of \((\zeta,p)\) to
\(\Theta_{kl}(x_*)\), so \(Q_*\) represents the frozen Moyal product exactly:
\(Q_*(f)\,Q_*(g)=Q_*(f\star_{\Theta(x_*)}g)\), with no defect at any order. The gap
between this frozen model and the chart products is exact and nonzero on the chart: for
the coordinate symbols
\[
x_k\star x_l=x_kx_l+\tfrac{\mathrm i}{2}\,\Theta_{kl}(x)+S_{kl},\qquad
S=\ell^2\,\mathrm{diag}\bigl(\tfrac12,-\tfrac12,0,0\bigr),
\]
and the symmetric defect \(S_{kl}\) does not enter the commutator
\([X_k,X_l]=\mathrm i\,\Theta_{kl}(X)\): the symmetric content required by
Assumption~\ref{ass:dictionary} is not determined by any commutator estimate. Over the
linearized model window of the preceding paragraph, with its recorded weight, the
frozen-model defect has closed Hilbert--Schmidt norm,
\[
\bigl\|Q(x_0)\,Q(x_0)-Q\bigl(x_0\star_{\Theta(x_*)}x_0\bigr)\bigr\|_{\mathrm{HS}}^2
=\frac{\ell^2s^2t^2}{16\,r_*^2},
\]
with \(s^4t^2/(64\,r_*^2)\) for the pair \((0,2)\), whose defect is the drift of
\(\Theta\); these values are exact for the model window and to leading order in \(s/r_*\)
for the coordinate window, and the defect symbols are independent of \(y_*\). Measured
against the linear part of the coordinate symbol at \(p_*=0\), \(|\zeta_*|=r_*/\ell\),
the relative defect is \(\ell^4/t^2\): at \(t=s\) the recorded regime \(s^2\gg\ell r_*\)
with \(r_*\gg\ell\) forces \(t\gg(\ell r_*)^{1/2}\gg\ell^2\) as \(\ell\to0\), while for
general \((s,t)\) it is a further condition. These are identities and window estimates
on the recorded stationary background and model window: product-level error control
toward the matching requirement of
Assumption~\ref{ass:dictionary}, not an identification of the algebraically generated
set with \(H_D\) or \(U_{\mathrm{ent}}\), and it closes nothing in Problem~A.

'''

def main():
    fires = []
    # ---- backslash-survival guard (item 144) on the RAW source string ----
    for cmd in ('\\paragraph', '\\Theta', '\\ell', '\\star', '\\zeta', '\\frac',
                '\\bigl', '\\mathrm', '\\ref', '\\[', '\\]', '\\neq', '\\tfrac', '\\gg',
                '\\to'):
        assert cmd in PAYLOAD, 'ESCAPE-LOST: ' + cmd
    assert '\\rho' not in PAYLOAD and '\r' not in PAYLOAD.replace('\n', ''), 'ESCAPE-CORRUPT'
    lf = PAYLOAD.replace('\r\n', '\n').replace('\n', '\r\n')
    assert lf.endswith('\r\n\r\n'), 'EOL-TAIL'
    assert '\n' not in lf.replace('\r\n', ''), 'BARE-LF'
    open(os.path.join(FOLD, 'payload_src_r2.tex'), 'wb').write(lf.encode('ascii'))
    payload = lf.encode('ascii')

    # ---- r2 finding guards: predicate + injected positive control shown to fire ----
    def norm(buf):     # wrap-tolerant: source line breaks are layout, not text
        return buf.replace(b'\r\n', b' ')
    def g_disp(buf):   # finding 1: HS display names Q, not Q_*
        n = norm(buf)
        return (b'-Q\\bigl(x_0\\star_{\\Theta(x_*)}x_0\\bigr)' in n and
                b'-Q_*\\bigl(x_0\\star_{\\Theta(x_*)}x_0\\bigr)' not in n)
    R1_DISP = (b'\\bigl\\|Q(x_0)\\,Q(x_0)-Q_*\\bigl(x_0\\star_{\\Theta(x_*)}x_0\\bigr)'
               b'\\bigr\\|_{\\mathrm{HS}}^2')          # the r1 display line (must trip the guard)
    assert g_disp(payload), 'F1-NOT-FIXED'
    assert not g_disp(R1_DISP); fires.append('CTRL-F1-DISP')

    def g_keeps_star(buf):  # Q_* must SURVIVE in the representation sentence (one-token fix only)
        return buf.count(b'Q_*') >= 4
    assert g_keeps_star(payload), 'QSTAR-OVERDELETED'
    assert not g_keeps_star(payload.replace(b'Q_*', b'Q')); fires.append('CTRL-F1-KEEP')

    def g_window(buf):  # finding 2 (option i): model-window opener, old coordinate-window opener gone
        n = norm(buf)
        return (b'Over the linearized model window of the preceding paragraph, with its recorded weight,' in n
                and b'Over the window of the preceding paragraph' not in n)
    R1_WIN = b'commutator estimate. Over the window of the preceding paragraph the frozen-model'
    assert g_window(payload), 'F2-NOT-FIXED'
    assert not g_window(R1_WIN); fires.append('CTRL-F2-WIN')

    def g_exact(buf):  # finding 2: exactness/leading-order scope at the assertion point
        return b'these values are exact for the model window and to leading order in \\(s/r_*\\)' in norm(buf)
    assert g_exact(payload), 'F2-SCOPE-MISSING'
    assert not g_exact(b'drift of \\(\\Theta\\); the defect symbols are independent'); fires.append('CTRL-F2-EXACT')

    def g_regime(buf):  # finding 3: regime chain with the semiclassical reading, old forced claim gone
        n = norm(buf)
        return (b'forces \\(t\\gg(\\ell r_*)^{1/2}\\gg\\ell^2\\) as \\(\\ell\\to0\\)' in n
                and b'forces \\(t\\gg\\ell^2\\),' not in n)
    R1_REG = b'forces \\(t\\gg\\ell^2\\), while for general \\((s,t)\\)'
    assert g_regime(payload), 'F3-NOT-FIXED'
    assert not g_regime(R1_REG); fires.append('CTRL-F3-REG')

    cfg = pk.GuardConfig(
        closer=b'and it closes nothing in Problem~A.\r\n\r\n',
        closer_token=b'closes nothing in Problem~A',
        labels={b'ass:dictionary'})
    pk.check_payload(payload, cfg)
    # ---- join guard on the payload head/tail bytes (own control below) ----
    assert payload.startswith(b'\\paragraph{') and payload.endswith(b'\r\n\r\n')
    def ctrl_join():  # positive control: a payload not ending in blank line must be caught
        bad = payload[:-2]
        return not (bad.endswith(b'\r\n\r\n'))
    assert ctrl_join(), 'CTRL-JOIN DEAD'
    fires.append('CTRL-JOIN')
    print('CTRL fires (r2 finding guards): ' + ', '.join(fires))

    pre = pk.read('chapters/appH-microscopic-proofs.tex',
                  sha1='3a3f17734688035883fa2125921c15015cde1bbb', length=1036996)
    post = pk.splice_before(pre, ANCHOR, payload)
    pk.splice_report(pre, payload, post, ANCHOR)
    ins = os.path.join(FOLD, 'insert-r2.tex')
    open(ins, 'wb').write(payload)
    sp = os.path.join(FOLD, 'appH-spliced-r2.tex')
    open(sp, 'wb').write(post)
    print('GEN PASS payload=%d B sha=%s post=%d B sha=%s' %
          (len(payload), hashlib.sha1(payload).hexdigest()[:10],
           len(post), hashlib.sha1(post).hexdigest()[:10]))

main()
