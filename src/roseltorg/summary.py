"""First-pass summary of the extracted Roseltorg tables -> markdown + leads CSV."""
from __future__ import annotations

import collections
import csv
import gzip
import os
import sys

csv.field_size_limit(1 << 30)

RU = "Россия"


def _rows(out_dir, name):
    with gzip.open(os.path.join(out_dir, f"{name}.csv.gz"), "rt", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(f)


def _f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return 0.0


def summarise(out_dir: str) -> str:
    tenders = list(_rows(out_dir, "tenders"))
    with gzip.open(os.path.join(out_dir, "index_attachments.tsv.gz"), "rt", encoding="utf-8") as f:
        att = collections.Counter(r["procedure_id"] for r in csv.DictReader(f, delimiter="\t"))

    by_year = collections.Counter((t["date_published"] or "")[:4] for t in tenders)
    ptype = collections.Counter(t["procedure_type"] for t in tenders)
    org_c = collections.Counter(t["org_country"] for t in tenders)
    orgs = collections.Counter((t["org_full_name"], t["org_inn"], t["org_country"]) for t in tenders)

    deliv = collections.Counter()
    deliv_cust = collections.defaultdict(collections.Counter)
    for t in tenders:
        for c in filter(None, t["delivery_countries"].split(" | ")):
            if c != RU:
                deliv[c] += 1
                deliv_cust[c][t["org_full_name"]] += 1

    leads = [t for t in tenders
             if t["org_country"] not in (RU, "") or any(
                 c not in (RU, "") for c in t["delivery_countries"].split(" | "))]
    for t in leads:
        t["n_attachments_in_dump"] = att.get(t["procedure_id"], 0)
    leads.sort(key=lambda t: (t["delivery_countries"], t["date_published"]))
    with open(os.path.join(out_dir, "foreign_leads.csv"), "w", encoding="utf-8", newline="") as f:
        cols = ["procedure_id", "registry_number", "date_published", "procedure_type", "org_full_name",
                "org_inn", "org_country", "delivery_countries", "customers", "title", "currency",
                "start_price_sum", "n_attachments_in_dump", "url"]
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader(); w.writerows(leads)

    L = ["# Roseltorg / Rosatom tender dump: first-pass summary", ""]
    L += [f"- tenders parsed: **{len(tenders):,}**",
          f"- tenders with attachments in the split archive: **{sum(1 for t in tenders if att.get(t['procedure_id'])):,}**",
          f"- tenders with a non-Russian organiser or delivery country: **{len(leads):,}** (see `foreign_leads.csv`)", ""]
    L += ["## By year published", "", "| year | tenders |", "|---|---|"]
    L += [f"| {y or '?'} | {n:,} |" for y, n in sorted(by_year.items())]
    L += ["", "## Procedure types", "", "| type | n |", "|---|---|"]
    L += [f"| {k} | {n:,} |" for k, n in ptype.most_common(12)]
    L += ["", "## Organiser country (from registered address)", "", "| country | tenders |", "|---|---|"]
    L += [f"| {k or '(blank)'} | {n:,} |" for k, n in org_c.most_common(30)]
    L += ["", "## Top 25 organisers", "", "| organiser | INN | country | tenders |", "|---|---|---|---|"]
    L += [f"| {o} | {i} | {c} | {n:,} |" for (o, i, c), n in orgs.most_common(25)]
    L += ["", "## Non-Russian organisers", "", "| organiser | INN | country | tenders |", "|---|---|---|---|"]
    L += [f"| {o} | {i} | {c} | {n:,} |" for (o, i, c), n in orgs.most_common() if c not in (RU, "")][:60]
    L += ["", "## Delivery countries outside Russia (lot units)", "",
          "| country | tenders | main organisers |", "|---|---|---|"]
    for c, n in deliv.most_common(40):
        top = "; ".join(f"{o} ({k})" for o, k in deliv_cust[c].most_common(3))
        L.append(f"| {c} | {n:,} | {top} |")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    d = sys.argv[1] if len(sys.argv) > 1 else "out/roseltorg"
    md = summarise(d)
    open(os.path.join(d, "summary.md"), "w", encoding="utf-8").write(md)
    print(md)
