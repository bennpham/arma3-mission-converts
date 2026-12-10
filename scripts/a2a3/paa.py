"""Decode an Arma PAA texture (DXT1/DXT5) into a Pillow image.

Only the top mipmap is decoded. LZO-compressed mipmaps (width flag 0x8000) are
handled with a small pure-Python LZO1X decompressor. The DXT data is wrapped in
a minimal DDS header so Pillow's DDS plugin does the block decoding.
"""
from __future__ import annotations

import io
import struct
from pathlib import Path

from PIL import Image

PAA_DXT1 = 0xFF01
PAA_DXT5 = 0xFF05


def _lzo1x_decompress(src: bytes, out_len: int) -> bytes:
    """Minimal LZO1X-1 decompressor (enough for Arma PAA mipmaps)."""
    dst = bytearray()
    ip = 0

    def take_len(base: int, mask_bits: int) -> int:
        nonlocal ip
        n = 0
        while src[ip] == 0:
            n += 255
            ip += 1
        n += src[ip] + base
        ip += 1
        return n

    state = 0
    if src[ip] > 17:
        t = src[ip] - 17
        ip += 1
        dst += src[ip:ip + t]
        ip += t
        state = 4 if t >= 4 else t
    while len(dst) < out_len:
        t = src[ip]
        ip += 1
        if t < 16:
            if state == 0:
                if t == 0:
                    t = take_len(15, 0)
                t += 3
                dst += src[ip:ip + t]
                ip += t
                state = 4
                continue
            if state == 4:
                m_pos = len(dst) - (1 + 0x0800) - (t >> 2) - (src[ip] << 2)
                ip += 1
                length = 3
            else:
                m_pos = len(dst) - 1 - (t >> 2) - (src[ip] << 2)
                ip += 1
                length = 2
        elif t >= 64:
            m_pos = len(dst) - 1 - ((t >> 2) & 7) - (src[ip] << 3)
            ip += 1
            length = (t >> 5) - 1 + 2
        elif t >= 32:
            length = t & 31
            if length == 0:
                length = take_len(31, 0)
            length += 2
            d = src[ip] | (src[ip + 1] << 8)
            ip += 2
            m_pos = len(dst) - 1 - (d >> 2)
            t = d
        else:  # 16..31
            length = t & 7
            if length == 0:
                length = take_len(7, 0)
            length += 2
            d = src[ip] | (src[ip + 1] << 8)
            ip += 2
            m_pos = len(dst) - ((t & 8) << 11) - (d >> 2)
            if m_pos == len(dst):
                break  # end of stream
            m_pos -= 0x4000
            t = d
        for _ in range(length):
            dst.append(dst[m_pos])
            m_pos += 1
        state = t & 3
        if state:
            dst += src[ip:ip + state]
            ip += state
    return bytes(dst[:out_len])


def _dds_header(width: int, height: int, fourcc: bytes, linear_size: int) -> bytes:
    flags = 0x1 | 0x2 | 0x4 | 0x1000 | 0x80000
    pf = struct.pack("<II4s5I", 32, 0x4, fourcc, 0, 0, 0, 0, 0)
    header = struct.pack("<7I", 124, flags, height, width, linear_size, 0, 1)
    header += b"\0" * 44 + pf + struct.pack("<5I", 0x1000, 0, 0, 0, 0)
    return b"DDS " + header


def decode_paa(path: Path) -> Image.Image:
    data = Path(path).read_bytes()
    kind = struct.unpack_from("<H", data, 0)[0]
    if kind not in (PAA_DXT1, PAA_DXT5):
        raise ValueError(f"{path}: unsupported PAA type 0x{kind:04X}")
    off = 2
    while data[off:off + 4] == b"GGAT":
        off += 12 + struct.unpack_from("<I", data, off + 8)[0]
    palette = struct.unpack_from("<H", data, off)[0]
    off += 2 + palette * 3
    width, height = struct.unpack_from("<HH", data, off)
    size = int.from_bytes(data[off + 4:off + 7], "little")
    block = data[off + 7:off + 7 + size]
    compressed = bool(width & 0x8000)
    width &= 0x7FFF
    bpp_block = 8 if kind == PAA_DXT1 else 16
    raw_len = max(1, width // 4) * max(1, height // 4) * bpp_block
    if compressed:
        block = _lzo1x_decompress(block, raw_len)
    fourcc = b"DXT1" if kind == PAA_DXT1 else b"DXT5"
    dds = _dds_header(width, height, fourcc, raw_len) + block[:raw_len]
    return Image.open(io.BytesIO(dds)).convert("RGB")


def paa_to_jpg(src: Path, dst: Path, size=(1024, 512), quality: int = 92) -> None:
    image = decode_paa(src)
    if size:
        image = image.resize(size, Image.LANCZOS)
    dst.parent.mkdir(parents=True, exist_ok=True)
    image.save(dst, "JPEG", quality=quality)
