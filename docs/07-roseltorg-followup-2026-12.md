# Roseltorg / Rosatom dump: follow-up (2026-12-17)

This follows up on `06-roseltorg-leads-2026-12.md`. It covers six things: a live
sanctions recheck, supplier names from the occupied-territory tenders, distributors
behind the Western-brand tenders, the security-system tenders, plan files inside design
archives, and a manual checklist for the payment-agent winners. The CSVs named here
are in `out/roseltorg/` (git-ignored because they hold staff names and contacts).
The code in `src/roseltorg/` regenerates them.

A correction to doc 06 comes first. It said Promsvyazbank does not appear in the dump.
That was true of the metadata, but the attachments name it hundreds of times (section 2).

## 1. Live sanctions recheck

Every organiser and lot customer INN was matched against the current OpenSanctions
`targets.simple` export, downloaded 2026-12-17. Only real sanctions datasets count;
company registers and PEP lists are ignored. The output is `sanctions_live.csv`, made
by `src/roseltorg/sanctions_live.py`.

- **Organisers:** 190 of the 309 organisers are on at least one list. Of all 332
  entities screened, 45 are US-listed, 16 EU, 21 UK and 196 Ukraine (NSDC).
- **Unlisted occupied-territory operators:** the companies that run Rosatom's business
  in occupied Ukraine are still on no list, by INN or by name. They are Energosbyt
  Luhansk (9725129223, 311 tenders), Energosbyt Donetsk (9725129199, 286), Energosbyt
  Zaporozhye (9725129181, 195), Energosbyt Kherson (9725129343, 129) and
  Teplovodokanal of Enerhodar (9721235012, 68). The ZNPP operating company (9721179921)
  is listed by the US, UK, Canada, Australia, New Zealand and Ukraine. Its sister
  companies are not. This is the clearest designation gap in the data.
- **Unlisted Novovoronezh firm:** Novovoronezh NPP-Avto (3651008478, 3,793 tenders) is
  on no list either.
- **Payment-agent organisers:** CKBM (7806394392) and the two Rosatom training ANOs
  (7706470787, 4025450383) are listed by Ukraine only. Rosatom Additive Technologies
  is listed by the US, UK, Canada and Ukraine. VNIINM (Bochvar institute)
  (7734598490) is listed by the UK and Ukraine.

## 2. Promsvyazbank and the A7 thread

PSB (INN 7744000912) is the Russian state bank for defence and for the occupied
regions, and A7 was built around it. It appears in the documents of 394 tenders from
2024–2025:

| Organiser | Tenders naming PSB |
|---|---|
| Energosbyt Luhansk | 174 |
| Energosbyt Donetsk | 110 |
| Energosbyt Kherson | 84 |
| Teplovodokanal (Enerhodar) | 21 |
| Energosbyt Zaporozhye | 3 |
| VPO Tochmash | 2 |

In the occupied-territory contracts PSB is the organiser's own bank. The accounts are
held at PSB in Moscow, at the Luhansk branch, and at the Yaroslavl branch for
Teplovodokanal. The Tochmash case is the LDL-NN contract in section 4. So the Rosatom
entities in occupied Ukraine bank with PSB, and so does at least one supplier of
Western parts to a sanctioned Rosatom plant.

There is still no mention of A7, A7A5 or Grinex. Every "A7" hit was a part number or
a grade.

## 3. Occupied Ukraine: who supplies the Energosbyt companies

The documents of 824 occupied-territory tenders were scanned for third-party INNs and
company names (`occupied_docscan.csv`). Most named parties are price-quote respondents
or payees, not confirmed winners. All of the INNs below were checked against
OpenSanctions.

| Tender | Organiser and subject | Named party | Role | Listed? |
|---|---|---|---|---|
| 694336 (2025-06) | Energosbyt Luhansk, smart electricity meters | Energomera Engineering 2635812104 (Stavropol); Avangard 6732166118 (Smolensk, Incotex/"Mercury" meters); AtomTsifroSbyt 9725039450 (Rosatom) | price-quote respondents | no |
| 677115 (2025-04) | Energosbyt Kherson, office rental | a sole proprietor registered in Crimea (details in `occupied_docscan.csv`) | sub-lessor in the draft lease | no |
| 697755 (2025-07) | Teplovodokanal Enerhodar, crane inspection | OOO "KTsPB" 9103087507 (Crimea) | named contractor | no |
| 678236 (2025-05) | Energosbyt Luhansk, Aktion 360 subscription | Forpost-Krasnodar 2312202486; Aktion 360 Don 6164135103 | quote respondents | no |
| 712485 (2025-08) | Energosbyt Donetsk, bill printing and delivery | GUP DNR "Voda Donbassa" 9303031163; DNR regional housing fund 9303039476 | payees whose charges go on the joint bills | no |
| 721535 (2025-09) | Energosbyt Kherson, bill printing | Forms Technology 7706225224; BBS 5043059336 | quote respondents | no |
| 533732 (2024-01) | Energosbyt Luhansk, vehicle insurance | Soglasie Insurance 7706196090; Surgutneftegaz Insurance 8601023568 | insurer quotes | Soglasie: EU (2026), AU, CA, CH and others. SNG Insurance: US non-SDN list and Ukraine |

What this gives an investigator:

- **Meters:** Rosatom's Luhansk retailer sources smart meters from mainstream Russian
  makers. Energomera and Incotex are both large exporters of meters, so they are worth
  checking against EU and UK lists, and for EU subsidiaries.
- **Insurance:** a Russian insurer listed by the EU in 2026 was quoting to insure
  vehicles in occupied Luhansk in January 2024.
- **Joint billing:** the Donetsk contract shows Energosbyt Donetsk acting as the
  billing agent for the occupation authority's water company and housing fund.

## 4. Western-brand tenders: distributors

Attachments of the 432 high-priority-goods tenders were scanned (`brands_docscan.csv`).
Twenty-two insist on original parts or allow no substitutes. Examples:

- Zeiss microscope service at SCC
- Canberra spectrometer repair at NZKhK
- Heidenhain and Fanuc parts for OKBM Afrikantov
- Endress+Hauser instruments for Alabuga-Volokno
- microchips for a Rosatom instrument-making institute

One draft contract names a supplier outright.

- **Supplier:** OOO GK "LDL-NN" (INN 5262307790, OGRN 1145262012158, Nizhny Novgorod,
  ul. Vaneeva 205, office 210; bank: PSB, Privolzhsky branch).
- **Tenders:** it is pre-filled as the seller in VPO Tochmash's draft contracts for
  Fanuc servo motors (tenders 569245, 2024-05-22, and 572034, 2024-05-30).
- **Status:** Tochmash is on the US SDN list and the EU list. LDL-NN is on no list.
  Fanuc is Japanese, and Japan bans exports of machine-tool parts to Russia.
- **Next step:** this is the most concrete diversion lead so far. Pull LDL-NN's
  customs records and its other customers.

## 5. Security systems

There are 4,382 security tenders (video, access control, intrusion detection,
inspection) in `security_index.csv`. Attachments for the 1,412 that have them were
downloaded and scanned for brands, suppliers and "no substitute" clauses (`security_docscan.csv`).

**Scope limit.** I read these documents only for vendors, components, prices and
contract terms. I did not extract or summarise sensor or camera placement, perimeter
layout, guard posts or response procedures at nuclear sites. Some of the organisers
run weapons work.

The general picture matches the metadata. After 2022 the cameras are Hikvision,
HiWatch and Dahua, plus Russian Beward and RVi, with Sony sensors inside. Western
cameras and access-control products drop out. Western and Taiwanese network,
detection and IT parts keep appearing in new projects, though:

| Tender | Organiser | Project | Components named |
|---|---|---|---|
| 571512 (2024-05, 71.5m RUB), 557804, 562165 | NPK Dedal (state defence order supplier; Ukraine-listed) | engineering security equipment, Kalinin NPP | Moxa industrial switches, NPort converters, ioLogik modules |
| 664108 (2025-03) | Atomstroyexport | access control and alarms, Kursk NPP-2 unit 1 | Moxa SFP modules and media converters |
| 667633 (2025-04) | Atomstroyexport | construction-site personnel and vehicle control | Moxa, Cisco SFP-10G-SR, Milestone, Optex, Bosch, HID multiCLASS |
| 629141 (2024-12, 90.4m RUB) | Techsnabexport (Tenex) | rebuild of the Tenex-TS terminal's physical-protection system | Axis cameras, Moxa NPort, Dell, Tyco |
| 644222 (2025-01), 719365 (2025-09, 8.3m RUB) | Berkut Monitoring Systems (7706433961, not listed) | maintenance of an engineering security complex | CEIA HI-PE metal detectors, Cisco 2960X, Vertiv, Sony; Panasonic PBX parts "no substitute" |
| 568949, 569597 (2024-05) | Sverdlovsk research institute of chemical engineering | access-control modernisation | existing Cisco Catalyst and HP servers |
| 459737 (2023-05) | Atomstroyexport | El-Dabaa site access control (Egypt) | CEIA SMD 600 Plus walk-through detectors |
| 548455 (2024-03) | Akkuyu Nuclear | physical-protection equipment, Akkuyu (Turkey) | Motorola DM4600e radios |
| 622034 (2024-11, 75.1m RUB) | Promyshlennye Innovatsii | security installation at SCC (Seversk), isotope plant | Cisco IE industrial switches and GLC-LH-SMD optics (about 26 line items), Nvidia T600 |
| 691634 (2025-06) | Berkut Monitoring Systems | spare parts for an engineering security complex | Dell PERC controllers, Nvidia Quadro P620, Supermicro disk shelves ("or equivalent") |

Reading these:

- **Moxa:** Moxa (Taiwan) shows up across Rosatom's protection projects, including the
  Dedal defence-order contract and Kursk NPP-2. Taiwan's export rules have covered
  some networking goods to Russia since 2022. A check on the Moxa distribution chain
  into Russia is worthwhile.
- **CEIA:** CEIA (Italy) metal detectors are named in 2025 maintenance contracts for
  Russian security systems. That may only be servicing kit installed before 2022.
  Supplying new units would breach EU rules.
- **Projects abroad:** the El-Dabaa and Akkuyu purchases are for projects outside
  Russia, where sourcing Western kit can be lawful.
- **Cisco, Nvidia and Supermicro:** new installations at SCC in late 2024 and spare
  parts in mid-2025 specify US-made switches, GPUs and server hardware. All three are
  on US export-control lists for Russia, so whoever supplied them is a lead.
- **Totals:** across all 1,412 tenders, 241 name a brand and 53 have a "no substitute"
  or "compatible with existing" clause. Most of these are Hikvision, Dahua or the
  Eleron HID reader format, not the HID brand.

## 6. Plans inside design archives

Of 5,577 design-named archives (27.6 GB), about 2,000 have been opened so far. Each was
fetched, its file list read, plan drawings kept and the archive deleted. The file
listing is `att/design3/archive_listing.tsv`. Plan files found so far:

- **Angarsk AECC:** general plan for the lithium hydroxide monohydrate plant (307014,
  2021, drawing 897-301б-ГП).
- **Smolensk NPP-Service:** general plan behind an environmental-measures design job
  (634305, 2024-12).
- **Atomdata-Center:** site utility layouts for a data-centre site: roads, heating,
  water, power, phone ducts and HVAC (606401, 2024-09).
- **Atomkomplekt:** the Xelent data centre in St Petersburg (414002, 2022). The
  archive includes the site plan and contractors' drawings for its security
  subsystems. I listed these but did not review them.
- **V/O Izotop:** site layout plan (SPZU) for its base in Staraya Kupavna, Moscow
  region (564038, 2024-05).
- **Volgodonsk NPP-Service:** DWG project set for the service building
  reconstruction, including the construction-organisation plan (566689, 2024-05).
- **CKBM:** equipment layout sketch for a new design-and-survey job (628549, 2024-11).
- **Pyrolysis system:** layout of heating zones and equipment on steelwork for a
  pyrolysis system in building 00UKS (533781, 2024-01).

Most other kept files are part drawings (RENERA busbars and brackets, Isoplit and
renewables parts), not site plans.

Plan files already found in plain attachments (doc 06 and `site_plans_index.csv`):

- **Tailings dams:** NZKhK tailings dam monitoring (561432, 715220); reconstruction of
  CMP tailings no. 3 (671779, 672729).
- **Radwaste:** a solid radwaste store for 5,700 containers (407542).
- **Alabuga-Volokno:** a temporary road to a tent structure (709233, 2025-08).
- **SCC:** the nitrogen-hydrogen station (467070, 540106).
- **Kazakhstan:** Rusatom Service surveys for the Ust-Kamenogorsk TPP (716049, 716354).

## 7. Payment-agent winners: manual checklist

The winners are not in the dump. Every lot shows status 8 (completed) with no winner
or final price. zakupki.rosatom.ru is a JavaScript application that streams search
results, so reading it would take many requests from an identifiable cloud address.
I stopped after two page loads. Check these by hand over Tor: search the registry
number on `https://zakupki.rosatom.ru/?link=procurements`, then open the result's
"Протоколы" tab for the winner.

| Registry no. | Platform ID | Date | Organiser INN |
|---|---|---|---|
| ATOM01072400244 | 581817 | 2024-07-01 | 7724424381 Rosatom Additive Technologies |
| ATOM04072400242 | 583067 | 2024-07-04 | 7806394392 CKBM |
| ATOM05072400377 | 583646 | 2024-07-05 | 7806394392 CKBM |
| ATOM08072400220 | 583889 | 2024-07-08 | 7724424381 |
| ATOM08072400292 | 583963 | 2024-07-08 | 7806394392 |
| ATOM22072400025 | 587688 | 2024-07-22 | 7724424381 |
| ATOM01082400211 | 591539 | 2024-08-01 | 7724424381 |
| ATOM14022500390 | 650251 | 2025-02-14 | 7706470787 Rosatom Corporate Academy |
| ATOM24042500204 | 675946 | 2025-04-24 | 7706470787 |
| ATOM18062500331 | 691976 | 2025-06-18 | 4025450383 Rosatom Technical Academy |
| ATOM08092500227 | 717024 | 2025-09-08 | 7734598490 |
| ATOM07072500304 | 697741 | 2025-07-07 | 5410043399 RENERA (Wonik line) |
| ATOM09072500424 | 698820 | 2025-07-09 | 5410043399 RENERA (Wonik line) |

Rosatom does not publish many of its 223-FZ results on the federal EIS
(zakupki.gov.ru), but searching the registry numbers there is a cheap second check.
The protocols, where public, list every bidder's name and INN, and in practice those
are the payment agents.

## 8. DSP ("for official use") documents

Searching the 459,816 attachment names for DSP markings gives 157 files. Most are
the NDAs and access procedures that Rosatom buyers attach instead of the restricted
spec: the bidder signs, and the DSP document is sent by courier or registered post.
After removing those, 88 files in 76 tenders remained. They were downloaded from the
leak mirror, converted, and OCR'd where they were scans. The index is
`out/roseltorg/dsp/dsp_index.csv`. Some hits are false: "ДСП-120" is an electric arc
furnace, and VNIIEF's "spec" files (286762, 598473, 243309) are placeholders saying
the real spec is released only after signing an NDA.

What the genuine DSP material and its surrounding tenders show:

- **NPO Centrotech (INN 6629020796, US SDN and Ukraine listed):** TVEL's gas
  centrifuge maker in Novouralsk. In 2024–2025 it ran DSP-classified purchases of:
  - a robotic complex of three CNC machining centres (715368, 715508)
  - a second robotic complex (715779)
  - a CNC machining centre with manipulator, model JHV-1020, maker unverified (719171)
  - a video measuring system for a part called "cover 1034" (723839, 723852;
    the DSP spec itself is in the dump)
  - moving its centrifuge-production equipment (689427)

  Its open tenders since March 2022 ask by name for Western industrial parts:
  - Phoenix Contact (20 tenders), Weidmüller (12), SMC (10), ABB (6), Siemens (5)
  - Kennametal/Gühring (5), Mitsubishi tooling (4), Fanuc robot modernisation (3)
  - Festo, Parker, Yaskawa servo motors, Agilent repair kits, Hexagon, Sandvik, Iscar

  The Siemens tender of 2025-10-09 (725877) lists S7-1200 CPUs and modules and
  Sinamics cables "for the manufacture of printers". It says equivalents are not
  allowed and attaches a justification. Many of these tenders also require proof
  that the goods come through an official distributor. No supplier is named in the
  documents. The winners are the next thing to check (zakupki.rosatom.ru, manually).
- **BREST-OD-300 (lot code SHB):** Concern Titan-2 ran 251 equipment lots for the
  lead-cooled fast reactor at Seversk from 2023 to 2025, under DSP NDAs. Items
  include steam-generator tooling, supports with collimators, reference channels,
  neutron calibration sources, radwaste handling equipment and pumps. No foreign
  brands appear in the metadata.
- **Swiss and Swedish spare parts, "no analogues":** MSZ Elektrostal bought diamond
  indenters for an Ernst (Swiss) AT-130 hardness tester in 2022 and 2024 (363707,
  568676). The DSP spec rules out analogues because the tester is already installed.
  AEM-Spetsstal (Izhora) ordered SKF bearings with analogues forbidden (580376, 2024).
- **SCC Lauffer press:** SCC orders tooling made to its own drawings for a Lauffer
  (German) press (642922, 657378, 2025). This shows the press is in use, but it is not
  a purchase from Germany.
- **VNIIEF (Sarov, EU/UK/US listed):** the DSP content is withheld. The metadata shows
  "measuring equipment" for 45.9m RUB awarded in 2021 (286762), a 40m RUB "secure
  full-lifecycle system" (243309), and 52.6m RUB of R&D for a project whose name is
  replaced by "...." (598473, 2024).

So the restricted specs are mostly not in the dump. The DSP flag is still useful
because it marks which purchases a plant considers sensitive. Centrotech's is the
cluster worth pursuing, together with its open orders for EU and US branded parts.

## 9. RENERA's Korean supply chain

The formation line from doc 06 is one part of a larger flow of Korean equipment and
parts into RENERA's new 4 GWh cell, module and pack plant in Moscow. The plant sits
in the Technopolis Moscow special economic zone; the formation-line delivery address
is RENERA's warehouse at Krasnaya Pakhra. The documents are in
`out/roseltorg/att/renera`.

**The formation line (697741, 698789, 698820; July 2025).**

- **Supplier:** in the first version of the draft contract (697741) the seller is
  already filled in. It is «ГПБ Комплект» (АО) (GPB Komplekt, INN 7724377290, OGRN
  1167746754801, Moscow, Valovaya 26), which banks at Gazprombank. Its deputy general
  director is also the addressee of RENERA's request for quotation. "ГПБК" in the
  later file name stands for GPB Komplekt.
- **Status:** GPB Komplekt is on no sanctions list. OpenSanctions has it only in the
  Russian company register and the securities depository (it has issued bonds).
- **Price:** 72,150,000,000 Korean won, VAT-free as an import. The specification
  gives the country of manufacture as the Republic of Korea, built in 2023.
- **Ownership and delivery:** title passes to RENERA "outside the Russian Federation,
  namely in China or Turkey". RENERA itself does the Russian customs clearance and
  takes delivery at its Krasnaya Pakhra warehouse.
- **Payment:** payment goes into a ring-fenced account at Gazprombank, a "bank
  escort" regime, and any sub-suppliers must open accounts there too. Gazprombank is
  listed by the EU, UK, Switzerland, Canada, Australia and New Zealand, and has been on
  the US SDN list since November 2024. TVEL guarantees RENERA's obligations. TVEL is
  listed only by Ukraine.
- **Scale:** 161 press pre-charge units, 160 formation units of 72 channels, IR/OCV
  testers, sorters, 14 stacker cranes and an IT management system, for 60,036 cells a
  day at 60 Ah. That is roughly 4–5 GWh a year, the whole plant's capacity.
- **Korean maker:** Wonik appears only in the file name of the later version
  ("ГПБК – РЭНЕРА – Wonik"). The contract text names no Korean company. The earlier
  note that "PNE Solution" appears in the item description could not be confirmed and
  should be dropped.
- **Platform currency:** "KPW" (North Korean won) on the platform is a data-entry
  error. The contract is in KRW.

**A second Korean line, insured in won (665536, 667464; March–April 2025).** RENERA
sought cargo insurance through Rosatom's insurance broker, AO "Atomny Strakhovoy
Broker" (INN 7705038292). The insured cargo is a "visual inspection line for
lithium-ion cell production" for the same plant, with a maximum cargo value of
35,224,000,000 KRW. The route runs from ports in China or South Korea to the
construction site in Russia, and the policy excludes the Black and Azov seas. The
signed specification file is named "Huminrobotics", which may point to the Korean
maker; this is unverified.

**Direct freight from Korea (703135, 703367, 709765; July–August 2025).** These are
air and sea freight tenders from Incheon airport (FCA ICN) and Busan port (FOB
Busan) to Technopolis Moscow. In each case the shipper handles Korean export
clearance. The cargo is 20 pallets of battery-module hardware: busbars, boards,
covers, clamps, fuse holders and fasteners. Fifteen of the pallets are lithium-ion
cells, UN3480.

**Routine parts flow through RENERA-Enertek (2022–2025).** RENERA-Enertek
(7813652485, not listed) ran 19 USD-priced component tenders between December 2024
and February 2025, all "FCA, Chundgu (Korea)". The items are module parts: MSD
sockets and connectors (some JST, Japan), boards and aluminium foil. Earlier rounds
in 2022–2023 were priced in CNY and USD with delivery from South Korea. In June 2023
RENERA also tried to buy a used cell-production line from Korea (465383, no
attachments in the dump).

**Customs set-up.** In late 2024 RENERA hired consultants to obtain a Federal Customs
Service permit for the free customs zone procedure (628648, 629999). That lets the
imported equipment and components for the Technopolis building enter duty-free.

**Follow-up: the maker and Korea's export controls (checked 2026-12-17).**

*Manufacturer.* No document in the dump names the Korean maker. The only Korean name
is "Wonik" in the file name of the later contract version. The specification says the
line must be new and built no earlier than 2023, but it is being bought in mid-2025.
That fits a finished line that was never delivered to its original customer.
- **Candidates:** the Korean makers of formation lines are Wonik PNE (formation and
  cycler equipment, from its acquisition of PNE Solution), A-Pro and Hanwha Momentum.
- **Wonik PNE's history:** it supplied formation equipment to Northvolt and Verkor in
  Europe.
- **Stranded equipment:** when Northvolt Ett went bankrupt in October 2024, Korean
  equipment makers such as SFA halted contracts and said finished stock would go to
  other customers.
- **No public record:** no public filing or report links Wonik PNE, or any of the
  others, to RENERA or Russia. The 72.15bn won figure does not appear in Korean
  disclosure searches.
- **Next steps:** Korean export statistics for formation equipment (HS 8504.40 or
  8479.89) to China and Turkey in 2025, Wonik PNE's DART filings for cancelled or
  re-assigned contracts, and Turkish and Chinese import data.

*Korea's controls.* MOTIE's annex 2-2 (상황허가 대상품목), version of 22 Feb 2024 with
1,159 items, was read in full. It has since been widened to 1,402 items (35th
amendment, 2024), so the older version can only understate what is covered. The
annex decides by HS code (General Note 3). It covers new and used goods (Note 2). It
also says a non-controlled plant must not be used to export controlled components
that are its main elements (Note 1). For Russia and Belarus the rule is a ban, with
case-by-case exceptions that are in principle refused.

Codes relevant to the formation line in the February 2024 list:

| Line component | Likely HS | On the Russia list? |
|---|---|---|
| Whole line as a functional unit | 8479.89 | Yes, item 822 (machines with individual functions, n.e.s.) |
| Stacker cranes, conveyors, sorters, tray handling | 8428.39 / 8428.90 | Yes, items 696 and 698 |
| IR/OCV testers, electrical test equipment | 9030.39 / 9030.89 | Yes, items 1143 and 1147 |
| Other measuring and inspection machines (the separate visual inspection line) | 9031.80 | Yes, item 1153 |
| Control computers | 8471.50 | Yes, item 796 |
| Pre-charge and formation units, if classed as static converters | 8504.40 | Only converters for computers (item 877) in the February 2024 version. The 1,402-item version has not been checked. |
| Lithium-ion cells (the July 2025 air freight) | 8507.60 | Yes, item 885 |

The conclusion is that, whichever way the formation line is classified as a whole,
much of it, and probably the line itself, is on Korea's Russia list. The only escape
route is classing the formation units as general static converters, and even then
the cranes, handling and test equipment are controlled. Lithium-ion cells (8507.60)
are listed outright. So the 15 pallets of cells in RENERA's July 2025 Incheon–Moscow
air freight needed a licence, unless it was a pre-2024 contract or an exempt case.

A breach needs an actual export. The documents show plans: an RFQ, draft contracts,
insurance and freight tenders. They do not show that anything shipped. Routing the
sale through China or Turkey does not take it outside Korea's controls if the
exporter knew the destination was Russia, and the Korean government has said it
targets exactly this kind of third-country diversion. The penalties are under
Korea's Foreign Trade Act; their exact size was not checked.

**Why it matters and what to check next.**
- **Korean export controls:** Korea restricts exports to Russia of a long list of
  industrial goods by HS code. The formation and inspection lines need classifying
  against that list. Passing title in China or Turkey makes the paperwork show a
  third-country sale even though the goods are made in Korea and the buyer is a
  UK-listed Rosatom company.
- **Payment risk:** KRW payments routed through a US-designated Russian bank
  expose the Korean seller and any correspondent bank.
- **Leads:** GPB Komplekt's other import contracts, the Wonik connection (Wonik PNE
  makes formation equipment), "Huminrobotics", and the "Chundgu" shipper are the
  threads to pull. Korean customs export data for HS 8543/8479 to China and Turkey
  in 2025–2026 would show whether the line moved.

## 10. Third-country supply routes

**Method.** I pulled every tender that is priced in a foreign currency and delivered to
Russia, plus every tender whose title mentions import, transit or a foreign port. That
gave 1,656 tenders (5,861 files, all from the ddosecrets mirror). I converted them to
text and searched them for:

- title passing outside Russia;
- an Incoterm or shipping point in a "friendly" hub (China, Hong Kong, Turkey, UAE,
  Central Asia, the Caucasus, India and others);
- transit or consolidation wording and "parallel import";
- named foreign companies, and goods of Western, Japanese, Korean or Taiwanese origin.

That flagged 145 tenders. The 19 with the strongest signal all belong to RENERA. Most
of the rest are Rosatom's own projects abroad, which are exports rather than imports
and are listed at the end.

The pattern the user asked about, Western or allied-made goods passing through a third
country into Russia, shows clearly in one place, RENERA's battery plant. Elsewhere the
documents show Chinese suppliers selling direct to sanctioned buyers, with Western or
Japanese parts inside.

### 10.1 RENERA: a whole Korean-made cell plant through China, Turkey and Hong Kong

The formation line in section 9 was not a one-off. Between 4 July and 21 August 2025
RENERA (UK, Canada and Australia-listed) ran price monitorings for every stage of a
cell plant. All of them use the same contract template, with these terms:

- a specification table that says "Date of manufacture 2023, Country of manufacturer
  Republic of Korea";
- ownership passing "at the place of shipment, China or Turkey";
- payment through a Gazprombank escort account, with a TVEL surety form.

| Line | Tenders | Currency | Where title passes |
| --- | --- | --- | --- |
| Slurry mixing | 698307, 711985 | USD | any Hong Kong port (698307); China or Turkey (711985) |
| Logistics line for mixing and electrode areas | 697842, 698783 | USD | China or Turkey |
| Coating, calendering and slitting (2 anode and 2 cathode coating lines, rolling, cutting) | 697412, 698824 | USD | China or Turkey |
| Z-fold electrode stacking | 697409, 697410, 698797, 698815 | USD | China or Turkey |
| Automatic cell assembly | 697845, 698781 | CNY | China or Turkey |
| Formation (section 9) | 697741, 698789, 698820 | KRW (shown as KPW) | China or Turkey |
| Hi-pot (electrical strength) testing of NMC 811/955 60 Ah cells | 698314, 711992 | USD | any Hong Kong port (698314); China or Turkey (711992) |
| Module-to-pack assembly with final DSF and EOL test, 30 ppm, 2 sets | 697411, 698788, 698809 | USD | China or Turkey |

- **Price.** One price leaked into a template. The cell assembly contract (697845) says
  257,301,250 yuan, about US$36 million. With the formation line at 72.15 billion won
  (about US$52 million), these two lines alone come to close to US$90 million.
- **The supplier is a pass-through.** The Hong Kong contracts (698307, 698314) oblige
  the supplier to "buy the products from the manufacturer named by the Buyer at the
  price agreed between the Buyer and the Manufacturer". RENERA chose the Korean maker
  and set the price itself. The winning supplier, probably GPB Komplekt again, only
  carries title through a third country.
- **Korean law.** Their product marking must meet "the requirements of the Russian
  Federation and the Republic of Korea", another sign of the Korean origin.
- **Where the August re-runs differ.** The August re-runs (711985, 711992) drop the
  country column from the specification but keep the China-or-Turkey clause.
- **What this looks like.** It looks like a complete 2023-built Korean plant (mixing,
  electrodes, stacking, assembly, formation, testing and packs) that was made for
  another customer and then sold on. That fits the Northvolt hypothesis in section 9,
  but nothing in the documents names the maker. The specifications were OCR'd. They
  give the technical parameters (for example 30 ppm pack lines and 60 Ah NMC 811/955
  cells, which confirms the cell chemistry that doc 06 could not verify earlier) but
  no brand.
- **Export controls.** The formation, handling and test headings are on Korea's Russia
  list (section 9). Calendering machines (HS 8420) are not in the February 2024 annex,
  so each line needs classifying on its own. The plant as a whole is almost certainly
  covered.
- **Next.** Korean export statistics for HS 8479.89, 8428, 9030 and 9031 to Hong Kong,
  China and Turkey in the second half of 2025 would show whether it moved. So would
  Hong Kong or Turkish company records for any GPB Komplekt-linked entity.

### 10.2 Japanese and Western parts in Chinese-made battery components (RENERA)

- **BMS kit for the Moskvich battery** (668572, April 2025, CNY, FCA Port of
  Shanghai). The datasheets attached are Murata (Japan) parts, with soldering
  instructions from Senju Metal and Alpha Metals Japan.
- **Traction-battery wiring harnesses** (640072, January 2025, CNY, FCA Shanghai). The
  draft contract names Winpo International Engineering Co., Ltd as the supplier. The
  drawings call for Molex, JST and Amphenol connectors.
- **Battery modules by air** (693812, June 2025). They come from the Changsha
  production site of Shenzhen Hanbd Technology Co., Ltd, FCA Changsha, to Moscow.
- **Battery parts** (642631, 690818). These ship FOB Shanghai against 100% prepayment.
- **Sanctions screening.** Neither Winpo nor Hanbd is on any list in OpenSanctions.
  The Japanese and US-brand parts are the classic diversion route. A Chinese
  assembler builds them into a product and sells it to a sanctioned buyer.

### 10.3 Sanctioned buyers supplied from China

- **OKBM Afrikantov** (5259077666). OKBM is UK-listed and designs naval and icebreaker
  reactors. Tender 557878 (April 2024) is for air freight of 64 packages from a
  supplier's warehouse in Pengzhou, Chengdu, FCA, to OKBM in Nizhny Novgorod. The cargo
  is stainless bar, pipe, forgings and fasteners (HS 7222, 7304, 7318, 7326, 7616),
  declared at 1,827,424 yuan. The supplier is not named. Pengzhou is a heavy-equipment
  and nuclear-component cluster.
- **Alabuga-Volokno** (1646031132). It is listed by the EU, Japan, Switzerland and New
  Zealand, and in the US under EO 14024 and on the Entity List.
  - **PAN precursor.** It ships PAN precursor tow from China repeatedly: 45 forty-foot
    containers a time, EXW Jilin (499605, 582723, 583873, 587185, 588446, October 2023
    to July 2024).
  - **Other freight.** It also ships acrylonitrile and methyl acrylate, and cable from
    China into the Alabuga zone (717878, 718966, September 2025).
  - **The supplier.** The supplier is not named. Jilin is home to Jilin Chemical Fiber,
    China's largest precursor maker, but that link is only a hypothesis.
  - **Older exports.** The same buyer arranged deliveries to Czechia (411210, November
    2022) and India in earlier years.
- **Prepreg-SKM** (7729632610, US SDN). Tender 512040 (November 2023, CNY) buys a
  slitting line for thermoset and thermoplastic tapes, FCA China.
- **Leningrad NPP-2 units 3 and 4.** Rosatom Mashinostroenie's draft contract
  (677206, 678065, April 2025) names Dongfang Turbine Co., Ltd as supplier, FOB Shanghai.
  This is a direct Chinese supply, not a bridge. It is still worth noting as a
  substitute for the turbine equipment Russia used to source in Europe. The general
  contractor is Titan-2, which is listed only by Ukraine.
- **Tochmash-avto** (3329064483, listed only by Ukraine). Tenders 547402 and 565446
  (2024, CNY) are for resistance-welding equipment, FOB Shanghai or DDP Vladimir.

### 10.4 Flagged but not imports into Russia

These are Rosatom projects abroad:

- **Kudankulam (India).** Freight shipped to Tuticorin, including equipment loaded at
  Rijeka, Marseille and Hamburg.
- **Akkuyu (Turkey).** Supplies DAP or DDP Mersin, plus freight from Gunsan, Korea, to
  the Akkuyu terminal (619831, 622153). ZiO-Podolsk's condenser for Akkuyu is priced
  in EUR (552421).
- **A Chinese site.** CNIITMASH supplies cooling-water equipment DAP to a customer
  warehouse in China (706002).

They show EU and Korean goods flowing to Rosatom projects abroad, which is a
different question from bridging into Russia.

NZKhK's 2022 request for a German Wenzel laser tracker (405883, EUR) names the brand
but not a route.

**Files.** route_hits.csv (145 tenders, with scores and matched text) is in
out/roseltorg. Attachments and text are in out/roseltorg/att/route and text/route
(git-ignored).

## Not done

- **Design archives:** about 2,300 archives remain unopened. The stream is still running
  but may not finish before the session ends.
- **Live portals:** no portal was crawled and no account was used. All live checks
  above are lists for manual follow-up.
