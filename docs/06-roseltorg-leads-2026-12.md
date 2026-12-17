# Roseltorg / Rosatom dump: investigative leads (first pass, 2026-12-16)

Everything below comes from the platform's own tender metadata and from attachments
pulled by byte range for a handful of tenders. Tender numbers are platform IDs
(`https://atom2.roseltorg.ru/#com/procedure/view/procedure/<id>`); registry numbers
(`ATOM…`) are what to search on zakupki.rosatom.ru. The full list of 893 leads with
reasons is `out/roseltorg/leads_2026-12.csv` (git-ignored, regenerate with the code).

Sanctions status comes from OCCRP Aleph's mirror of OpenSanctions, last refreshed in
April 2024. Treat "not found" as unverified, not as clear, and recheck every named
entity against the live OFAC, EU, UK and Korean lists before publishing.

These are price-monitoring requests and draft contracts, not signed deals. They show
what Rosatom entities tried to buy and on what terms; whether anyone supplied it has to
be established separately.

## 1. Payments and the A7 thread

There is no direct mention of A7, A7A5 or Grinex anywhere in the metadata or in the
attachments read so far ("А7" hits are an aluminium grade). Promsvyazbank does not
appear in the metadata, but the follow-up found it in the attachments of 394
occupied-territory and supplier tenders; see doc 07, section 2.

What the dump does show is the demand A7 exists to meet. Between July 2024 and
September 2025 eleven tenders sought "payment agent services for international
payments". The organisers are Rosatom Additive Technologies (INN 7724424381, US SDN
and UK listed; four tenders), CKBM, the reactor-pump bureau in St Petersburg (three),
Rosatom's Corporate Academy (two), the Technical Academy for a new branch in Egypt,
and VNIINM Bochvar, TVEL's materials institute (UK listed). The draft agency contracts
have the agent pay foreign suppliers in its own name, in EUR, USD "or another
currency", through non-resident sub-agents evidenced by SWIFT messages, with clauses
letting the agent refuse anything that breaches "sanctions" defined to include OFAC.
CKBM expects up to 30 payments a month over five years.

Next steps. Look up the winners of ATOM01072400244, ATOM04072400242, ATOM05072400377,
ATOM08072400292, ATOM08072400220, ATOM22072400025, ATOM01082400211, ATOM14022500390,
ATOM24042500204, ATOM18062500331 and ATOM08092500227 on zakupki.rosatom.ru and in EIS
contract records, and compare against A7, its Kyrgyz counterparts and known
payment-agent firms. Rosatom's environmental operator also runs a "Central Asia"
branch in Bishkek that pays suppliers directly (2021-2022 tenders), and tenders in
Kyrgyz som appear from 2022.

Foreign-currency tenders by year show the shift: yuan tenders go from 4 in 2021 to 40,
66, 139 and 133 in 2022-2025, while euro tenders fall from 939 to 275.

## 2. Possible sanctions and export-control breaches

**Korean battery production line routed through China or Turkey.** Tenders 697741,
698789 and 698820 (July 2025) by RENERA, Rosatom's battery company (UK, Canadian and
Australian listed), seek a lithium-ion cell formation line (60 Ah cells, about 60,000 cells a day). The attached draft contract is titled "ГПБК – РЭНЕРА –
Wonik", is priced at 72.15 billion won with country of manufacture "Republic of
Korea", and passes title to RENERA in China or Turkey with delivery DAP Moscow to
RENERA's warehouse at Krasnaya Pakhra. The bank named is Gazprombank, US SDN-listed
since November 2024. Questions: whether this line falls under Korea's Russia export
restrictions, and whether it shipped. (Follow-up in doc 07, section 9: "ГПБК" is
GPB Komplekt, a Gazprombank-group supplier. Wonik appears only in the file name, and
an earlier mention here of "PNE Solution" could not be confirmed. NMC 811 is confirmed: the hi-pot test line in tender 698314 is for NMC 811/955 60 Ah cells, see doc 07 section 10.) The
platform shows the currency as KPW, almost certainly a mis-click for KRW. RENERA
also ran 2023 tenders for a used cell line and battery parts delivered from South
Korea.

**Named Western parts on the EU/US high-priority list.** In 2025, sanctioned Rosatom
plants (Chepetsky Mechanical Plant, OKBM Afrikantov, AEM-technologies Volgodonsk,
Mashinostroitelny Zavod, VPO Tochmash and others) asked for specific Fanuc servo
drives, Heidenhain encoders and scales, Siemens Sinumerik panels, Renishaw probes,
Mazak service, and Analog Devices, Texas Instruments and Microchip chips by part
number. Twenty examples are in the leads file; `out/roseltorg/brand_hits.csv` has
9,287 post-February-2022 tenders naming a Western brand (noisy, needs filtering).
Price-monitoring replies identify which distributors answered. Those are in the
attachments only sometimes and would be the path to the supply chain.

**Sanctions exposure of organisers.** Of 239 organisers screened, 32 are on the OFAC
SDN list, including VNIIEF (Sarov), VNIITF (Snezhinsk), VPO Tochmash, NIKIMT-Atomstroy,
Rosatom Additive Technologies, Trest Rosspetsenergomontazh (Rooppur, Egypt) and the
Zaporizhzhia NPP operating company. Any non-Russian supplier in their tenders is a lead.

## 3. Occupied Ukraine

838 tenders since 2023 concern occupied territory. Most come from four electricity retailers registered in
Moscow in 2023 and apparently set up by Rosatom's retailer Atomenergosbyt (ownership
not yet verified): Energosbyt Luhansk (INN 9725129223, 311 tenders), Energosbyt Donetsk
(9725129199, 286), Energosbyt Kherson (9725129343, 129) and Energosbyt Zaporozhye
(9725129181, 16). None of the four turned up on any list in the sanctions mirror.
Energodar is served by Novovoronezh NPP-Avto (65 tenders, from October 2024) and
Teplovodokanal (23, from April 2025), buying food, catering, software and vehicles for
a unit labelled "ОП Энергодар". The Zaporizhzhia NPP operating company (INN
9721179921) appears with closed tenders for valves, pumps and parts for units 1-4 and
the radiation monitoring sampling system. Almost all of these have attachments in the
dump (contracts, supplier forms), which should name Russian suppliers working in the
occupied areas.

## 4. Defence and war footing

NPK Dedal (Dubna) issued 2025 tenders under state defence order contract
2224187301991412225222819 of 5 April 2022 (topics 8301321С and 8301321Х). Several
nuclear organisations bought counter-drone equipment in 2025: Dalur's uranium mine
(Dozor-1M), VPO Tochmash (Volnorez jammer), Sverdlovsk NIIKhimmash (Garpun-3),
Atomspetstrans (mobile EW). AEM-technologies Volgodonsk bought "mobilisation kits" in
September 2025. Defence-order tenders fell from 90 in 2021 to 19 in 2025, which
probably reflects a shift to closed procedures rather than less defence work.

## 5. Government, policy and influence

Rusatom International Network (INN 7706471614) has bought media monitoring of Finland,
Germany, Sweden, Norway, Denmark, the Czech Republic, Slovakia, Poland, Lithuania and
Iceland every year since 2022, plus Asia, Latin America and Africa. Its 2025 contract
for Mali, Congo, Burkina Faso, Ethiopia, Rwanda, South Africa and Namibia (668132,
692323) goes beyond monitoring. The contractor places Rosatom-approved material in
local media to publication quotas, issues crisis alerts within three hours, runs
"anti-crisis management of the information field", and in Namibia monitors social
media accounts of named experts and organisations daily, where Uranium One's
in-situ leaching project has faced opposition. Angarsk's enrichment combine ran
IAEA training courses on gas-centrifuge safeguards in 2025.

The metadata holds little on direct correspondence with ministries. Filenames point
to Government decree 1875 of 23 December 2024 (national regime for foreign goods) and
internal Rosatom orders; the useful material will be in the attachments.

## 6. Plans and maps

About 105 standalone site-plan, survey or layout files are at the top level of the
attachment archive (`out/roseltorg/site_plans_index.csv`), across enrichment plants,
NPP service sites, SCC Seversk and new builds. Most design documentation is probably
inside the 130 GB of nested ZIP/RAR archives, which still have to be pulled. Material
on physical protection, access control and perimeter security (1,415 tenders,
including Rosatom's departmental guard service) was deliberately left out of this
index and not opened.
