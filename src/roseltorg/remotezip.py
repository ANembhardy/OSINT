"""Read individual members of a (possibly split, possibly ZIP64) zip over HTTP.

Nothing here downloads a whole archive. The central directory is read from the
tail of the last segment with Range requests, and each member is then fetched
by byte range from whichever segment holds it. Stdlib only.

Split archives (``name.z01 .. name.zNN`` + ``name.zip``) are handled by mapping
the (disk number, offset-within-disk) pairs in the central directory onto the
list of segment URLs, in order.
"""
from __future__ import annotations

import struct
import time
import urllib.request
import zlib
from dataclasses import dataclass

UA = "remotezip/0.1 (research tool)"

EOCD_SIG = b"PK\x05\x06"
EOCD64_LOC_SIG = b"PK\x06\x07"
EOCD64_SIG = b"PK\x06\x06"
CDH_SIG = b"PK\x01\x02"
LFH_SIG = b"PK\x03\x04"


def http_range(url: str, start: int, end: int, retries: int = 4) -> bytes:
    """Return bytes [start, end] inclusive of ``url``."""
    req = urllib.request.Request(url, headers={"Range": f"bytes={start}-{end}", "User-Agent": UA})
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                if r.status != 206:
                    raise IOError(f"server ignored Range (HTTP {r.status}) for {url}")
                return r.read()
        except (OSError, IOError):
            if attempt == retries - 1:
                raise
            time.sleep(2 ** attempt)
    raise AssertionError("unreachable")


def http_size(url: str) -> int:
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        return int(r.headers["Content-Length"])


@dataclass
class Member:
    name: str
    method: int          # 0 stored, 8 deflate, others unsupported here
    csize: int
    usize: int
    crc: int
    disk: int
    offset: int          # offset of local header within its disk
    mtime: tuple         # (dos_date, dos_time)
    flags: int

    @property
    def is_dir(self) -> bool:
        return self.name.endswith("/")


class RemoteZip:
    def __init__(self, segment_urls: list[str], sizes: list[int] | None = None):
        """``segment_urls`` in disk order; the last is the one with the central directory."""
        self.urls = segment_urls
        self.sizes = sizes or [http_size(u) for u in segment_urls]
        self.members: list[Member] = []
        self._read_central_directory()

    # -- low level -----------------------------------------------------
    def _read(self, disk: int, offset: int, length: int) -> bytes:
        """Read ``length`` bytes starting at (disk, offset), spilling across segments."""
        out = bytearray()
        while length > 0:
            avail = self.sizes[disk] - offset
            if avail <= 0:
                disk, offset = disk + 1, 0
                continue
            n = min(length, avail)
            out += http_range(self.urls[disk], offset, offset + n - 1)
            length -= n
            disk, offset = disk + 1, 0
        return bytes(out)

    def _read_central_directory(self) -> None:
        last = len(self.urls) - 1
        tail_len = min(self.sizes[last], 65536 + 22 + 20 + 56)
        tail = self._read(last, self.sizes[last] - tail_len, tail_len)
        i = tail.rfind(EOCD_SIG)
        if i < 0:
            raise ValueError("no end-of-central-directory record found")
        (_, disk_no, cd_disk, _, n_total, cd_size, cd_off, _) = struct.unpack("<4sHHHHIIH", tail[i:i + 22])
        # ZIP64?
        j = i - 20
        if j >= 0 and tail[j:j + 4] == EOCD64_LOC_SIG:
            _, eocd64_disk, eocd64_off, _ = struct.unpack("<4sIQI", tail[j:j + 20])
            rec = self._read(eocd64_disk, eocd64_off, 56)
            (sig, _, _, _, _, cd_disk, _, n_total, cd_size, cd_off) = struct.unpack("<4sQHHIIQQQQ", rec)
            assert sig == EOCD64_SIG
        cd = self._read(cd_disk, cd_off, cd_size)
        p = 0
        for _ in range(n_total):
            if cd[p:p + 4] != CDH_SIG:
                raise ValueError(f"bad central directory header at {p}")
            (_, _, _, flags, method, mt, md, crc, csize, usize, nlen, xlen, clen,
             disk, _, _, off) = struct.unpack("<4sHHHHHHIIIHHHHHII", cd[p:p + 46])
            raw = cd[p + 46:p + 46 + nlen]
            extra = cd[p + 46 + nlen:p + 46 + nlen + xlen]
            name = raw.decode("utf-8" if flags & 0x800 else "cp437", "replace")
            csize, usize, off, disk = _apply_zip64(extra, csize, usize, off, disk)
            self.members.append(Member(name, method, csize, usize, crc, disk, off, (md, mt), flags))
            p += 46 + nlen + xlen + clen

    # -- public --------------------------------------------------------
    def read(self, m: Member, max_bytes: int | None = None) -> bytes:
        """Decompressed contents of ``m``. With ``max_bytes`` only a prefix is fetched and inflated."""
        if m.flags & 0x1:
            raise ValueError(f"{m.name}: encrypted")
        lfh = self._read(m.disk, m.offset, 30)
        if lfh[:4] != LFH_SIG:
            raise ValueError(f"{m.name}: bad local header")
        nlen, xlen = struct.unpack("<HH", lfh[26:30])
        data_disk, data_off = self._advance(m.disk, m.offset + 30 + nlen + xlen)
        want = m.csize if max_bytes is None else min(m.csize, max_bytes)
        blob = self._read(data_disk, data_off, want)
        if m.method == 0:
            data = blob
        elif m.method == 8:
            d = zlib.decompressobj(-15)
            data = d.decompress(blob, max_bytes or 0)
        else:
            raise ValueError(f"{m.name}: compression method {m.method} not supported")
        if max_bytes is None and zlib.crc32(data) != m.crc:
            raise ValueError(f"{m.name}: CRC mismatch")
        return data

    def plan_groups(self, members: list[Member], chunk: int = 32 << 20) -> list[list[Member]]:
        """Partition small members into runs that can each be fetched with one
        Range request of at most ~``chunk`` bytes (same disk, on-disk order)."""
        ms = sorted((m for m in members if not m.is_dir), key=lambda m: (m.disk, m.offset))
        groups, cur = [], []
        for m in ms:
            if cur and (m.disk != cur[0].disk or m.offset + m.csize + 2048 - cur[0].offset > chunk):
                groups.append(cur); cur = []
            cur.append(m)
        if cur:
            groups.append(cur)
        return groups

    def read_group(self, group: list[Member]):
        """Yield (member, data) for one group from ``plan_groups``. Members whose
        local header does not fit the fetched window fall back to ``read``."""
        if len(group) == 1:
            yield group[0], self.read(group[0]); return
        disk, start = group[0].disk, group[0].offset
        last = group[-1]
        end = min(last.offset + 30 + 2048 + last.csize, self.sizes[disk])
        buf = http_range(self.urls[disk], start, end - 1)
        for m in group:
            p = m.offset - start
            if buf[p:p + 4] != LFH_SIG:
                raise ValueError(f"{m.name}: bad local header in bulk read")
            nlen, xlen = struct.unpack("<HH", buf[p + 26:p + 30])
            q = p + 30 + nlen + xlen
            blob = buf[q:q + m.csize]
            if len(blob) < m.csize:
                yield m, self.read(m); continue
            data = blob if m.method == 0 else zlib.decompress(blob, -15)
            if zlib.crc32(data) != m.crc:
                raise ValueError(f"{m.name}: CRC mismatch")
            yield m, data

    def iter_bulk(self, members: list[Member], chunk: int = 32 << 20, workers: int = 4):
        """Yield (member, data) for many small members using a few parallel
        large Range requests. Order follows the archive, group by group."""
        from concurrent.futures import ThreadPoolExecutor
        groups = self.plan_groups(members, chunk)
        with ThreadPoolExecutor(workers) as ex:
            for res in ex.map(lambda g: list(self.read_group(g)), groups):
                yield from res

    def extract(self, m: Member, dest_path: str, chunk: int = 8 << 20) -> None:
        """Stream one (possibly large) member to disk without holding it in memory."""
        lfh = self._read(m.disk, m.offset, 30)
        if lfh[:4] != LFH_SIG:
            raise ValueError(f"{m.name}: bad local header")
        nlen, xlen = struct.unpack("<HH", lfh[26:30])
        disk, off = self._advance(m.disk, m.offset + 30 + nlen + xlen)
        d = zlib.decompressobj(-15) if m.method == 8 else None
        if m.method not in (0, 8):
            raise ValueError(f"{m.name}: compression method {m.method} not supported")
        crc, left = 0, m.csize
        with open(dest_path, "wb") as f:
            while left > 0:
                n = min(chunk, left, self.sizes[disk] - off)
                blob = http_range(self.urls[disk], off, off + n - 1)
                out = d.decompress(blob) if d else blob
                crc = zlib.crc32(out, crc); f.write(out)
                left -= n; off += n
                if off >= self.sizes[disk]:
                    disk, off = disk + 1, 0
            if d:
                out = d.flush(); crc = zlib.crc32(out, crc); f.write(out)
        if crc != m.crc:
            raise ValueError(f"{m.name}: CRC mismatch")

    def _advance(self, disk: int, off: int) -> tuple[int, int]:
        while off >= self.sizes[disk]:
            off -= self.sizes[disk]
            disk += 1
        return disk, off


def _apply_zip64(extra: bytes, csize, usize, off, disk):
    q = 0
    while q + 4 <= len(extra):
        hid, hlen = struct.unpack("<HH", extra[q:q + 4])
        body = extra[q + 4:q + 4 + hlen]
        if hid == 0x0001:
            k = 0
            if usize == 0xFFFFFFFF:
                usize = struct.unpack("<Q", body[k:k + 8])[0]; k += 8
            if csize == 0xFFFFFFFF:
                csize = struct.unpack("<Q", body[k:k + 8])[0]; k += 8
            if off == 0xFFFFFFFF:
                off = struct.unpack("<Q", body[k:k + 8])[0]; k += 8
            if disk == 0xFFFF:
                disk = struct.unpack("<I", body[k:k + 4])[0]
            break
        q += 4 + hlen
    return csize, usize, off, disk
