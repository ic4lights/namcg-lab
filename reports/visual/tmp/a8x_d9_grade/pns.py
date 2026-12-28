"""Bridge-side PNG chunk parse + alpha audit (verification only, no rendering)."""
import struct, sys, zlib

path = sys.argv[1]
data = open(path, 'rb').read()
print("file", len(data), "bytes")
assert data[:8] == b'\x89PNG\r\n\x1a\n', "not a PNG"
off = 8
chunks = []
while off < len(data):
    ln = struct.unpack('>I', data[off:off+4])[0]
    typ = data[off+4:off+8]
    chunks.append((off, ln, typ.decode('latin1')))
    if typ == b'IEND':
        break
    off += 12 + ln
for off, ln, typ in chunks:
    extra = ""
    if typ == 'IHDR':
        o = off + 8
        w, h, bd, ct, comp, filt, inter = struct.unpack('>IIBBBBB', data[o:o+13])
        extra = " w=%d h=%d bitdepth=%d colortype=%d comp=%d filt=%d interlace=%d" % (w, h, bd, ct, comp, filt, inter)
    if typ == 'pHYs':
        o = off + 8
        px, py, unit = struct.unpack('>IIB', data[o:o+9])
        extra = " x=%d y=%d unit=%d  dpi=%.4f" % (px, py, unit, px*0.0254)
    print("chunk start=%d len=%d type=%s lenfield@%d typefield@%d%s" % (off, ln, typ, off, off+4, extra))

print("--- pHYs byte-position probe (swarm's claim: length field @103, type @107) ---")
i = data.find(b'pHYs')
while i != -1:
    print("first occurrence of 'pHYs' bytes at index", i, "-> implied chunk start", i-4)
    i = data.find(b'pHYs', i+1)