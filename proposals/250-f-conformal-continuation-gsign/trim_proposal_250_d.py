"""Final trim: two anchored prose shortenings to land under the 25 KB cap.
No mathematics, no payload text, no anchor text is changed.
"""
import hashlib
import pathlib
import sys

P = pathlib.Path(__file__).with_name('proposal-r1.md')
raw = P.read_bytes()
text = raw.decode('utf-8')
print('PRE  sha1 %s  %d B' % (hashlib.sha1(raw).hexdigest(), len(raw)))

if text.count('THIS-STRING-DOES-NOT-OCUR-XYZ') != 0:
    print('CTRL ABORT')
    sys.exit(3)

OLD1 = (
    "   confirm zero Overfull `\\hbox` above 2pt; the payload obeys the\n"
    "   right-margin rule (long expressions are displays; the longest inline math\n"
    "   body is 70 bytes against the kit's 90-byte limit).\n"
)
NEW1 = (
    "   confirm zero Overfull `\\hbox` above 2pt; the payload obeys the\n"
    "   right-margin rule (long expressions are displays).\n"
)

OLD2 = (
    "   `13063fed2770c2fb4d1c0144194d463a05bfb258`, 1400946 B. Another chain may\n"
    "   have moved the anchor; `gen_payload_250.py` asserts the pin and fails\n"
    "   loudly rather than splicing into a changed file.\n"
)
NEW2 = (
    "   `13063fed2770c2fb4d1c0144194d463a05bfb258`, 1400946 B, re-verified\n"
    "   after the certificate run. `gen_payload_250.py` asserts the pin and\n"
    "   fails loudly rather than splicing into a changed file.\n"
)

for i, (old, new) in enumerate([(OLD1, NEW1), (OLD2, NEW2)], 1):
    n = text.count(old)
    if n != 1:
        print('PATCH ABORT: S%d anchor occurs %d times (need 1)' % (i, n))
        sys.exit(2)
    text = text.replace(old, new)
    print('S%d applied: %+d B' % (i, len(new) - len(old)))

out = text.encode('utf-8')
assert out.count(b'\r') == 0, 'CR found'
for probe in (b'C_R^L=-C_R^E', b'G_{\\mathrm{eff}}=\\frac{12\\pi',
              b'payload_src_r1.tex', b'appH-spliced.tex',
              b'Problem~F remains open and PROGRAMME CONDITIONAL.'):
    assert probe in out, 'damaged: %r' % probe
P.write_bytes(out)
print('POST sha1 %s  %d B  (= %.2f KB)  %s' % (
    hashlib.sha1(out).hexdigest(), len(out), len(out) / 1024,
    'UNDER 25 KB' if len(out) < 25600 else 'STILL OVER'))
sys.exit(0 if len(out) < 25600 else 1)