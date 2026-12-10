"""Parser for unbinarized Arma config text (Arma 2 mission.sqm, version=11).

Produces nested dicts in file order: `class X {..};` becomes a dict value,
`key=value;` a scalar (int/float/str), `key[]={...};` a list. Strings use the
Arma escaping where a doubled quote ("") stands for one quote.
"""
from __future__ import annotations

import re
from typing import Any, Dict, List, Tuple

_TOKEN = re.compile(
    r'\s*(?:(?P<comment>//[^\n]*)|(?P<str>"(?:[^"]|"")*")|(?P<punct>[{}\[\];=,])|(?P<word>[^\s{}\[\];=,"]+))',
    re.S)


def _tokens(text: str) -> List[Tuple[str, str]]:
    out = []
    pos = 0
    while pos < len(text):
        m = _TOKEN.match(text, pos)
        if not m or m.end() == pos:
            if text[pos:].strip() == "":
                break
            raise ValueError(f"cannot tokenize near: {text[pos:pos + 40]!r}")
        pos = m.end()
        kind = m.lastgroup
        if kind != "comment":
            out.append((kind, m.group(kind)))
    return out


def _scalar(kind: str, value: str) -> Any:
    if kind == "str":
        return value[1:-1].replace('""', '"')
    try:
        if re.fullmatch(r"[-+]?\d+", value):
            return int(value)
        return float(value)
    except ValueError:
        return value


class _Parser:
    def __init__(self, tokens):
        self.t = tokens
        self.i = 0

    def peek(self):
        return self.t[self.i] if self.i < len(self.t) else (None, None)

    def take(self, expect=None):
        tok = self.t[self.i]
        self.i += 1
        if expect is not None and tok[1] != expect:
            raise ValueError(f"expected {expect!r}, got {tok!r} at token {self.i}")
        return tok

    def body(self, closing: bool) -> Dict[str, Any]:
        node: Dict[str, Any] = {}
        while self.i < len(self.t):
            kind, val = self.peek()
            if val == "}" and closing:
                self.take("}")
                if self.peek()[1] == ";":
                    self.take(";")
                return node
            if val == ";":
                self.take()
                continue
            _, name = self.take()
            if name == "class":
                _, cname = self.take()
                if self.peek()[1] == ";":  # forward declaration
                    self.take(";")
                    node[cname] = {}
                    continue
                self.take("{")
                node[cname] = self.body(True)
                continue
            if self.peek()[1] == "[":
                self.take("[")
                self.take("]")
                self.take("=")
                node[name] = self.array()
                self.take(";")
                continue
            self.take("=")
            k2, v2 = self.take()
            node[name] = _scalar(k2, v2)
            if self.peek()[1] == ";":
                self.take(";")
        return node

    def array(self) -> List[Any]:
        self.take("{")
        items: List[Any] = []
        while self.peek()[1] != "}":
            kind, val = self.peek()
            if val == "{":
                items.append(self.array())
            elif val == ",":
                self.take()
                continue
            else:
                self.take()
                items.append(_scalar(kind, val))
        self.take("}")
        return items


def parse(text: str) -> Dict[str, Any]:
    return _Parser(_tokens(text)).body(False)


def items(node: Dict[str, Any] | None) -> List[Dict[str, Any]]:
    """Return the ItemN children of a container class, in order."""
    if not node:
        return []
    out = []
    for key, value in node.items():
        if isinstance(value, dict) and re.fullmatch(r"Item\d+", key):
            out.append(value)
    return out


def load(path) -> Dict[str, Any]:
    with open(path, encoding="latin-1") as fh:
        return parse(fh.read())
