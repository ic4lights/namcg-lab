# make_payload_r1.py -- item 166 r1 generator: writes payload_src_r1.tex (RAW string,
# item-144 escape trap), runs payload_kit guards + positive controls, splices into a
# copy of the live appH bytes, writes report. Run from the repo root:
#   python -I proposals/166-a-rank4-local-weyl-products/make_payload_r1.py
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
window of the preceding paragraph the frozen-model defect has closed Hilbert--Schmidt
norm,
\[
\bigl\|Q(x_0)\,Q(x_0)-Q_*\bigl(x_0\star_{\Theta(x_*)}x_0\bigr)\bigr\|_{\mathrm{HS}}^2
=\frac{\ell^2s^2t^2}{16\,r_*^2},
\]
with \(s^4t^2/(64\,r_*^2)\) for the pair \((0,2)\), whose defect is the drift of
\(\Theta\); the defect symbols are independent of \(y_*\). Measured against the linear
part of the coordinate symbol at \(p_*=0\), \(|\zeta_*|=r_*/\ell\), the relative defect
is \(\ell^4/t^2\): at \(t=s\) the recorded regime \(s^2\gg\ell r_*\) with \(r_*\gg\ell\)
forces \(t\gg\ell^2\), while for general \((s,t)\) it is a further condition. These are
identities and window estimates on the recorded stationary background and model window:
product-level error control toward the matching requirement of
Assumption~\ref{ass:dictionary}, not an identification of the algebraically generated
set with \(H_D\) or \(U_{\mathrm{ent}}\), and it closes nothing in Problem~A.

'''

def main():
    # ---- backslash-survival guard (item 144) on the RAW source string ----
    for cmd in ('\\paragraph', '\\Theta', '\\ell', '\\star', '\\zeta', '\\frac',
                '\\bigl', '\\mathrm', '\\ref', '\\[', '\\]', '\\neq', '\\tfrac', '\\gg'):
        assert cmd in PAYLOAD, 'ESCAPE-LOST: ' + cmd
    assert '\\rho' not in PAYLOAD and '\r' not in PAYLOAD.replace('\n', ''), 'ESCAPE-CORRUPT'
    lf = PAYLOAD.replace('\r\n', '\n').replace('\n', '\r\n')
    assert lf.endswith(b'' .decode() + '\r\n\r\n') or lf.endswith('\r\n'), 'EOL-TAIL'
    assert '\n' not in lf.replace('\r\n', ''), 'BARE-LF'
    open(os.path.join(FOLD, 'payload_src_r1.tex'), 'wb').write(lf.encode('ascii'))
    payload = lf.encode('ascii')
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
    pre = pk.read('chapters/appH-microscopic-proofs.tex',
                  sha1='3a3f17734688035883fa2125921c15015cde1bbb', length=1036996)
    post = pk.splice_before(pre, ANCHOR, payload)
    pk.splice_report(pre, payload, post, ANCHOR)
    ins = os.path.join(FOLD, 'insert-r1.tex')
    open(ins, 'wb').write(payload)
    sp = os.path.join(FOLD, 'appH-spliced-r1.tex')
    open(sp, 'wb').write(post)
    print('GEN PASS payload=%d B sha=%s post=%d B sha=%s' %
          (len(payload), hashlib.sha1(payload).hexdigest()[:10],
           len(post), hashlib.sha1(post).hexdigest()[:10]))

main()
