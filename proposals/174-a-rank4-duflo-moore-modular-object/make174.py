# -*- coding: utf-8 -*-
"""Item 174 r1 payload generator.
Pins PRE (appH with items 170-173 integrated, uncommitted) and the bib, pins payload_src_r1.tex, runs the
payload_kit guards and their positive controls, a backslash-survival guard with its own controls, required-token,
forbidden-token and notation-collision checks against sec:status-A of PRE (including the item-170..173 symbols),
each with a positive control, the bib-entry guards, and the canonical splice directly before the Problem A
Missing-step paragraph (two-line anchor, directly after the item-173 closer).
Writes payload-r1.bin, appH-spliced-r1.tex and bib-spliced-r1.bib.  Run from the repo root:
    python proposals/174-a-rank4-duflo-moore-modular-object/make174.py
All byte literals containing backslashes are raw (rb'...')."""
import sys, os, re, hashlib
sys.path.insert(0, 'scripts')
import payload_kit as pk

D = 'proposals/174-a-rank4-duflo-moore-modular-object'
PRE_SHA1, PRE_LEN = 'c5f79e808752add37ca0835057272d95c3ca357d', 1080031
BIB_SHA1, BIB_LEN = 'b46df27cd4d8eaa5da7b9d6d3f5f969746e58571', 40942
SRC_SHA1, SRC_LEN = None, None          # filled below from SRC_PIN
SRC_PIN = open(os.path.join(D, 'SRC_PIN_r1.txt')).read().split()
SRC_SHA1, SRC_LEN = SRC_PIN[0], int(SRC_PIN[1])
ANCHOR = (rb'\paragraph{Missing step.}' + b'\r\n' +
          rb'An error-controlled identification of the algebraic inclusion generated')
PREV_TAIL = (rb'identify the algebraically generated set with \(H_D\) or \(U_{\mathrm{ent}}\), and it closes nothing in Problem~A.'
             + b'\r\n\r\n' + ANCHOR)

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)
print('PRE pin OK: sha1 %s %d B' % (PRE_SHA1, PRE_LEN))
bib = pk.read('bib/namcg.bib', sha1=BIB_SHA1, length=BIB_LEN)
print('BIB pin OK: sha1 %s %d B' % (BIB_SHA1, BIB_LEN))
assert pre.count(ANCHOR) == 1, 'anchor not unique'
assert pre.count(ANCHOR.split(b'\r\n')[0]) > 1
assert pre.count(PREV_TAIL) == 1, 'anchor not directly after the item-173 paragraph'
assert pre.count(rb'\paragraph{Transcription of the Moyal terms into the fields \(D_k\) at every order on the rank-\(4\) chart.}') == 1
print('two-line anchor unique (single-line form has %d hits); directly preceded by the item-173 closer: OK'
      % pre.count(ANCHOR.split(b'\r\n')[0]))
src = open(os.path.join(D, 'payload_src_r1.tex'), 'rb').read()
assert hashlib.sha1(src).hexdigest() == SRC_SHA1 and len(src) == SRC_LEN, 'source pin'
print('payload_src_r1.tex pin OK: sha1 %s %d B' % (SRC_SHA1, SRC_LEN))
payload = pk.to_crlf_payload(src)

# bibliography entry
entry = open(os.path.join(D, 'bib174.bib'), 'rb').read().replace(b'\r\n', b'\n').replace(b'\n', b'\r\n')
keys_pre = set(re.findall(rb'@\w+\{([^,]+),', bib))
pk.check_bib_entry(entry, keys_pre)
bib_post = pk.append_bib(bib, entry)
print('BIB PRE %d B -> POST %d B (sha1 %s)' % (len(bib), len(bib_post), hashlib.sha1(bib_post).hexdigest()))

FORBIDDEN = [
    ('forbid-kappa', rb'\\kappa'),
    ('forbid-old-closer', rb'remains OPEN'),
    ('forbid-identifies', rb'(?<!not )identif(y|ies) [^.]{0,60}with \\\(H_D'),
    ('forbid-is-HD', rb'is the (diamond )?modular Hamiltonian \\\(H_D'),
    ('forbid-derives-dict', rb'derives? the dictionary'),
    ('forbid-solved', rb'\b(solves|closes) Problem'),
    ('forbid-bare-J', rb'\\\(J\\\)|\\\(J\\Delta|JX_0J'),
    ('forbid-Xi', rb'\\Xi'),
    ('forbid-beta', rb'\\beta'),
    ('forbid-lambda', rb'\\lambda'),
]
cfg = pk.GuardConfig(
    closer=b'and it closes nothing in Problem~A.\r\n\r\n',
    closer_token=b'closes nothing in Problem~A',
    cite_keys={b'DufloMoore1976'},
    extra_forbidden=FORBIDDEN,
)
pk.check_payload(payload, cfg)
for name, inj in (('forbid-kappa', rb' \(\kappa\) '), ('forbid-old-closer', b' Problem~A remains OPEN. '),
                  ('forbid-identifies', rb' which identifies the flow with \(H_D\) '),
                  ('forbid-is-HD', rb' is the modular Hamiltonian \(H_D\) '),
                  ('forbid-derives-dict', b' this derives the dictionary '), ('forbid-solved', b' this closes Problem A '),
                  ('forbid-bare-J', rb' \(J\) '), ('forbid-Xi', rb' \(\Xi\) '), ('forbid-beta', rb' \(\beta\) '),
                  ('forbid-lambda', rb' \(\lambda\) ')):
    assert name in pk.guards(pk._inject(payload, inj), cfg), name + ' control did not fire'
    print('CTRL-FIRED %s (%s injected)' % (name, inj.decode().strip()))
assert 'forbid-identifies' not in pk.guards(pk._inject(payload, rb' does not identify the flow with \(H_D\) '), cfg)
print('negative control: "does not identify ... with H_D" leaves forbid-identifies silent')

# backslash survival
diff = pk.escape_survival(src, payload)
print('escape-survival: ' + ('CLEAN' if not diff else repr(diff)))
assert not diff
for tok in (rb'\varphi', rb'\bar', rb'\frac', rb'\varrho', rb'\varsigma', rb'\Delta', rb'\mathcal', rb'\times', rb'\theta'):
    assert tok in payload, tok
for a_, b_ in ((rb'\varphi', b'\x0barphi'), (rb'\bar', b'\x08ar'), (rb'\frac', b'\x0crac'), (rb'\theta', b'\theta'.replace(b'\\t', b'\t')),
               (rb'\varrho', b'\x0barrho')):
    bad = payload.replace(a_, b_, 1)
    assert pk.escape_survival(src, bad), 'escape-survival control did not fire for ' + a_.decode()
    print('CTRL-FIRED escape-survival (%s -> control byte)' % a_.decode())

REQ = (rb'\bigl(\pi(b,a)\psi\bigr)(\zeta)=|a|\,e^{\mathrm i\operatorname{Re}(\bar b\zeta)}\,\psi(a\zeta)',
       rb'\(\Delta_G(b,a)=|a|^{-2}\)',
       rb'\mathcal C=\frac{2\pi}{|\zeta|}=2\pi\ell\,\bigl(X_2^2+X_3^2\bigr)^{-1/2}',
       rb'\(\pi(g)\,\mathcal C\,\pi(g)^*=\Delta_G(g)^{1/2}\,\mathcal C\)',
       rb'\(\varphi_{\mathrm P}(T)=\operatorname{Tr}(\mathcal C^{-1}T\,\mathcal C^{-1})\)',
       rb'\(\operatorname{Pf}\hat\Theta=\ell^2(X_2^2+X_3^2)\)',
       rb'h_{\mathrm P}=\frac{\operatorname{Pf}\hat\Theta}{4\pi^2\ell^4}',
       rb'\varphi_{\mathrm P}\bigl(Q_{\alpha,n}(f)\bigr)=\frac{1}{(2\pi\ell)^4}\int_\Omega f\,\mathrm d^4x',
       rb'\(h_{\mathrm P}^{\mathrm it}=(2\pi)^{-2\mathrm it}\,U_{2t,0}\)',
       rb'\sigma^{\mathrm P}_t(X_0)=X_0+2\ell t',
       rb'\sigma^{\mathrm P}_t\bigl(\pi(g)\bigr)=\Delta_G(g)^{\mathrm it}\,\pi(g)',
       rb'\sigma^{\mathrm P}_t\bigl(Q_{\alpha,n}(f)\bigr)=Q_{\alpha+2t,n}\bigl(f(\cdot+2\ell t\,e_0)\bigr)',
       rb'\(\{x_k,\ln\operatorname{Pf}\Theta\}=2\ell\,\delta_{k0}\)',
       rb'\(\partial_l\Theta_{kl}=\ell\operatorname{tr}\operatorname{ad}E_k\)',
       rb'\(\int_\Omega\{f,g\}\,\mathrm d^4x=-2\ell\int_\Omega g\,\partial_0f\,\mathrm d^4x\)',
       rb'\sigma^{\mathrm P}_t\bigl(Q_{\alpha,n}(x_0^3)\bigr)-Q_{\alpha,n}\bigl((x_0+2\ell t)^3\bigr)=-\ell^3t',
       rb'\([X_0,\ln h_{\mathrm P}]=2\mathrm i\ell\)',
       rb'e^{2\pi\mathrm itX_0/\ell}\,e^{-\mathrm iaX_2/\ell}\,e^{-2\pi\mathrm itX_0/\ell}=e^{-\mathrm i\,e^{-2\pi t}aX_2/\ell}',
       rb'\(\Delta_{\mathcal L}^{\mathrm it}=e^{2\pi\mathrm itX_0/\ell}\)',
       rb'\(e^{-\mathrm iaX_2/\ell}\mathcal L\subset\mathcal L\) for \(a\ge0\)',
       rb'\(-\ln\Delta_{\mathcal L}=-2\pi X_0/\ell\)',
       b'they do not second-quantize the standard pair',
       b'they give no error control')
missing = [t for t in REQ if t not in payload]
print('required-tokens: ' + ('CLEAN' if not missing else repr(missing)))
assert not missing
for a_, b_ in ((rb'X_0+2\ell t', rb'X_0-2\ell t'), (rb'=-\ell^3t', rb'=-\tfrac12\ell^3t'), (rb'U_{2t,0}', rb'U_{-2t,0}')):
    assert any(t not in payload.replace(a_, b_) for t in REQ), 'required-token control dead: ' + a_.decode()
    print('CTRL-FIRED required-tokens (%s -> %s)' % (a_.decode(), b_.decode()))
assert rb'\ref{' not in payload
assert rb'\ref{' in payload + rb'\ref{x}'
print('CTRL-FIRED no-ref guard (payload carries no \\ref)')

# notation-collision check against sec:status-A of PRE (includes the item-170..173 paragraphs)
a0 = pre.index(rb'\section{Problem A: matrix-to-modular map}')
a1 = pre.index(rb'\section{Problem B: replica Ward identity}')
secA = pre[a0:a1]
b170 = pre.index(rb'\paragraph{Remainder bounds for products of general symbols on the rank-\(4\) chart.}')
assert a0 < b170 < pre.index(ANCHOR) < a1
NEW = [rb'\mathcal C', rb'G_\pi', rb'\Delta_G', rb'\varphi_{\mathrm P}', rb'h_{\mathrm P}', rb'\sigma^{\mathrm P}',
       rb'\mathcal H_-', rb'\mathcal L', rb'\Delta_{\mathcal L}', rb'J_{\mathcal L}', rb'\varrho', rb'e_0', rb'\hat\Theta',
       rb'\varsigma', rb'\mathfrak f', rb'\pi(g)']
def collisions(sec):
    return [t.decode() for t in NEW if t in sec]
col = collisions(secA)
print('notation-collision (new symbols absent from sec:status-A of PRE, items 170-173 included): '
      + ('CLEAN' if not col else repr(col)))
assert not col
for t in (rb'\mathcal C', rb'\varrho', rb'\mathcal L'):
    assert t.decode() in collisions(secA + b' \\(' + t + b'\\) '), 'collision control dead for ' + t.decode()
print('CTRL-FIRED notation-collision (\\mathcal C, \\varrho, \\mathcal L injected into a copy of sec:status-A)')
# symbols of sec:status-A deliberately avoided in the payload (they carry other meanings there)
AVOID = [rb'\Xi', rb'\beta', rb'\lambda', rb'\(J\)', rb'\kappa', rb'\mathcal K', rb'\mathsf']
present = [t.decode() for t in AVOID if t in secA]
inpay = [t.decode() for t in AVOID if t in payload]
print('avoided sec:status-A symbols present there: %s; in payload: %s' % (present, inpay or 'none'))
assert not inpay and len(present) == len(AVOID)
REUSED = [rb'U_{\alpha,n}', rb'Q_{\alpha,n}(f)=U_{\alpha,n}\,Q(f(\cdot+\delta))\,U_{\alpha,n}^{-1}',
          rb'\Lambda=\alpha\ln|\zeta|+n\vartheta', rb'\delta=\ell\,(-\alpha,n,0,0)',
          rb'Q_{\alpha,n}(f)-Q(f)=-\tfrac{1}{12}\ell^3\,\operatorname{Re}\bigl[(\alpha-\mathrm in)(\partial_0-\mathrm i\partial_1)^3f\bigr]',
          rb'\rho=1/\operatorname{Pf}\Theta=\ell^{-2}r^{-2}', rb'\(V_0\) has divergence \(2\ell=\ell\operatorname{tr}\operatorname{ad}E_0\)',
          rb'E_0=\zeta\cdot\nabla+1', rb'X_k=\mathrm i\ell E_k', rb'\Theta_{kl}=\ell\,c_{kl}{}^mx_m', rb'e^{2\pi\mathrm iX_1/\ell}=1',
          rb'x_0=-\ell\,\zeta\cdot p', rb'take \(\mathcal H=L^2(\mathbb R^2)\)', rb'D_k=\Theta_{kl}(x)\partial_l',
          rb'e^{\mathrm itX_k}\,Q_{\alpha,n}(f)\,e^{-\mathrm itX_k}=Q_{\alpha,n}\bigl(f\circ\Phi_{k,-t}\bigr)',
          rb'The operators \(X_k\) act irreducibly']
miss = [t.decode() for t in REUSED if t not in secA]
print('reused-symbol definitions present in sec:status-A: ' + ('CLEAN' if not miss else repr(miss)))
assert not miss
assert [t for t in REUSED if t not in secA.replace(rb'e^{2\pi\mathrm iX_1/\ell}=1', b'XX')], 'reused control dead'
print('CTRL-FIRED reused-symbol check (e^{2 pi i X_1/ell}=1 removed from a copy)')

post = pk.splice_before(pre, ANCHOR, payload)
pk.splice_report(pre, payload, post, ANCHOR)
i = pre.index(ANCHOR)
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:]
assert len(post) == len(pre) + len(payload)
assert post == pre.replace(ANCHOR, payload + ANCHOR, 1)
print('POST recomputed by slicing and by replace(anchor, INS+anchor): OK')
print('INS sha1 %s %d B; POST sha1 %s %d B' % (hashlib.sha1(payload).hexdigest(), len(payload),
                                                hashlib.sha1(post).hexdigest(), len(post)))
open(os.path.join(D, 'payload-r1.bin'), 'wb').write(payload)
open(os.path.join(D, 'appH-spliced-r1.tex'), 'wb').write(post)
open(os.path.join(D, 'bib-spliced-r1.bib'), 'wb').write(bib_post)
print('wrote payload-r1.bin, appH-spliced-r1.tex and bib-spliced-r1.bib')
