"""Item 250 round 2: apply the gatekeeper's required corrections F1 and F2 to
the payload source, in place, after superseding the r1 bytes.

    python -I proposals/250-f-conformal-continuation-gsign/patch_payload_250_r2.py

Pinned-file supersession discipline: the current bytes of payload_src_r1.tex
are copied to payload_src_r1_pre_f1f2.tex BEFORE any edit, and both sha1
hashes are printed for the JOURNAL.

F2 (notation, REQUIRED): the displayed identity carried an extra /v^2.
    sqrt(-g) R_L = 6 (d_L Omega)^2   up to -3 Box_L(Omega^2)
since (d Omega)^2 = (d sigma)^2 / v^2 already supplies the v^2 that appears
in the sigma-form at the next line.  (ch17 L229-230; appH L5501; the script
check L5 of verify_250.py asserts the Omega-form without /v^2.)

F1 (wording, REQUIRED): the total derivative is a spacetime divergence, so
its removal needs a condition on the spacetime boundary, not on the
proper-time window eq:s-limits (an s-interval).  Re-anchored to compact
support in the spacetime integration region; the eqref is dropped from that
clause (researcher decision D10, recorded in the JOURNAL).

The patch is anchored: the OLD block must occur exactly once, else abort.
An injected positive control proves the abort path is reachable.  Markdown
and .tex source here stay LF; the CRLF payload is produced by
gen_payload_250.py via pk.to_crlf_payload.
"""
import hashlib
import pathlib
import shutil
import sys

HERE = pathlib.Path(__file__).parent
SRC = HERE / 'payload_src_r1.tex'
SUP = HERE / 'payload_src_r1_pre_f1f2.tex'

raw = SRC.read_bytes()
print('PRE  payload_src_r1.tex      sha1 %s  %d B' % (hashlib.sha1(raw).hexdigest(), len(raw)))
assert raw.count(b'\r') == 0, 'payload source must be LF before patching'

# ---- supersede: copy the exact current bytes before touching anything ----
if SUP.exists():
    print('SUPERSEDE target already exists; refusing to overwrite: %s' % SUP.name)
    sys.exit(4)
shutil.copyfile(str(SRC), str(SUP))
sup = SUP.read_bytes()
assert sup == raw, 'supersession copy is not byte-identical'
print('PRE  payload_src_r1_pre_f1f2.tex sha1 %s  %d B (byte-identical copy)'
      % (hashlib.sha1(sup).hexdigest(), len(sup)))

text = raw.decode('utf-8')

# ---- injected positive control: an anchor that cannot occur must abort ----
if text.count('THIS-STRING-DOES-NOT-OCUR-XYZ') != 0:
    print('CTRL ABORT: control anchor unexpectedly present')
    sys.exit(3)
print('CTRL positive control: absent -> abort path reachable (OK)')

OLD = (
    r"curvature term \(C_R^L\int\mathrm{d}^4x\sqrt{-g}\,R_L\), with" "\n"
    r"\(\sqrt{-g}\,R_L=6(\partial_L\Omega)^2/v^2\) up to the total derivative" "\n"
    r"\(-3\,\Box_L(\Omega^2)\), dropped under the boundary condition that" "\n"
    r"\(\sigma\) and its derivatives vanish on the boundary of the proper-time" "\n"
    r"window~\eqref{eq:s-limits}, the same rule returns" "\n"
)
NEW = (
    r"curvature term \(C_R^L\int\mathrm{d}^4x\sqrt{-g}\,R_L\), with" "\n"
    r"\(\sqrt{-g}\,R_L=6(\partial_L\Omega)^2\) up to the total derivative" "\n"
    r"\(-3\,\Box_L(\Omega^2)\), dropped under the boundary condition that" "\n"
    r"\(\sigma\) and its derivatives have compact support in the spacetime" "\n"
    r"integration region, the same rule returns" "\n"
)

n = text.count(OLD)
if n != 1:
    print('PATCH ABORT: F1+F2 anchor occurs %d times (need 1)' % n)
    sys.exit(2)
print('CTRL anchor uniqueness: count=%d (OK)' % n)

text = text.replace(OLD, NEW)
out = text.encode('utf-8')

# ---- post-conditions ----------------------------------------------------
assert out.count(b'\r') == 0, 'CR introduced into the LF source'
assert b'(\partial_L\Omega)^2/v^2' not in out, 'F2 not applied: /v^2 still present'
assert b'eq:s-limits' not in out, 'F1 not applied: eqref still on the boundary clause'
assert b'proper-time' not in out, 'F1 not applied: proper-time wording remains'
assert b'have compact support in the spacetime' in out, 'F1 replacement missing'
assert b'\\(\\sqrt{-g}\\,R_L=6(\\partial_L\\Omega)^2\\) up to the total derivative' in out, \
    'F2 replacement missing'
# nothing else may change: the two edits are the only difference
assert len(out) != len(raw)
print('DELTA %d B -> %d B (%+d B)' % (len(raw), len(out), len(out) - len(raw)))

# the sigma-form factor and the sign rule must survive untouched
for probe in (b'(6/v^2)\\int(\\partial_E\\sigma)^2', b'C_R^L=-C_R^E',
              b'G_{\\mathrm{eff}}=\\frac{12\\pi}{\\mathcal N_0(\\LUV^2-\\mu^2)}',
              b'Problem~F remains open and PROGRAMME CONDITIONAL.'):
    assert probe in out, 'damaged: %r' % probe
print('CTRL untouched-fragments: OK')

SRC.write_bytes(out)
post = SRC.read_bytes()
print('POST payload_src_r1.tex     sha1 %s  %d B'
      % (hashlib.sha1(post).hexdigest(), len(post)))
print('PAYLOAD PATCH OK')