"""Offline test: the remote zip reader against an in-memory archive split into segments."""
import io
import zipfile

from roseltorg import remotezip
from roseltorg.extract import flatten


def _fake_remote(blob: bytes, cut: int, monkeypatch):
    segs = [blob[:cut], blob[cut:]]
    urls = ["mem://a.z01", "mem://a.zip"]

    def fake_range(url, start, end, retries=4):
        return segs[urls.index(url)][start:end + 1]

    monkeypatch.setattr(remotezip, "http_range", fake_range)
    return urls, [len(s) for s in segs]


def test_read_single_segment(monkeypatch):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for i in range(50):
            z.writestr(f"dump/json/data_{i}.json", '{"n": %d}' % i * 40)
        z.writestr("stored.bin", b"x" * 1000, compress_type=zipfile.ZIP_STORED)
    blob = buf.getvalue()
    urls, sizes = _fake_remote(blob, len(blob), monkeypatch)
    rz = remotezip.RemoteZip(urls[:1], sizes[:1])
    names = {m.name: m for m in rz.members}
    assert len(names) == 51
    assert rz.read(names["dump/json/data_7.json"]).startswith(b'{"n": 7}')
    assert rz.read(names["stored.bin"]) == b"x" * 1000
    bulk = dict((m.name, d) for m, d in rz.iter_bulk(rz.members, chunk=2048, workers=2))
    assert len(bulk) == 51 and bulk["dump/json/data_49.json"].startswith(b'{"n": 49}')


def test_member_spanning_segments(monkeypatch, tmp_path):
    payload = bytes(range(256)) * 400
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_STORED) as z:
        z.writestr("a.bin", payload)
    blob = buf.getvalue()
    # Pretend the archive was split part-way through the member's data; the
    # central directory then sits in the second segment with disk=0 offsets.
    urls, sizes = _fake_remote(blob, 5000, monkeypatch)

    crc = zipfile.ZipFile(io.BytesIO(blob)).getinfo("a.bin").CRC
    rz = remotezip.RemoteZip.__new__(remotezip.RemoteZip)
    rz.urls, rz.sizes = urls, sizes
    rz.members = [remotezip.Member("a.bin", 0, len(payload), len(payload), crc, 0, 0, (0, 0), 0)]
    out = tmp_path / "a.bin"
    rz.extract(rz.members[0], str(out))
    assert out.read_bytes() == payload
    assert rz.read(rz.members[0]) == payload


def test_flatten_minimal():
    p = {"id": 1, "title": "t", "org_main_address": "115563, Российская Федерация (РФ, Россия), г. Москва",
         "lots": [{"id": 2, "start_price": "10.5", "lot_customers_info": [{"full_name": "АО АСЭ", "inn": "1"}],
                   "lot_units": [{"name": "x", "country": "Египет", "incoterms": "DAP"}]}],
         "common_files": [{"id": 3, "name": "a.pdf"}]}
    t, lots, units, files = flatten(p)
    assert t["org_country"] == "Россия" and t["delivery_countries"] == "Египет"
    assert t["start_price_sum"] == 10.5 and t["customers"] == "АО АСЭ"
    assert len(lots) == 1 and len(units) == 1 and files[0]["name"] == "a.pdf"
