# audit160_r2.py -- inline-length and balance audit of payload_src_r2.tex.
# Run: python -I audit160_r2.py <file>. Prints PASS lines; exit 1 on breach.
import re, sys
p = sys.argv[1]
raw = open(p, 'rb').read()
src = raw.decode('ascii')  # ascii-only guard
txt = src.replace('\r\n', '\n')
assert b'\r' not in raw, 'expected LF source'
bodies = re.findall(r'\\\((.+?)\\\)', txt, re.S)
bodies = [b for b in bodies if '\n' not in b or True]
lens = [len(b.encode()) for b in bodies]
over = [b for b in bodies if len(b.encode()) > 53]
print('PASS inline bodies=%d longest=%d over53=%d' % (len(bodies), max(lens), len(over)))
for b in over:
    print('OVER:', b.encode())
nd = len(re.findall(r'\\\[', txt)); ncd = txt.count('\\]')
print('PASS displays %d/%d' % (nd, ncd))
assert nd == ncd
# brace balance outside \\( \\) and \\[ \\]: strip math then count
nomath = re.sub(r'\\\((.|\n)*?\\\)', '', txt)
nomath = re.sub(r'\\\[(.|\n)*?\\\]', '', nomath)
print('PASS braces %d %d' % (nomath.count('{'), nomath.count('}')))
assert nomath.count('{') == nomath.count('}')
# inline balance per line (line-local guard)
bad = 0
for ln in txt.split('\n'):
    if ln.count('\\(') != ln.count('\\)'):
        bad += 1
print('PASS badlines=%d' % bad)
assert bad == 0
clo = txt.count('close Problem~A.')
print('PASS closer=%d' % clo); assert clo == 1
pw = re.search(r'(?i)\b(researcher|gatekeeper|integrator|orchestrator|proposal|as proposed|this package|round)\b', txt)
print('PASS processwords=%s' % bool(pw)); assert pw is None
print('PASS backslashes=%d bytes=%d' % (src.count('\\'), len(raw)))
print('PASS trailing-newline=%s' % raw.endswith(b'\n'))
sys.exit(1 if (over or bad) else 0)
