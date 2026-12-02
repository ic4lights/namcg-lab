# -*- coding: ascii -*-
# Item 151 r2, check 4: independent byte-level audit of the payload source and
# of the LIVE appH insertion site (main checks do not import payload_kit; a
# kit cross-check is printed at the end as a secondary view).
# Checks on payload_src_r1.tex normalized to the CRLF payload form:
#  ASCII, no BOM, no bare CR/LF, no control bytes, starts with \paragraph{,
#  ends with the closer, title token exactly once, no triple blank, no
#  trailing whitespace, \[ \] and \( \) balanced, braces balanced, no \label,
#  refs only in {ass:emergent-op, ass:dictionary}, no \cite, no process words,
#  no escape-tail line starts, every inline pair closes on its own line,
#  max inline math body <= 90 bytes, no orphan (backslash-free) greek names
#  in math bodies, the isotropic-planar Gaussian profile formula pinned
#  (count 1) and the ambiguous 'product-Gaussian' phrase absent,
#  closer and title absent from LIVE appH, anchor count == 1
#  in LIVE appH with CRLFCRLF immediately before, PRE sha1/length pins.
# Positive controls (r2: 14): one injected defect per check class; each must
# be caught. Two r2 controls guard the profile pin (review-r1 major finding 1).
# Re-run (repo root):
#   python -I proposals/151-a-windowed-response-cut/check_payload_bytes_r1.py
# Expected: all PASS, all CTRL FIRED, last line 'ALL CHECKS PASS', exit 0.
import hashlib
import re

ROOT = 'C:/Users/redgi/Projects/namcg-lab@gpu/'
SRC = ROOT + 'proposals/151-a-windowed-response-cut/payload_src_r1.tex'
APPH = ROOT + 'chapters/appH-microscopic-proofs.tex'
PRE_SHA1 = 'c92e8ebec25081db01453ce50145c1e24c4eb70a'
PRE_LEN = 985546
ANCHOR = b'\\paragraph{Missing step.}\r\nAn error-controlled identification'
CLOSER = b'and they do not close Problem~A.\r\n\r\n'
TITLE = b'Windowed responses of the dictionary-free cut family'
PROFILE = b'\\chi=\\exp\\bigl(-((x_2-r_*)^2+x_3^2)/(2s^2)\\bigr)'
AMBIG = b'product-Gaussian'
REFS_OK = {b'ass:emergent-op', b'ass:dictionary'}
PROCESS = rb'(?i)\b(researcher|gatekeeper|integrator|orchestrator|proposal|as proposed|this package|round)\b'
ESCAPE_TAIL = rb'(?m)^(?:ho|ight|angle|abla|ewline|oindent|onumber|eq|eqq|ightarrow|aisebox)'
ORPHAN = rb'(?<![\\A-Za-z])(?:rho|theta|Theta|alpha|beta|gamma|delta|Delta|epsilon|varepsilon|varphi|phi|Phi|psi|Psi|chi|sigma|Sigma|omega|Omega|lambda|Lambda|zeta|ell)\b'

def to_payload(src):
    s = src.replace(b'\r\n', b'\n').rstrip(b'\n') + b'\n\n'
    return s.replace(b'\n', b'\r\n')

def audit(p):
    bad = []
    if p.startswith(b'\xef\xbb\xbf'): bad.append('bom')
    if any(c > 127 for c in p): bad.append('non-ascii')
    if re.search(rb'(?<!\r)\n', p): bad.append('bare-lf')
    if re.search(rb'\r(?!\n)', p): bad.append('bare-cr')
    if any((c < 32 and c not in (10, 13)) or c == 127 for c in p): bad.append('control-byte')
    if not p.startswith(b'\\paragraph{'): bad.append('start')
    if not p.endswith(CLOSER): bad.append('closer')
    if p.count(TITLE) != 1: bad.append('title-count')
    if re.search(rb'\r\n\r\n\r\n', p): bad.append('double-blank')
    if re.search(rb'[ \t]\r?\n', p): bad.append('trailing-ws')
    if re.search(PROCESS, p): bad.append('process-language')
    if re.search(ESCAPE_TAIL, p): bad.append('escape-tail')
    if p.count(b'\\[') != p.count(b'\\]'): bad.append('display-balance')
    if p.count(b'\\(') != p.count(b'\\)'): bad.append('inline-balance')
    if p.count(b'{') != p.count(b'}'): bad.append('brace-balance')
    if b'\\label{' in p: bad.append('new-label')
    for lab in re.findall(rb'\\(?:ref|eqref|autoref|cref)\{([^}]*)\}', p):
        if lab not in REFS_OK: bad.append('label:' + lab.decode())
    if re.search(rb'\\cite', p): bad.append('citation')
    if AMBIG in p: bad.append('product-Gaussian-phrase')
    if p.count(PROFILE) != 1: bad.append('profile-formula')
    mx = 0
    for mth in re.findall(rb'\\\((.*?)\\\)', p, re.S):
        mx = max(mx, len(mth))
    if mx > 90: bad.append('long-inline')
    for ln in p.split(b'\r\n'):
        if ln.count(b'\\(') != ln.count(b'\\)'): bad.append('inline-split'); break
    for mth in re.findall(rb'\\\((.*?)\\\)', p, re.S) + re.findall(rb'\\\[(.*?)\\\]', p, re.S):
        if re.search(ORPHAN, mth): bad.append('orphan-name'); break
    return bad, mx

def main():
    ok = True
    def say(name, passed, detail=''):
        nonlocal ok
        ok = ok and passed
        print('%-56s %s  %s' % (name, 'PASS' if passed else 'FAIL', detail))
    def ctrl(name, fired, detail=''):
        nonlocal ok
        ok = ok and fired
        print('CTRL %-53s %s  %s' % (name, 'FIRED' if fired else 'NOT-FIRED', detail))

    src = open(SRC, 'rb').read()
    pre = open(APPH, 'rb').read()
    p = to_payload(src)
    bad, mx = audit(p)
    say('PRE sha1 pin', hashlib.sha1(pre).hexdigest() == PRE_SHA1, PRE_SHA1)
    say('PRE length pin', len(pre) == PRE_LEN, '%d B' % len(pre))
    say('anchor count == 1 in LIVE appH', pre.count(ANCHOR) == 1)
    i = pre.find(ANCHOR)
    say('CRLFCRLF immediately before anchor', pre[i - 4:i] == b'\r\n\r\n',
        repr(pre[i - 30:i])[:74])
    say('closer absent from LIVE appH', pre.count(CLOSER) == 0)
    say('title token absent from LIVE appH', pre.count(TITLE) == 0)
    say('payload audit clean', not bad, repr(bad))
    say('max inline math body <= 90 B', mx <= 90, 'max %d B' % mx)
    say('displays: 3 open / 3 close', p.count(b'\\[') == 3 and p.count(b'\\]') == 3)
    say('refs exactly {ass:emergent-op, ass:dictionary}',
        sorted(set(re.findall(rb'\\ref\{([^}]*)\}', p))) == sorted(REFS_OK),
        repr(sorted(set(re.findall(rb'\\ref\{([^}]*)\}', p)))))
    say('no citation commands', b'\\cite' not in p)
    say('ends with one blank line only',
        p.endswith(b'A.\r\n\r\n') and not p.endswith(b'\r\n\r\n\r\n'))
    say('isotropic-planar profile formula pinned (count 1)', p.count(PROFILE) == 1)
    say('no ambiguous product-Gaussian phrase', AMBIG not in p)

    # positive controls: each injected defect must be caught by its class
    ctrls = [
        ('process word injected', p + b'researcher note\r\n\r\n', 'process-language'),
        ('non-ascii injected', p.replace(b'Problem~A', b'Problem~A \xe2\x80\x94'), 'non-ascii'),
        ('bare LF injected', p.replace(b'Problem~A.\r\n\r\n', b'Problem~A.\n\r\n'), 'bare-lf'),
        ('long inline injected',
         p.replace(b'\\(\\rho\\)-null', b'\\(' + b'x+' * 46 + b'x\\) \\rho-null'), 'long-inline'),
        ('new label injected', p.replace(b'\\paragraph{', b'\\label{foo}\r\n\\paragraph{'), 'new-label'),
        ('stray ref injected', p.replace(b'\\paragraph{', b'\\ref{ass:wrong}\r\n\\paragraph{'), 'label:ass:wrong'),
        ('escape-tail line injected', p.replace(b'normal distribution', b'normal\r\nhowever distribution'), 'escape-tail'),
        ('inline split injected', p.replace(b'\\(d=q s\\)', b'\\(\r\nd=q s\\)'), 'inline-split'),
        ('display unbalanced', p.replace(b'\\]\r\nPut', b'Put'), 'display-balance'),
        ('closer removed', p.replace(CLOSER, b'and that is that.\r\n\r\n'), 'closer'),
        ('orphan name injected', p.replace(b'\\(\\rho\\)-null', b'\\(rho\\)-null'), 'orphan-name'),
        ('trailing space injected', p.replace(b'the centre,\r\n', b'the centre, \r\n'), 'trailing-ws'),
        ('product-Gaussian phrase injected',
         p.replace(b'For the Gaussian window', b'For the product-Gaussian window'),
         'product-Gaussian-phrase'),
        ('profile formula removed', p.replace(PROFILE, b'\\chi=XX'), 'profile-formula'),
    ]
    for name, mut, expect in ctrls:
        got = audit(mut)[0]
        ctrl(name, expect in got,
             'caught by ' + repr(expect) if expect in got else 'got ' + repr(got))

    # secondary view: canonical kit guards (cross-check, not the authority)
    try:
        import sys
        sys.path.insert(0, ROOT + 'scripts')
        import payload_kit as pk
        cfg = pk.GuardConfig(start=b'\\paragraph{', closer=CLOSER, closer_token=TITLE,
                             labels=REFS_OK, ascii_only=True, allow_new_labels=False, max_inline=90)
        kbad = pk.guards(p, cfg)
        say('kit guards agree (cross-check)', not kbad, repr(kbad))
    except Exception as e:
        say('kit cross-check ran', False, repr(e))
    print('ALL CHECKS PASS' if ok else 'CHECKS FAILED')
    return 0 if ok else 1

if __name__ == '__main__':
    raise SystemExit(main())
