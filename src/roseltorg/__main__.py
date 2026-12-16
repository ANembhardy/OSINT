"""python -m roseltorg {index,extract,fetch} -- see docs/05-roseltorg-rosatom.md"""
import argparse
import json
import os
import sys

from . import extract as ex


def main(argv=None):
    ap = argparse.ArgumentParser(prog="roseltorg")
    ap.add_argument("--out", default="out/roseltorg")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("index", help="read both central directories, write file listings")
    e = sub.add_parser("extract", help="flatten tender JSON into CSV tables")
    e.add_argument("--limit", type=int, help="only the first N JSON files (archive order)")
    e.add_argument("--workers", type=int, default=4)
    f = sub.add_parser("fetch", help="download attachments of given tenders by byte range")
    f.add_argument("ids", nargs="+")
    f.add_argument("--max-mb", type=float, default=200)
    a = ap.parse_args(argv)

    cache = os.path.join(a.out, "cache")
    os.makedirs(cache, exist_ok=True)
    if a.cmd == "index":
        jz = ex.open_json_zip(cache)
        print("json files:", ex.write_index(jz, os.path.join(a.out, "index_json.tsv.gz")))
        dz = ex.open_data_zip(cache)
        print("attachment files:", ex.write_index(dz, os.path.join(a.out, "index_attachments.tsv.gz")))
    elif a.cmd == "extract":
        print(json.dumps(ex.extract(a.out, cache, a.limit, a.workers), indent=1))
    elif a.cmd == "fetch":
        got = ex.fetch_attachments(a.ids, os.path.join(a.out, "attachments"), cache, a.max_mb)
        print(f"{len(got)} files", file=sys.stderr)


if __name__ == "__main__":
    main()
