"""Fill proposal-r1.md from proposal-r1.template.md using the EDITS strings of anchor_check_281.py.

Guarantees that the LaTeX quoted in the proposal is byte-identical (LF) to the text the guard checks.
Run: python build_proposal_281.py
"""
import contextlib
import importlib.util
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("ac", os.path.join(HERE, "anchor_check_281.py"))
mod = importlib.util.module_from_spec(spec)
buf = io.StringIO()
try:
    with contextlib.redirect_stdout(buf):
        spec.loader.exec_module(mod)
except SystemExit as e:
    if e.code != 0:
        print(buf.getvalue())
        sys.exit("guard failed; proposal not built")

tpl = open(os.path.join(HERE, "proposal-r1.template.md"), encoding="utf-8").read()
for key, (_f, anchor, payload) in mod.EDITS.items():
    for tag, val in (("ANCHOR", anchor), ("PAYLOAD", payload)):
        marker = f"@@{tag}:{key}@@"
        assert tpl.count(marker) == 1, marker
        tpl = tpl.replace(marker, val)
assert "@@" not in tpl, "unfilled marker"
with open(os.path.join(HERE, "proposal-r1.md"), "w", encoding="utf-8", newline="\n") as fh:
    fh.write(tpl)
print("proposal-r1.md written,", len(tpl.encode("utf-8")), "bytes")
