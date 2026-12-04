#!/usr/bin/env python3
"""Apply the 2026-12-04 execution-timeout directive to the guard-protected files.

The author directive (2026-12-04: every computation runs under a hard cap;
stalled shells are killed at a fixed <=10-min deadline; see
scripts/run_capped.py) must live in CLAUDE.md and the four heavy-computation
agent definitions, which .claude/hooks/guard.py keeps author-edits-only. This
script carries the exact insertions so the author applies them with one
audited command:

  python scripts/apply_timeout_patch.py --check   # verify anchors, write nothing
  python scripts/apply_timeout_patch.py           # apply; re-running SKIPs

Every anchor must occur exactly once (else the file aborts untouched, nothing
partially written). Per-file EOL is detected and preserved; a mixed-EOL file
aborts. Files already carrying the directive are SKIPped (idempotent).
Review afterwards with: git diff -- CLAUDE.md .claude/agents/

Exit codes: 0 all applied or already present (SKIP/OK); 1 anchor/marker/
mixed-EOL failure; 2 bad root.
"""
import argparse
import os
import sys

GK = "Execution cap (CLAUDE.md, author directive 2026-12-04)"

CLAUDE_BLOCK = """## Execution timeouts (author directive 2026-12-04)

- **Every computation runs under a hard wall-clock cap.** Default cap 5 minutes; hard maximum 10 minutes per
  invocation (the Bash tool's own ceiling). Foreground: always pass an explicit `timeout`. Anything that may
  outrun it runs through `python scripts/run_capped.py --timeout <s> -- CMD...`, which kills the whole process
  tree at the cap and prints `CAPPED rc=124` (run `--selftest` for its positive controls). A run needing more
  than 10 minutes must be split into capped pieces, never launched uncapped.
- **No idle waits on background work.** Do not start a computation with `run_in_background` and stop to wait.
  Every background task gets a fixed deadline of at most 10 minutes from launch; poll to the deadline; at expiry
  kill it (TaskStop / process kill) and move on.
- **A capped run is a result, not a pending step.** Record it as non-terminating with the exact command and cap,
  then shrink it (numeric substitute, restricted jets/profiles) or drop it with disclosure - as the 165 reviews
  already disclose confirmatory-only runs. Never leave live background work behind when a proposal, review,
  ledger entry or final message is written.
- **Orchestrator.** When a finished subagent re-notifies because a child is still running, TaskStop the task
  unless that child's result can still arrive within its deadline; route whatever content arrived as usual.

"""

GK_BLOCK = """- **Execution cap (CLAUDE.md, author directive 2026-12-04).** Run every verification or re-derivation script
  under a hard wall-clock cap: foreground with an explicit `timeout` (default 300 s, never past 600 s) or via
  `python scripts/run_capped.py --timeout <s> -- ...`. Never hold a review open waiting on background work: give
  each background run a fixed deadline of at most 10 min, kill it at expiry, record it as non-terminating
  (exact command + cap) among the confirmatory-only disclosures, and issue the verdict on completed checks.
"""

RS_BLOCK = """**Execution cap (CLAUDE.md, author directive 2026-12-04).** Every computation you launch carries a hard
wall-clock cap: default 300 s, hard maximum 600 s, enforced by the Bash tool's `timeout` parameter or by
`python scripts/run_capped.py --timeout <s> -- ...` (it kills the whole process tree at the cap and prints
`CAPPED rc=124`; see its `--selftest`). Save capped `.out` records as produced and list capped or dropped runs
in the reproduction pack with their exact command and cap. A computation that needs more than 10 minutes is
split into capped pieces or replaced by a numeric or restricted-jets substitute - never left running in the
background. Finish with no live background work.
"""

FU_BLOCK = """
Execution cap (CLAUDE.md, author directive 2026-12-04): every computation you launch carries a hard wall-clock
cap (default 300 s, hard maximum 600 s) via the Bash `timeout` parameter or
`python scripts/run_capped.py --timeout <s> -- ...`; give any background run a fixed deadline of at most 10 min,
kill it at expiry, record it as non-terminating with the exact command and cap, and finish on completed checks
with no live background work.
"""

AD_BLOCK = """- **Execution cap (CLAUDE.md, author directive 2026-12-04).** Run every probe script under a hard wall-clock cap
  (default 300 s, hard maximum 600 s) via the Bash `timeout` parameter or
  `python scripts/run_capped.py --timeout <s> -- ...`; never leave a background run unpolled past its fixed
  deadline of at most 10 min - kill it, record it as non-terminating with command and cap, and report on the
  completed probes.
"""

# file: (marker, anchor, block, mode in {"before","after"})
EDITS = [
    ("CLAUDE.md",
     "## Execution timeouts (author directive 2026-12-04)",
     "## Source reading (token-efficient protocol)",
     CLAUDE_BLOCK, "before"),
    (".claude/agents/gatekeeper.md", GK,
     "- The gatekeeper's `ACCEPT` is a review verdict, not merge approval. Only the author merges.",
     GK_BLOCK, "before"),
    (".claude/agents/researcher.md", GK,
     "so the gatekeeper can reproduce mechanically before re-deriving. Tool output is not a proof; give the reasoning.",
     "\n\n" + RS_BLOCK, "after"),
    (".claude/agents/fundamentality.md", GK,
     "citations or numbers; verify records (DOI/arXiv) before quoting them.",
     FU_BLOCK, "after"),
    (".claude/agents/adversary.md", GK,
     "never generate the digest (concurrent chains refresh it; if stale, read the working-tree files directly).",
     "\n" + AD_BLOCK, "after"),
]


def one_file(relpath, marker, anchor, block, mode, apply, root):
    path = os.path.join(root, *relpath.split("/"))
    if not os.path.isfile(path):
        return "FAIL missing file " + path
    data = open(path, "rb").read()
    crlf = data.count(b"\r\n")
    lf = data.count(b"\n") - crlf
    if crlf and lf:
        return "FAIL mixed EOL in %s (crlf=%d lone-lf=%d): refusing" % (relpath, crlf, lf)
    eol = "\r\n" if crlf else "\n"
    text = data.decode("utf-8").replace("\r\n", "\n")
    if marker in text:
        return "SKIP  %s (directive already present)" % relpath
    n = text.count(anchor)
    if n != 1:
        return "FAIL  %s: anchor found %d times (need exactly 1): %r" % (relpath, n, anchor[:60])
    new = (block + anchor) if mode == "before" else (anchor + block)
    text = text.replace(anchor, new, 1)
    if not apply:
        return "OK    %s: anchor unique, not written (--check)" % relpath
    open(path, "wb").write(text.replace("\n", eol).encode("utf-8"))
    return "PASS  %s: +%d bytes (eol %s)" % (relpath, len(new) - len(anchor), "crlf" if crlf else "lf")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="verify anchors only, write nothing")
    ap.add_argument("--root", default=os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd())
    a = ap.parse_args()
    if not os.path.isfile(os.path.join(a.root, "CLAUDE.md")):
        print("run from the repository root or pass --root; CLAUDE.md not found")
        return 2
    rc = 0
    for rel, marker, anchor, block, mode in EDITS:
        line = one_file(rel, marker, anchor, block, mode, not a.check, a.root)
        print(line)
        if line.startswith("FAIL"):
            rc = 1
    if not a.check and rc == 0:
        print("Done. Review: git diff -- CLAUDE.md .claude/agents/")
    return rc


if __name__ == "__main__":
    sys.exit(main())
