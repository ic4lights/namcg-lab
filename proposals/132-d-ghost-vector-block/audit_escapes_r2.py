# Escape-hygiene audit for all item-132-r2 scripts:
# (1) every first argument of re.findall/compile/sub/fullmatch must compile;
# (2) flag string constants containing control characters produced by
#     python escape interpretation (\r \n \t \b \f \v \0) that are not the
#     intentional newline/CRLF joiners. Prints problems; exit 0 = clean.
import ast
import io
import re
import sys

FILES = ["gen_payload_132_r2.py", "run_cert_132_r2.py",
         "make_tree_132_r2.py", "ghost_class_block_132A_r2.py",
         "ghost_frame_match_132B_r2.py", "fix_gen_regex_r2.py",
         "fix_cert_regex_r2.py"]

CTRLS = "\x00\x08\x0b\x0c"
problems = 0
for f in FILES:
    src = io.open(f, encoding="utf-8").read()
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and \
                getattr(node.func, "attr", "") in (
                    "findall", "compile", "sub", "fullmatch", "search",
                    "finditer"):
            if node.args and isinstance(node.args[0], ast.Constant) \
                    and isinstance(node.args[0].value, str):
                try:
                    re.compile(node.args[0].value)
                except Exception as e:
                    problems += 1
                    print("BADRE %s line %s: %r -> %s"
                          % (f, node.lineno, node.args[0].value, e))
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            v = node.value
            if any(c in v for c in CTRLS):
                problems += 1
                print("CTRL %s line %s: %r" % (f, node.lineno, v[:60]))
            # a \r not followed by \n inside text is a mangled escape
            for i, c in enumerate(v):
                if c == "\r" and (i + 1 >= len(v) or v[i + 1] != "\n"):
                    problems += 1
                    print("CRX %s line %s: %r" % (f, node.lineno, v[:60]))
                    break
print("AUDIT-ESCAPES-DONE problems=%d" % problems)
sys.exit(1 if problems else 0)
