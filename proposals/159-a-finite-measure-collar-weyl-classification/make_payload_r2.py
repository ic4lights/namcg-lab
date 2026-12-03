#!/usr/bin/env python3
"""Item 159 r2 payload generator. Deterministic; ABORTS before any write on any
PRE drift or pin mismatch (every check precedes the first open(...,'wb')).

r2 text = r1 text plus the review-r1 scope qualifiers: rigidity "even m>=2"
(L21); complementarity "positive measure ... when m>=1" and generic-reality
"in general non-real ... possibly real at finitely many sigma" (L38-42 block);
threshold "both parities of nonzero m" (L61 block); "At even m>=2" dichotomy
change (L67 block); new m=0 data sentence (skew at lambda=n+1+c/2, defect
(0,0) since Re nu_c = 0). No other mathematics changed.

Payload: fibre Weyl thresholds under exponential deformations dmu_c = e^{c tau} dmu_0
of the recorded rank-4 A_{4,12} chart measure. Guards: live PRE sha1/size pins, the
unique two-line anchor (paragraph heading + 'An error-controlled identification';
the bare heading occurs 9 times and is never anchorable), closer counts 10 -> 11,
payload_kit guards (max inline body 53 B, no ref/cite/labels, ASCII, process-language,
closure-claim, display/inline/brace balance, token counts pinned, withdrawn forms and
status words in extra_forbidden), own per-line \\( \\) balance check, and item-144
escape-survival with pinned backslash totals. Every own guard is proven to fire by an
injected control (CTRL-FIRED lines); the kit's own controls print via check_payload.

Writes (only after ALL checks pass): payload_src_r2.tex (LF), insert-r2.tex
(CRLF, = payload_kit to_crlf_payload), appH-spliced-r2.tex = pre[:68009]+ins+pre[68009:].
Run: python -I make_payload_r2.py   (rerun: bytes identical -> idempotent)
"""
import importlib.util
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
_spec = importlib.util.spec_from_file_location(
    'payload_kit', os.path.join(ROOT, 'scripts', 'payload_kit.py'))
pk = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pk)

REL = 'chapters/appH-microscopic-proofs.tex'
PRE_SHA = '825d838a19ac7c6379bf7686568174e2679ea7fc'
PRE_SIZE = 1010337
PARA = b'\\paragraph{Missing step.}'
ANCHOR = PARA + b'\r\nAn error-controlled identification'
ANCHOR_BYTE = 68009
ANCHOR_LINE = 467
BARE_PRE = 9
CLOSER = b'do not close Problem~A.'
CLOSER_PRE = 10
CLOSER_POST = 11
MAXINLINE = 53

SRC = 'payload_src_r2.tex'
INS = 'insert-r2.tex'
POSTF = 'appH-spliced-r2.tex'

# Filled from the computed tables printed by the earlier (aborting, write-free) runs:
SRC_SHA = '3e23e6f8e35f5247e55e8eeb1be442afe48efcbd'
SRC_SIZE = 4361
BS_TOTAL = 317
INS_SHA = '99ea2c6431219a996ab11fe860c8a9a7a6993215'
INS_SIZE = 4437
POST_SHA = 'aa23b6e2ae7e7cbcd378a8f6d66f2cd9f709e602'
POST_SIZE = 1014774
TOKEN_PINS = {b'\\mu': 11, b'\\tau': 6, b'\\lambda': 21, b'\\sigma': 9, b'\\nu': 9, b'\\psi': 4, b'\\Gamma': 2, b'\\kappa': 1, b'\\dagger': 4, b'\\infty': 3, b'\\tfrac': 10, b'\\operatorname': 6, b'\\widetilde': 2, b'\\mathrm': 10, b'\\pm': 1, b'\\neq': 6}

PAYLOAD = r"""\paragraph{Fibre Weyl thresholds under exponential deformations of the chart density.}
As a comparison datum for the recorded deficiency computation, deform the chart
measure by a positive exponential in \(\tau\),
\[
d\mu_c=e^{c\tau}\,d\mu_0 ,
\]
with real parameter \(c\). The trace measure is a constant multiple of the flat chart
measure and, up to a constant, the only Hamilton-invariant density on \(\Omega\): the
deformation is a chart-level comparison datum, not a matrix trace density candidate,
and the recorded rigidity pins \(c=0\) within the matrix-derived class. The half-collar
\(\{\tau<-T\}\) has finite \(\tau\)-measure if and only if \(c>0\), the transverse
factor is unchanged, and the chart distances are untouched. The map
\(W_c\psi=e^{c\tau/2}\psi\) is unitary from \(L^2(\mu_c)\) onto \(L^2(\mu_0)\), and the
family conjugates as
\[
W_c\,G_{n,j,\lambda}\,W_c^{-1}
=(E+\lambda-\tfrac c2)\,B^{n}\,(D-\tfrac c2)^{m};
\]
the \(\mu_c\)-adjoint anti-involution is \(E^{\dagger_c}=-E-2-c\), \(B^{\dagger_c}=B\),
\(D^{\dagger_c}=-D-c\). Consequently, for \(c\neq0\) no value of \(\lambda\) makes the
original family symmetric for odd \(m\) or skew-symmetric for even \(m\ge2\), and the
recorded symmetric value \(\lambda=n+1\) is rigid to \(c=0\). A symmetric replacement
exists at every \(c\): the shifted member
\[
\widetilde G_{n,j}=(E+n+1+\tfrac c2)\,B^{n}\,(D+\tfrac c2)^{m}
\]
is symmetric for odd \(m\), skew-symmetric for even \(m\), and obeys
\(W_c\widetilde G_{n,j}W_c^{-1}=G_{n,j,n+1}\), so its defect spaces are the unitary
images of the recorded ones. Fibrewise, the defect equation
\(G_{n,j,\lambda}^{\dagger_c}\psi=\mu\psi\) with \(\mu=\pm\mathrm i\) reduces under
\(W_c\) to the recorded fibre ODE with the label shift
\(-\mathrm i\sigma\mapsto\tfrac c2-\mathrm i\sigma\):
\[
\bar q_c=4^{n}(-1)^{n}s^{n}\,(\tfrac c2-\mathrm i\sigma)^{m}\,\mathrm e^{2nt},
\qquad
\nu_c=\frac{\mu}{4^{n}(-1)^{n}s^{n}(\tfrac c2-\mathrm i\sigma)^{m}} .
\]
The number \(\nu_c\) is in general non-real when \(c\neq0\) and \(\sigma\neq0\), possibly
real at finitely many \(\sigma\); its modulus is invariant under \(\sigma\mapsto-\sigma\)
and its real part changes sign, so the surviving labels for \(\mu=+\mathrm i\) and
\(\mu=-\mathrm i\) remain complementary sets of positive measure in \((s,\sigma)\) when
\(m\ge1\). By the isometry, the squared fibre norm is
the recorded \(x=\mathrm e^{-2t}\) integral with \(\lambda\mapsto\lambda-\tfrac c2\)
and \(\nu\mapsto\operatorname{Re}\nu_c\),
\[
\int_0^\infty x^{\lambda-c/2-2}\,
e^{-(\operatorname{Re}\nu_c/n)\,x^{n}}\,\mathrm dx ,
\]
which converges if and only if \(\operatorname{Re}\nu_c>0\) and \(\lambda>1+c/2\), with
closed form
\[
w_c=\frac1n\Bigl(\frac{n}{\operatorname{Re}\nu_c}\Bigr)^{p_c/n}
\Gamma\bigl(p_c/n\bigr),
\qquad
p_c=\lambda-1-\tfrac c2 .
\]
The weight has a simple \(\Gamma\)-pole at the borderline \(\lambda=1+c/2\), where the
integral diverges logarithmically, and for \(p_c=n\), i.e. \(\lambda=n+1+c/2\), it
equals \(1/\operatorname{Re}\nu_c\) for every \(c\); at \(c=0\) the threshold and the
weight reduce to the recorded ones. For \(n\ge1\) and \(c\neq0\) the defect equation
has \(L^2(\mu_c)\) solutions exactly at \(\lambda>1+c/2\), for both parities of nonzero
\(m\), so at \(\lambda=n+1\) the defect spaces are infinite-dimensional for \(c<2n\) and
trivial for \(c\ge2n\); at \(c=0\) the statement reduces to the recorded dichotomy,
\((\infty,\infty)\) for odd \(m\) when \(\lambda>1\) and \((0,0)\) otherwise. At even
\(m\ge2\) the deformation changes that dichotomy: the defect spaces are trivial for every
\(\lambda\) at \(c=0\) and infinite-dimensional exactly at \(\lambda>1+c/2\) for
\(c\neq0\). At \(m=0\) the original family is skew-symmetric at \(\lambda=n+1+\tfrac c2\),
and \(\operatorname{Re}\nu_c\equiv0\), so its defect spaces are \((0,0)\) for every
\(\lambda\) and \(c\). The line \(\lambda=1+c/2\) and the half-collar finiteness line
\(c=0\) are independent: finite \(\tau\)-measure at \(c>0\) coexists with trivial defect
spaces at \(\lambda\le1+c/2\), and for \(c<0\) the criterion is unchanged in form. These
are exact operator identities and exact fibre integrability checks on this chart family
only, with \(c\neq0\) a comparison datum; they decide no gauge as matrix-derived, they
leave the choice of \(\kappa\) open, and they do not close Problem~A.
"""

# Withdrawn forms (dispatch): banned from payload and manuscript text.
WITHDRAWN = [
    ('withdrawn-W-hash', b' W# ', rb'W#'),
    ('withdrawn-W-bs-hash', b' W\\# ', rb'W\\#'),
    ('withdrawn-CWC', b' CWC ', rb'CWC'),
    ('withdrawn-even-sigma', b' even in sigma ', rb'even in sigma'),
    ('withdrawn-even-bsigma', b' even in \\sigma ', rb'even in \\sigma'),
    ('withdrawn-theta-even', b' theta even in sigma ', rb'theta even in sigma'),
]
STATUS_WORDS = [b'Status:', b'Priority:', b'Completion:', b'CRITICAL PATH',
                b'PROGRAMME CONDITIONAL']
TOKEN_TOKENS = [b'\\mu', b'\\tau', b'\\lambda', b'\\sigma', b'\\nu', b'\\psi',
                b'\\Gamma', b'\\kappa', b'\\dagger', b'\\infty', b'\\tfrac',
                b'\\operatorname', b'\\widetilde', b'\\mathrm', b'\\pm', b'\\neq']
BSURV = TOKEN_TOKENS + [b'\\ne', b'\\le', b'\\ge', b'\\bar', b'\\Omega',
                        b'\\mapsto', b'\\int']


class GuardFail(Exception):
    pass


def toks_count(src):
    """Same counting rule as payload_kit.guards token_counts: tok not followed by a letter."""
    return {t: len(re.findall(re.escape(t) + rb'(?![A-Za-z])', src))
            for t in TOKEN_TOKENS}


def make_cfg():
    return pk.GuardConfig(
        start=b'\\paragraph{',
        closer=CLOSER + b'\r\n\r\n',
        closer_token=CLOSER,
        labels=set(),
        cite_keys=set(),
        ascii_only=True,
        max_inline=MAXINLINE,
        extra_forbidden=([(n, rx) for n, _, rx in WITHDRAWN]
                         + [('status-word:' + w.decode('latin-1'), re.escape(w))
                            for w in STATUS_WORDS]),
        token_counts=dict(TOKEN_PINS) if TOKEN_PINS else None,
    )


def status_bad(p):
    return any(w in p for w in STATUS_WORDS)


def check_src(src):
    if src.startswith(b'\xef\xbb\xbf'):
        raise GuardFail('src-bom')
    if b'\r' in src:
        raise GuardFail('src-not-lf')
    if any(c > 127 for c in src):
        raise GuardFail('src-nonascii')
    if not src.endswith(b'\n') or src.endswith(b'\n\n'):
        raise GuardFail('src-end-not-single-lf')
    if src.count(CLOSER) != 1:
        raise GuardFail('src-closer-count:%d' % src.count(CLOSER))
    if not src.rstrip(b'\n').endswith(CLOSER):
        raise GuardFail('src-closer-not-final')


def check_inline(src):
    bodies = re.findall(rb'\\\((.*?)\\\)', src, re.S)
    if not bodies:
        raise GuardFail('no-inlines')
    mx = max(len(x) for x in bodies)
    if mx > MAXINLINE:
        raise GuardFail('long-inline:%d' % mx)
    bad = [i for i, l in enumerate(src.split(b'\n'))
           if l.count(b'\\(') != l.count(b'\\)')]
    if bad:
        raise GuardFail('unbalanced-line:%r' % bad)
    if src.count(b'\\[') != src.count(b'\\]'):
        raise GuardFail('display-balance')
    if b'\\ref' in src or b'\\cite' in src or b'\\label' in src:
        raise GuardFail('ref-cite-label-forbidden')
    return len(bodies), mx


def check_pre(pre):
    if pk.sha1(pre) != PRE_SHA:
        raise GuardFail('wrong-pre-pin')
    if len(pre) != PRE_SIZE:
        raise GuardFail('wrong-pre-size')
    if pre.count(ANCHOR) != 1:
        raise GuardFail('anchor-not-unique')
    if pre.count(PARA) != BARE_PRE:
        raise GuardFail('bare-count-drift')
    if pre.index(ANCHOR) != ANCHOR_BYTE:
        raise GuardFail('anchor-byte-drift')
    if pk.line_of(pre, ANCHOR_BYTE) != ANCHOR_LINE:
        raise GuardFail('anchor-line-drift')
    if pre.count(CLOSER) != CLOSER_PRE:
        raise GuardFail('closer-pre-count')
    if pre[ANCHOR_BYTE - 4:ANCHOR_BYTE] != b'\r\n\r\n':
        raise GuardFail('anchor-no-blank-before')


def check_escape_survival(src, ins):
    diff = pk.escape_survival(src, ins)
    if diff:
        raise GuardFail('escape-survival:%r' % diff)
    for tok in BSURV:
        if tok not in ins:
            raise GuardFail('backslash-lost:' + tok.decode('latin-1'))
    if src.count(b'\\') != BS_TOTAL:
        raise GuardFail('bslash-total:%d' % src.count(b'\\'))


def main():
    src = PAYLOAD.replace('\r\n', '\n').encode('ascii')
    toks = toks_count(src)
    if SRC_SHA == '0':
        print('COMPUTED-PINS (paste into generator, rerun; zero writes by design):')
        print("SRC_SHA = %r" % pk.sha1(src))
        print('SRC_SIZE = %d' % len(src))
        print('BS_TOTAL = %d' % src.count(b'\\'))
        print('TOKEN_PINS = {')
        for k in TOKEN_TOKENS:
            print('    %r: %d,' % (k, toks[k]))
        print('}')
        raise GuardFail('first-run-pin-computation')
    if pk.sha1(src) != SRC_SHA or len(src) != SRC_SIZE:
        raise GuardFail('src-pin-mismatch:%s/%d' % (pk.sha1(src), len(src)))
    for k in TOKEN_TOKENS:
        if TOKEN_PINS.get(k) != toks[k]:
            raise GuardFail('token-pin:%s:%s!=%d' % (k, TOKEN_PINS.get(k), toks[k]))
    if len(TOKEN_PINS) != len(TOKEN_TOKENS):
        raise GuardFail('token-pin-set-size')
    check_src(src)
    nb, mx = check_inline(src)
    if status_bad(src):
        raise GuardFail('status-words-in-src')
    for name, inj, _rx in WITHDRAWN:
        if inj.strip() in src:
            raise GuardFail('withdrawn-present:' + name)
    # PRE verified BEFORE any write: wrong-pin abort leaves no artifact on disk
    pre = open(os.path.join(ROOT, REL), 'rb').read()
    check_pre(pre)
    print('PRE %s %d B; ANCHOR unique at byte %d (PRE line %d); BARE %d; CLOSER %d'
          % (pk.sha1(pre), len(pre), ANCHOR_BYTE, ANCHOR_LINE, BARE_PRE, CLOSER_PRE))
    ins = pk.to_crlf_payload(src)
    check_escape_survival(src, ins)
    cfg = make_cfg()
    pk.check_payload(ins, cfg)          # kit guards + built-in positive controls
    fired = 0
    for name, inj, _rx in WITHDRAWN:
        if name not in pk.guards(pk._inject(ins, inj), cfg):
            raise GuardFail('dead-guard:' + name)
        fired += 1
        print('CTRL-FIRED %s' % name)
    for w in STATUS_WORDS:
        if not any(n.startswith('status-word') for n in
                   pk.guards(pk._inject(ins, b' ' + w + b' '), cfg)):
            raise GuardFail('dead-guard:status-word:' + w.decode('latin-1'))
        fired += 1
        print('CTRL-FIRED status-word:' + w.decode('latin-1'))
    if 'closer-count' not in pk.guards(ins + CLOSER + b'\r\n\r\n', cfg):
        raise GuardFail('dead-guard:closer-count')
    fired += 1
    print('CTRL-FIRED closer-count')
    if not pk.escape_survival(src, ins.replace(b'\\Gamma', b'Gamma', 1)):
        raise GuardFail('dead-guard:escape-survival')
    fired += 1
    print('CTRL-FIRED escape-survival')
    post = pk.splice_before(pre, ANCHOR, ins)
    if post.count(CLOSER) != CLOSER_POST:
        raise GuardFail('closer-post-count:%d' % post.count(CLOSER))
    if post.count(CLOSER + b'\r\n\r\n' + ANCHOR) != 1:
        raise GuardFail('blank-line-join-not-single')
    if INS_SHA == '0' or POST_SHA == '0':
        print('COMPUTED OUTS (paste, rerun; zero writes by design):')
        print("INS_SHA = %r ; INS_SIZE = %d" % (pk.sha1(ins), len(ins)))
        print("POST_SHA = %r ; POST_SIZE = %d" % (pk.sha1(post), len(post)))
        raise GuardFail('output-pins-unset')
    if pk.sha1(ins) != INS_SHA or len(ins) != INS_SIZE:
        raise GuardFail('ins-pin-mismatch:%s/%d' % (pk.sha1(ins), len(ins)))
    if pk.sha1(post) != POST_SHA or len(post) != POST_SIZE:
        raise GuardFail('post-pin-mismatch:%s/%d' % (pk.sha1(post), len(post)))
    open(os.path.join(HERE, SRC), 'wb').write(src)
    open(os.path.join(HERE, INS), 'wb').write(ins)
    open(os.path.join(HERE, POSTF), 'wb').write(post)
    for fn, want in [(SRC, src), (INS, ins), (POSTF, post)]:
        if open(os.path.join(HERE, fn), 'rb').read() != want:
            raise GuardFail('write-verify-failed:' + fn)
    print('SRC %s %d B LF; inlines %d max-body %d B' % (pk.sha1(src), len(src), nb, mx))
    print('INS %s %d B CRLF=%d bareLF=%d'
          % (pk.sha1(ins), len(ins), ins.count(b'\r\n'),
             ins.count(b'\n') - ins.count(b'\r\n')))
    print('POST %s %d B; closer %d -> %d'
          % (pk.sha1(post), len(post), CLOSER_PRE, post.count(CLOSER)))
    for l in pk.splice_report(pre, ins, post, ANCHOR):
        print('SPL ' + l)
    print('own injected controls FIRED=%d/13' % fired)
    print('VERIFY-159-R2-PAYLOAD ALL OK')
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (GuardFail, AssertionError) as e:
        print('ABORT: %s' % e)
        sys.exit(1)
