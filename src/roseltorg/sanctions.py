"""First-screen sanctions check of organiser INNs against sanction-tagged entities in OCCRP Aleph.

Aleph mirrors OpenSanctions; each hit carries a `publisher` (e.g. OFAC SDN, EU FSF,
UK HMT, Ukraine NSDC). The mirror can lag the live lists, so a "no" here is not clearance.
Uses curl (the Python urllib path through this environment's proxy was very slow).
"""
import csv, json, sqlite3, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

API = "https://aleph.occrp.org/api/2/entities"


def lookup(inn: str) -> tuple[str, list[str], list[str]]:
    cmd = ["curl", "-sS", "-m", "90", "--retry", "3", "-G", API,
           "--data-urlencode", f"filter:properties.innCode={inn}",
           "--data-urlencode", "filter:properties.topics=sanction", "--data-urlencode", "limit=30"]
    try:
        d = json.loads(subprocess.run(cmd, capture_output=True, timeout=300).stdout)
    except Exception:
        return inn, ["ERROR"], []
    pubs, names = set(), set()
    for e in d.get("results", []):
        pubs.update(e["properties"].get("publisher", []))
        names.update(e["properties"].get("name", [])[:1])
    return inn, sorted(pubs), sorted(names)


def run(db_path: str, out_csv: str, inns: dict[str, str]):
    db = sqlite3.connect(db_path)
    with ThreadPoolExecutor(8) as ex, open(out_csv, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["inn", "organiser", "n_tenders", "sanctioned", "publishers", "names"])
        for inn, pubs, names in ex.map(lookup, sorted(inns)):
            n = db.execute("SELECT count(*) FROM tenders WHERE org_inn=?", (inn,)).fetchone()[0]
            w.writerow([inn, inns[inn], n, "error" if pubs == ["ERROR"] else ("yes" if pubs else "no"),
                        " | ".join(pubs), " | ".join(names)[:300]])


if __name__ == "__main__":
    db = sqlite3.connect("out/roseltorg/roseltorg.db")
    top = int(sys.argv[1]) if len(sys.argv) > 1 else 150
    inns = {r[0]: r[1] for r in db.execute(
        "SELECT org_inn, max(org_full_name) FROM tenders WHERE org_inn!='' GROUP BY org_inn ORDER BY count(*) DESC LIMIT ?", (top,))}
    for inn in sys.argv[2:]:
        r = db.execute("SELECT max(org_full_name) FROM tenders WHERE org_inn=?", (inn,)).fetchone()
        if r and r[0]:
            inns[inn] = r[0]
    run("out/roseltorg/roseltorg.db", "out/roseltorg/sanctions_check.csv", inns)
