# -*- coding: utf-8 -*-
r"""
verify_327_r4_astdiff.py

Proves that verify_327_r4.py differs from verify_327_r3.py ONLY in
documentation: module/function docstrings and one inline comment.  Method -
parse both files, blank every docstring, and compare the normalized AST dumps
function by function, plus the module-level CHECKS and PERTURBATIONS tables.

Positive controls (both directions):
  CTRL-A  a one-character CODE change injected into a temp copy of r4 must be
          DETECTED (so the comparison is not vacuous);
  CTRL-B  a docstring-only change injected into a temp copy of r4 must NOT be
          detected (so the guard is docstring-insensitive, not blind).

Writes nothing outside this folder; the injected copies live in memory only.

  python -I -B proposals/327-.../verify_327_r4_astdiff.py
"""
import ast
import copy
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
R3 = os.path.join(HERE, "verify_327_r3.py")
R4 = os.path.join(HERE, "verify_327_r4.py")


def read(p):
    return io.open(p, encoding="utf-8", newline="").read()


def blank_docstrings(tree):
    """Remove every docstring from a parsed module, in place."""
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef,
                             ast.ClassDef)):
            body = getattr(node, "body", None)
            if not body:
                continue
            first = body[0]
            if (isinstance(first, ast.Expr)
                    and isinstance(first.value, ast.Constant)
                    and isinstance(first.value.value, str)):
                node.body = body[1:] or [ast.Pass()]
    return tree


def dump(src):
    return ast.dump(blank_docstrings(ast.parse(src)))


def funcs(src):
    """{function name : normalized AST dump} for every top-level function."""
    tree = ast.parse(src)
    out = {}
    for node in tree.body:
        if isinstance(node, ast.FunctionDef):
            out[node.name] = ast.dump(blank_docstrings(copy.deepcopy(node)))
    return out


def tables(src):
    """Normalized dumps of the module-level CHECKS / PERTURBATIONS tables."""
    tree = ast.parse(src)
    out = {}
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for t in node.targets:
                if isinstance(t, ast.Name) and t.id in ("CHECKS", "PERTURBATIONS"):
                    out[t.id] = ast.dump(node.value)
    return out


def diff(a, b, la, lb):
    bad = []
    fa, fb = funcs(a), funcs(b)
    if sorted(fa) != sorted(fb):
        bad.append("function sets differ: only-%s %s ; only-%s %s"
                   % (la, sorted(set(fa) - set(fb)),
                      lb, sorted(set(fb) - set(fa))))
    for k in sorted(set(fa) & set(fb)):
        if fa[k] != fb[k]:
            bad.append("function %s differs" % k)
    ta, tb = tables(a), tables(b)
    for k in sorted(set(ta) | set(tb)):
        if ta.get(k) != tb.get(k):
            bad.append("table %s differs" % k)
    if dump(a) != dump(b):
        # the module body can still differ outside functions (e.g. the module
        # docstring, already blanked) - report it but classify separately
        bad.append("MODULE BODY differs after docstring blanking")
    return bad


def main():
    a, b = read(R3), read(R4)
    print("verify_327_r3.py  %6d B  sha256 %s" % (len(a), hashlib.sha256(a.encode()).hexdigest()[:16]))
    print("verify_327_r4.py  %6d B  sha256 %s" % (len(b), hashlib.sha256(b.encode()).hexdigest()[:16]))

    bad = diff(a, b, "r3", "r4")
    for x in bad:
        print("  DIFF  " + x)
    clean = not bad
    print("r3 -> r4 executable code: %s" % ("IDENTICAL" if clean else "DIFFERS"))

    # ---------------------------------------------------- CTRL-A (code change)
    ctrl_a = b.replace("sp.Rational(1, 3), sp.Rational(-1, 5)",
                       "sp.Rational(1, 3), sp.Rational(-1, 6)", 1)
    fired_a = ctrl_a != b and bool(diff(a, ctrl_a, "r3", "r4"))
    print("CTRL-A one-character code change injected -> %s"
          % ("DETECTED" if fired_a else "MISSED (vacuous guard)"))

    # ------------------------------------------------- CTRL-B (docstring only)
    ctrl_b = b.replace("expose a symmetry gap; ck_G6 does, with M^T explicit.",
                       "expose a symmetry gap; ck_G6 does, with M^T explicit. "
                       "(ctrl-b)", 1)
    fired_b = (ctrl_b != b) and (not diff(a, ctrl_b, "r3", "r4"))
    print("CTRL-B docstring-only change injected     -> %s"
          % ("NOT detected (correct)" if fired_b else "MISSED or false positive"))

    ok = clean and fired_a and fired_b
    print("--- summary: %d guard(s), %d failure(s) ---"
          % (3, 0 if ok else (0 if clean else 1) + (0 if fired_a else 1)
             + (0 if fired_b else 1)))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())