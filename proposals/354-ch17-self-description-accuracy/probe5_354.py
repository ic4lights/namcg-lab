"""Proposal 354 probe 5: the ch17 problem/status inventory and the appH pin,
so the Status-label section reports measured figures rather than quoted ones.
"""
import os
import re
import hashlib

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
out = []


def emit(s=""):
    out.append(s)
    print(s)


def rd(rel):
    with open(os.path.join(ROOT, rel.replace("/", os.sep)), "rb") as f:
        return f.read()


c17 = rd("chapters/ch17-agenda.tex").decode("utf-8").split("\r\n")
emit("=== ch17 problem paragraphs and their stated status line ===")
cur = None
for i, l in enumerate(c17, 1):
    m = re.match(r"\\paragraph\{(Problem [A-Z0-9]+[^}]*)\}", l)
    if m:
        cur = (i, m.group(1))
        emit("L%-5d %s" % (i, l.strip()[:90]))
        continue
    if cur and l.strip().startswith("\\emph{"):
        emit("        L%-5d %s" % (i, l.strip()[:100]))
        cur = None

emit()
emit("=== ch17 label-string counts (PRE) ===")
pre = rd("chapters/ch17-agenda.tex")
for s in [b"OPEN", b"CRITICAL PATH", b"PROGRAMME CONDITIONAL", b"COMPLETION",
          b"Status:", b"Priority:", b"Completion:"]:
    emit("  %-22s %d" % (s.decode(), pre.count(s)))

emit()
emit("=== appH current pin (the verify report's pin is stale) ===")
h = rd("chapters/appH-microscopic-proofs.tex")
emit("  bytes=%d sha1=%s CRLF=%d bareLF=%d lines=%d"
     % (len(h), hashlib.sha1(h).hexdigest(), h.count(b"\r\n"),
        len(re.findall(rb"(?<!\r)\n", h)), len(h.split(b"\r\n"))))
emit("  verify-pass5-major.md L507-L509 recorded: 1885536 B, sha1")
emit("  5e68dd9d80bbf9fbd7120147bc2b0f86c6f0af56, 12013 CRLF lines.")
emit("  ledger L11457 records POST-352: 1886101 B, sha1")
emit("  2facdcda4aeea6198a92bbae25f39228d3232d27, 12023 CRLF, 0 bare LF.")

emit()
emit("=== ch17 + appE + appL current pins ===")
for rel in ["chapters/ch17-agenda.tex", "chapters/appE-rar-bridge.tex",
            "chapters/appL-coupling.tex"]:
    b = rd(rel)
    emit("  %-38s %7d B sha1=%s CRLF=%d bareLF=%d"
         % (rel, len(b), hashlib.sha1(b).hexdigest(), b.count(b"\r\n"),
            len(re.findall(rb"(?<!\r)\n", b))))

emit()
emit("=== git: is ch17 / appE / appL modified in the working tree? ===")
import subprocess
r = subprocess.run(["git", "status", "--porcelain", "--",
                    "chapters/ch17-agenda.tex", "chapters/appE-rar-bridge.tex",
                    "chapters/appL-coupling.tex", "chapters/appH-microscopic-proofs.tex"],
                   cwd=ROOT, capture_output=True, text=True)
emit("  " + (r.stdout.strip() or "(clean for these four paths)"))

with open(os.path.join(os.path.dirname(__file__), "probe5_354.out"), "w", encoding="utf-8") as f:
    f.write("\n".join(out) + "\n")