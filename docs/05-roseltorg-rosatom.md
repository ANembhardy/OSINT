# Roseltorg / Rosatom tender dump (DDoSecrets)

Source: https://data.ddosecrets.org/Rosatom%20State%20Corporation%20Electronic%20Trading%20Platform/
This is a 2025-10-18 dump of atom2.roseltorg.ru, the electronic trading platform Rosatom
and its subsidiaries use for procurement. It is a separate line of work from the
Russia–China tracker and lives in its own package, `src/roseltorg/`.

## What is on the server

| path | size | content |
|---|---|---|
| `README.txt` | 1 KiB | leaker's note, uses tender 723120 as the worked example |
| `projects-by-country.txt` | 1.4 KiB | count of tenders per delivery country |
| `dump_json-database.zip` | 3.4 GiB | 519,525 files `dump/json/data_<id>.json`, one per tender |
| `data/dump_data.z01` … `z12`, `.zip` | 12 × 32 GiB + 6.2 GiB | split zip, 459,816 attachments (457 GB unpacked) for 142,710 tenders under `dump/data/data_<id>/` |
| `screenshots/` | 6 PNGs | platform screenshots (Zaporizhzhia NPP, El-Dabaa, Arako) |

Attachments by type: 168k PDF (221 GB), 201k DOCX (24 GB), 29k DOC, 25k ZIP (68 GB),
13k RAR (62 GB), 13k XLSX, 6k 7z (28 GB), plus a few hundred images and multi-part archives.

## How the extraction avoids downloading 420 GB

The server answers HTTP Range requests, so nothing is downloaded whole. `remotezip.py`
reads the zip's central directory from the tail of the last segment (ZIP64 and split
archives are handled), which gives the name, size, segment and offset of every file.
After that any single file can be pulled out by byte range and CRC-checked. The
metadata pass groups neighbouring JSON files into 32 MB range requests and runs eight
in parallel, so the whole 3.4 GiB JSON archive streams through in about six minutes
and nothing but the flattened tables is kept on disk.

## Commands

```bash
export PYTHONPATH=src
python3 -m roseltorg index            # both central directories -> index_*.tsv.gz  (~30 s)
python3 -m roseltorg extract          # all tender JSON -> CSV tables              (~6 min)
python3 -m roseltorg.summary          # summary.md + foreign_leads.csv
python3 -m roseltorg fetch 723120     # attachments of given tenders (default skip >200 MB)
python3 -m roseltorg.todb             # load all tables into out/roseltorg/roseltorg.db (SQLite, ~3 GB)
python3 src/roseltorg/sanctions.py    # first-screen sanctions check of organisers via OCCRP Aleph
# live recheck against the current OpenSanctions export (download targets.simple.csv first)
PYTHONPATH=src python3 -I src/roseltorg/sanctions_live.py targets.simple.csv
```

Everything is written under `out/roseltorg/`, which is git-ignored because the dump
contains names, phone numbers and e-mail addresses of procurement staff.

## Output tables

* `tenders.csv.gz`, one row per tender: registry number, type, title, dates, organiser
  name, INN, address and derived country, contact person, delivery countries,
  end customers (`lot_customers_info`), number of files, platform URL.
* `lots.csv.gz`: start and final price, currency, winner_id, customer names and INNs,
  delivery places, OKPD2 codes.
* `lot_units.csv.gz`: item lines with English name, quantity, unit price, incoterms,
  delivery country and delivery window. Delivery country lives here.
* `files.csv.gz`: every attachment the JSON references, with SHA-256 and size.
  Only about 30% of tenders actually have their attachments in the split archive.
* `errors.csv.gz`: JSON files that held no tender. 42,612 are the platform's
  "no rights to view this procedure type" reply, 1,504 are empty.
* `index_json.tsv.gz`, `index_attachments.tsv.gz`: the archive listings, with segment
  and offset, so anything can be located without reading the central directory again.

## First pass, 2026-12-16

475,409 tenders parsed, published 2019 to October 2025. 86% are price monitoring
requests (`Мониторинг цен`), which are market soundings rather than awards, so prices
are often blank. The per-country delivery counts reproduce `projects-by-country.txt`
exactly, which confirms the parse.

10,086 tenders have a foreign organiser or a delivery point outside Russia and are
listed in `foreign_leads.csv`. The larger clusters are Rooppur in Bangladesh (2,856),
Akkuyu in Turkey (2,594, mostly organised by Akkuyu Nuclear itself), Belarus (1,260),
El-Dabaa in Egypt (781) and Paks II in Hungary (543, mostly Atomstroyexport). Smaller ones
include RAOS Project Oy in Finland (Hanhikivi, 249), Uranium One entities in the
Netherlands, Tenex-Japan, Arako spol. s r.o. in the Czech Republic buying valves for
El-Dabaa (the README's example), and 15 tenders with delivery to Iran.

Things to be careful with. Organiser country comes from the registered address, so a
Russian branch office abroad still shows as Russia. `winner_id` is a platform-internal
contragent id with no name attached in this dump. Keyword matching on titles is noisy:
"ЗАЭС" is usually ВПО «ЗАЭС» (Zarubezhatomenergostroy), not the Zaporizhzhia plant.

Leads from the second pass are in `docs/06-roseltorg-leads-2026-12.md`.

## Next steps

1. Pull and text-extract attachments for the foreign leads that have them
   (`n_attachments_in_dump > 0`), starting with Egypt, Hungary, Iran and the EU-registered
   organisers. Contract drafts and technical specs name suppliers and manufacturers.
2. Match organiser and customer INNs against the EU, UK and US sanctions lists.
3. Search titles and item lines properly for occupied-territory sites
   (Запорожская АЭС, Энергодар) and for dual-use OKPD2 codes.
4. Resolve `winner_id` from the attachments (protocols) where possible.
