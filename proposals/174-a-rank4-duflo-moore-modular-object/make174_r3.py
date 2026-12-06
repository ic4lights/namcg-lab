# -*- coding: utf-8 -*-
"""Item 174 r3 payload generator (derived from make174_r2.py by gen_make174_r3.py; r3 changes payload L50 only).
Pins PRE (appH with items 170-173 integrated, uncommitted), the bib and payload_src_r3.tex (SRC_PIN_r3.txt, written
by edit174_r3.py); runs the payload_kit guards and their positive controls, forbidden-token guards (r1 set plus the
r2 stale-wording guards), a backslash-survival guard with controls, required tokens (r2 wording), notation-collision
checks against sec:status-A of PRE (r2 adds \psi_1, \psi_2, P_{\pi/2}), reused-definition presence (r2 adds the
cut-family definitions behind P_{\pi/2}), the bib-entry guards for each of the two entries of bib174_r2.bib, and
the canonical splice directly before the Problem A Missing-step paragraph (same two-line anchor as r1).
Writes payload-r3.bin and appH-spliced-r3.tex; checks the bib POST against bib-spliced-r2.bib.  Run from the repo root:
    python proposals/174-a-rank4-duflo-moore-modular-object/make174_r3.py
All byte literals containing backslashes are raw (rb'...')."""
import sys, os, re, hashlib
sys.path.insert(0, 'scripts')
import payload_kit as pk

D = 'proposals/174-a-rank4-duflo-moore-modular-object'
PRE_SHA1, PRE_LEN = 'c5f79e808752add37ca0835057272d95c3ca357d', 1080031
BIB_SHA1, BIB_LEN = 'b46df27cd4d8eaa5da7b9d6d3f5f969746e58571', 40942
SRC_PIN = open(os.path.join(D, 'SRC_PIN_r3.txt')).read().split()
SRC_SHA1, SRC_LEN = SRC_PIN[0], int(SRC_PIN[1])
assert SRC_SHA1 == '74fe110c2d5967cf57d4381ad22245acd264e736' and SRC_LEN == 9253, 'SRC_PIN_r3 drifted'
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
src = open(os.path.join(D, 'payload_src_r3.tex'), 'rb').read()
assert hashlib.sha1(src).hexdigest() == SRC_SHA1 and len(src) == SRC_LEN, 'source pin'
print('payload_src_r3.tex pin OK: sha1 %s %d B' % (SRC_SHA1, SRC_LEN))
payload = pk.to_crlf_payload(src)

# bibliography: two entries, guarded one at a time, appended in file order
bibsrc = open(os.path.join(D, 'bib174_r2.bib'), 'rb').read()
assert b'\r\n' in bibsrc and not re.search(rb'(?<!\r)\n', bibsrc)
entries = [e + b'}\r\n' for e in bibsrc.split(b'}\r\n\r\n')]
entries[-1] = entries[-1][:-3]
assert len(entries) == 2 and all(e.endswith(b'}\r\n') for e in entries)
assert b'\r\n'.join(entries) == bibsrc
keys = set(re.findall(rb'@\w+\{([^,]+),', bib))
print('bib PRE keys: %d (unique: %s)' % (len(re.findall(rb'@\w+\{([^,]+),', bib)), len(keys) == len(re.findall(rb'@\w+\{([^,]+),', bib))))
bib_post = bib
for e in entries:
    k = re.findall(rb'@\w+\{([^,]+),', e)[0]
    print('entry %s:' % k.decode())
    pk.check_bib_entry(e, keys)
    bib_post = pk.append_bib(bib_post, e)
    keys.add(k)
assert bib_post == bib + b'\r\n' + bibsrc
allk = re.findall(rb'@\w+\{([^,]+),', bib_post)
assert len(allk) == len(set(allk))
assert bib_post.count(b'Aniello2003') == 1 and bib_post.count(b'DufloMoore1976') == 1 and bib.count(b'Aniello') == 0
assert not re.search(rb'(?<!\r)\n', bib_post) and all(c < 128 for c in bib_post[len(bib):])
print('BIB PRE %d B -> POST %d B (sha1 %s); %d keys, all unique; POST = PRE + CRLF + bib174_r2.bib'
      % (len(bib), len(bib_post), hashlib.sha1(bib_post).hexdigest(), len(allk)))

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
    # r2 stale-wording guards (findings 2, 4, 6, 7, 8)
    ('forbid-phi', rb'\\phi(?![A-Za-z])'),
    ('forbid-positive-energy', rb'positive-energy'),
    ('forbid-unscoped-intrinsic', rb'This intrinsic modular object'),
    ('forbid-nonfaithful', rb'No normal state'),
    ('forbid-Cformal', rb'\\mathcal C\\\) is the (formal degree|Duflo--Moore operator)'),
    ('forbid-stale-L50', rb'Plancherel modular Hamiltonian\.'),
]
cfg = pk.GuardConfig(
    closer=b'and it closes nothing in Problem~A.\r\n\r\n',
    closer_token=b'closes nothing in Problem~A',
    cite_keys={b'DufloMoore1976', b'Aniello2003'},
    extra_forbidden=FORBIDDEN,
)
pk.check_payload(payload, cfg)
for name, inj in (('forbid-kappa', rb' \(\kappa\) '), ('forbid-old-closer', b' Problem~A remains OPEN. '),
                  ('forbid-identifies', rb' which identifies the flow with \(H_D\) '),
                  ('forbid-is-HD', rb' is the modular Hamiltonian \(H_D\) '),
                  ('forbid-derives-dict', b' this derives the dictionary '), ('forbid-solved', b' this closes Problem A '),
                  ('forbid-bare-J', rb' \(J\) '), ('forbid-Xi', rb' \(\Xi\) '), ('forbid-beta', rb' \(\beta\) '),
                  ('forbid-lambda', rb' \(\lambda\) '),
                  ('forbid-phi', rb' \(\psi,\phi\in\mathcal H\) '),
                  ('forbid-positive-energy', b' the positive-energy translations '),
                  ('forbid-unscoped-intrinsic', b' This intrinsic modular object supplies no modular Hamiltonian. '),
                  ('forbid-nonfaithful', b' No normal state of the irreducible algebra '),
                  ('forbid-Cformal', rb' so \(\mathcal C\) is the Duflo--Moore operator of \(\pi\) '),
                  ('forbid-stale-L50', b' conjugate to the Plancherel modular Hamiltonian. ')):
    assert name in pk.guards(pk._inject(payload, inj), cfg), name + ' control did not fire'
    print('CTRL-FIRED %s (%s injected)' % (name, inj.decode().strip()))
assert 'forbid-identifies' not in pk.guards(pk._inject(payload, rb' does not identify the flow with \(H_D\) '), cfg)
print('negative control: "does not identify ... with H_D" leaves forbid-identifies silent')
assert 'forbid-phi' not in pk.guards(pk._inject(payload, rb' \(\varphi\) '), cfg)
print('negative control: \\varphi leaves forbid-phi silent')
assert 'forbid-nonfaithful' not in pk.guards(pk._inject(payload, b' No faithful normal state '), cfg)
print('negative control: "No faithful normal state" leaves forbid-nonfaithful silent')

# backslash survival
diff = pk.escape_survival(src, payload)
print('escape-survival: ' + ('CLEAN' if not diff else repr(diff)))
assert not diff
for tok in (rb'\varphi', rb'\bar', rb'\frac', rb'\varrho', rb'\varsigma', rb'\Delta', rb'\mathcal', rb'\times', rb'\theta',
            rb'\neq', rb'\psi_1', rb'\psi_2', rb'\pi/2', rb'\cite{Aniello2003}'):
    assert tok in payload, tok
assert payload.count(b'\\') == src.count(b'\\') == 699
print('backslash count: source %d = payload %d' % (src.count(b'\\'), payload.count(b'\\')))
for a_, b_ in ((rb'\varphi', b'\x0barphi'), (rb'\bar', b'\x08ar'), (rb'\frac', b'\x0crac'), (rb'\theta', b'\theta'.replace(b'\\t', b'\t')),
               (rb'\varrho', b'\x0barrho'), (rb'\neq', b'\neq'.replace(b'\\n', b'\n'))):
    bad = payload.replace(a_, b_, 1)
    assert pk.escape_survival(src, bad), 'escape-survival control did not fire for ' + a_.decode()
    print('CTRL-FIRED escape-survival (%s -> control byte)' % a_.decode())

REQ = (rb'\bigl(\pi(b,a)\psi\bigr)(\zeta)=|a|\,e^{\mathrm i\operatorname{Re}(\bar b\zeta)}\,\psi(a\zeta)',
       rb'\(\Delta_G(b,a)=|a|^{-2}\)',
       rb'\int_{G_\pi}\bigl|\langle\pi(g)\psi_1,\psi_2\rangle\bigr|^2\,\mathrm dg=\|\psi_2\|^2\,\|\mathcal C\psi_1\|^2,',
       rb'both sides being finite, for \(\psi_2\neq0\), exactly when \(\psi_1\) lies in the domain of \(\mathcal C\).',
       rb'in the normalization fixed by this orthogonality relation and this Haar measure',
       rb'\(\mathcal C\) is the operator called the Duflo--Moore operator of \(\pi\) in~\cite{Aniello2003}',
       rb'\(\mathcal C^{-2}\) is what~\cite{DufloMoore1976} call the formal degree of \(\pi\), as stated in~\cite{Aniello2003}.',
       rb'\mathcal C=\frac{2\pi}{|\zeta|}=2\pi\ell\,\bigl(X_2^2+X_3^2\bigr)^{-1/2}',
       rb'\(\pi(g)\,\mathcal C\,\pi(g)^*=\Delta_G(g)^{1/2}\,\mathcal C\)',
       rb'\(\varphi_{\mathrm P}(T)=\operatorname{Tr}(\mathcal C^{-1}T\,\mathcal C^{-1})\)',
       rb'for other \(T\) it denotes the same trace whenever \(\mathcal C^{-1}T\,\mathcal C^{-1}\) is trace class, as it is for \(T=Q_{\alpha,n}(f)\) below.',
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
       rb'As a modular object of the whole irreducible algebra, \(\varphi_{\mathrm P}\) supplies no modular Hamiltonian of a region.',
       rb'No faithful normal state of the irreducible algebra has \(\sigma^{\mathrm P}\) as its modular group',
       rb'\([X_0,\ln h_{\mathrm P}]=2\mathrm i\ell\), so the dilation \(X_0\) is canonically conjugate to the Plancherel modular Hamiltonian \(-\ln h_{\mathrm P}\).',
       rb'which is the range of the projection \(P_{\pi/2}\) of the paragraph on rotation-covariant cuts;',
       rb'e^{2\pi\mathrm itX_0/\ell}\,e^{-\mathrm iaX_2/\ell}\,e^{-2\pi\mathrm itX_0/\ell}=e^{-\mathrm i\,e^{-2\pi t}aX_2/\ell}',
       rb'by irreducibility it is, up to a phase, the only antiunitary with \(J_{\mathcal L}X_kJ_{\mathcal L}=-X_k\) for \(k=0,1\) and \(J_{\mathcal L}X_kJ_{\mathcal L}=X_k\) for \(k=2,3\).',
       rb'\(\Delta_{\mathcal L}^{\mathrm it}=e^{2\pi\mathrm itX_0/\ell}\)',
       rb'\(e^{-\mathrm iaX_2/\ell}\mathcal L\subset\mathcal L\) for \(a\ge0\)',
       rb'the translations with positive generator',
       rb'the phase of \(J_{\mathcal L}\) replaces \(\mathcal L\) by a unimodular multiple of itself.',
       rb'\(-\ln\Delta_{\mathcal L}=-2\pi X_0/\ell\)',
       b'they do not second-quantize the standard pair',
       b'they give no error control')
missing = [t for t in REQ if t not in payload]
print('required-tokens (%d): ' % len(REQ) + ('CLEAN' if not missing else repr(missing)))
assert not missing
for a_, b_ in ((rb'X_0+2\ell t', rb'X_0-2\ell t'), (rb'=-\ell^3t', rb'=-\tfrac12\ell^3t'), (rb'U_{2t,0}', rb'U_{-2t,0}'),
               (rb'for \(\psi_2\neq0\)', b''), (rb'No faithful normal', b'No normal'), (rb'P_{\pi/2}', rb'P_{-\pi/2}'),
               (rb'for \(k=0,1\)', rb'for \(k=0\)'), (rb'Hamiltonian \(-\ln h', rb'Hamiltonian \(\ln h')):
    assert any(t not in payload.replace(a_, b_) for t in REQ), 'required-token control dead: ' + a_.decode()
    print('CTRL-FIRED required-tokens (%s -> %s)' % (a_.decode(), b_.decode() or '<deleted>'))
assert rb'\ref{' not in payload
assert rb'\ref{' in payload + rb'\ref{x}'
print('CTRL-FIRED no-ref guard (payload carries no \\ref)')
cites = re.findall(rb'\\cite\{([^}]*)\}', payload)
print('citations in payload: %s' % [c.decode() for c in cites])
assert sorted(set(cites)) == [b'Aniello2003', b'DufloMoore1976'] and len(cites) == 3

# notation-collision check against sec:status-A of PRE (includes the item-170..173 paragraphs)
a0 = pre.index(rb'\section{Problem A: matrix-to-modular map}')
a1 = pre.index(rb'\section{Problem B: replica Ward identity}')
secA = pre[a0:a1]
b170 = pre.index(rb'\paragraph{Remainder bounds for products of general symbols on the rank-\(4\) chart.}')
assert a0 < b170 < pre.index(ANCHOR) < a1
NEW = [rb'\mathcal C', rb'G_\pi', rb'\Delta_G', rb'\varphi_{\mathrm P}', rb'h_{\mathrm P}', rb'\sigma^{\mathrm P}',
       rb'\mathcal H_-', rb'\mathcal L', rb'\Delta_{\mathcal L}', rb'J_{\mathcal L}', rb'\varrho', rb'e_0', rb'\hat\Theta',
       rb'\varsigma', rb'\mathfrak f', rb'\pi(g)', rb'\psi_1', rb'\psi_2', rb'P_{\pi/2}']
def collisions(sec):
    return [t.decode() for t in NEW if t in sec]
col = collisions(secA)
print('notation-collision (%d new symbols absent from sec:status-A of PRE, items 170-173 included): ' % len(NEW)
      + ('CLEAN' if not col else repr(col)))
assert not col
for t in (rb'\mathcal C', rb'\varrho', rb'\mathcal L', rb'\psi_1', rb'\psi_2'):
    assert t.decode() in collisions(secA + b' \\(' + t + b'\\) '), 'collision control dead for ' + t.decode()
print('CTRL-FIRED notation-collision (\\mathcal C, \\varrho, \\mathcal L, \\psi_1, \\psi_2 injected into a copy of sec:status-A)')
AVOID = [rb'\Xi', rb'\beta', rb'\lambda', rb'\(J\)', rb'\kappa', rb'\mathcal K', rb'\mathsf', rb'\phi']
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
          rb'The operators \(X_k\) act irreducibly',
          rb'\paragraph{Dictionary-free rotation-covariant cuts of the rank-4 background.}',
          rb'Let \(V=\langle X_2,X_3\rangle\) be the derived plane of the',
          rb'let \(H_\psi=\{\xi\in V:\sin(\varphi(\xi)-\psi)>0\}\) be the open',
          rb'the spectral projection \(P_\psi=\mathbf 1_{H_\psi}(X_2,X_3)\) is a']
miss = [t.decode() for t in REUSED if t not in secA]
print('reused-symbol definitions present in sec:status-A (%d): ' % len(REUSED) + ('CLEAN' if not miss else repr(miss)))
assert not miss
assert [t for t in REUSED if t not in secA.replace(rb'e^{2\pi\mathrm iX_1/\ell}=1', b'XX')], 'reused control dead'
assert [t for t in REUSED if t not in secA.replace(rb'P_\psi=\mathbf 1_{H_\psi}(X_2,X_3)', b'XX')], 'reused control dead (cut)'
print('CTRL-FIRED reused-symbol check (e^{2 pi i X_1/ell}=1 removed; P_psi definition removed)')
# the cut paragraph precedes the payload anchor inside sec:status-A ("the paragraph on rotation-covariant cuts")
cut = pre.index(rb'\paragraph{Dictionary-free rotation-covariant cuts of the rank-4 background.}')
assert a0 < cut < pre.index(ANCHOR)
assert pre.count(rb'rotation-covariant cuts') == 1
print('cut paragraph lies in sec:status-A before the anchor, and its title is the only "rotation-covariant cuts" in PRE')

post = pk.splice_before(pre, ANCHOR, payload)
pk.splice_report(pre, payload, post, ANCHOR)
i = pre.index(ANCHOR)
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:]
assert len(post) == len(pre) + len(payload)
assert post == pre.replace(ANCHOR, payload + ANCHOR, 1)
print('POST recomputed by slicing and by replace(anchor, INS+anchor): OK')
print('INS sha1 %s %d B; POST sha1 %s %d B' % (hashlib.sha1(payload).hexdigest(), len(payload),
                                                hashlib.sha1(post).hexdigest(), len(post)))
assert bib_post == open(os.path.join(D, 'bib-spliced-r2.bib'), 'rb').read()
assert hashlib.sha1(bib_post).hexdigest() == '1acf6e41562218d5eaf3053f09689bea3a2ccc37' and len(bib_post) == 41590
print('bib POST equals the pinned bib-spliced-r2.bib (sha1 1acf6e41..., 41590 B); reused unchanged')
open(os.path.join(D, 'payload-r3.bin'), 'wb').write(payload)
open(os.path.join(D, 'appH-spliced-r3.tex'), 'wb').write(post)
print('wrote payload-r3.bin and appH-spliced-r3.tex')
