"""Item 220 r2, Finding 2 negative control: demonstrate that the E2 gate added to pstar_dtn.py
    report('E2 %s: D_OS* != 0 (P_*) for c=-2,1' % tag, not ops_zero)
has teeth - it evaluates a computed condition and would print FAIL (and flip ALL PASS) on a false
claim - and is not a vacuous pass.  Run from the repo root:
    python proposals/220-b-pstar-connection-conditions-dtn/e2_gate_teeth_check.py

Parts:
  T0  the gate line exists exactly once in the edited pstar_dtn.py source (ties the check to the edit);
  T1  importing pstar_dtn runs the full E0-E2 suite (must end ALL PASS) and exposes the module-level
      `summary` dict with the computed ops_zero (D_OS*-zero) values per direction;
  T2  semantic teeth: the gate condition `not ops_zero` is True on the simplest metric-only direction
      (D_OS* != 0, gate passes) and False on the constant rescaling direction (D_OS* = 0, so the gate
      expression would be False -> the gate WOULD fire there).  The condition is computed from the
      actual normal-form differences, not a constant: it takes both truth values across the families;
  T3  mechanism teeth: call the real pstar_dtn.report with a False condition and confirm it prints
      FAIL (the same report() the gate uses), proving the gate is wired to the pass/fail accumulator.
Expected final line: TEETH-OK
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

GATE_LINE = "            report('E2 %s: D_OS* != 0 (P_*) for c=-2,1' % tag, not ops_zero)\n"

# ---- T0: the gate line exists exactly once in the edited source -------------------------------
src = open(os.path.join(HERE, 'pstar_dtn.py'), 'rb').read().decode('utf-8')
assert src.count(GATE_LINE) == 1, 'T0 FAIL: gate line count = %d' % src.count(GATE_LINE)
print('T0 PASS: E2 gate line present exactly once in pstar_dtn.py')

# ---- T1: run the suite via import; summary dict exposes computed ops_zero ----------------------
import pstar_dtn  # runs E0-E2, prints ALL PASS if all gates pass
print('T1: pstar_dtn import completed (see PASS lines / ALL PASS above)')
assert pstar_dtn.ok, 'T1 FAIL: pstar_dtn.ok is False - the suite itself did not pass'
print('T1 PASS: suite ok=True; summary keys =', sorted(pstar_dtn.summary.keys(), key=str))

# ---- T2: semantic teeth - the gate condition is computed and takes both truth values -----------
# summary[(t1,t2,name)] = (os_zero, ops_zero, pl_zero); gate condition is `not ops_zero`.
teeth = {}
for key, (os_zero, ops_zero, pl_zero) in pstar_dtn.summary.items():
    teeth[key] = (not ops_zero)
    print('    gate condition `not ops_zero` = %-5s for %s  (ops_zero=%s)'
          % (teeth[key], key, ops_zero))

const_keys = [k for k in pstar_dtn.summary if k[2].startswith('constant')]
simple_keys = [k for k in pstar_dtn.summary if k[2].startswith('simplest')]
assert const_keys and simple_keys, 'T2 FAIL: expected both direction families in summary'
assert all(teeth[k] is False for k in const_keys), \
    'T2 FAIL: constant direction should have ops_zero=True -> gate condition False (would fire)'
assert all(teeth[k] is True for k in simple_keys), \
    'T2 FAIL: simplest direction should have ops_zero=False -> gate condition True (passes)'
assert len({teeth[k] for k in teeth}) == 2, \
    'T2 FAIL: gate condition must take both truth values across families (non-vacuous)'
print('T2 PASS: gate condition is computed (not constant); False on constant-rescaling direction '
      '(D_OS*=0 -> would fire), True on simplest direction (D_OS*!=0 -> passes)')

# ---- T3: mechanism teeth - the real report() prints FAIL on a false condition ------------------
import io, contextlib
buf = io.StringIO()
ok_before = pstar_dtn.ok
with contextlib.redirect_stdout(buf):
    pstar_dtn.report('TEETH-CONTROL (deliberately false): D_OS* != 0', False)
out = buf.getvalue()
assert out.startswith('FAIL '), 'T3 FAIL: report() did not print FAIL: %r' % out
assert pstar_dtn.ok is False and ok_before is True, \
    'T3 FAIL: report(False) did not flip the ok accumulator'
print('T3 PASS: real report() prints FAIL and flips the accumulator on a false condition '
      '(output was: %s)' % out.strip())

print('TEETH-OK')
