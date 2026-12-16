"""Load the extracted CSV tables into one SQLite file: out/roseltorg/roseltorg.db"""
import csv, gzip, os, sqlite3, sys

csv.field_size_limit(1 << 30)


def load(out_dir: str) -> str:
    path = os.path.join(out_dir, "roseltorg.db")
    if os.path.exists(path):
        os.remove(path)
    db = sqlite3.connect(path)
    for name, fn, delim in (("tenders", "tenders.csv.gz", ","), ("lots", "lots.csv.gz", ","),
                            ("lot_units", "lot_units.csv.gz", ","), ("files", "files.csv.gz", ","),
                            ("attachments", "index_attachments.tsv.gz", "\t")):
        with gzip.open(os.path.join(out_dir, fn), "rt", encoding="utf-8", newline="") as f:
            r = csv.reader(f, delimiter=delim)
            cols = next(r)
            db.execute(f"CREATE TABLE {name} ({', '.join('"' + c + '" TEXT' for c in cols)})")
            db.executemany(f"INSERT INTO {name} VALUES ({', '.join('?' * len(cols))})", r)
        db.execute(f"CREATE INDEX ix_{name}_pid ON {name}(procedure_id)")
    db.commit()
    db.close()
    return path


if __name__ == "__main__":
    print(load(sys.argv[1] if len(sys.argv) > 1 else "out/roseltorg"))
