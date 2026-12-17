"""Screen every organiser and customer INN against a local OpenSanctions targets.simple.csv.

Download: https://data.opensanctions.org/datasets/latest/default/targets.simple.csv
(CC BY-NC 4.0). Matching is on exact INN in the `identifiers` column, so it only
finds entities whose INN the issuing list (or OpenSanctions enrichment) records.
"""
import csv, re, sqlite3, sys

# datasets that are actual sanctions / export-control designations (others in the
# file are registries, PEP lists, enrichment and tagging, which are not designations)
SANCTION_RX = re.compile(r"(?i)sanction|SDN|consolidated|FCDO|HMT|embargo|freez|entity list|russian list|"
                         r"designated|official journal|sanctions map|strategic high-tech|end user|NSDC")

csv.field_size_limit(1 << 30)


def load_index(path):
    idx = {}
    with open(path, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            if r["schema"] not in ("Company", "Organization", "LegalEntity", "PublicBody"):
                continue
            for ident in r["identifiers"].split(";"):
                if re.fullmatch(r"\d{10}|\d{12}", ident.strip()):
                    e = idx.setdefault(ident.strip(), {"names": set(), "datasets": set(), "programs": set(), "first_seen": r["first_seen"]})
                    e["names"].add(r["name"]); e["datasets"].update(d for d in r["dataset"].split(";") if d)
                    e["programs"].update(p for p in r["program_ids"].split(";") if p)
                    e["first_seen"] = min(e["first_seen"], r["first_seen"])
    return idx


def screen(db_path, targets, out_csv):
    idx = load_index(targets)
    db = sqlite3.connect(db_path)
    orgs = {}
    for inn, name, n in db.execute("SELECT org_inn, max(org_full_name), count(*) FROM tenders WHERE org_inn!='' GROUP BY org_inn"):
        orgs[inn] = [name, n, 0]
    for inns, names in db.execute("SELECT customer_inns, customers FROM lots WHERE customer_inns!=''"):
        for inn, nm in zip(inns.split(" | "), names.split(" | ")):
            inn = inn.strip()
            if inn:
                orgs.setdefault(inn, [nm, 0, 0])[2] += 1
    with open(out_csv, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["inn", "name", "tenders_as_organiser", "lots_as_customer", "sanctioned", "datasets", "programs", "listed_names"])
        hits = 0
        for inn, (name, n, c) in sorted(orgs.items(), key=lambda kv: -(kv[1][1] + kv[1][2])):
            e = idx.get(inn)
            sanc = sorted(d for d in e["datasets"] if SANCTION_RX.search(d)) if e else []
            hits += bool(sanc)
            w.writerow([inn, name, n, c, "yes" if sanc else "no",
                        " | ".join(sanc), " | ".join(sorted(e["programs"]))[:300] if e else "",
                        " | ".join(sorted(e["names"]))[:200] if e else ""])
    return len(orgs), hits


if __name__ == "__main__":
    print(screen("out/roseltorg/roseltorg.db", sys.argv[1], "out/roseltorg/sanctions_live.csv"))
