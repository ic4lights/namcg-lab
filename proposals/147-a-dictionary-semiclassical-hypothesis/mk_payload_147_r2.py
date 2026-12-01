"""Generator for proposal 147 r2 payloads (run from the repository root).
Builds spliced copies of ch03 and appH inside the proposal folder; never writes chapters/."""
import sys
sys.path.insert(0, 'scripts')
import payload_kit as pk

D = 'proposals/147-a-dictionary-semiclassical-hypothesis/'
CH03 = 'chapters/ch03-matrix-action.tex'
APPH = 'chapters/appH-microscopic-proofs.tex'
pre03 = pk.read(CH03, sha1='97f4fd9c3ea626606767870ccb8d7a672147d0ac', length=38011)
preH = pk.read(APPH, sha1='d442e4e23f46f55d5ce8159de52dca8545a2fe61', length=971672)

# ---- E1 (ch03): hypothesis clause of ass:dictionary
E1_old = (rb'  In a condensate phase in which the matrices \(\hat X^\mu\) are,' b'\r\n'
          rb'  to leading order, commutative coordinates \(x^\mu\mathbb{I}\) plus' b'\r\n'
          rb'  fluctuations, there exists a slowly varying field' b'\r\n')
E1_new = (rb'  In a condensate phase in which the matrices \(\hat X^\mu\) are,' b'\r\n'
          rb'  to leading order in \(\Theta\), quantizations of commutative' b'\r\n'
          rb'  coordinates \(x^\mu\), times \(\mathbb{I}\), plus fluctuations, there' b'\r\n'
          rb'  exists a slowly varying field' b'\r\n')
# ---- E2 (ch03): new paragraph before the constant-Theta Moyal remark
E2_anchor = rb'\begin{remark}[Constant-\(\Theta\) Moyal check (conditional; not closure)]' b'\r\n'
src03 = open(D + 'payload_src_ch03_r2.tex', 'rb').read()
P03 = pk.to_crlf_payload(src03)
# ---- E3-E5 (appH): sentences that classify the rank-4 data against the hypothesis
E3_old = rb'The background is not of the commutative form of Assumption~\ref{ass:dictionary}, and fluctuations about it are not treated.'
E3_new = (rb'In the reading recorded after the statement of Assumption~\ref{ass:dictionary}, on \(\Omega\) the background has the form of its hypothesis, with commutative limit \(\ell\to0\) at fixed \(x\) as a formal series;'
          rb' fluctuations about it, the field \(\Phi^I{}_A\) and its connection are not treated.')
E4_old = rb'the trace, fluctuations about the background, or the commutative condensate of Assumption~\ref{ass:dictionary}.'
E4_new = rb'the trace, fluctuations about the background, or the field \(\Phi^I{}_A\) of Assumption~\ref{ass:dictionary}.'
E5_old = rb'not the commutative condensate of Assumption~\ref{ass:dictionary}.'
E5_new = rb'not the field \(\Phi^I{}_A\) or the connection of Assumption~\ref{ass:dictionary}.'
# ---- E6 (appH): new paragraph before the Problem A Missing step
E6_anchor = b'\\paragraph{Missing step.}\r\nAn error-controlled identification of the algebraic inclusion generated\r\n'
srcH = open(D + 'payload_src_appH_r2.tex', 'rb').read()
PH = pk.to_crlf_payload(srcH)

for name, src, pay in (('ch03', src03, P03), ('appH', srcH, PH)):
    diff = pk.escape_survival(src, pay)
    assert not diff, (name, diff)
    print('escape survival %s: OK' % name)
cfg03 = pk.GuardConfig(closer=b'neither derives the\r\nassumption.\r\n\r\n', closer_token=b'neither derives the')
pk.check_payload(P03, cfg03)
cfgH = pk.GuardConfig(closer=b'does not close Problem~A.\r\n\r\n', closer_token=b'does not close Problem~A')
pk.check_payload(PH, cfgH)
for name, b in (('E1', E1_new), ('E3', E3_new), ('E4', E4_new), ('E5', E5_new)):
    cfg = pk.GuardConfig(start=None, closer=None, closure_check=True, labels=pk.chapter_labels())
    bad = pk.guards(b.replace(b'\r\n', b' ').rstrip() + b'\r\n', cfg)
    bad = [x for x in bad if x not in ('inline-split',)]
    assert not bad, (name, bad)
    print('guards %s: CLEAN' % name)

post03 = pk.replace_once(pre03, E1_old, E1_new)
post03 = pk.splice_before(post03, E2_anchor, P03)
postH = pk.replace_once(preH, E3_old, E3_new)
postH = pk.replace_once(postH, E4_old, E4_new)
postH = pk.replace_once(postH, E5_old, E5_new)
postH = pk.splice_before(postH, E6_anchor, PH)
assert len(post03) == len(pre03) - len(E1_old) + len(E1_new) + len(P03)
assert len(postH) == len(preH) + sum(len(n) - len(o) for o, n in ((E3_old, E3_new), (E4_old, E4_new), (E5_old, E5_new))) + len(PH)
for tag, a, b in (('ch03', pre03, post03), ('appH', preH, postH)):
    print('%s PRE  sha1 %s %d B' % (tag, pk.sha1(a), len(a)))
    print('%s POST sha1 %s %d B' % (tag, pk.sha1(b), len(b)))
    assert b.count(b'\r\n') == b.count(b'\n'), 'bare LF in POST ' + tag
open(D + 'payload-ch03-r2.tex', 'wb').write(P03)
open(D + 'payload-appH-r2.tex', 'wb').write(PH)
open(D + 'ch03-spliced-r2.tex', 'wb').write(post03)
open(D + 'appH-spliced-r2.tex', 'wb').write(postH)
print('INS ch03 E2 %d B sha1 %s; INS appH E6 %d B sha1 %s' % (len(P03), pk.sha1(P03), len(PH), pk.sha1(PH)))
print('E2 anchor POST line %d; E6 anchor POST line %d' % (pk.line_of(post03, post03.index(E2_anchor)), pk.line_of(postH, postH.index(E6_anchor))))
print('GENERATOR OK')
