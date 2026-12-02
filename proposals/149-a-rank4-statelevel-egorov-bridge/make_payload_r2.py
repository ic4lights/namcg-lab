"""Item 149 r2 payload generator (clause wording fix).  Run from the repo root:
    python proposals/149-a-rank4-statelevel-egorov-bridge/make_payload_r2.py
Pins PRE (appH, sha1+length), loads payload_src_r2.tex, runs the payload_kit guards (each with a firing
positive control), the kit's escape_survival (source vs payload backslash-command multiset) with an
injected positive control, one proposal guard (BACKSPL: the \\star command must survive; never a bare
star) with its own positive control, splices the paragraph before the unique 'Missing step' anchor of
Problem A, writes insert-r2.tex and appH-spliced-r2.tex, prints PRE/INS/POST and recomputes POST
independently by slicing.  The compile certificate is a separate kit call (see the proposal)."""
import sys, re, os, hashlib
sys.path.insert(0, 'scripts')
import payload_kit as pk

HERE = 'proposals/149-a-rank4-statelevel-egorov-bridge'
PRE_SHA1 = 'd342a745b1e42e695d76efa70a7d30d6b8c7ec2e'
PRE_BYTES = 979674
pre = pk.read('chapters/appH-microscopic-proofs.tex', sha1=PRE_SHA1, length=PRE_BYTES)
ANCHOR = b'\\paragraph{Missing step.}\r\nAn error-controlled identification of the algebraic inclusion'
assert pre.count(ANCHOR) == 1, 'anchor not unique'

src = open(os.path.join(HERE, 'payload_src_r2.tex'), 'rb').read()
payload = pk.to_crlf_payload(src)
keys = pk.bib_keys(open('bib/namcg.bib', 'rb').read())
cfg = pk.GuardConfig(closer=b'does not close Problem~A.\r\n\r\n',
                     closer_token=b'does not close Problem~A', cite_keys=keys)
pk.check_payload(payload, cfg)

diff = pk.escape_survival(src, payload)
print('escape_survival: ' + ('CLEAN' if not diff else repr(diff)))
assert not diff
# kit control for escape_survival: a payload with one backslash-Theta eaten must differ.
# Backslash bytes are spelled bytes([92]) throughout (item 144 escape-eating class).
BS = bytes([92])
mut = payload.replace(BS + b'Theta', b'Theta', 1)
assert mut != payload, 'control precondition: payload must contain backslash-Theta'
fired = bool(pk.escape_survival(src, mut))
print('CTRL-%s escape_survival (backslash-Theta -> Theta)' % ('FIRED' if fired else 'DEAD'))
assert fired


def star_guard(p):
    """Every 'star' occurrence must carry a leading backslash; a bare star is an eaten backslash
    (item 144 class). The payload uses no English word containing 'star'."""
    bad = []
    i = p.find(b'star')
    while i != -1:
        if p[max(0, i - 1):i] != BS:
            bad.append('bare-star')
        i = p.find(b'star', i + 1)
    return bad


b = star_guard(payload)
print('STAR guard: ' + ('CLEAN' if not b else repr(b)))
assert payload.count(BS + b'star') >= 1, 'control precondition: payload must contain backslash-star'
assert not b
fired = bool(star_guard(payload.replace(BS + b'star', b'star', 1)))
print('CTRL-%s STAR (backslash-star -> star)' % ('FIRED' if fired else 'DEAD'))
assert fired

post = pk.splice_before(pre, ANCHOR, payload)
i = pre.find(ANCHOR)
post2 = pre[:i] + payload + pre[i:]
assert post == post2, 'POST slice mismatch'
assert len(post) == len(pre) + len(payload)
open(os.path.join(HERE, 'insert-r2.tex'), 'wb').write(payload)
open(os.path.join(HERE, 'appH-spliced-r2.tex'), 'wb').write(post)
h = lambda x: hashlib.sha1(x).hexdigest()
print('PRE  %s / %d B' % (h(pre), len(pre)))
print('INS  %s / %d B' % (h(payload), len(payload)))
print('POST %s / %d B' % (h(post), len(post)))
print('SLICE-CHECK OK; anchor line %d (PRE)' % (pre[:i].count(b'\n') + 1))
pk.splice_report(pre, payload, post, ANCHOR)
