"""Minimal decoder for binarized (raP) Arma config files, printing config text.
Used only to study Eden's mission.sqm layout from existing A3 missions."""
from __future__ import annotations

import struct
import sys


class Rap:
    def __init__(self, data: bytes):
        if data[:4] != b"\0raP":
            raise ValueError("not a raP file")
        self.d = data

    def cint(self, o):
        v = 0
        shift = 0
        while True:
            b = self.d[o]
            o += 1
            v |= (b & 0x7F) << shift
            if not b & 0x80:
                return v, o
            shift += 7

    def asciiz(self, o):
        e = self.d.index(b"\0", o)
        return self.d[o:e].decode("utf-8", "replace"), e + 1

    def array(self, o):
        n, o = self.cint(o)
        out = []
        for _ in range(n):
            t = self.d[o]
            o += 1
            if t in (0, 4):
                v, o = self.asciiz(o)
                out.append('"%s"' % v.replace('"', '""'))
            elif t == 1:
                out.append(repr(struct.unpack_from("<f", self.d, o)[0]))
                o += 4
            elif t == 2:
                out.append(str(struct.unpack_from("<i", self.d, o)[0]))
                o += 4
            elif t == 3:
                v, o = self.array(o)
                out.append(v)
            elif t == 6:
                out.append(str(struct.unpack_from("<q", self.d, o)[0]))
                o += 8
            else:
                raise ValueError(f"array elem type {t}")
        return "{" + ",".join(out) + "}", o

    def body(self, o, depth, lines):
        _, o = self.asciiz(o)  # inherited
        n, o = self.cint(o)
        ind = "\t" * depth
        for _ in range(n):
            t = self.d[o]
            o += 1
            if t == 0:
                name, o = self.asciiz(o)
                off = struct.unpack_from("<I", self.d, o)[0]
                o += 4
                lines.append(f"{ind}class {name}")
                lines.append(ind + "{")
                self.body(off, depth + 1, lines)
                lines.append(ind + "};")
            elif t == 1:
                st = self.d[o]
                o += 1
                name, o = self.asciiz(o)
                if st == 0:
                    v, o = self.asciiz(o)
                    v = '"%s"' % v.replace('"', '""')
                elif st == 1:
                    v = repr(struct.unpack_from("<f", self.d, o)[0])
                    o += 4
                elif st == 2:
                    v = str(struct.unpack_from("<i", self.d, o)[0])
                    o += 4
                elif st == 6:
                    v = str(struct.unpack_from("<q", self.d, o)[0])
                    o += 8
                else:
                    raise ValueError(f"value subtype {st}")
                lines.append(f"{ind}{name}={v};")
            elif t == 2:
                name, o = self.asciiz(o)
                v, o = self.array(o)
                lines.append(f"{ind}{name}[]={v};")
            elif t == 3:
                name, o = self.asciiz(o)
                lines.append(f"{ind}class {name};")
            elif t == 4:
                name, o = self.asciiz(o)
                lines.append(f"{ind}delete {name};")
            elif t == 5:
                o += 4
                name, o = self.asciiz(o)
                v, o = self.array(o)
                lines.append(f"{ind}{name}[]+={v};")
            else:
                raise ValueError(f"entry type {t} at {o}")
        return o


    # ------------------------------------------------------------------
    # structured decode (used by a3cfg.py)
    # ------------------------------------------------------------------
    def tarray(self, o):
        n, o = self.cint(o)
        out = []
        for _ in range(n):
            t = self.d[o]
            o += 1
            if t in (0, 4):
                v, o = self.asciiz(o)
            elif t == 1:
                v = struct.unpack_from("<f", self.d, o)[0]
                o += 4
            elif t == 2:
                v = struct.unpack_from("<i", self.d, o)[0]
                o += 4
            elif t == 3:
                v, o = self.tarray(o)
            elif t == 6:
                v = struct.unpack_from("<q", self.d, o)[0]
                o += 8
            else:
                raise ValueError(f"array elem type {t}")
            out.append(v)
        return out, o

    def tree(self, o=16, keep=None, path=()):
        """Decode a class body into a dict.

        A class is {"@name": name, "@base": base, "@body": bool, key_lower: value | class}.
        `keep(path, kind, name)` may return False to skip an entry (kind "class"/"value").
        `+=` arrays are stored as {"@append": [...]}; deletions as {"@delete": True}.
        """
        base, o = self.asciiz(o)
        n, o = self.cint(o)
        node = {"@base": base, "@body": True}
        for _ in range(n):
            t = self.d[o]
            o += 1
            if t == 0:
                name, o = self.asciiz(o)
                off = struct.unpack_from("<I", self.d, o)[0]
                o += 4
                if keep is None or keep(path, "class", name):
                    child = self.tree(off, keep, path + (name.lower(),))
                    child["@name"] = name
                    node[name.lower()] = child
            elif t == 1:
                st = self.d[o]
                o += 1
                name, o = self.asciiz(o)
                if st == 0:
                    v, o = self.asciiz(o)
                elif st == 1:
                    v = struct.unpack_from("<f", self.d, o)[0]
                    o += 4
                elif st == 2:
                    v = struct.unpack_from("<i", self.d, o)[0]
                    o += 4
                elif st == 6:
                    v = struct.unpack_from("<q", self.d, o)[0]
                    o += 8
                else:
                    raise ValueError(f"value subtype {st}")
                if keep is None or keep(path, "value", name):
                    node[name.lower()] = v
            elif t == 2:
                name, o = self.asciiz(o)
                v, o = self.tarray(o)
                if keep is None or keep(path, "value", name):
                    node[name.lower()] = v
            elif t == 3:
                name, o = self.asciiz(o)
                if (keep is None or keep(path, "class", name)) and name.lower() not in node:
                    node[name.lower()] = {"@name": name, "@base": "", "@body": False}
            elif t == 4:
                name, o = self.asciiz(o)
                node[name.lower()] = {"@delete": True}
            elif t == 5:
                o += 4
                name, o = self.asciiz(o)
                v, o = self.tarray(o)
                if keep is None or keep(path, "value", name):
                    node[name.lower()] = {"@append": v}
            else:
                raise ValueError(f"entry type {t} at {o}")
        return node


def derap(path) -> str:
    r = Rap(open(path, "rb").read())
    lines = []
    r.body(16, 0, lines)
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    print(derap(sys.argv[1]))
