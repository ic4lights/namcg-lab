# guards240_r2.py -- item 240 round r2: payload_kit hygiene guards on the FINAL canonical
# bytes, with the kit's positive controls (every control must FIRE), plus the directed
# two-closer accommodation: the payload deliberately does NOT end with the standard
# closer, so the closer is pinned to the exact r2 tail bytes (including the embedded
# blank line) and 'Problem~B remains open' is registered as forbidden.
#
# RAW strings only. Run: python -I guards240_r2.py
import sys, os, hashlib

ROOT = r"C:\Users\redgi\Projects\namcg-lab@gpu"
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import payload_kit as pk

CANON = os.path.join(ROOT, "scratch", "payload240_r2_canonical.tex")
p = open(CANON, "rb").read()
assert hashlib.sha1(p).hexdigest() == "9e60554611f343c91b3d51ba8162cab6d98d0eb6"
assert len(p) == 5052
print("canonical pin OK: sha1 9e60554611f343c91b3d51ba8162cab6d98d0eb6, 5052 B")

# exact tail bytes pinned, including the embedded blank line (item-239 lineage convention)
tail = b"stationarity or to the missing step of Problem~B.\r\n\r\n"
assert p.endswith(tail) and p.count(tail) == 1
print("closer tail pinned exactly once:", repr(tail))

bib = open(os.path.join(ROOT, "bib", "namcg.bib"), "rb").read()
cfg = pk.GuardConfig(
    start=b"\\paragraph{",
    closer=tail,
    closer_token=b"add no closure to the",
    labels=None,                      # default: all chapter labels (payload has no \ref)
    cite_keys=pk.bib_keys(bib),       # non-None so the cite positive control is generated
    ascii_only=True,
    allow_new_labels=False,
    max_inline=90,
    closure_check=True,
    escape_checks=True,
    allow_inline_split=False,
    token_counts={
        b"do not solve it for a specified gluing": 1,
        b"add no closure to the": 1,
    },
    extra_forbidden=[(b"std-closer-absent", rb"Problem~B remains open")],
)
print("payload \\cite count:", p.count(b"\\cite"), "| \\ref count:", p.count(b"\\ref"))
ok = pk.check_payload(p, cfg)
print("check_payload:", ok)