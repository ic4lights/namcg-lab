r"""Item 242 round r1 -- canonical payload generator.

Emits payload_242_r1.tex (new paragraph for the Problem-B ledger block, spliced
before the anchor "\paragraph{Which first law is established ...}"), then runs
the payload_kit guards with positive controls, the escape-survival check,
regression guards with injected teeth, and the splice accounting with the POST
recomputed independently by slicing.

Byte conventions (item-239 lineage): CRLF only, pure ASCII, no BOM, trailing
blank line EMBEDDED (file ends CRLF CRLF), no double blank, no trailing
whitespace, starts with \paragraph{, ends with the scoped closer.

Run:  python -I gen242_r1.py        (writes only payload_242_r1.tex)
"""
import hashlib
import importlib.util
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
CRLF = b'\r\n'

spec = importlib.util.spec_from_file_location('payload_kit', os.path.join(ROOT, 'scripts', 'payload_kit.py'))
kit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kit)

OUT = os.path.join(HERE, 'payload_242_r1.tex')
APP = os.path.join(ROOT, 'chapters', 'appH-microscopic-proofs.tex')
ANCHOR = b"\\paragraph{Which first law is established (conditional; not closure).}"

# raw bytes throughout: item-144 escape-eating class
LINES = [
    r"\paragraph{The apex radial contribution is form-selected and the sub-unit certified roots are shifted lattices (bounded positive result; not closure).}",
    r"Keep the setting of the paragraph on the per-ray heat-trace constant: the flat cone of angle \(2\pi n\), the scalar field without matrix fibre, the Wronskian-conserving jumps at the \(2n\) rays, and the representation \eqref{eq:per-ray-bessel-sum}. On the limit-circle range \(0\le\mu<1\) the radial operator at the apex has indicial exponents \(r^{1/2\pm\mu}\) after the substitution \(u=\sqrt r\,R\). The kinetic energy \(\int_0^1|u'|^2\,\mathrm dr\) is finite for \(r^{1/2+\mu}\) and infinite for \(r^{1/2-\mu}\) when \(\mu>0\), and at \(\mu=0\) the second solution \(r^{1/2}\log r\) also has infinite energy. The one-loop operator is the Friedrichs extension of the doubled-coefficient form, whose form domain consists of energy-finite functions, so the branch \(R\sim r^{\mu}\) is selected and no self-adjoint extension at the apex is free for these data. The radially traced kernel carries the factor \(I_\mu\), which behaves as \(x^{\mu}\) as \(x\to0\) and not as \(x^{-\mu}\), so the representation already uses the selected branch.",
    r"\begin{equation}",
    r"  \operatorname{tr}M(\mu)=\cos^2(\pi\mu)\Bigl(T+\frac1T\Bigr)-\frac{2(1+d^2)}{T}\sin^2(\pi\mu)",
    r"\end{equation}",
    r"with \(T=1-d^2\), so the certified roots are exactly \(\{m\pm\delta\}_{m\in\mathbb Z}\) with \(\sin(\pi\delta)=d^2/\sqrt{4+d^4}\), and the positive roots are the twisted lattice \(\{|m+\delta|\}_{m\in\mathbb Z}\). The Bessel sum over the certified roots is then the twisted uniform sum, which converges, and",
    r"\begin{equation}",
    r"  C_{\mathrm{ray}}(d)=\frac{B_2(\delta)}{2}-\frac1{12}=\frac{\delta^2}{2}-\frac{\delta}{2},",
    r"\end{equation}",
    r"where \(B_2(a)=a^2-a+1/6\). This is finite and reduces to \(\tfrac1{12}(1/n-n)\) at \(d=0\). At \(n=2\) with \(\tau=(1+d,1-d,1+d,1-d)\) the monodromy is \(M=Q^2\), the sector condition splits into \(\operatorname{tr}Q=\pm2\), and the certified set is a union of two shifted lattices, with \(\sin^2(\pi\mu)=d^4/(4+d^4)\) on the integer sector and \(\cos^2(\pi\mu)=4d^2/(4+d^4)\) on the half-integer sector; there the constant is finite and independent of the truncation to within \(1.1\times10^{-13}\). In the seven data sets checked a certified root occupies the zero cell \((0,1/(2n))\) exactly when \(\operatorname{tr}M(0)>2\), and it is that root whose radial trace stands in for the zero angular channel of the uniform cone.",
    r"These statements are for the flat cone of angle \(2\pi n\), the scalar transmission data with the recorded gluings, the representation \eqref{eq:per-ray-bessel-sum}, and the Friedrichs extension of the doubled-coefficient form. They are derived for the dilation sub-family and for the two sectors at \(n=2\); the zero-cell criterion is checked on seven families and is not proved in general; and the identification of the radially traced kernel with the Friedrichs kernel of the apex operator is established through its boundary behaviour only. They compute no area response, they supply no clause of the stationarity or of the map, and they add no closure to the missing step of Problem~B, which remains open.",
]

P = CRLF.join(s.encode('ascii') for s in LINES) + CRLF + CRLF

# regression guards: statements this package must NOT make
EXTRA = [
    (b'no-generic-completion', rb'generic certified data[^.]*converges'),
    (b'no-theorem-criterion', rb'criterion is proved in general'),
    (b'no-friedrichs-identification', rb'is the Friedrichs kernel'),
    (b'no-sqrt-mu-tightening', rb'1/\\sqrt\\mu'),
]
EXTRA_CTRL = [
    rb' x on generic certified data the sum converges y ',
    rb' x the criterion is proved in general y ',
    rb' x the kernel is the Friedrichs kernel y ',
    rb' x separations tighten like \(1/\sqrt\mu\) y ',
]

CLOSER = b'which remains open.\r\n\r\n'


def sha1(b):
    return hashlib.sha1(b).hexdigest()


def build():
    assert LINES[0].startswith(r"\paragraph{"), 'paragraph head missing'
    return P


def main():
    p = build()

    # ------------------------------- byte invariants
    assert not p.startswith(b'\xef\xbb\xbf'), 'BOM'
    assert all(c < 128 for c in p), 'non-ascii byte present'
    assert not re.search(rb'(?<!\r)\n', p), 'bare LF'
    assert not re.search(rb'\r(?!\n)', p), 'bare CR'
    assert p.endswith(b'\r\n\r\n'), 'trailing blank line not embedded'
    assert not re.search(rb'\r\n\r\n\r\n', p), 'double blank line'
    assert not re.search(rb'[ \t]\r?\n', p), 'trailing whitespace'
    print('byte invariants: ASCII-only, CRLF-only, no BOM, trailing blank embedded, no double blank, no trailing ws')
    print('PRE-build  sha1 %s  %d B  CRLF=%d  lines=%d' % (sha1(p), len(p), p.count(CRLF), p.count(CRLF) + 1))

    # -------------------------------------------------- payload_kit guards
    labels = kit.chapter_labels()
    assert b'eq:per-ray-bessel-sum' in labels, 'referenced label not defined in chapters/'
    cfg = kit.GuardConfig(
        start=b'\\paragraph{',
        closer=CLOSER,
        closer_token=b'which remains open.',
        labels=labels,
        cite_keys=None,
        ascii_only=True,
        allow_new_labels=False,
        max_inline=90,
        closure_check=True,
        escape_checks=True,
        allow_inline_split=False,
        extra_forbidden=EXTRA,
    )
    print('GuardConfig: closer %r' % cfg.closer)
    print('             closer_token %r (payload count %d); NO new label; max_inline=%d'
          % (cfg.closer_token, p.count(cfg.closer_token), cfg.max_inline))
    kit.check_payload(p, cfg, verbose=True)

    dead = []
    for (name, _rx), inj in zip(EXTRA, EXTRA_CTRL):
        h = len(p) // 2
        fired = name in kit.guards(p[:h] + inj + p[h:], cfg)
        print('CTRL-%s %s' % ('FIRED' if fired else 'DEAD', name.decode()))
        if not fired:
            dead.append(name)
    assert not dead, 'dead regression guard(s): %r' % dead
    assert kit.guards(p, cfg) == [], 'canonical payload trips a regression guard'

    # -------------------------------------------------- backslash survival
    cs = kit.escape_survival(b'', p)
    ncmd = sum(v[1] for v in cs.values())
    print('escape_survival (empty source vs payload): %d command tokens over %d distinct'
          % (ncmd, len(cs)))
    assert ncmd > 40, 'too few backslash commands (escape-eating suspect)'
    for tok in [b'\\mu', b'\\delta', b'\\operatorname', b'\\mathrm', b'\\eqref', b'\\sin', b'\\cos']:
        assert p.count(tok) > 0, 'backslash command %r eaten' % tok
    print('backslash survival: \\mu \\delta \\operatorname \\mathrm \\eqref \\sin \\cos all present')

    # -------------------------------------------------- splice accounting
    pre = open(APP, 'rb').read()
    print('PRE appH sha1 %s  %d B  CRLF=%d' % (sha1(pre), len(pre), pre.count(CRLF)))
    assert sha1(pre) == '817b678badc8904ef0369c732b73d6e44f8590b2', 'appH pin moved'
    assert len(pre) == 1376052, 'appH length pin moved'
    assert pre.count(ANCHOR) == 1, 'anchor count %d (must be 1)' % pre.count(ANCHOR)
    i = pre.index(ANCHOR)
    assert pre[i - 4:i] == CRLF * 2, 'anchor not preceded by a CRLF blank line'
    print('anchor: count 1, byte offset %d, appH line %d' % (i, kit.line_of(pre, i)))
    post = kit.splice_before(pre, ANCHOR, p)
    kit.splice_report(pre, p, post, ANCHOR)
    assert len(post) == len(pre) + len(p)
    post2 = pre[:i] + p + pre[i:]
    assert post2 == post and sha1(post2) == sha1(post), 'POST not reproduced by independent slicing'
    print('POST independently recomputed by slicing: identical')
    print('POST prediction for integration: sha1 %s  %d B  CRLF=%d  (= PRE %d B + payload %d B)'
          % (sha1(post), len(post), post.count(CRLF), len(pre), len(p)))

    open(OUT, 'wb').write(p)
    print('wrote %s  sha1 %s  %d B  CRLF=%d  lines=%d'
          % (os.path.basename(OUT), sha1(p), len(p), p.count(CRLF), p.count(CRLF) + 1))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())