# -*- coding: utf-8 -*-
r"""Item 183 r2 payload generator.  Run from the repo root:
    python proposals/183-a-rank4-k0-noncentral-theta/make183_r2.py
Same structure as the r1 generator (make183.py, pinned d6c0139f, left byte-untouched), with the round-1
revisions folded in:
  * source is payload_src_r2.tex (sha1 28b82309...), produced from payload_src_r1.tex (7c12e833...) by
    edit183_r2.py: M1 deletes the "form \eta drops out" line, m1/m3/m4 fold the three optional minors;
  * two NEW forbidden-claim regression guards, forbid-eta and forbid-drops-out, each with a positive control,
    so the M1 deletion cannot silently regress;
  * presence checks for the three r2 folds (m1 x2, m3, m4);
  * outputs payload-r2.bin and appH-spliced-r2.tex (the r1 artifacts are not touched).
PRE (appH, bib) pins are re-verified by pk.read at run time.  All byte literals are raw."""
import sys, os, re, hashlib
sys.path.insert(0, 'scripts')
import payload_kit as pk

D = 'proposals/183-a-rank4-k0-noncentral-theta'
PRE_SHA1, PRE_LEN = 'd2f8e11c5bde3947db6eb7f5df677ac6d6f67834', 1124738
BIB_SHA1, BIB_LEN = '998b517f4569af2a6923c067ed5ec48f603ab4f3', 42597
SRC_SHA1 = '28b82309d59fa4284c1ca76978766f46ee8bc5d4'  # produced by edit183_r2.py from r1 (7c12e833...)
ANCHOR = (rb'\paragraph{Missing step.}' + b'\r\n' +
          rb'An error-controlled identification of the algebraic inclusion generated')
PREV_TAIL = (rb'do not derive the dictionary assumption, and close nothing in Problem~A.'
             + b'\r\n\r\n' + ANCHOR)
H182 = rb'\paragraph{Quadratic fluctuations of the rank-\(4\) point and their one-particle space.}'

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)
print('PRE pin OK: sha1 %s %d B' % (PRE_SHA1, PRE_LEN))
bib = pk.read('bib/namcg.bib', sha1=BIB_SHA1, length=BIB_LEN)
print('BIB pin OK: sha1 %s %d B (unchanged by this item)' % (BIB_SHA1, BIB_LEN))
assert pre.count(ANCHOR) == 1, 'anchor not unique'
print('two-line anchor unique (single-line form has %d hits)' % pre.count(ANCHOR.split(b'\r\n')[0]))
assert pre.count(PREV_TAIL) == 1 and pre.count(H182) == 1
i182 = pre.index(H182)
assert i182 < pre.index(ANCHOR) and pre[i182:pre.index(ANCHOR)].count(rb'\paragraph{') == 1
print('anchor directly preceded by the item-182 paragraph and its closer: OK')

src = open(os.path.join(D, 'payload_src_r2.tex'), 'rb').read()
SRC_SHA1_NOW = hashlib.sha1(src).hexdigest()
assert SRC_SHA1_NOW == SRC_SHA1, 'r2 source pin moved: %s' % SRC_SHA1_NOW
print('payload_src_r2.tex sha1 %s %d B' % (SRC_SHA1_NOW, len(src)))
payload = pk.to_crlf_payload(src)

# ---- guards
FORBIDDEN = [
    ('forbid-identifies-HD', rb'(?<!not )identif(y|ies) [^.]{0,80}with \\\(H_D'),
    ('forbid-derives-Hquad', rb'(?<!not )derives? \\\(H_\{\\mathrm\{quad\}\}'),
    ('forbid-derives-vacuum', rb'(?<!not )derives? the vacuum'),
    ('forbid-derives-dict', rb'(?<!not )derives? the dictionary'),
    ('forbid-solved', rb'\b(solves|closes) Problem'),
    ('forbid-hadamard', rb'(?i)hadamard'),
    ('forbid-metric', rb'(?i)\bmetric\b'),
    ('forbid-order-independent', rb'(?i)(independent of the order|ordering-independent|order-independent)'),
    ('forbid-K0-modular', rb'K_0\\\) is (the|a) modular'),
    ('forbid-S2-is-Hquad', rb'\\\(S_2\\\) is the Hamiltonian'),
    ('forbid-selects-charge', rb'K_0\\\) selects (the|a|its) charge'),
    ('forbid-bare-hfl', rb'(?<!\\mathfrak )h_\{\\mathrm\{fl\}\}'),
    ('forbid-bare-ak', rb'(?<![A-Za-z\\])(?<!\\mathsf )a_[0-9k]'),
    ('forbid-g-coeff', rb'g_\{?(ab|20|02)'),
    ('forbid-bare-lambda', rb'\\lambda'),
    ('forbid-sigma', rb'\\sigma'),
    # r2 regression guards for the M1 deletion (review-r1 M1): eta has no antecedent and collides with
    # ~432 manuscript uses; the sentence it appeared in is removed and must not return.
    ('forbid-eta', rb'\\eta(?![A-Za-z])'),
    ('forbid-drops-out', rb'drops out'),
]
cfg = pk.GuardConfig(
    closer=b'and close nothing in Problem~A.\r\n\r\n',
    closer_token=b'close nothing in Problem~A',
    cite_keys=set(),
    extra_forbidden=FORBIDDEN,
)
pk.check_payload(payload, cfg)
for name, inj in (('forbid-identifies-HD', rb' which identifies the charge with \(H_D\) '),
                  ('forbid-derives-Hquad', rb' this derives \(H_{\mathrm{quad}}\) '),
                  ('forbid-derives-vacuum', b' this derives the vacuum '),
                  ('forbid-derives-dict', b' this derives the dictionary '),
                  ('forbid-solved', b' this closes Problem A '),
                  ('forbid-hadamard', b' a Hadamard state '),
                  ('forbid-metric', b' the emergent metric '),
                  ('forbid-order-independent', b' is independent of the order '),
                  ('forbid-K0-modular', rb' \(K_0\) is the modular Hamiltonian '),
                  ('forbid-S2-is-Hquad', rb' \(S_2\) is the Hamiltonian \(H_{\mathrm{quad}}\) '),
                  ('forbid-selects-charge', rb' \(K_0\) selects the charge '),
                  ('forbid-bare-hfl', rb' \(h_{\mathrm{fl}}\) '),
                  ('forbid-bare-ak', rb' \(a_0\) '),
                  ('forbid-g-coeff', rb' \(g_{20}\) '),
                  ('forbid-bare-lambda', rb' \(\lambda\) '),
                  ('forbid-sigma', rb' \(\sigma\) '),
                  ('forbid-eta', rb' the form \(\eta\) '),
                  ('forbid-drops-out', b' so the form drops out of it ')):
    assert name in pk.guards(pk._inject(payload, inj), cfg), name + ' control did not fire'
    print('CTRL-FIRED %s (%s injected)' % (name, inj.decode().strip()))
for name, inj in (('forbid-derives-Hquad', rb' They do not derive \(H_{\mathrm{quad}}\) '),
                  ('forbid-identifies-HD', rb' They do not identify \(K_0\) with \(H_D\) '),
                  ('forbid-selects-charge', rb' \(K_0\) selects no charge '),
                  ('forbid-bare-hfl', rb' \(\mathfrak h_{\mathrm{fl}}\) '),
                  ('forbid-bare-ak', rb' \(\mathsf a_k\) ')):
    assert name not in pk.guards(pk._inject(payload, inj), cfg), name + ' negative control fired'
    print('negative control silent: %s' % name)

# ---- backslash survival and control bytes
diff = pk.escape_survival(src, payload)
print('escape-survival: ' + ('CLEAN' if not diff else repr(diff)))
assert not diff
nb = src.count(b'\\')
assert payload.count(b'\\') == nb
print('backslash count: source %d = payload %d' % (nb, payload.count(b'\\')))
CTL = rb'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]'
assert not re.search(CTL, payload) and all(c < 128 for c in payload)
assert re.search(CTL, payload.replace(rb'\bigl', b'\x08igl', 1))
assert not re.search(rb'\r(?!\n)|(?<!\r)\n', payload)
print('control bytes: 0, payload ASCII, no bare CR/LF (CTRL-FIRED control-byte scan on injected \\x08)')
nctl = 0
for a_, b_ in ((rb'\mathsf', b'\x0dathsf'), (rb'\frac', b'\x0crac'), (rb'\bigl', b'\x08igl'),
               (rb'\varepsilon', b'\x0barepsilon'), (rb'\neq', b'\n' + b'eq'), (rb'\alpha', b'\x07lpha'),
               (rb'\hat', b'\x08at'), (rb'\tfrac', b'\x09frac'), (rb'\mathrm', b'\x0dathrm')):
    if a_ not in payload:
        continue
    bad = payload.replace(a_, b_, 1)
    assert pk.escape_survival(src, bad), 'escape-survival control did not fire for ' + a_.decode()
    nctl += 1
    print('CTRL-FIRED escape-survival (%s -> control byte)' % a_.decode())
assert nctl >= 7

# ---- required tokens (central equations and scope sentences) -- unchanged from r1
REQ = (rb'\hat\Theta^{-1}=-\hat\Theta\,(\operatorname{Pf}\hat\Theta)^{-1}=-\frac{\mathcal C^2\,\hat\Theta}{4\pi^2\ell^4}',
       rb'\(\hat\Theta^2=-\operatorname{Pf}\hat\Theta\,\mathbb 1\)',
       rb'and the common domain of its entries is the domain of \(\mathcal C\)',
       rb'a continuous vector with \(\psi(0)\neq0\) is not in it',
       rb'\(\Theta^{-1}_{kl}[X_k,[X_l,H]]=\tfrac12\Theta^{-1}_{kl}[[X_k,X_l],H]=0\)',
       rb'so \(K_0[\ln h_{\mathrm P}]=\mathrm i\) for every order',
       rb'Within the reversal-symmetric orders the order is thus a labelled input',
       rb'At constant \(\Theta\), \(-\mathrm iK_0=H_{\mathrm{quad}}\) for homogeneous quadratic \(h\)',
       rb'\(Q_{\alpha,n}(\Theta^{-1})=\hat\Theta^{-1}\)',
       rb'the printed order is \((\hat\Theta^{-1})_{kl}X_k[X_l,H]\)',
       rb'\sum_k[X_k,(\hat\Theta^{-1})_{kl}]=-2\mathrm i\ell\,(\hat\Theta^{-1})_{0l}',
       rb'because \(\operatorname{tr}\operatorname{ad}E_0=2\)',
       rb'K_0[H]=\frac{\mathrm i}{2}\,Q(\varepsilon f)+(1-2\mathsf o)\,\frac{\mathrm i}{2}\,Q\bigl(S_{kl}\partial_k\partial_lf\bigr)',
       rb'S_{kl}\partial_k\partial_lf=\ell^2(u_{20}-u_{02})',
       rb'the printed order alone gives \(\tfrac{\mathrm i}{2}H-\ell\mathsf c_0\), its reverse \(\tfrac{\mathrm i}{2}H+\ell\mathsf c_0\)',
       rb'\(K_0^{\mathrm W}[H]=\tfrac{\mathrm i}{2}Q(\varepsilon f)\), at \(\mathsf o=\tfrac12\)',
       rb'removes the pair dependence of this symbol-level definition, not the order of the product',
       rb'\(K_0=\tfrac{\mathrm i}{2}W_\Theta(x^\mu\partial_\mu h)\) for every order',
       rb'and the real charge is \(-\mathrm iK_0\)',
       rb'K_0\bigl[\mathcal Y(H\otimes1)\mathcal Y^*\bigr]=\mathcal Y\bigl(K_0[H]\otimes1\bigr)\mathcal Y^*',
       rb'commutes with the derivations and has \(K_0=0\)',
       rb'\(\tfrac12\varepsilon f=f_2+\tfrac12f_1\)',
       rb'\(-\mathrm iK_0[H]=k\) holds exactly if \(H=2k+c\,\mathbb 1\) with \(c\) real',
       rb'is homogeneous of degree \(-a-b\) in \((x_2,x_3)\)',
       rb'\(-\mathrm iK_0[2k]=k\mp2\mathrm i\), which is not symmetric',
       rb'\(-\mathrm iK_0[\mathsf L_w]=\mathsf L_w\) for every reversal-symmetric order',
       rb'if \(S_2\) is used as \(H_{\mathrm{quad}}\)',
       rb'and \(K_0\) selects no charge of its own',
       rb'are inputs.',
       rb'They do not derive \(H_{\mathrm{quad}}\), select \(\mathsf o\) or the vacuum',
       rb'with \(H_D\) of Definition~\ref{def:rhoD} or with \(U_{\mathrm{ent}}\) of Definition~\ref{def:Uent}')
missing = [t for t in REQ if t not in payload]
print('required-tokens (%d): ' % len(REQ) + ('CLEAN' if not missing else repr(missing)))
assert not missing
for a_, b_ in ((rb'=-2\mathrm i\ell\,(\hat\Theta^{-1})_{0l}', rb'=0'), (rb'(1-2\mathsf o)', rb'(1-\mathsf o)'),
               (rb'\ell^2(u_{20}-u_{02})', rb'\ell^2(u_{20}+u_{02})'), (rb'H-\ell\mathsf c_0', rb'H+\ell\mathsf c_0'),
               (rb'k\mp2\mathrm i', rb'k\pm2\mathrm i'), (rb'H=2k+c', rb'H=k+c'),
               (rb'-\frac{\mathcal C^2\,\hat\Theta}{4\pi^2\ell^4}', rb'-\frac{\mathcal C^2\,\hat\Theta}{4\pi^2\ell^2}'),
               (rb'f_2+\tfrac12f_1', rb'2f_2+f_1'), (b'selects no charge', b'selects the charge'),
               (b'They do not derive', b'They derive'), (rb'K_0[\ln h_{\mathrm P}]=\mathrm i', rb'K_0[\ln h_{\mathrm P}]=2\mathrm i'), (b'not the order of the product', b'and the order of the product')):
    assert a_ in payload, 'required-token control source absent: ' + a_.decode()
    assert any(t not in payload.replace(a_, b_) for t in REQ), 'required-token control dead: ' + a_.decode()
    print('CTRL-FIRED required-tokens (%s -> %s)' % (a_.decode(), b_.decode()))

# ---- r2 folds (review-r1 m1, m3, m4): presence checks with a mutation control each
FOLD = (rb'the ordering datum \(S\)',
        rb'with real coefficients \(\mathsf c_k\)',
        rb'the inverse of the coefficient matrix of this commutator map is')
for tok in FOLD:
    assert tok in payload, 'r2 fold missing: ' + tok.decode()
assert payload.count(FOLD[0]) == 2, 'm1 fold must appear twice (L2 list and order-weight sentence)'
# mutation control: reverting each fold must make the fold token absent (presence check has teeth)
for tok, rev in ((FOLD[0], rb'the datum \(S\)'), (FOLD[1], b'with real coefficients'),
                 (FOLD[2], rb'the inverse of this commutator matrix is')):
    mut = payload.replace(tok, rev)
    assert tok not in mut, 'fold mutation control dead for ' + tok.decode()
    print('CTRL-FIRED r2-fold reverted (%s -> absent)' % tok.decode())
print('r2 folds m1(x2)/m3/m4 present')

refs = re.findall(rb'\\(?:eq)?ref\{([^}]*)\}', payload)
labs = pk.chapter_labels()
assert sorted(set(refs)) == [b'def:Uent', b'def:rhoD'] and all(r in labs for r in refs)
assert b'no-such-label' not in labs
print('refs %s all defined in chapters/ (control: no-such-label undefined)' % sorted(set(r.decode() for r in refs)))
assert not re.search(rb'\\cite', payload)
print('citations in payload: none')
assert not re.search(rb'\\label\{', payload)
print('no new label')

# ---- notation collision against sec:status-A of PRE (items 170-182 included)
a0 = pre.index(rb'\section{Problem A: matrix-to-modular map}')
a1 = pre.index(rb'\section{Problem B: replica Ward identity}')
secA = pre[a0:a1]
b170 = pre.index(rb'\paragraph{Remainder bounds for products of general symbols on the rank-\(4\) chart.}')
assert a0 < b170 < i182 < pre.index(ANCHOR) < a1
NEW = [rb'\mathcal Q', rb'K_0^{\mathrm W}', rb'\mathsf o', rb'\mathsf L', rb'\mathsf v', rb'\mathsf h', rb'\mathsf c',
       rb'u_{ab}', rb'x^\mu\partial_\mu', rb'[X_l,H]', rb'\hat\Theta_{kl}', rb'\hat\Theta^{-1}']
assert all(t in payload for t in NEW), [t for t in NEW if t not in payload]
def collisions(sec):
    return [t.decode() for t in NEW if t in sec]
col = collisions(secA)
print('notation-collision (%d new symbols vs sec:status-A of PRE): ' % len(NEW) + ('CLEAN' if not col else repr(col)))
assert col == [], col
for t in NEW:
    assert t.decode() in collisions(secA + b' \\(' + t + b'\\) '), 'collision control dead for ' + t.decode()
print('CTRL-FIRED notation-collision (%d new symbols injected one at a time into a copy of sec:status-A)' % len(NEW))
# \hat\Theta itself is reused with the same meaning (operator bivector, Duflo-Moore paragraph)
assert secA.count(rb'\operatorname{Pf}\hat\Theta=\ell^2(X_2^2+X_3^2)') == 1
print('\\hat\\Theta reused: defined in sec:status-A as the operator bivector with Pf = l^2(X_2^2+X_3^2)')
# bare H: one earlier, local use in sec:status-A (functions H of y); here H is a generic operator, local to the paragraph
nH = secA.count(rb'\(H\)')
print('bare \\(H\\) in sec:status-A: %d (local use in an earlier paragraph); used here as a local generic operator' % nH)
AVOID = [rb'\lambda', rb'\sigma', rb'\mathcal D', rb'\mathsf T', rb'\mathsf a_k', rb'\mathfrak h_{\mathrm{fl}}']
present = [t.decode() for t in AVOID if t in secA]
print('symbols avoided because they are taken in sec:status-A: %s' % present)
assert len(present) == len(AVOID)
assert not any(re.search(re.escape(t) + rb'(?![A-Za-z])', payload) for t in AVOID[:5])
REUSED = [rb'With \(\varepsilon=x_k\partial_k\), the operator',
          rb'with \(S=\ell^2\operatorname{diag}(\tfrac12,-\tfrac12,0,0)\)',
          rb'\mathcal C=\frac{2\pi}{|\zeta|}=2\pi\ell\,\bigl(X_2^2+X_3^2\bigr)^{-1/2}',
          rb'Its density relative to the trace is \(h_{\mathrm P}=\mathcal C^{-2}\)',
          rb'\(W_\Theta(f)=\int',
          rb'with coefficients smooth in \((x_2,x_3)\)',
          rb'since \(\mathcal A_{4,12}\) is not unimodular',
          rb'[X_k,\mathcal Y(\psi\otimes\mathsf e)]=\mathcal Y(X_k\psi\otimes\mathsf e)',
          rb'\(\mathcal Y(1\otimes|1+\mathsf q|^{2\mathrm it}|\mathsf q|^{-2\mathrm it})\mathcal Y^*\)',
          rb'whose second variation is \(\operatorname{Tr}(\mathsf a\sum_lw_l[X_l,[X_l,\mathsf a]])/2g_{\mathrm{YM}}^2\)',
          rb'K_0=\mathrm d\Gamma_{\mathrm F}(k),\qquad k=-\frac1\ell\bigl(\pm X_0+\gamma_2X_2+\gamma_3X_3\bigr)',
          rb'\(H_{\mathrm{quad}}\) is not specified for this background',
          rb'\(S_2\) is not the Hamiltonian \(H_{\mathrm{quad}}\)',
          rb'K_0=\frac12\Theta^{-1\mu\nu}\operatorname{tr}\bigl(\hat X_\mu[\hat X_\nu,H_{\mathrm{quad}}]\bigr)']
miss = [t.decode() for t in REUSED if t not in secA]
print('reused-symbol and back-reference sources present in sec:status-A (%d): ' % len(REUSED) + ('CLEAN' if not miss else repr(miss)))
assert not miss
assert [t for t in REUSED if t not in secA.replace(rb'With \(\varepsilon=x_k\partial_k\)', b'XX')], 'reused control dead'
print('CTRL-FIRED reused-symbol check (epsilon definition removed)')

# ---- splice
post = pk.splice_before(pre, ANCHOR, payload)
pk.splice_report(pre, payload, post, ANCHOR)
i = pre.index(ANCHOR)
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:]
assert post == pre.replace(ANCHOR, payload + ANCHOR, 1)
assert len(post) == len(pre) + len(payload)
print('POST recomputed by slicing and by replace(anchor, INS+anchor): OK')
open(os.path.join(D, 'payload-r2.bin'), 'wb').write(payload)
open(os.path.join(D, 'appH-spliced-r2.tex'), 'wb').write(post)
print('INS sha1 %s %d B CRLF=%d; POST sha1 %s %d B' % (hashlib.sha1(payload).hexdigest(), len(payload),
      payload.count(b'\r\n'), hashlib.sha1(post).hexdigest(), len(post)))
print('BIB POST = PRE (no entry added): sha1 %s %d B' % (hashlib.sha1(bib).hexdigest(), len(bib)))
print('MAKE183_R2 DONE')