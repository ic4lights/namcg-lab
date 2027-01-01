# probe_pins_348_r1.py -- (1) verify the ANCHOR pin against live appH bytes;
# (2) compute INS pins via pk.to_crlf_payload; (3) token counts with the kit
# regex; (4) vocabulary precedent probe for the payload's wording.
import io, sys, os, re, hashlib
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk

PRE = os.path.join(ROOT, 'chapters', 'appH-microscopic-proofs.tex')
pre = open(PRE, 'rb').read()
print('PRE sha1 %s  %d B  CRLF %d' % (pk.sha1(pre), len(pre), pre.count(b'\r\n')))

ANCHOR = (b"\\paragraph{Missing step.}\r\n"
          b"Either route of the Problem~A item of Section~\\ref{sec:ch17-done}:")
print('anchor count:', pre.count(ANCHOR))
i = pre.index(ANCHOR)
print('anchor offset:', i, ' line:', pk.line_of(pre, i))
print('blank before:', pre[i - 4:i] == b'\r\n\r\n')
print('single-line paragraph count:', pre.count(b"\\paragraph{Missing step.}"))

SRC = os.path.join(ROOT, 'proposals', '348-a-state-clause-resolvent-convergence',
                   'payload_src_348_r1.tex')
src = open(SRC, 'rb').read()
print()
print('SRC sha1 %s  %d B  LF %d  CR %d' % (pk.sha1(src), len(src), src.count(b'\n'), src.count(b'\r')))
payload = pk.to_crlf_payload(src)
print('INS sha1 %s  %d B  CRLF %d' % (pk.sha1(payload), len(payload), payload.count(b'\r\n')))
print('INS formula check: SRC+%d+2 = %d ; CRLF+1 = %d'
      % (src.count(b'\n'), len(src) + src.count(b'\n') + 2, src.count(b'\n') + 1))
print('escape survival:', pk.escape_survival(src, payload))
print('payload ends with CRLF CRLF:', payload.endswith(b'\r\n\r\n'))
print('payload starts:', payload[:40])

print()
print('== token counts with the kit regex (on SRC and on payload) ==')
for tok in [rb"\theta_0", rb"\epsilon", rb"\Pi_X", rb"M_\epsilon", rb"B_\epsilon",
            rb"K_w", rb"L(k)", rb"PROGRAMME CONDITIONAL", rb"CRITICAL PATH",
            rb"OPEN", rb"def:rhoD", rb"ass:dictionary", rb"sec:status-A",
            rb"\hat X", rb"Neumann", rb"Schwartz", rb"\operatorname{diag}",
            rb"\lambda_{\min}", rb"r^*", rb"q_n", rb"S_i", rb"\nu", rb"Da",
            rb"affine", rb"subclass", rb"\\(Da\\)", rb"c^{lk}", rb"\star",
            rb"\\mathrm i", rb"16.8", rb"65.9", rb"2.83", rb"0.1236", rb"1.89"]:
    cs = len(re.findall(re.escape(tok) + b"(?![A-Za-z])", src))
    cp = len(re.findall(re.escape(tok) + b"(?![A-Za-z])", payload))
    print('%-26s src=%3d payload=%3d' % (tok.decode(), cs, cp))

print()
print('== vocabulary precedents in appH (file-wide) ==')
txt = pre.decode('utf-8', errors='replace')
for w in ['pure-gauge', 'self-adjoint', 'unbounded', 'operator-norm', 'wave-packet',
          'genuine', 'reciprocal', 'quartic', 'affine', 'packet', 'spectral',
          'moduli', 'infimum', 'rescaling', 'sphere', 'chart', 'gradient',
          'witness', 'subclass', 'relaxation', 'obstruction', 'bounded-geometry',
          'derivation', 'convergence', 'resolvent', 'kernel', 'state clause',
          'slice-generators', 'Moyal', 'sandwich', 'defect', 'potential',
          'relabelling', 'Euclidean section', 'non-degenerate', 'positive definite',
          'Darboux', 'multiplier', 'scale invariance', 'congruence', 'weighted',
          'Neumann', 'Schwartz', 'plane wave', 'plane-wave', 'central', 'chart coordinate',
          'gradient matrix', 'spectral data', 'root', 'uniformly', 'absolutely',
          'diagonal', 'zero mode', 'determinant', 'identity extends', 'surviving',
          'cancelling', 'composition', 'pointwise', 'correction term', 'vanishes',
          'measured', 'grow', 'linearly', 'unavailable', 'named', 'hypothesis',
          'recorded here', 'pursued', 'checked', 'family', 'state-of-the-Gaussian-action']:
    n = len(re.findall(re.escape(w), txt))
    flag = '' if n > 0 else '   <-- NO PRECEDENT'
    print('%-28s %4d%s' % (w, n, flag))