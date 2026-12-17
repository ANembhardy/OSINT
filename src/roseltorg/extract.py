"""Flatten the Roseltorg / Rosatom tender JSON dump into analysable CSV tables.

Source: DDoSecrets, "Rosatom State Corporation Electronic Trading Platform"
(2025-10-18 dump of atom2.roseltorg.ru). Each ``dump/json/data_<id>.json`` is the
platform's ``Procedure.load`` API response for one tender. Attachments live in
the split archive ``data/dump_data.z01..zip`` under ``dump/data/data_<id>/``.
"""
from __future__ import annotations

import csv
import gzip
import json
import os
import pickle
import re
import sys
import time

from .remotezip import RemoteZip

BASE = "https://data.ddosecrets.org/Rosatom%20State%20Corporation%20Electronic%20Trading%20Platform/"
JSON_URLS = [BASE + "dump_json-database.zip"]
DATA_URLS = [BASE + f"data/dump_data.z{i:02d}" for i in range(1, 13)] + [BASE + "data/dump_data.zip"]
DATA_SIZES = [34359738368] * 12 + [6684312341]

ID_RE = re.compile(r"data_(\d+)")

TENDER_COLS = [
    "procedure_id", "registry_number", "procedure_type", "title", "date_published",
    "date_end_registration", "date_archived", "currency", "org_full_name", "org_inn",
    "org_customer_type", "org_country", "org_main_address", "contact_person",
    "contact_email", "contact_phone", "source_system", "is_223_fz", "private",
    "n_lots", "start_price_sum", "delivery_countries", "customers", "n_files",
    "zakupki_url", "url", "payment_terms", "description", "finance_source",
    "contact_other_info", "cancel_basis",
]
LOT_COLS = [
    "procedure_id", "lot_id", "number", "subject", "status", "start_price",
    "final_price", "currency", "winner_id", "is_foreign", "date_end_contract",
    "customers", "customer_inns", "delivery_places", "okpd2_codes", "okpd2_names",
    "delivery_terms", "product_requirements", "simple_requirements", "contract_subject",
]
UNIT_COLS = [
    "procedure_id", "lot_id", "name", "name_en", "quantity", "measure_unit",
    "price_unit", "currency", "incoterms", "country", "date_delivery",
]
FILE_COLS = ["procedure_id", "file_id", "group", "name", "descr", "size", "sha256", "date", "link"]


def _cache(path: str, build):
    if os.path.exists(path):
        with open(path, "rb") as f:
            return pickle.load(f)
    obj = build()
    with open(path, "wb") as f:
        pickle.dump(obj, f)
    return obj


def open_json_zip(cache_dir: str) -> RemoteZip:
    return _cache(os.path.join(cache_dir, "json_cd.pkl"), lambda: RemoteZip(JSON_URLS))


def open_data_zip(cache_dir: str) -> RemoteZip:
    return _cache(os.path.join(cache_dir, "data_cd.pkl"), lambda: RemoteZip(DATA_URLS, DATA_SIZES))


def write_index(z: RemoteZip, path: str) -> int:
    """Central-directory listing as TSV: procedure_id, path, size, compressed, segment."""
    n = 0
    with gzip.open(path, "wt", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["procedure_id", "path", "size", "compressed_size", "segment", "offset"])
        for m in z.members:
            if m.is_dir:
                continue
            mid = ID_RE.search(m.name)
            seg = os.path.basename(z.urls[m.disk])
            w.writerow([mid.group(1) if mid else "", m.name, m.usize, m.csize, seg, m.offset])
            n += 1
    return n


def _country_from_address(addr: str | None) -> str:
    if not addr:
        return ""
    a = re.sub(r"^\d{5,6},\s*", "", addr.strip())
    head = a.split(",")[0].strip()
    if "Российская Федерация" in head or head.startswith("Россия"):
        return "Россия"
    return head


def _s(v) -> str:
    if v is None:
        return ""
    return str(v).replace("\r", " ").replace("\n", " ").strip()


def flatten(p: dict) -> tuple[dict, list[dict], list[dict], list[dict]]:
    pid = p.get("id")
    lots, units, files = [], [], []
    countries, customers = set(), set()
    price_sum = 0.0
    for lot in p.get("lots") or []:
        cust = lot.get("lot_customers_info") or []
        cn = [_s(c.get("full_name")) for c in cust]
        customers.update(x for x in cn if x)
        places = [_s(d.get("address")) for d in (lot.get("lot_delivery_places") or [])]
        nom = lot.get("nomenclature") or []
        try:
            price_sum += float(lot.get("start_price") or 0)
        except ValueError:
            pass
        lots.append({
            "procedure_id": pid, "lot_id": lot.get("id"), "number": lot.get("number"),
            "subject": _s(lot.get("subject")), "status": lot.get("status"),
            "start_price": lot.get("start_price"), "final_price": lot.get("final_price"),
            "currency": lot.get("currency_vocab") or p.get("currency_vocab_short"),
            "winner_id": lot.get("winner_id"), "is_foreign": lot.get("is_foreign"),
            "date_end_contract": lot.get("date_end_contract"),
            "customers": " | ".join(cn), "customer_inns": " | ".join(_s(c.get("inn")) for c in cust),
            "delivery_places": " | ".join(x for x in places if x),
            "okpd2_codes": " | ".join(_s(n.get("code")) for n in nom),
            "okpd2_names": " | ".join(_s(n.get("name")) for n in nom),
            "delivery_terms": " | ".join(_s(d.get("term")) for d in (lot.get("lot_delivery_places") or []))[:4000],
            "product_requirements": _s(lot.get("product_requirements"))[:4000],
            "simple_requirements": _s(lot.get("simple_requirements"))[:4000],
            "contract_subject": _s(lot.get("contract_subject")),
        })
        for u in lot.get("lot_units") or []:
            if u.get("country"):
                countries.add(_s(u["country"]))
            units.append({
                "procedure_id": pid, "lot_id": lot.get("id"), "name": _s(u.get("name")),
                "name_en": _s(u.get("name_en")), "quantity": u.get("quantity"),
                "measure_unit": u.get("measure_unit"), "price_unit": u.get("price_unit"),
                "currency": u.get("currency"), "incoterms": u.get("incoterms"),
                "country": _s(u.get("country")), "date_delivery": u.get("date_delivery"),
            })
        for fobj in lot.get("lot_documentation") or []:
            files.append(_file(pid, "lot_documentation", fobj))
    for grp in ("common_files", "retrading_files", "cancel_files"):
        for fobj in p.get(grp) or []:
            files.append(_file(pid, grp, fobj))
    tender = {
        "procedure_id": pid, "registry_number": p.get("registry_number"),
        "procedure_type": p.get("procedure_type_vocab") or p.get("procedure_type"),
        "title": _s(p.get("title")), "date_published": p.get("date_published"),
        "date_end_registration": p.get("date_end_registration"),
        "date_archived": p.get("date_archived"), "currency": p.get("currency_vocab_short"),
        "org_full_name": _s(p.get("org_full_name")), "org_inn": p.get("org_inn"),
        "org_customer_type": p.get("org_customer_type"),
        "org_country": _country_from_address(p.get("org_main_address")),
        "org_main_address": _s(p.get("org_main_address")),
        "contact_person": _s(p.get("contact_person")), "contact_email": p.get("contact_email"),
        "contact_phone": p.get("contact_phone"), "source_system": p.get("source_system"),
        "is_223_fz": p.get("is_223_fz"), "private": p.get("private"),
        "n_lots": len(p.get("lots") or []), "start_price_sum": round(price_sum, 2) or "",
        "delivery_countries": " | ".join(sorted(countries)),
        "customers": " | ".join(sorted(customers)), "n_files": len(files),
        "zakupki_url": p.get("procedure_url"), "url": p.get("url"),
        "payment_terms": _s(p.get("payment_terms"))[:4000], "description": _s(p.get("description"))[:4000],
        "finance_source": _s(p.get("finance_source")), "contact_other_info": _s(p.get("contact_other_info")),
        "cancel_basis": _s(p.get("cancel_basis")),
    }
    return tender, lots, units, files


def _file(pid, group, f) -> dict:
    return {
        "procedure_id": pid, "file_id": f.get("id"), "group": group, "name": _s(f.get("name")),
        "descr": _s(f.get("descr")), "size": f.get("size"), "sha256": f.get("hash"),
        "date": f.get("date"), "link": f.get("link"),
    }


def extract(out_dir: str, cache_dir: str, limit: int | None = None, workers: int = 4) -> dict:
    z = open_json_zip(cache_dir)
    members = [m for m in z.members if not m.is_dir]
    members.sort(key=lambda m: m.offset)
    if limit:
        members = members[:limit]
    os.makedirs(out_dir, exist_ok=True)
    handles, writers = {}, {}
    for name, cols in (("tenders", TENDER_COLS), ("lots", LOT_COLS), ("lot_units", UNIT_COLS),
                       ("files", FILE_COLS), ("errors", ["member", "reason"])):
        h = gzip.open(os.path.join(out_dir, f"{name}.csv.gz"), "wt", encoding="utf-8", newline="")
        handles[name] = h
        writers[name] = csv.DictWriter(h, fieldnames=cols, extrasaction="ignore")
        writers[name].writeheader()
    stats = {"members": len(members), "tenders": 0, "empty": 0, "no_procedure": 0, "bad_json": 0}
    t0, done = time.time(), 0
    try:
        for m, data in z.iter_bulk(members, workers=workers):
            done += 1
            if done % 20000 == 0:
                rate = done / (time.time() - t0)
                print(f"  {done}/{len(members)}  {rate:.0f}/s  eta {(len(members)-done)/rate/60:.1f} min",
                      file=sys.stderr, flush=True)
            if not data.strip():
                stats["empty"] += 1; writers["errors"].writerow({"member": m.name, "reason": "empty"}); continue
            try:
                j = json.loads(data)
            except ValueError:
                stats["bad_json"] += 1; writers["errors"].writerow({"member": m.name, "reason": "bad_json"}); continue
            p = (j.get("result") or {}).get("procedure") if isinstance(j, dict) else None
            if not p:
                msg = (j.get("result") or {}).get("message") if isinstance(j, dict) else None
                stats["no_procedure"] += 1
                writers["errors"].writerow({"member": m.name, "reason": f"no_procedure: {_s(msg)[:200]}"}); continue
            t, lots, units, files = flatten(p)
            writers["tenders"].writerow(t)
            for r in lots: writers["lots"].writerow(r)
            for r in units: writers["lot_units"].writerow(r)
            for r in files: writers["files"].writerow(r)
            stats["tenders"] += 1
    finally:
        for h in handles.values():
            h.close()
    stats["seconds"] = round(time.time() - t0, 1)
    return stats


def fetch_attachments(procedure_ids: list[str], dest: str, cache_dir: str, max_mb: float | None = None) -> list[str]:
    """Pull the attachments of the given tenders out of the 420 GB split archive by byte range."""
    z = open_data_zip(cache_dir)
    want = {f"data_{i}/" for i in procedure_ids}
    got = []
    for m in z.members:
        if m.is_dir:
            continue
        parts = m.name.split("/")
        if len(parts) < 4 or parts[2] + "/" not in want:
            continue
        if max_mb and m.usize > max_mb * 1e6:
            print(f"  skip {m.name} ({m.usize/1e6:.0f} MB > {max_mb} MB)", file=sys.stderr)
            continue
        safe = [re.sub(r"[^\w.\-\[\]() ]", "_", x).lstrip(".") or "_" for x in parts[2:]]
        path = os.path.join(dest, *safe)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        z.extract(m, path)
        got.append(path)
        print(f"  {path}  ({m.usize/1e6:.1f} MB)", file=sys.stderr)
    return got


def fetch_many(procedure_ids, dest: str, cache_dir: str, max_mb: float = 200, workers: int = 8,
               name_filter=None) -> dict:
    """Parallel version of fetch_attachments for many tenders. Skips files already on disk.
    ``name_filter`` (callable on the archive path) restricts which files are pulled."""
    from concurrent.futures import ThreadPoolExecutor
    z = open_data_zip(cache_dir)
    want = {f"data_{i}" for i in procedure_ids}
    jobs = []
    for m in z.members:
        parts = m.name.split("/")
        if m.is_dir or len(parts) < 4 or parts[2] not in want:
            continue
        if name_filter and not name_filter(m.name):
            continue
        if m.usize > max_mb * 1e6:
            continue
        safe = [re.sub(r"[^\w.\-\[\]() ]", "_", x).lstrip(".") or "_" for x in parts[2:]]
        path = os.path.join(dest, *safe)
        if os.path.exists(path) and os.path.getsize(path) == m.usize:
            continue
        jobs.append((m, path))
    stats = {"files": len(jobs), "bytes": sum(m.usize for m, _ in jobs), "errors": 0}

    def one(job):
        m, path = job
        os.makedirs(os.path.dirname(path), exist_ok=True)
        try:
            z.extract(m, path + ".part"); os.replace(path + ".part", path)
        except Exception as e:  # keep going; report at the end
            print(f"  ERR {m.name}: {e}", file=sys.stderr); return 1
        return 0

    t0 = time.time()
    with ThreadPoolExecutor(workers) as ex:
        for i, err in enumerate(ex.map(one, jobs), 1):
            stats["errors"] += err
            if i % 200 == 0:
                print(f"  {i}/{len(jobs)} files, {time.time()-t0:.0f}s", file=sys.stderr, flush=True)
    stats["seconds"] = round(time.time() - t0)
    return stats
