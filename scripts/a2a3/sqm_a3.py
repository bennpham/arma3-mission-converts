"""Tiny writer for Arma 3 (Eden, version 54) mission.sqm text.

A Cls is an ordered list of (key, value) where value is a scalar, a list
(written as key[]={...}), a Cls (written as a nested class) or an Items list
(written as items=N; class Item0..ItemN-1).
"""
from __future__ import annotations

import math
from typing import Any, List, Tuple


class Items(list):
    """A list of Cls written as items=N + ItemK classes."""


class Cls:
    def __init__(self, *pairs: Tuple[str, Any]):
        self.pairs: List[Tuple[str, Any]] = list(pairs)

    def add(self, key: str, value: Any) -> "Cls":
        self.pairs.append((key, value))
        return self

    def get(self, key, default=None):
        for k, v in self.pairs:
            if k == key:
                return v
        return default


def num(v: float) -> str:
    if isinstance(v, bool):
        return "1" if v else "0"
    if isinstance(v, int):
        return str(v)
    if math.isfinite(v) and v == int(v) and abs(v) < 1e15:
        return str(int(v))
    s = repr(float(v))
    return s


def string(s: str) -> str:
    return '"' + str(s).replace('"', '""') + '"'


def _scalar(v: Any) -> str:
    if isinstance(v, str):
        return string(v)
    return num(v)


def _array(v: list) -> str:
    return "{" + ",".join(_array(x) if isinstance(x, list) else _scalar(x) for x in v) + "}"


def write(cls: Cls, depth: int = 0, out: List[str] = None) -> List[str]:
    out = [] if out is None else out
    ind = "\t" * depth
    for key, value in cls.pairs:
        if isinstance(value, Items):
            out.append(f"{ind}items={len(value)};")
            for i, item in enumerate(value):
                out.append(f"{ind}class Item{i}")
                out.append(ind + "{")
                write(item, depth + 1, out)
                out.append(ind + "};")
        elif isinstance(value, Cls):
            out.append(f"{ind}class {key}")
            out.append(ind + "{")
            write(value, depth + 1, out)
            out.append(ind + "};")
        elif isinstance(value, list):
            out.append(f"{ind}{key}[]={_array(value)};")
        else:
            out.append(f"{ind}{key}={_scalar(value)};")
    return out


def render(root: Cls) -> str:
    return "\r\n".join(write(root)) + "\r\n"


def attributes_block(attrs: List[Tuple[str, str, str, Any]]) -> Cls:
    """Eden CustomAttributes: [(property, expression, singleType, value)]."""
    c = Cls()
    for i, (prop, expr, stype, value) in enumerate(attrs):
        c.add(f"Attribute{i}", Cls(
            ("property", prop),
            ("expression", expr),
            ("Value", Cls(("data", Cls(("singleType", stype), ("value", value))))),
        ))
    c.add("nAttributes", len(attrs))
    return c
