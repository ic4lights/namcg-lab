# -*- coding: utf-8 -*-
"""Round 2: byte-level edits payload_src_r1.tex -> payload_src_r2.tex (exactly-once replacements; r1 file untouched).
TeX backslashes are written as '@' here and converted to bytes([92]); '@' does not occur in the payload.
F1: tau relation stated with its symbolic general-jet verification; closing check sentence rewritten accordingly.
F2: constant-b statement and compact-support condition in the independence sentence.
F3: Y carriers include E_s through its R_G/4 part (explicit tangential term of the item-211 E_s formula).
F4: "56" refers to the space of second-order jets at the point (inside the rewritten closing check sentence)."""
import os, re, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'payload_src_r1.tex')
DST = os.path.join(HERE, 'payload_src_r2.tex')
BS = bytes([92])
T = lambda s: s.encode('ascii').replace(b'@', BS)
src = open(SRC, 'rb').read()
assert hashlib.sha1(src).hexdigest() == 'ea7143e4580a4de4dee923b2afa56d6b568dddb3' and len(src) == 9108, 'r1 source pin'
assert b'@' not in src and b'#' not in src

EDITS = [
    ('F1-tau',
     T('carried to the fibre by @(a^@mu@mapsto a^@mu@omega_{@mu@nu}@), exact arithmetic at the backgrounds stated below gives @(@mathsf D[@tau_@Omega]=-@mathsf D[R_{ijij}]@);'),
     T('carried to the fibre by @(a^@mu@mapsto a^@mu@omega_{@mu@nu}@), one has @(@mathsf D[@tau_@Omega]=-@mathsf D[R_{ijij}]@) at every point of @(@Sigma@) and on every radial block background;')),
    ('F2-indep',
     T("The three are independent: @(@delta@omega_{34}=@psi+@tfrac12r^2@chi@), with @(@psi@), @(@chi@) of compact support on @(@Sigma@), obtained from @(@varpi_4@) and a term of @(@varpi_2@) that vanishes at @(x^1=0@) and restores @(@delta@rho=0@), has @(@delta a=-2b@psi@) and @(@Delta_@perp@delta@omega_{34}=2@chi@); so @(@mathsf Y@) is independent of the other two, and @(@mathsf A@), @(@mathsf Z@) are independent when @(F'(0)@neq0@) and @(R_@Sigma@) is not constant."),
     T('Since @(@Delta_@perp@delta@omega_{34}=@partial_3d_4-@partial_4d_3@) on @(@Sigma@), constant @(b@) gives @(@mathsf Y=0@), and also @(@mathsf Z=0@) since then @(R_@Sigma=0@). For nonconstant @(b@) the three are independent: @(@delta@omega_{34}=@psi+@tfrac12r^2@chi@), with @(@psi@), @(@chi@) of compact support on @(@Sigma@) and @(@int@chi@,@mathrm dx^3=0@) for every @(x^4@), so that @(@chi=@partial_3v@) with @(v@) of compact support, obtained from @(@varpi_4@) and a term of @(@varpi_2@) that vanishes at @(x^1=0@) and restores @(@delta@rho=0@), has @(@delta a=-2b@psi@), @(@Delta_@perp@delta@omega_{34}=2@chi@), @(d_3=0@) and @(d_4=2v@), hence compact @(d_@gamma@), and#NL#'
       '@[#NL#  @mathsf Y=-@frac{2}{F(0)^2}@int_@Sigma v@,@partial_3b@,@mathrm d^2x ,#NL#@]#NL#'
       "which is nonzero for a suitable @(v@), with @(x^3@) and @(x^4@) exchanged if @(@partial_3b@) vanishes identically; so @(@mathsf Y@) is independent of the other two, and @(@mathsf A@), @(@mathsf Z@) are independent when @(F'(0)@neq0@) and @(R_@Sigma@) is not constant.")),
    ('F3-carriers',
     T('The datum @(@mathsf Y@) is therefore carried only by @(R_G@), by @(R_{ijij}@) through @(W@), and by @(@tau_@Omega@).'),
     T('The datum @(@mathsf Y@) is therefore carried only by @(R_G@) (also through @(E_s@), whose datum is @(@tfrac14@mathsf D[R_G]+@tfrac14@partial_@gamma@ln b@,@partial_@gamma(@delta a/b^2)@)), by @(R_{ijij}@) and by @(@tau_@Omega@).')),
    ('F1F4-checks',
     T('The pointwise formulas were checked in exact rational arithmetic at eight radial backgrounds, on directions whose jets span the space of closed first-order directions with @(@delta@rho=0@) at the point (of dimension @(56@)), so that at each of these backgrounds they hold for every such direction;'),
     T('The pointwise formulas, including the one for @(@tau_@Omega@), were checked in exact symbolic arithmetic at a point of @(@Sigma@), with general jets of @(F@) and @(b@), on a basis of the space of second-order jets at the point of closed first-order directions with @(@delta@rho=0@), which has dimension @(56@); the data are linear in these jets, so the formulas hold for every such direction on every radial block background;')),
]
for tag, old, new in EDITS:
    assert b'#NL#' not in old
    new = new.replace(b'#NL#', bytes([10]))
    assert src.count(old) == 1, (tag, src.count(old))
    assert src.count(new) == 0
    src = src.replace(old, new, 1)
    print('applied %-12s %+d B' % (tag, len(new) - len(old)))
assert b'@' not in src and bytes([13]) not in src and all(c < 128 for c in src)
for ch in (0, 7, 8, 9, 11, 12, 13):
    assert bytes([ch]) not in src.replace(b'\n', b''), 'control byte %d' % ch
open(DST, 'wb').write(src)
print('payload_src_r2.tex %d B sha1 %s' % (len(src), hashlib.sha1(src).hexdigest()))
