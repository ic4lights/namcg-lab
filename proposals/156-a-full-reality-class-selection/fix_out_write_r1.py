# fix_out_write_r1.py -- repair make_payload_r1.py: bytes-mode write must not pass newline=;
# fix the custom control tally line.
import io
p = r'C:\Users\redgi\Projects\namcg-lab@gpu\proposals\156-a-full-reality-class-selection\make_payload_r1.py'
src = io.open(p, 'r', newline='').read()
old1 = "log('FIRED = %d / %d' % (FIRED + len(TOKS) + 1, len(TOKS) + 1 + len(EXTRA) + 1))"
new1 = "log('CTRL-CUSTOM = %d / %d (standard controls counted by check_payload)' % (FIRED, len(EXTRA) + 2))"
assert src.count(old1) == 1
old2 = "io.open(os.path.join(FOLDER, 'make_payload_r1.out'), 'wb', newline=b'\\n').write("
assert src.count(old2) == 1
new2 = "io.open(os.path.join(FOLDER, 'make_payload_r1.out'), 'wb').write("
src = src.replace(old1, new1, 1).replace(old2, new2, 1)
io.open(p, 'w', newline='').write(src)
print('PATCHED 2 sites')
