#!/usr/bin/env python3
"""PreToolUse guard for the NAMCG-Lab workflow (re-wired 2026-11-29).

Reads the hook JSON on stdin (UTF-8) and exits 2 (block, reason on stderr) for forbidden actions.
Branch policy follows the 2026-11-05 directive: work on the branch already checked out; never on main/master.
Fails CLOSED on unreadable input for write/shell tools.
"""
import json
import os
import re
import subprocess
import sys
import tempfile

root = os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()


def deny(msg):
    sys.stderr.buffer.write(("BLOCKED by .claude/hooks/guard.py: " + msg + "\n").encode("ascii", "backslashreplace"))
    sys.stderr.flush()
    sys.exit(2)


try:
    data = json.loads(sys.stdin.buffer.read().decode("utf-8", "replace"))
except Exception:
    deny("unreadable hook input")

tool = data.get("tool_name", "")
inp = data.get("tool_input", {}) or {}


def norm(p):
    return os.path.normcase(os.path.abspath(p))


def under(path, base):
    p, b = norm(path), norm(base)
    return p == b or p.startswith(b.rstrip("/" + chr(92)) + os.sep)


def rel(path):
    p = os.path.abspath(path if os.path.isabs(path) else os.path.join(root, path))
    try:
        return os.path.relpath(p, root).replace("\\", "/")
    except ValueError:
        return p.replace("\\", "/")


def branch():
    try:
        return subprocess.run(["git", "-C", root, "branch", "--show-current"],
                              capture_output=True, text=True, timeout=10).stdout.strip()
    except Exception:
        return ""


def on_protected_branch():
    b = branch()
    return b in ("main", "master", "")  # "" = detached HEAD or git failure: treat as protected


def flat(s):
    return re.sub(r"\s+", " ", s or "")


# Outside the repository: only Claude's session scratchpad and per-project memory/tool-results.
EXTERNAL_OK = [os.path.join(tempfile.gettempdir(), "claude"),
               os.path.join(os.path.expanduser("~"), ".claude", "projects")]
ALLOWED_ALWAYS = ("scripts/", "proposals/", "scratch/", "reports/", ".claude/state/", "../visual/swarm/mail/inbox/", "../visual/incoming/")
MANUSCRIPT = ("chapters/", "bib/")  # integrator only, behind the author-kept flag
CHAPTERS_FLAG = os.path.join(root, ".claude", "state", "allow_chapters")
PROTECTED = ("agents/", "archive/", ".claude/hooks/", ".claude/commands/", ".claude/settings",
             "CLAUDE.md", "MILESTONE.md", "code/", "figs/", "frontmatter/", "namcg-book7.tex")
STATUS_TOKENS = ("CRITICAL PATH", "PROGRAMME CONDITIONAL")
CLOSURE = re.compile(r"Problems?~?\s*[A-Z][0-9A-Za-z-]*\b[^.]{0,40}\b(is|are)\s+(now\s+)?"
                     r"(closed|solved|derived|complete)\b", re.I)

if tool in ("Write", "Edit", "MultiEdit", "NotebookEdit"):
    path = inp.get("file_path") or inp.get("notebook_path") or ""
    if not path:
        deny("write without a file path")
    r = rel(path)
    if r.startswith("../") or os.path.isabs(r):
        if any(under(path, b) for b in EXTERNAL_OK):
            sys.exit(0)
        deny("write outside the repository: " + r)
    if r.startswith(MANUSCRIPT):
        if not os.path.exists(CHAPTERS_FLAG):
            deny("chapters/ and bib/ may only be edited by the integrator (flag .claude/state/allow_chapters absent)")
        if on_protected_branch():
            deny("chapters/ and bib/ edits are not allowed on main/master or a detached HEAD")
        if tool == "Write" and os.path.exists(os.path.join(root, r)):
            old = open(os.path.join(root, r), "rb").read().decode("utf-8", "replace")
            new = inp.get("content", "") or ""
        else:
            old = inp.get("old_string", "") or ""
            new = inp.get("new_string", "") or ""
            for edit in inp.get("edits", []) or []:
                old += "\n" + (edit.get("old_string", "") or "")
                new += "\n" + (edit.get("new_string", "") or "")
        fo, fn = flat(old), flat(new)
        for token in STATUS_TOKENS:
            if fo.count(token) > fn.count(token):
                deny("edit would remove the status marker '%s'" % token)
        if len(CLOSURE.findall(fn)) > len(CLOSURE.findall(fo)):
            deny("edit appears to declare a problem closed/solved/derived (author approval required)")
    elif r.startswith(PROTECTED):
        deny("protected path (author edits only): " + r)
    elif not r.startswith(ALLOWED_ALWAYS):
        deny("path not in the allowed write set (proposals/, scratch/, reports/, scripts/): " + r)

elif tool == "Bash":
    cmd = inp.get("command", "") or ""
    low = cmd.lower()
    patterns = [
        (r"\bgit\s+push\b", "git push"),
        (r"\bgit\s+reset\b", "git reset"),
        (r"\bgit\s+clean\b", "git clean"),
        (r"\bgit\s+(checkout|switch)\b", "git checkout/switch (work on the checked-out branch only)"),
        (r"\bgit\s+merge\b", "git merge"),
        (r"\bgit\s+rebase\b", "git rebase"),
        (r"\bgit\s+branch\s+-[dDmMcC]\b", "branch delete/rename/copy"),
        (r"\bgit\s+commit\b.*--amend", "git commit --amend"),
        (r"--no-verify", "--no-verify"),
        (r"\bgit\s+stash\b", "git stash"),
        (r"\bgit\s+restore\b(?!\s+--\s+namcg-book7\.pdf\s*(?:$|[;&|]))", "git restore of anything but namcg-book7.pdf"),
        (r"(remove-item|\brm\b|\bdel\b)[^;|&]*(?<![\w.-])(chapters|bib)(?=[/\\s'\"]|$)", "deleting chapters/ or bib/"),
        (r"(>|>>|set-content|out-file|add-content|tee(-object)?)\s*['\"]?\.?[\/]?(chapters|bib)[\/]", "shell write into chapters/ or bib/"),
    ]
    for pat, name in patterns:
        if re.search(pat, low):
            deny("forbidden command: " + name)
    if re.search(r"\bgit\s+(add|commit)\b", low) and on_protected_branch():
        deny("git add/commit not allowed on main/master or a detached HEAD")
    # --- Write-target inspection (author directive 2027-01-01) -------------
    # The Edit branch protects PROTECTED paths and the chapters/bib flag, but a
    # shell redirect or an interpreter one-liner reaches the same files without
    # touching those tools, so the author-edits-only control was Edit-tool-only.
    # Inserted last so every pattern above still runs first. Fail closed: a write
    # operator followed by a protected token is blocked.
    _GRANT = ("python scripts/apply_timeout_patch.py",
              "python scripts/apply_timeout_patch.py --check")
    _flat = " ".join((cmd or "").split())
    if _flat in _GRANT and not on_protected_branch():
        sys.exit(0)          # the single audited exception; chaining defeats it
    _PROT = tuple(t.lower() for t in PROTECTED) + (".claude/agents/",)
    _PROT += tuple(m.lower() for m in MANUSCRIPT)
    _OPS = (r">>", r"(?<![0-9&])>(?!&)", r"\btee\b", r"\bset-content\b",
            r"\bout-file\b", r"\badd-content\b", r"\bsed\s+-i\b",
            r"\bremove-item\b", r"\bmove-item\b", r"\bcopy-item\b",
            r"\bnew-item\b", r"\bopen\s*\(", r"write_text",
            r"\bgit\s+apply\b", r"\bshutil\.", r"\brm\b", r"\bdel\b",
            r"\bmv\b")
    # --- read-only open() exemption (author directive 2027-01-01) -----
    # open() reads by default and with 'r'/'rb'/'rt'. The inspection cannot
    # see the mode argument, so a pure read was denied. Grant the exemption
    # ONLY when every open() call is recognisably read-only; fail closed on
    # anything unparsable. No other operator is affected.
    _OPEN_OP = r"\bopen\s*\("
    # s is the LOWERCASED command, so every literal here must be lowercase.
    # The first version of this patch matched O_RDONLY against a lowercased
    # string and silently denied every read-only os.open; the selftest caught it.
    _READMODE = re.compile(r"^rb?t?$")
    _OSWRITE = re.compile(r"o_wronly|o_rdwr|o_creat|o_trunc|o_append")
    def _opens_read_only(s):
        if not re.search(_OPEN_OP, s):
            return True
        found = False
        for _m in re.finditer(r"\bopen\s*\(([^()]*)\)", s):
            found = True
            _ps = [x.strip() for x in _m.group(1).split(",")]
            if len(_ps) < 2:
                continue
            _rest = ",".join(_ps[1:])
            _mk = re.search(r"\bmode\s*=\s*['\"]([^'\"]*)['\"]", _rest)
            if _mk:
                if not _READMODE.match(_mk.group(1)):
                    return False
            elif "o_" in _ps[1]:
                if _OSWRITE.search(_ps[1]):
                    return False
            elif not _READMODE.match(_ps[1].strip("'\"")):
                return False
        return found

    for _t in _PROT:
        if _t not in low:
            continue
        for _o in _OPS:
            if _o == _OPEN_OP and _opens_read_only(low):
                continue
            if re.search(_o + r"[^|;&]{0,100}" + re.escape(_t), low):
                deny("shell write toward a protected path (token %r via %r)" % (_t, _o))

sys.exit(0)
