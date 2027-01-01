# probe_src_348_r1.py -- hygiene and pin probe for payload_src_348_r1.tex:
# EOL, ASCII, trailing whitespace, double blanks, inline-math lengths,
# display balance, start/closer, token counts, sha1, length.
import io, sys, re, hashlib
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

P = 'proposals/348-a-state-clause-resolvent-convergence/payload_src_348_r1.tex'
raw = open(P, 'rb').read()
print('bytes:', len(raw))
print('sha1:', hashlib.sha1(raw).hexdigest())
print('CR bytes:', raw.count(b'\r'))
print('LF bytes:', raw.count(b'\n'))
print('CRLF pairs:', raw.count(b'\r\n'))
print('BOM:', raw[:3] == b'\xef\xbb\xbf')
try:
    raw.decode('ascii')
    print('ASCII: yes')
except UnicodeDecodeError as e:
    print('ASCII: NO ->', e)

lines = raw.split(b'\n')
print('lines:', len(lines))
tw = [i + 1 for i, l in enumerate(lines) if l != l.rstrip()]
print('trailing-whitespace lines:', tw)
db = [i + 1 for i in range(len(lines) - 1) if lines[i] == b'' and lines[i + 1] == b'']
print('double-blank lines:', db)
print('starts with paragraph:', lines[0].startswith(b'\\paragraph{'))
print('last non-empty line:', lines[-2][:90] if lines[-1] == b'' else lines[-1][:90])
print('ends with newline:', raw.endswith(b'\n'))

# inline math lengths
text = raw.decode('ascii', errors='replace')
inline = re.findall(r'\\\((.*?)\\\)', text, re.S)
bad = [(m, len(m.encode())) for m in inline if len(m.encode()) > 90]
print('inline math count:', len(inline), ' over-90:', bad)
disp_open = len(re.findall(r'\\\[', text))
disp_close = len(re.findall(r'\\\]', text))
print('displays: open=%d close=%d' % (disp_open, disp_close))

# closer / token counts
closer = 'PROGRAMME CONDITIONAL.'
print('closer occurrences:', text.count(closer))
print('closer token occurrences:', text.count('paragraph leaves Problem~A OPEN'))
for tok in ['\\theta_0', '\\epsilon', 'Q_X', 'P_X', '\\Pi_X', 'M_\\epsilon', 'Da', '\\ref{',
            'PROGRAMME CONDITIONAL', 'CRITICAL PATH', 'OPEN', 'affine', 'subclass',
            '\\mathrm{i}', '\\nu', 'K_w', 'L(k)', 'c^{lk}', '\\star', 'def:rhoD',
            'ass:dictionary', 'sec:status-A', '\\hat X', 'Neumann', 'Schwartz',
            '\\operatorname{diag}', '\\lambda_{\\min}', 'r^*', 'q_n', 'S_i', 'B_\\epsilon']:
    print('token %-24s %d' % (tok, text.count(tok)))

# process words and forbidden patterns
for pat in [r'(?i)\b(researcher|gatekeeper|integrator|orchestrator|proposal|as proposed|this package|round)\b',
            r'(?i)Problems?~?\s*[A-Z][0-9A-Za-z-]*\b[^.]{0,40}\b(is|are)\s+(now\s+)?(closed|solved|derived|complete)\b']:
    ms = re.findall(pat, text)
    print('pattern %r -> %d' % (pat[:40], len(ms)))

# orphan names inside math
ORPH = ['rho', 'theta', 'Theta', 'alpha', 'beta', 'gamma', 'delta', 'Delta',
        'epsilon', 'varepsilon', 'tau', 'nabla', 'varpi', 'partial', 'frac',
        'sigma', 'Sigma', 'omega', 'Omega', 'ell', 'kappa', 'lambda', 'mu',
        'nu', 'zeta', 'operatorname', 'mathrm', 'mathbb', 'mathcal', 'sqrt']
mathbodies = re.findall(r'\\\((.*?)\\\)', text, re.S) + re.findall(r'\\\[(.*?)\\\]', text, re.S)
orph_hit = []
for mb in mathbodies:
    body = re.sub(r'\\(?:text|mbox|textrm|emph)\{[^}]*\}', '', mb)
    for nm in ORPH:
        if re.search(r'(?<![\\A-Za-z])' + nm + r'(?![A-Za-z])', body):
            orph_hit.append((nm, body[:60]))
print('orphan-name hits:', orph_hit[:5], 'total', len(orph_hit))

# double backslash
print('double backslash:', len(re.findall(r'(?<!\\)\\\\[A-Za-z]', text)))
# escape-tail lines
ET = re.compile(rb'(?m)^(?:ho|ight|angle|abla|ewline|oindent|onumber|eq|eqq|ightarrow|aisebox)(?![A-Za-z])')
print('escape-tail lines:', len(ET.findall(raw)))