"""Minimal pure-Python reader for Natural Earth shapefiles (.shp polygons/polylines/points + .dbf attributes)."""
import struct, pathlib
NE = pathlib.Path("contour/data/naturalearth")

def read_dbf(path):
    b = pathlib.Path(path).read_bytes(); n = struct.unpack("<I", b[4:8])[0]; hl, rl = struct.unpack("<HH", b[8:12])
    fields, off = [], 32
    while b[off] != 0x0D:
        name = b[off:off + 11].split(b"\0")[0].decode("latin1"); ln = b[off + 16]; fields.append((name, ln)); off += 32
    recs, p = [], hl
    for _ in range(n):
        r, q = {}, p + 1
        for name, ln in fields: r[name] = b[q:q + ln].decode("utf-8", "replace").strip(); q += ln
        recs.append(r); p += rl
    return recs

def read_shp(path):
    b = pathlib.Path(path).read_bytes(); off, shapes = 100, []
    while off < len(b):
        clen = struct.unpack(">I", b[off + 4:off + 8])[0] * 2; c = off + 8; st = struct.unpack("<i", b[c:c + 4])[0]
        if st == 0: shapes.append(None)
        elif st == 1: shapes.append(("point", struct.unpack("<2d", b[c + 4:c + 20])))
        elif st in (3, 5):
            nparts, npts = struct.unpack("<2i", b[c + 36:c + 44]); parts = list(struct.unpack(f"<{nparts}i", b[c + 44:c + 44 + 4 * nparts]))
            pp = c + 44 + 4 * nparts; pts = [struct.unpack("<2d", b[pp + 16 * i:pp + 16 * i + 16]) for i in range(npts)]
            rings = [pts[parts[i]:(parts[i + 1] if i + 1 < nparts else npts)] for i in range(nparts)]
            shapes.append(("poly" if st == 5 else "line", rings))
        off = c + clen
    return shapes

def layer(name):
    d = NE / name; return read_shp(d / f"{name}.shp"), read_dbf(d / f"{name}.dbf")
