# edit_src_348_r1.py -- apply the three vocabulary edits to payload_src_348_r1.tex
# by span replacement between exact boundary bytes, with uniqueness assertions.
import hashlib

P = 'proposals/348-a-state-clause-resolvent-convergence/payload_src_348_r1.tex'
s = open(P, 'rb').read()
print('before: sha1 %s  %d B' % (hashlib.sha1(s).hexdigest(), len(s)))

# edit 1: "Moyal correction term" -> "Moyal correction"
old1 = b'every Moyal correction term vanishes'
new1 = b'every Moyal correction vanishes'
assert s.count(old1) == 1, 'edit1 anchor %d' % s.count(old1)
s = s.replace(old1, new1, 1)

# edit 2: span from "The wave-packet norms" through "constant for affine dressing), so"
b0 = b'in \\(y\\) at fixed \\(k\\ne0\\). '
b1 = b'The wave-packet norms'
b2 = b'constant for affine dressing), so'
i0 = s.index(b0)
i1 = s.index(b1, i0)
i2 = s.index(b2, i1)
assert s.count(b1) == 1 and s.count(b2) == 1, 'edit2 boundaries not unique'
# verify the span content is what we think (norm-ratio sentence)
span = s[i1:i2]
assert b'wave-packet' in span and b'packet index' in span and b'16.8' in span and b'65.9' in span and b'2.83' in span, repr(span[:120])
new_span = (b'For a sequence \\(\\phi_n\\) of\n'
            b'Schwartz symbols the ratios \\(\\|P_1\\phi_n\\|/\\|\\phi_n\\|\\) grow linearly in\n'
            b'\\(n\\) (measured on the witness: \\(16.8\\) to \\(65.9\\) for \\(n=1,\\dots,5\\),\n'
            b'against \\(2.83\\) constant for affine dressing), so')
s = s[:i1] + new_span + s[i2:]

# edit 3: "not pursued" -> "left open"
old3 = b'recorded here and not pursued.'
new3 = b'recorded here and left open.'
assert s.count(old3) == 1, 'edit3 anchor %d' % s.count(old3)
s = s.replace(old3, new3, 1)

assert b'packet' not in s, 'packet still present'
assert b'pursued' not in s, 'pursued still present'
assert b'correction term' not in s, 'correction term still present'
open(P, 'wb').write(s)
print('after:  sha1 %s  %d B  LF %d  CR %d' % (hashlib.sha1(s).hexdigest(), len(s), s.count(b'\n'), s.count(b'\r')))
print('ends single LF:', s.endswith(b'\n') and not s.endswith(b'\n\n'))
print('EDIT OK')