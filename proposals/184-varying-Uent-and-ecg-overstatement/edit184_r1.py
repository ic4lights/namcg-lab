"""Item 184 r1: byte-level replace-once edits for ch11, ch10, ch08.

Run from the repository root:  python proposals/184-varying-Uent-and-ecg-overstatement/edit184_r1.py
Writes only <file>-spliced-r1.tex inside the proposal folder.
"""
import os, sys, hashlib

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'payload_src_r1.tex')
CRLF = b'\r\n'

PINS = {
    'chapters/ch11-conservation.tex': 'ccb796f5ddebb7abc561b27c4172ded77806b827',
    'chapters/ch10-lorentz-locking.tex': '13aa049fead9528eaab0afeeac36d6d820813061',
    'chapters/ch08-heat-kernel.tex': 'fe313f3480ca550f8d82fa8d2f1f38f002bdb2be',
}


def parse_src(path=SRC):
    """Return [(relpath, old_bytes, new_bytes)] with CRLF joins and no trailing newline."""
    raw = open(path, 'rb').read().replace(CRLF, b'\n')
    items, cur, mode, buf = [], None, None, {b'OLD': [], b'NEW': []}
    for ln in raw.split(b'\n'):
        if ln.startswith(b'@@ FILE '):
            cur = ln[8:].decode('ascii'); buf = {b'OLD': [], b'NEW': []}; mode = None
        elif ln in (b'@@ OLD', b'@@ NEW'):
            mode = ln[3:]
        elif ln == b'@@ END':
            items.append((cur, CRLF.join(buf[b'OLD']), CRLF.join(buf[b'NEW'])))
            cur = mode = None
        elif mode is not None:
            buf[mode].append(ln)
    assert len(items) == 3, items
    return items


def stale_controls(pre, post, old, new):
    """old once in PRE and absent in POST; new absent in PRE and once in POST; teeth: mutated old must fail."""
    assert pre.count(old) == 1 and post.count(old) == 0, 'stale old text'
    assert pre.count(new) == 0 and post.count(new) == 1, 'new text count'
    try:
        pk.replace_once(pre, old + b'X', new)
    except AssertionError:
        fired = True
    else:
        fired = False
    assert fired, 'replace-once control DEAD'
    try:
        pk.replace_once(post, old, new)
    except AssertionError:
        refired = True
    else:
        refired = False
    assert refired, 'idempotence control DEAD (old text still present in POST)'
    return True


def run(write=True):
    out = {}
    for rel, old, new in parse_src():
        pre = pk.read(rel, sha1=PINS[rel])
        assert pre.count(old) == 1, '%s: anchor count %d' % (rel, pre.count(old))
        line = pk.line_of(pre, pre.index(old))
        post = pk.replace_once(pre, old, new)
        stale_controls(pre, post, old, new)
        # the change is confined to the replaced span
        i = pre.index(old)
        assert post[:i] == pre[:i] and post[i + len(new):] == pre[i + len(old):]
        assert post.count(b'\r\n') == pre.count(b'\r\n') + new.count(b'\r\n') - old.count(b'\r\n')
        print('%s PRE  sha1 %s %d B' % (rel, pk.sha1(pre), len(pre)))
        print('%s POST sha1 %s %d B  (old at PRE line %d, %d->%d lines)' % (
            rel, pk.sha1(post), len(post), line, old.count(CRLF) + 1, new.count(CRLF) + 1))
        print('CTRL-FIRED replace-once/stale/idempotence %s' % rel)
        name = os.path.basename(rel).replace('.tex', '-spliced-r1.tex')
        if write:
            open(os.path.join(HERE, name), 'wb').write(post)
        out[rel] = (pre, post, old, new, name)
    return out


if __name__ == '__main__':
    run()
