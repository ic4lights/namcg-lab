# -*- coding: utf-8 -*-
"""Item 176 r2 payload generator (r1 generator make176.py plus the review-r1 fixes; r1 files untouched).
Run from the repo root:
    python proposals/176-a-rank4-dm-second-quantization/make176_r2.py
Pins PRE (appH with items 170-174 integrated, uncommitted) and the bib; normalizes payload_src_r2.tex (from edit176_r2.py) to a CRLF
payload; runs the payload_kit guards and their positive controls, item-specific forbidden-wording guards with
controls, a backslash-survival guard with controls, required tokens with controls, a notation-collision check
against sec:status-A of PRE (items 170-174 included) with controls, reused-definition presence; guards and
appends the two bib176.bib entries; splices directly before the two-line Missing-step anchor, right after the
item-174 closer.  Writes payload-r2.bin and appH-spliced-r2.tex; the bib POST is recomputed and asserted
byte-identical to bib-spliced-r1.bib (sha1 4dedf199ac2cd2cc2a27206992862d8af826d25c), which is reused.
All byte literals containing backslashes are raw (rb'...')."""
import sys, os, re, hashlib
sys.path.insert(0, 'scripts')
import payload_kit as pk

D = 'proposals/176-a-rank4-dm-second-quantization'
PRE_SHA1, PRE_LEN = '5ad72b56adba3b04662ad1bac6bd46b6280db95f', 1089361
BIB_SHA1, BIB_LEN = '1acf6e41562218d5eaf3053f09689bea3a2ccc37', 41590
ANCHOR = (rb'\paragraph{Missing step.}' + b'\r\n' +
          rb'An error-controlled identification of the algebraic inclusion generated')
SRC_R2_SHA1 = 'f08fa03b0ab35577d2cf7b9ec441572f88bd1247'
BIB_POST_SHA1 = '4dedf199ac2cd2cc2a27206992862d8af826d25c'
PREV_TAIL = (rb'do not supply a continuum limit or treat fluctuations, and it closes nothing in Problem~A.'
             + b'\r\n\r\n' + ANCHOR)

pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_LEN)
print('PRE pin OK: sha1 %s %d B' % (PRE_SHA1, PRE_LEN))
bib = pk.read('bib/namcg.bib', sha1=BIB_SHA1, length=BIB_LEN)
print('BIB pin OK: sha1 %s %d B' % (BIB_SHA1, BIB_LEN))
assert pre.count(ANCHOR) == 1, 'anchor not unique'
assert pre.count(ANCHOR.split(b'\r\n')[0]) > 1
assert pre.count(PREV_TAIL) == 1, 'anchor not directly after the item-174 paragraph'
assert pre.count(rb'\paragraph{Duflo--Moore operator and modular flows of the rank-\(4\) representation.}') == 1
print('two-line anchor unique (single-line form has %d hits); directly preceded by the item-174 closer: OK'
      % pre.count(ANCHOR.split(b'\r\n')[0]))
src = open(os.path.join(D, 'payload_src_r2.tex'), 'rb').read()
assert hashlib.sha1(src).hexdigest() == SRC_R2_SHA1, 'payload_src_r2.tex not the edit176_r2.py output'
print('payload_src_r2.tex: sha1 %s %d B' % (hashlib.sha1(src).hexdigest(), len(src)))
payload = pk.to_crlf_payload(src)

# ---- bibliography: two entries, guarded one at a time
bibsrc = open(os.path.join(D, 'bib176.bib'), 'rb').read()
assert b'\r\n' in bibsrc and not re.search(rb'(?<!\r)\n', bibsrc) and bibsrc.endswith(b'}\r\n')
entries = [e + b'}\r\n' for e in bibsrc[:-3].split(b'}\r\n\r\n')]
entries[-1] = entries[-1]
assert len(entries) == 2 and b'\r\n'.join(entries) == bibsrc
keys = set(re.findall(rb'@\w+\{([^,]+),', bib))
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
assert bib.count(b'ArakiZsido2005') == 0 and bib.count(b'Longo2019Coherent') == 0
assert hashlib.sha1(bib_post).hexdigest() == BIB_POST_SHA1
assert bib_post == open(os.path.join(D, 'bib-spliced-r1.bib'), 'rb').read()
print('bib POST byte-identical to bib-spliced-r1.bib (reused, not rewritten)')
print('BIB PRE %d B -> POST %d B (sha1 %s); %d keys, all unique; POST = PRE + CRLF + bib176.bib'
      % (len(bib), len(bib_post), hashlib.sha1(bib_post).hexdigest(), len(allk)))

# ---- guards
FORBIDDEN = [
    ('forbid-identifies', rb'(?<!not )identif(y|ies) [^.]{0,80}with \\\(H_D'),
    ('forbid-is-HD', rb'is the (diamond )?modular Hamiltonian \\\(H_D'),
    ('forbid-derives-dict', rb'(?<!not )derives? the dictionary'),
    ('forbid-solved', rb'\b(solves|closes) Problem'),
    ('forbid-matrix-vacuum', rb'(?<!not )derived (vacuum|state) of the matrix'),
    ('forbid-vacuum-selected', rb'selects the (vacuum|state)'),
    ('forbid-diamond-claim', rb'(?<!not )the (modular )?flow of a causal diamond(?! of the emergent geometry\.)'),
    ('forbid-bare-N', rb'\\mathcal N(?![A-Za-z])'),
    ('forbid-bare-Gamma', rb'\\Gamma(?!_\{\\mathrm F\})'),
    ('forbid-phi', rb'\\phi(?![A-Za-z])'),
    ('forbid-whole-commutant', rb'(?:\A|\.\s+(?=\S))(?!They do not show)[^.]*is the whole relative commutant'),
]
cfg = pk.GuardConfig(
    closer=b'and close nothing in Problem~A.\r\n\r\n',
    closer_token=b'close nothing in Problem~A',
    cite_keys={b'ArakiZsido2005', b'Longo2019Coherent'},
    extra_forbidden=FORBIDDEN,
)
pk.check_payload(payload, cfg)
for name, inj in (('forbid-identifies', rb' which identifies the modular group with \(H_D\) '),
                  ('forbid-is-HD', rb' is the modular Hamiltonian \(H_D\) '),
                  ('forbid-derives-dict', b' this derives the dictionary '),
                  ('forbid-solved', b' this closes Problem A '),
                  ('forbid-matrix-vacuum', b' the derived vacuum of the matrix integral '),
                  ('forbid-vacuum-selected', b' the translation invariance selects the vacuum '),
                  ('forbid-diamond-claim', b' it is the flow of a causal diamond, '),
                  ('forbid-bare-N', rb' \(\mathcal N\) '),
                  ('forbid-bare-Gamma', rb' \(\Gamma(U)\) '),
                  ('forbid-phi', rb' \(\phi\) '),
                  ('forbid-whole-commutant', b' so it is the whole relative commutant ')):
    assert name in pk.guards(pk._inject(payload, inj), cfg), name + ' control did not fire'
    print('CTRL-FIRED %s (%s injected)' % (name, inj.decode().strip()))
for name, inj in (('forbid-identifies', rb' do not identify the modular group with \(H_D\) '),
                  ('forbid-bare-Gamma', rb' \(\Gamma_{\mathrm F}(U)\) '),
                  ('forbid-whole-commutant', b'. They do not show that it is the whole relative commutant. ')):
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
               (rb'\upsilon', b'\x0bpsilon'.replace(b'\x0b', b'\x0b')), (rb'\neq', b'\neq'.replace(b'\\n', b'\n')),
               (rb'\times', b'\times'.replace(b'\\t', b'\t'))):
    if a_ not in payload:
        continue
    bad = payload.replace(a_, b_, 1)
    assert pk.escape_survival(src, bad), 'escape-survival control did not fire for ' + a_.decode()
    print('CTRL-FIRED escape-survival (%s -> control byte)' % a_.decode())

# ---- required tokens (the load-bearing formulas)
REQ = (rb'\mathcal U_a=e^{-\mathrm iaX_2/\ell}',
       rb'g_f(\zeta)=\mathrm i\int_0^\infty f(\varsigma,\upsilon)\,e^{\mathrm i\varsigma\zeta_1}\,\mathrm d\varsigma',
       rb"{(\varsigma'-\varsigma+\mathrm i0)^2}",
       rb'\(\pi\int\!\!\int f_1\,\partial_\varsigma f_2\,\mathrm d\varsigma\,\mathrm d\upsilon\)',
       rb'\mathcal V(h+k)=e^{\mathrm i\operatorname{Im}\langle h,k\rangle}\,\mathcal V(h)\,\mathcal V(k)',
       rb'\langle\Psi_{\mathrm F},\mathcal V(h)\Psi_{\mathrm F}\rangle=e^{-\|h\|^2/2}',
       rb'\(\mathcal S_{\mathcal E}(h)=-\langle h,\ln\Delta_{\mathcal E}h\rangle\)~\cite{Longo2019Coherent}',
       rb'\hat P=\mathrm d\Gamma_{\mathrm F}(-X_2/\ell)\ge0',
       rb'\Delta_{\mathcal M_0}^{\mathrm it}\,\mathcal M_1\,\Delta_{\mathcal M_0}^{-\mathrm it}=\mathcal M\bigl(\mathcal U_{e^{-2\pi t}}\mathcal L\bigr)\subset\mathcal M_1\qquad(t\le0)',
       rb'in the sign convention of~\cite{ArakiZsido2005}',
       rb'\(\mathcal U_1X_0\,\mathcal U_1^*=X_0-X_2\)',
       rb'\ln\Delta_{\mathcal M_0}=\tfrac{2\pi}{\ell}\,\mathrm d\Gamma_{\mathrm F}(X_0)',
       rb'\ln\Delta_{\mathcal M_1}=\tfrac{2\pi}{\ell}\,\mathrm d\Gamma_{\mathrm F}(X_0-X_2)',
       rb'\tfrac{1}{2\pi}\bigl(\ln\Delta_{\mathcal M_1}-\ln\Delta_{\mathcal M_0}\bigr)=\hat P',
       rb'\(J_{\mathcal M_1}J_{\mathcal M_0}=\Gamma_{\mathrm F}(\mathcal U_2)\)',
       rb'\mathcal S_{\mathcal L}(g_f)=2\pi^2\!\int_{\mathbb R}\mathrm d\upsilon\int_0^\infty\varsigma\,(\partial_\varsigma f)^2\,\mathrm d\varsigma',
       rb'=-\tfrac{2\pi}{\ell}\,\langle g_f,X_2\,g_f\rangle=2\pi^2\!\int_{\mathbb R}\mathrm d\upsilon\int_0^\infty(\partial_\varsigma f)^2\,\mathrm d\varsigma',
       rb'\(f_{\mathcal T}(\varsigma,\upsilon)=f(\varsigma/(1+\varsigma),\upsilon)\)',
       rb'\(\mathcal L_{(0,1)}=\mathcal T^*\mathcal L\)',
       rb"\(\mathcal M(\mathcal L_{(0,1)})\subset\mathcal M_1'\cap\mathcal M_0\)",
       rb'by the flow of \(2\pi\varsigma(1-\varsigma)\partial_\varsigma\)',
       rb'\ln\Delta_{\mathcal L_{(0,1)}}=\frac{2\pi}{\ell}\Bigl(X_0-X_2^{-1}X_0\,(X_0-\mathrm i\ell)\Bigr)',
       rb'\int_0^1\varsigma(1-\varsigma)\,(\partial_\varsigma f)^2',
       rb'[X_0,C_{(0,1)}]=-\mathrm i\ell\,C_{(0,1)}', rb'[X_2,C_{(0,1)}]=-2\mathrm i\ell X_0',
       b'the Bose functor and', b'is the Fock vacuum', b'It is not derived from the matrix integral',
       b'selects no state of the Weyl algebra', b'They do not show that',
       rb'with \(H_D\) of Definition~\ref{def:rhoD} or with \(U_{\mathrm{ent}}\) of Definition~\ref{def:Uent}',
       b'they give no error control')
missing = [t for t in REQ if t not in payload]
print('required-tokens (%d): ' % len(REQ) + ('CLEAN' if not missing else repr(missing)))
assert not missing
for a_, b_ in ((rb'(t\le0)', rb'(t\ge0)'), (rb'=X_0-X_2\)', rb'=X_0+X_2\)'), (rb'-2\mathrm i\ell X_0', rb'2\mathrm i\ell X_0'),
               (rb'(1+\varsigma)', rb'(1-\varsigma)'), (rb'(X_0-\mathrm i\ell)\Bigr)', rb'(X_0+\mathrm i\ell)\Bigr)'),
               (b'It is not derived', b'It is derived'), (rb'e^{-\|h\|^2/2}', rb'e^{-\|h\|^2}')):
    assert any(t not in payload.replace(a_, b_) for t in REQ), 'required-token control dead: ' + a_.decode()
    print('CTRL-FIRED required-tokens (%s -> %s)' % (a_.decode(), b_.decode()))
# ---- r2: review-r1 fixes present exactly once, r1 wording absent (stale-text guards with controls)
REQ2 = (rb'is \(\mathrm d\Gamma_{\mathrm F}\) of \(2\pi\) times the Weyl quantization',
        rb'On the \(g_f\) with \(f\) supported in \((0,1)\times\mathbb R\), which the modular group leaves invariant and which therefore form a core for its generator, and with \(X_2\) invertible on \(\mathcal H_-\),',
        rb'the operators \(X_2\), \(X_0\) and \(C_{(0,1)}\) leave the span of the \(g_f\) invariant, act there on \(f\) as \(-\mathrm i\ell\,\partial_\varsigma\), \(-\mathrm i\ell\,\varsigma\partial_\varsigma\) and \(-\mathrm i\ell\,\varsigma^2\partial_\varsigma\), and satisfy on it',
        rb'is a function of the matrices on \(\mathcal H_-\), fixed by \(\mathcal L\) and \(\mathcal U_a\) through the kernel above, but it is not in the span')
STALE = (b'is the second quantization of', rb'On \(\mathcal H_-\), where \(X_2\) is invertible,',
         rb'\(X_0\), \(X_2\) and \(C_{(0,1)}\) satisfy' + b'\r\n',
         rb'on \(\mathcal H_-\), but it is not in the span')
def r2check(p):
    return [t for t in REQ2 if p.count(t) != 1] + [t for t in STALE if t in p]
bad2 = r2check(payload)
print('r2 tokens (%d required once, %d stale absent): ' % (len(REQ2), len(STALE)) + ('CLEAN' if not bad2 else repr(bad2)))
assert not bad2
for t in STALE:
    assert r2check(payload + t), 'stale control dead'
for t in REQ2:
    assert r2check(payload.replace(t, b'', 1)), 'req2 control dead'
print('CTRL-FIRED r2 stale-text (each r1 phrase re-injected) and r2 required (each fix removed)')
refs = re.findall(rb'\\ref\{([^}]*)\}', payload)
labs = pk.chapter_labels()
assert sorted(set(refs)) == [b'def:Uent', b'def:rhoD'] and all(r in labs for r in refs)
assert b'no-such-label' not in labs
print('refs %s all defined in chapters/ (control: no-such-label undefined)' % [r.decode() for r in refs])
cites = re.findall(rb'\\cite\{([^}]*)\}', payload)
print('citations in payload: %s' % [c.decode() for c in cites])
assert sorted(set(cites)) == [b'ArakiZsido2005', b'Longo2019Coherent'] and len(cites) == 3

# ---- notation collision against sec:status-A of PRE (items 170-174 included)
a0 = pre.index(rb'\section{Problem A: matrix-to-modular map}')
a1 = pre.index(rb'\section{Problem B: replica Ward identity}')
secA = pre[a0:a1]
b174 = pre.index(rb'\paragraph{Duflo--Moore operator and modular flows of the rank-\(4\) representation.}')
b170 = pre.index(rb'\paragraph{Remainder bounds for products of general symbols on the rank-\(4\) chart.}')
assert a0 < b170 < b174 < pre.index(ANCHOR) < a1
NEW = [rb'\mathcal U', rb'\upsilon', rb'\mathcal F', rb'\Psi_{\mathrm F}', rb'\Gamma_{\mathrm F}', rb'\mathrm d\Gamma',
       rb'\mathcal V', rb'\mathcal M', rb'\mathcal E', rb'\mathcal S', rb'\hat P', rb'\mathcal T', rb'f_{\mathcal T}',
       rb'\mathcal L_{(0,1)}', rb'C_{(0,1)}', rb'\mathfrak{sl}', rb'g_f', rb'f_1', rb'f_2']
def collisions(sec):
    return [t.decode() for t in NEW if t in sec]
col = collisions(secA)
print('notation-collision (%d new symbols vs sec:status-A of PRE): ' % len(NEW) + ('CLEAN' if not col else repr(col)))
EXPECTED = []
assert col == EXPECTED, col
for t in (rb'\mathcal U', rb'\upsilon', rb'\hat P', rb'C_{(0,1)}', rb'\Psi_{\mathrm F}'):
    assert t.decode() in collisions(secA + b' \\(' + t + b'\\) '), 'collision control dead for ' + t.decode()
print('CTRL-FIRED notation-collision (\\mathcal U, \\upsilon, \\hat P, C_{(0,1)}, \\Psi_F injected into a copy of sec:status-A)')
AVOID = [rb'\mathcal N', rb'\mathcal W', rb'\mathcal R', rb'\sharp']
present = [t.decode() for t in AVOID if t in secA]
inpay = [t.decode() for t in AVOID if t in payload]
print('avoided sec:status-A symbols present there: %s; in payload: %s' % (present, inpay or 'none'))
assert not inpay and len(present) == len(AVOID)
REUSED = [rb'Let \(\mathcal H_-\) be the spectral subspace of \(X_2\) for \((-\infty,0)\)',
          rb'Let \(\mathcal L\subset\mathcal H_-\) be the closed real span of the functions',
          rb'\(\Delta_{\mathcal L}^{\mathrm it}=e^{2\pi\mathrm itX_0/\ell}\)',
          rb'e^{2\pi\mathrm itX_0/\ell}\,e^{-\mathrm iaX_2/\ell}\,e^{-2\pi\mathrm itX_0/\ell}=e^{-\mathrm i\,e^{-2\pi t}aX_2/\ell}',
          rb'Let \(J_{\mathcal L}\) be complex conjugation of functions of \(\zeta\)',
          rb'E_0=\zeta\cdot\nabla+1', rb'E_2=\mathrm i\zeta_1', rb'X_k=\mathrm i\ell E_k', rb'x_0=-\ell\,\zeta\cdot p',
          rb'D_k=\Theta_{kl}(x)\partial_l', rb'whose unitaries act on \(\Omega\) by the flow of \(D_2\)']
miss = [t.decode() for t in REUSED if t not in secA]
print('reused-symbol definitions present in sec:status-A (%d): ' % len(REUSED) + ('CLEAN' if not miss else repr(miss)))
assert not miss
assert [t for t in REUSED if t not in secA.replace(rb'E_2=\mathrm i\zeta_1', b'XX')], 'reused control dead'
print('CTRL-FIRED reused-symbol check (E_2 definition removed)')

# ---- splice
post = pk.splice_before(pre, ANCHOR, payload)
pk.splice_report(pre, payload, post, ANCHOR)
i = pre.index(ANCHOR)
assert post[:i] == pre[:i] and post[i + len(payload):] == pre[i:]
assert post == pre.replace(ANCHOR, payload + ANCHOR, 1)
assert post.count(PREV_TAIL.replace(ANCHOR, b'')) == 1
print('POST recomputed by slicing and by replace(anchor, INS+anchor): OK')
print('INS sha1 %s %d B CRLF=%d; POST sha1 %s %d B' % (hashlib.sha1(payload).hexdigest(), len(payload),
      payload.count(b'\r\n'), hashlib.sha1(post).hexdigest(), len(post)))
open(os.path.join(D, 'payload-r2.bin'), 'wb').write(payload)
open(os.path.join(D, 'appH-spliced-r2.tex'), 'wb').write(post)
print('wrote payload-r2.bin, appH-spliced-r2.tex (bib-spliced-r1.bib reused)')
