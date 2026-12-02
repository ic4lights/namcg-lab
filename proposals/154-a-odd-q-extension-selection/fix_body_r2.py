# fix_body_r2.py -- one-time correction of the proposal-r2 body before payload
# embedding. Two paragraphs I had drafted with malformed inline math needed the
# authorized finding-2 wording: (a) Result item 2's parenthetical class
# identification, (b) section 2's "Class description" paragraph, replacing an
# unbalanced-math sentence and an unverified identity-W claim with the review's
# descriptions plus a direct even-phase strictness witness (one-line algebra
# under the review's chart-conjugation convention: W#(sigma) = conj(W(-sigma))).
# Raw-byte literals (item-144 lesson: no shell/heredoc escaping involved; Write
# bytes == file bytes). Each pattern must match exactly once.
import hashlib

f = 'proposal-r2-body.md'
d = open(f, 'rb').read()

old1 = rb"""   conjugation (equivalently \(\{AC_+\): \(A\) an antilinear involution of \(K_+\)\}); the \(\varphi\)-covariant class"""
new1 = rb"""   conjugation (identified with the antilinear involutions of \(K_+\), review-r1 finding 2); the \(\varphi\)-covariant
   class"""
if d.count(old1) != 1:
    raise SystemExit('old1 count %d' % d.count(old1))
d = d.replace(old1, new1, 1)

i = d.find(rb"*Class description (finding 2, replacing r1's orbit/coincidence record).*")
j = d.find(rb"orbit is a proper subfamily of \(\mathcal R\).", i)
assert i > 0 and j > i, (i, j)
j += len(rb"orbit is a proper subfamily of \(\mathcal R\).")
new2 = rb"""*Class description (finding 2, replacing r1's orbit/coincidence record).* Writing \(U=WU_0\) with \(W\) a linear
unitary of the \(+\) defect space and \(W^{\#}:=CWC\), conjugation by the chart conjugation
\((CG)(\sigma)=\overline{G(-\sigma)}\), the condition \(UC_-U=C_+\) is equivalent to \(WW^{\#}=\mathrm{id}\); the
reality-compatible class is \(\mathcal R=\{WU_0: W\ \text{unitary},\ WW^{\#}=\mathrm{id}\}\), which the review
identifies with the antilinear involutions of \(K_+\). The phase circle lies in \(\mathcal R\): for constant
\(W=e^{\mathrm i\theta}\), \(W^{\#}=e^{-\mathrm i\theta}\) so \(WW^{\#}=1\). The containment is strict, with an
elementary witness: for \(W\) acting as multiplication by \(e^{\mathrm i\theta(\sigma)}\) the conjugation computes
to \(W^{\#}(\sigma)=\overline{W(-\sigma)}=e^{-\mathrm i\theta(-\sigma)}\), so \(WW^{\#}=\mathrm{id}\) exactly when
\(\theta\) is even in \(\sigma\) - a non-constant even phase is reality-compatible and not of the form
\(e^{\mathrm i\theta}\). This supersedes r1's statement that the admissible set is the single orbit
\(\{e^{\mathrm i\theta}U_0\}\): that orbit is a proper subfamily of \(\mathcal R\)."""
d = d[:i] + new2 + d[j:]

# the section sign U+00A7 (C2 A7) crept into six cross-references; the body must
# be pure ASCII, so replace it with the ASCII form (control: must have been
# present and must be absent afterwards; an all-ASCII body would abort here)
n_sec = d.count(b'\xc2\xa7')
if n_sec == 0:
    raise SystemExit('CONTROL DEAD: no C2 A7 present - fix step vacuous')
d = d.replace(b'\xc2\xa7', b'Sec.')
print('CTRL-FIRED section-sign-ascii %d replacements' % n_sec)
assert d.count(b'\xc2\xa7') == 0

# hygiene of the body: LF only, ASCII, placeholder present once, no CR
assert b'\r' not in d and all(c < 128 for c in d)
assert d.count(b'@@PAYLOAD_SRC_R2@@') == 1
open(f, 'wb').write(d)
print('EDITS-OK body %d B sha1 %s' % (len(d), hashlib.sha1(d).hexdigest()))
# positive control: the old broken fragments must now be absent (fire on presence)
for bad in (rb'\{AC_+\)', rb'\mathrm{id\)', rb'identity corresponds to \(W=U_0\)'):
    assert d.count(bad) == 0, bad
    print('CTRL-FIRED body-fragment-removed', bad[:24])
print('ALL PASS')
