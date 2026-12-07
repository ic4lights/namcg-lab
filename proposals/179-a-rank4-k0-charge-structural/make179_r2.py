# -*- coding: utf-8 -*-
r"""Item 179 r2 payload generator.  Run from the repo root:
    python proposals/179-a-rank4-k0-charge-structural/make179_r2.py
Same pins, guards and splice as make179.py (r1); differences: reads payload_src_r2.tex (written by edit179_r2.py
from raw strings), adds required tokens for the R1/R2, R3 and m4 wording with controls, a stale-r1-wording guard with
a control, \mathcal O_{\mathcal M} and \bigcap in the notation check, and does NOT write a bibliography: the bib POST is
recomputed and asserted byte-equal to the unchanged r1 artefact bib-spliced-r1.bib (sha1 998b517f...).
Writes payload-r2.bin and appH-spliced-r2.tex.  All byte literals containing backslashes are raw (rb'...')."""
import sys, os, re, hashlib
sys.path.insert(0, 'scripts')
import payload_kit as pk

D = 'proposals/179-a-rank4-k0-charge-structural'
PRE_SHA1, PRE_LEN = '90965513e28a9f7c50292fdbce09c8c4dffe3717', 1099215
BIB_SHA1 = '4dedf199ac2cd2cc2a27206992862d8af826d25c'
BIB_POST_SHA1, BIB_POST_LEN = '998b517f4569af2a6923c067ed5ec48f603ab4f3', 42597
SRC_SHA1 = 'b0ba34352d99f2cf7b0e06c1c757be915cbcf415'
ANCHOR = (rb'\paragraph{Missing step.}' + b'\r\n' +
          rb'An error-controlled identification of the algebraic inclusion generated')
PREV_TAIL = (rb'do not derive the dictionary assumption, and close nothing in Problem~A.'
             + b'\r\n\r\n' + ANCHOR)

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)
print('PRE pin OK: sha1 %s %d B' % (PRE_SHA1, PRE_LEN))
bib = pk.read('bib/namcg.bib', sha1=BIB_SHA1)
print('BIB pin OK: sha1 %s %d B' % (BIB_SHA1, len(bib)))
assert pre.count(ANCHOR) == 1, 'anchor not unique'
print('two-line anchor unique (single-line form has %d hits)' % pre.count(ANCHOR.split(b'\r\n')[0]))
assert pre.count(PREV_TAIL) == 1, 'anchor not directly after the item-176 paragraph'
assert pre.count(rb'\paragraph{Bose second quantization of the rank-\(4\) standard pair.}') == 1
i176 = pre.index(rb'\paragraph{Bose second quantization of the rank-\(4\) standard pair.}')
assert i176 < pre.index(ANCHOR) and pre[i176:pre.index(ANCHOR)].count(rb'\paragraph{') == 1
print('anchor directly preceded by the item-176 paragraph and its closer: OK')
src = open(os.path.join(D, 'payload_src_r2.tex'), 'rb').read()
assert hashlib.sha1(src).hexdigest() == SRC_SHA1, 'payload_src_r2.tex pin mismatch'
print('payload_src_r2.tex: sha1 %s %d B (pinned)' % (hashlib.sha1(src).hexdigest(), len(src)))
payload = pk.to_crlf_payload(src)

# ---- bibliography: unchanged from r1; recompute and compare with the r1 artefact (not rewritten)
bibsrc = open(os.path.join(D, 'bib179.bib'), 'rb').read()
assert b'\r\n' in bibsrc and not re.search(rb'(?<!\r)\n', bibsrc) and bibsrc.endswith(b'}\r\n')
keys = set(re.findall(rb'@\w+\{([^,]+),', bib))
assert b'MorinelliNeeb2023Euler' not in keys
print('entry MorinelliNeeb2023Euler:')
pk.check_bib_entry(bibsrc, keys)
bib_post = pk.append_bib(bib, bibsrc)
assert bib_post == bib + b'\r\n' + bibsrc
r1bib = open(os.path.join(D, 'bib-spliced-r1.bib'), 'rb').read()
assert bib_post == r1bib and hashlib.sha1(r1bib).hexdigest() == BIB_POST_SHA1 and len(r1bib) == BIB_POST_LEN
allk = re.findall(rb'@\w+\{([^,]+),', bib_post)
assert len(allk) == len(set(allk))
print('BIB PRE %d B -> POST %d B (sha1 %s) == bib-spliced-r1.bib (reused, not rewritten); %d keys, all unique'
      % (len(bib), len(bib_post), hashlib.sha1(bib_post).hexdigest(), len(allk)))

# ---- guards
FORBIDDEN = [
    ('forbid-identifies', rb'(?<!not )identif(y|ies) [^.]{0,80}with \\\(H_D'),
    ('forbid-is-HD', rb'is the (diamond )?modular Hamiltonian \\\(H_D'),
    ('forbid-derives-dict', rb'(?<!not )derives? the dictionary'),
    ('forbid-solved', rb'\b(solves|closes) Problem'),
    ('forbid-K0-equals', rb'(?<!must show that )\\\(K_0=\\mathrm d\\Gamma_\{\\mathrm F\}\(k\)\\\) (holds|is derived)'),
    ('forbid-K0-computed', rb'(?<!do not define \\\(H_\{\\mathrm\{quad\}\}\\\), )compute \\\(K_0\\\)'),
    ('forbid-unique-HD', rb'unique (diamond|modular Hamiltonian of a region)'),
    ('forbid-bare-V', rb'\\mathcal V(?!\()'),
    ('forbid-tau-sym', rb'\\tau'),
    ('forbid-bare-h-euler', rb'Euler element \\\(h\\\)'),
    ('forbid-must-regular', rb'must (therefore )?show[^.;]{0,200}for such an \\\(\\mathcal M\\\)'),
    ('forbid-cone-needed', rb'The cone is needed'),
    ('forbid-N-nbhd', rb'g\\in N\b'),
]
cfg = pk.GuardConfig(
    closer=b'and close nothing in Problem~A.\r\n\r\n',
    closer_token=b'close nothing in Problem~A',
    cite_keys={b'MorinelliNeeb2023Euler'},
    extra_forbidden=FORBIDDEN,
)
pk.check_payload(payload, cfg)
for name, inj in (('forbid-identifies', rb' which identifies the modular group with \(H_D\) '),
                  ('forbid-is-HD', rb' is the modular Hamiltonian \(H_D\) '),
                  ('forbid-derives-dict', b' this derives the dictionary '),
                  ('forbid-solved', b' this closes Problem A '),
                  ('forbid-K0-equals', rb' so \(K_0=\mathrm d\Gamma_{\mathrm F}(k)\) holds '),
                  ('forbid-K0-computed', rb' we compute \(K_0\) here '),
                  ('forbid-unique-HD', b' the unique modular Hamiltonian of a region '),
                  ('forbid-bare-V', rb' \(\mathcal V\) '),
                  ('forbid-tau-sym', rb' \(\tau_h\) '),
                  ('forbid-bare-h-euler', rb' the Euler element \(h\) '),
                  ('forbid-must-regular', rb' must therefore show that \(2\pi K_0=-\ln\Delta_{\mathcal M}\) for such an \(\mathcal M\) '),
                  ('forbid-cone-needed', b' The cone is needed: '),
                  ('forbid-N-nbhd', rb' \(\bigcap_{g\in N}\) ')):
    assert name in pk.guards(pk._inject(payload, inj), cfg), name + ' control did not fire'
    print('CTRL-FIRED %s (%s injected)' % (name, inj.decode().strip()))
for name, inj in (('forbid-identifies', rb' do not identify the modular group with \(H_D\) '),
                  ('forbid-K0-computed', rb' They do not define \(H_{\mathrm{quad}}\), compute \(K_0\) or '),
                  ('forbid-bare-V', rb' \(\mathcal V(h)\) ')):
    assert name not in pk.guards(pk._inject(payload, inj), cfg), name + ' negative control fired'
    print('negative control silent: %s' % name)

# ---- backslash survival
diff = pk.escape_survival(src, payload)
print('escape-survival: ' + ('CLEAN' if not diff else repr(diff)))
assert not diff
nb = src.count(b'\\')
assert payload.count(b'\\') == nb
print('backslash count: source %d = payload %d' % (nb, payload.count(b'\\')))
for a_, b_ in ((rb'\varsigma', b'\x0barsigma'), (rb'\frac', b'\x0crac'), (rb'\bigl', b'\x08igl'),
               (rb'\upsilon', b'\x0bpsilon'), (rb'\neq', b'\neq'.replace(b'\\n', b'\n')),
               (rb'\times', b'\x09imes'), (rb'\bar', b'\x08ar'), (rb'\bigcap', b'\x08igcap'),
               (rb'\kappa', b'\x07appa')):
    if a_ not in payload:
        continue
    bad = payload.replace(a_, b_, 1)
    assert pk.escape_survival(src, bad), 'escape-survival control did not fire for ' + a_.decode()
    print('CTRL-FIRED escape-survival (%s -> control byte)' % a_.decode())

# ---- required tokens (load-bearing formulas and scope sentences)
REQ = (rb'its eigenvalues are \(0\), \(0\) and \(\gamma_0\pm\mathrm i\gamma_1\)',
       rb'Real diagonalizability forces \(\gamma_1=0\)',
       rb'\(\operatorname{ad}\mathfrak y\,(\operatorname{ad}\mathfrak y\mp1)=0\)',
       rb'the Euler elements of \(\mathfrak g\) are exactly the \(\pm E_0+\gamma_2E_2+\gamma_3E_3\)',
       rb'\(e^{\operatorname{ad}\mathfrak w}E_0=E_0-\mathfrak w\)',
       rb'and equals \(\operatorname{Ad}e^{\pi E_1}\)',
       rb'\(\mathcal U_1X_0\,\mathcal U_1^*=X_0-X_2\)',
       rb'\(e^{2\pi X_0/\ell}=e^{2\pi\mathrm iE_0}\)',
       rb'\(\mathcal L_{\mathcal H}=\mathcal L\oplus\pi(0,-1)\mathcal L\)',
       rb'\(\Delta_{\mathcal L_{\mathcal H}}^{-\mathrm it/2\pi}=e^{tE_0}\)',
       rb'supported compactly in the cone \(\varsigma>1+|\upsilon|\)',
       rb"with \(b'=b/\bar a\)",
       rb'\mathcal O=\bigl\{(b,a):|b|<\min(1,|a|)\bigr\}',
       rb'Without the cone the inclusion fails: a support point at \((\varsigma,\upsilon)=(1/2,10)\) is moved to \(\varsigma<0\) by \(b=-\mathrm i/5\)',
       rb'\cite[Theorem~3.1]{MorinelliNeeb2023Euler}',
       rb'\cite[Remark~3.2]{MorinelliNeeb2023Euler}',
       rb'-\ln\Delta_{\mathcal B}=-\frac{2\pi}{\ell}\bigl(\pm X_0+\gamma_2X_2+\gamma_3X_3\bigr)',
       rb'\(g=(\mp(\gamma_2+\mathrm i\gamma_3),1)\)',
       rb'fixed only up to multiplication by a unimodular function of \(\upsilon\)',
       rb'no \(cX_0\) with \(c\neq\pm2\pi/\ell\) and no element with a nonzero \(X_1\) component',
       rb'unless \(c=\pm1\)',
       rb'\(\ln\Delta_{\mathcal M_0}=2\pi\mathrm i\,\mathrm d\Gamma_{\mathrm F}(E_0)\)',
       rb'\cite[Theorem~3.7]{MorinelliNeeb2023Euler}',
       rb'is regular, in that \(\Psi_{\mathrm F}\) is cyclic for',
       rb'\bigcap_{g\in\mathcal O_{\mathcal M}}\Gamma_{\mathrm F}(\pi(g))\,\mathcal M\,\Gamma_{\mathrm F}(\pi(g))^*',
       rb'for some identity neighbourhood \(\mathcal O_{\mathcal M}\) of \(G_-\), and has',
       rb'Equation~\eqref{eq:appB-BW} at \(\kappa=1\), where a modular Hamiltonian is \(2\pi\) times the boost charge',
       rb'an identification of \(K_0\) with a modular Hamiltonian in this sector must show that \(2\pi K_0=-\ln\Delta_{\mathcal M}\) for a von Neumann algebra \(\mathcal M\) with \(\Psi_{\mathrm F}\) cyclic and separating',
       rb'the classification constrains this only when \(\mathcal M\) satisfies the regularity hypothesis.',
       rb'For such a regular \(\mathcal M\), if \(K_0\) is \(\mathrm d\Gamma_{\mathrm F}\) of an operator in the span of \(X_0,X_2,X_3\), the identification is equivalent to the one-particle identity',
       rb'\(2\pi K_0=-\ln\Delta_{\mathcal M}\)',
       rb'k=-\frac1\ell\bigl(\pm X_0+\gamma_2X_2+\gamma_3X_3\bigr)',
       rb'\(k\) is the Weyl quantization of \(\zeta\cdot p\)',
       rb'says nothing about charges outside the span of the \(X_k\)',
       rb'\(H_{\mathrm{quad}}\) is not specified for this background',
       rb'not from \(\mathcal H\) itself',
       rb'They do not define \(H_{\mathrm{quad}}\), compute \(K_0\) or compare it with \(X_0\)',
       rb'with \(H_D\) of Definition~\ref{def:rhoD} or with \(U_{\mathrm{ent}}\) of Definition~\ref{def:Uent}',
       rb'Equation~\eqref{eq:appB-BW}')
missing = [t for t in REQ if t not in payload]
print('required-tokens (%d): ' % len(REQ) + ('CLEAN' if not missing else repr(missing)))
assert not missing
for a_, b_ in ((rb'(\operatorname{ad}\mathfrak y\mp1)', rb'(\operatorname{ad}\mathfrak y\pm1)'),
               (rb'E_0-\mathfrak w\)', rb'E_0+\mathfrak w\)'), (rb'=X_0-X_2\)', rb'=X_0+X_2\)'),
               (rb'\min(1,|a|)', rb'\max(1,|a|)'), (rb'-\frac{2\pi}{\ell}\bigl(\pm', rb'-\frac{1}{\ell}\bigl(\pm'),
               (rb'(\mp(\gamma_2', rb'(\pm(\gamma_2'), (rb'2\pi K_0=', rb'K_0='), (rb'k=-\frac1\ell', rb'k=-\frac{2\pi}\ell'),
               (b'They do not define', b'They define'),
               (rb' at \(\kappa=1\)', b''),
               (b'Without the cone the inclusion fails', b'The cone is needed'),
               (rb'For such a regular \(\mathcal M\)', rb'For such an \(\mathcal M\)'),
               (rb'constrains this only when', b'requires that'),
               (rb'is regular, in that', b'satisfies the same regularity'),
               (rb'\bigcap_{g\in\mathcal O_{\mathcal M}}', rb'\bigcup_{g\in\mathcal O_{\mathcal M}}')):
    assert a_ in payload, 'required-token control source absent: ' + a_.decode()
    assert any(t not in payload.replace(a_, b_) for t in REQ), 'required-token control dead: ' + a_.decode()
    print('CTRL-FIRED required-tokens (%s -> %s)' % (a_.decode(), b_.decode()))

# ---- stale r1 wording absent
STALE = (rb'The cone is needed', rb'for such an \(\mathcal M\).', rb'must therefore show',
         rb'this is equivalent to the one-particle identity', rb'satisfies the same regularity',
         rb'Equation~\eqref{eq:appB-BW}, where')
r1pay = open(os.path.join(D, 'payload-r1.bin'), 'rb').read()
left = [t.decode() for t in STALE if t in payload]
print('stale-r1-wording (%d): ' % len(STALE) + ('CLEAN' if not left else repr(left)))
assert not left
assert all(t in r1pay for t in STALE)
print('CTRL-FIRED stale-r1-wording (every stale token present in payload-r1.bin)')

refs = re.findall(rb'\\(?:eq)?ref\{([^}]*)\}', payload)
labs = pk.chapter_labels()
assert sorted(set(refs)) == [b'def:Uent', b'def:rhoD', b'eq:appB-BW'] and all(r in labs for r in refs)
assert b'no-such-label' not in labs
print('refs %s all defined in chapters/ (control: no-such-label undefined)' % sorted(set(r.decode() for r in refs)))
cites = re.findall(rb'\\cite(?:\[[^]]*\])?\{([^}]*)\}', payload)
print('citations in payload: %s' % [c.decode() for c in cites])
assert set(cites) == {b'MorinelliNeeb2023Euler'} and len(cites) == 5

# ---- notation collision against sec:status-A of PRE (items 170-176 included)
a0 = pre.index(rb'\section{Problem A: matrix-to-modular map}')
a1 = pre.index(rb'\section{Problem B: replica Ward identity}')
secA = pre[a0:a1]
b170 = pre.index(rb'\paragraph{Remainder bounds for products of general symbols on the rank-\(4\) chart.}')
assert a0 < b170 < i176 < pre.index(ANCHOR) < a1
NEW = [rb'\mathfrak g', rb'\mathfrak y', rb'\mathfrak w', rb'G_-', rb'\gamma_', rb'\mathcal L_{\mathcal H}', rb'J_{\mathcal H}',
       rb'\mathcal L_{\mathrm c}', rb'\mathcal O', rb'\mathcal B', rb'\min', rb'\Delta_{\mathcal M}', rb"(b',1)",
       rb'\mathcal O_{\mathcal M}', rb'\bigcap']
def collisions(sec):
    return [t.decode() for t in NEW if t in sec]
col = collisions(secA)
print('notation-collision (%d new symbols vs sec:status-A of PRE): ' % len(NEW) + ('CLEAN' if not col else repr(col)))
assert col == [], col
for t in (rb'\mathfrak g', rb'\mathcal L_{\mathrm c}', rb'\mathcal O', rb'\mathcal B', rb'\gamma_', rb'\mathcal O_{\mathcal M}', rb'\bigcap'):
    assert t.decode() in collisions(secA + b' \\(' + t + b'\\) '), 'collision control dead for ' + t.decode()
print('CTRL-FIRED notation-collision (\\mathfrak g, \\mathcal L_c, \\mathcal O, \\mathcal B, \\gamma_, \\mathcal O_M, \\bigcap injected into a copy of sec:status-A)')
nN = secA.count(rb'\(N\)')
print('plain \\(N\\) in sec:status-A: %d uses (matrix size) -> neighbourhood named \\mathcal O_{\\mathcal M}, payload uses of \\(N\\): %d'
      % (nN, payload.count(rb'\(N\)')))
assert nN > 0 and payload.count(rb'\(N\)') == 0
print('\\kappa: %d uses in sec:status-A (other meanings); payload uses it once, tied to Equation~\\eqref{eq:appB-BW}: %s'
      % (secA.count(rb'\kappa'), payload.count(rb'\kappa') == 1 and rb'\eqref{eq:appB-BW} at \(\kappa=1\)' in payload))
assert payload.count(rb'\kappa') == 1
AVOID = [rb'\mathcal N', rb'\mathcal W', rb'\mathcal R', rb'\mathcal K', rb'\tau', rb'\beta_']
present = [t.decode() for t in AVOID if t in secA]
inpay = [t.decode() for t in AVOID if t in payload]
print('avoided sec:status-A symbols present there: %s; in payload: %s' % (present, inpay or 'none'))
assert not inpay and len(present) == len(AVOID)
REUSED = [rb'\paragraph{A noncentral rank-\(4\) stationary point of the matrix action.}',
          rb'E_0=\zeta\cdot\nabla+1', rb'E_2=\mathrm i\zeta_1', rb'X_k=\mathrm i\ell E_k', rb'x_0=-\ell\,\zeta\cdot p',
          rb'\bigl(\pi(b,a)\psi\bigr)(\zeta)=|a|\,e^{\mathrm i\operatorname{Re}(\bar b\zeta)}\,\psi(a\zeta)',
          rb'Let \(\mathcal H_-\) be the spectral subspace of \(X_2\) for \((-\infty,0)\)',
          rb'\(\Delta_{\mathcal L}^{\mathrm it}=e^{2\pi\mathrm itX_0/\ell}\)',
          rb'Let \(J_{\mathcal L}\) be complex conjugation of functions of \(\zeta\)',
          rb'\(J_{\mathcal L}X_kJ_{\mathcal L}=-X_k\) for \(k=0,1\)',
          rb'Put \(\mathcal U_a=e^{-\mathrm iaX_2/\ell}\) and \(\upsilon=\zeta_2/\zeta_1\)',
          rb'g_f(\zeta)=\mathrm i\int_0^\infty f(\varsigma,\upsilon)\,e^{\mathrm i\varsigma\zeta_1}\,\mathrm d\varsigma',
          rb'let \(\mathcal M(\mathcal E)\) be the von Neumann algebra generated by',
          rb'Put \(\mathcal M_0=\mathcal M(\mathcal L)\)',
          rb'\ln\Delta_{\mathcal M_0}=\tfrac{2\pi}{\ell}\,\mathrm d\Gamma_{\mathrm F}(X_0)',
          rb'With \(C_{(0,1)}=X_2^{-1}X_0(X_0-\mathrm i\ell)\)', rb'Its density relative to the trace is \(h_{\mathrm P}=\mathcal C^{-2}\)',
          rb'the bivector of a state with one-point functions', rb'\Theta_{kl}=\ell\,c_{kl}{}^mx_m',
          rb'K_0=\frac12\Theta^{-1\mu\nu}\operatorname{tr}\bigl(\hat X_\mu[\hat X_\nu,H_{\mathrm{quad}}]\bigr)',
          rb'whose boundary value vanishes on \((0,1)\), hence zero']
miss = [t.decode() for t in REUSED if t not in secA]
print('reused-symbol definitions present in sec:status-A (%d): ' % len(REUSED) + ('CLEAN' if not miss else repr(miss)))
assert not miss
assert [t for t in REUSED if t not in secA.replace(rb'E_2=\mathrm i\zeta_1', b'XX')], 'reused control dead'
print('CTRL-FIRED reused-symbol check (E_2 definition removed)')

# ---- r1 -> r2 payload delta: exactly the three edited regions
r1src = open(os.path.join(D, 'payload_src_r1.tex'), 'rb').read()
assert hashlib.sha1(r1src).hexdigest() == '27865790d3efa52cfcf23bd7617f41287f084941'
assert pk.to_crlf_payload(r1src) == r1pay
print('r1 payload regenerates from payload_src_r1.tex: OK (sha1 %s)' % hashlib.sha1(r1pay).hexdigest())

# ---- splice
post = pk.splice_before(pre, ANCHOR, payload)
pk.splice_report(pre, payload, post, ANCHOR)
i = pre.index(ANCHOR)
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:]
assert post == pre.replace(ANCHOR, payload + ANCHOR, 1)
assert len(post) == len(pre) + len(payload)
print('POST recomputed by slicing and by replace(anchor, INS+anchor): OK')
print('INS sha1 %s %d B CRLF=%d; POST sha1 %s %d B' % (hashlib.sha1(payload).hexdigest(), len(payload),
      payload.count(b'\r\n'), hashlib.sha1(post).hexdigest(), len(post)))
open(os.path.join(D, 'payload-r2.bin'), 'wb').write(payload)
open(os.path.join(D, 'appH-spliced-r2.tex'), 'wb').write(post)
print('wrote payload-r2.bin, appH-spliced-r2.tex (bib: bib-spliced-r1.bib reused)')
