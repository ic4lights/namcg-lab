r"""Item 181 r1: byte-level replace-once edits with PRE pins and stale-text controls.
Run from the repo root:  python proposals/181-appF-Tent-sign-and-followups/edit181_r1.py
Writes <file>-spliced-r1.tex into the proposal folder only."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
sys.path.insert(0, HERE)
import payload_kit as pk  # noqa: E402
from edits181_r1_data import EDITS, STALE  # noqa: E402

PRE_PINS = {
    'chapters/appF-field-equation.tex': ('ccbc82a191eb9d8798be13390f9cb631c7e58624', 3333),
    'chapters/ch06-entanglement-equilibrium.tex': ('693d82a1fe35cdf7d7b74c14e2476848246f9506', 20182),
    'chapters/ch16-falsifiers.tex': ('81b2f23ed40d57bb478c0c021065f8afd3c8e0cb', 16832),
    'chapters/appD-empirical.tex': ('56f36208934f5ec06816b43c4ce7a7a250e4cf2b', 4630),
    'chapters/ch02-preliminaries.tex': ('b009e50e31263479452dde65434c37eaa74e239b', 23627),
    'chapters/ch04-vierbein-emergence.tex': ('c17edefd44ad2e8b07d4ac2388d3401071231411', 19956),
    'chapters/appC-integrator.tex': ('0a88b1f183299d732528804a08aa2fb1cd91aeb8', 7901),
}


def crlf(s):
    b = s.encode('ascii')
    assert b'\r' not in b
    return b.replace(b'\n', b'\r\n')


def spliced_name(rel):
    return os.path.join(HERE, os.path.basename(rel)[:-4] + '-spliced-r1.tex')


def build(write=True, verbose=True):
    pre, post, news = {}, {}, {}
    for rel, tag, old, new in EDITS:
        if rel not in pre:
            sha, n = PRE_PINS[rel]
            pre[rel] = pk.read(rel, sha1=sha, length=n)
            post[rel] = pre[rel]
        o, w = crlf(old), crlf(new)
        news.setdefault(rel, []).append((tag, w))
        post[rel] = pk.replace_once(post[rel], o, w)
        if verbose:
            i = pre[rel].index(o)
            print('%-5s %s  OLD PRE line %d  -%d B +%d B' % (tag, rel, pk.line_of(pre[rel], i), len(o), len(w)))
    for rel, toks in STALE.items():
        for t in toks:
            tb = t.encode('ascii')
            # positive control: the stale token must be present in PRE (guard has teeth) and absent in POST
            assert pre[rel].count(tb) >= 1, 'stale control DEAD (token not in PRE): %s %r' % (rel, t)
            assert post[rel].count(tb) == 0, 'stale text survives in POST: %s %r' % (rel, t)
            if verbose:
                print('STALE-CTRL FIRED-ON-PRE / ABSENT-IN-POST  %s  %r' % (rel, t))
    for rel in pre:
        assert post[rel].count(b'\r\n') == post[rel].count(b'\n'), 'bare LF in POST ' + rel
        assert not post[rel].startswith(b'\xef\xbb\xbf')
        if write:
            open(spliced_name(rel), 'wb').write(post[rel])
        if verbose:
            print('%s PRE %s %d B  POST %s %d B  spliced=%s' % (
                rel, pk.sha1(pre[rel]), len(pre[rel]), pk.sha1(post[rel]), len(post[rel]),
                os.path.basename(spliced_name(rel))))
    return pre, post, news


if __name__ == '__main__':
    build()
    print('EDIT181 OK')
