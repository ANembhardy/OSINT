# Roseltorg: Western brands bought by sanctioned buyers, and Tochmash's suppliers

December 2026. Source: the DDoSecrets Roseltorg (atom2) dump only. Nothing was requested from Rosatom or zakupki systems.

## What I checked and how

**Buyers.** I took every buyer in the leak that is listed by a Western regime: the US, EU, UK, Canada, Australia, Japan, Switzerland or New Zealand. Ukraine-only listings were left out. This gave 55 tax IDs (INNs). A tender counted if a listed company was either the organiser or a named customer on a lot.

**Award evidence.** I required some evidence that a purchase actually happened.
- Price surveys ("мониторинг цен") were excluded. They make up 86% of all lots and never record a winner.
- What remained were competitive procedures (quotation requests, requests for proposals, tenders, auctions) published on or after 24 February 2022, where the lot has a winner ID and a final price.

**Brands.** I matched about 110 Western and allied brands, with their home countries, against the lot subject and every line item.

**Result.** 42 awarded lots, saved in `out/roseltorg/xcheck_awarded_brands.csv` (git-ignored).

**Limitation: winner names are missing.** The leak stores the winner only as an internal platform ID, with no name or INN. The tender documents attached to these lots are the blank versions, so they name no winner either. Winner IDs can still be linked across tenders, which is how the repeat winners in section 3 were found.

**Second pass: supplier names in documents.** I scanned all the document text I had already converted (Tochmash, route, DSP, brands, new leads) for draft contracts where a supplier name had been filled in. This found named counterparties only at Tochmash.

## 1. Timing changes most of the list

Most of the 42 purchases happened before the buyer was designated. Before that date, an asset-freeze listing doesn't apply. What remains for those purchases is an export-control question: whether the goods fall under the EU, US, UK or Japanese bans on selling to Russia, which apply to any Russian buyer. That is a different and weaker case.

| Buyer | Designations (date) | Awarded Western-brand purchases | Before or after listing |
|---|---|---|---|
| Tochmash (3329051460) | US 12 Apr 2023; Canada 20 Sep 2023; EU 18 Dec 2023; Switzerland 21 Dec 2023; Japan 21 Jun 2024 | Jan 2023, Dec 2023, Jan 2024 | The last two are after the US listing; Jan 2024 is also after the EU listing |
| NIKIMT-Atomstroy (7715719854) | US 12 Apr 2023; Canada 22 Aug 2023 | Dec 2023 (Siemens/Rittal/Schneider control systems) | After |
| RIAR, Dimitrovgrad (7302040242) | Australia 23 Feb 2023; UK 18 May 2023; Canada 22 Aug 2023 | Sep 2022 (ANSYS work), Mar 2023 (bearings, mostly Russian GOST) | Mostly before; weak |
| NPO Centrotech (6629020796) | US 15 Jan 2025 | Dec 2022 to Oct 2024 (Schneider, STMicro/Infineon, Sandvik, Parker) | All before |
| Rosatom Additive Technologies (7724424381) | US 19 May 2023; UK Feb 2025; Canada Feb 2026 | Oct 2022 (Fanuc robot) | Before |
| Bochvar Institute (VNIINM) (7734598490) | UK 18 May 2023 | Jun 2022, Dec 2022 (Thermo repair, Olympus microscope) | Before |
| OKBM Afrikantov (5259077666) | UK 24 Feb 2026 | 2022–2025 (Sandvik, Atlas Copco, SKF; plus calibration services) | Before |
| Chepetsk Mechanical Plant (1829008035) | Canada (listing date not in the data) | 2022–2023 (Zeiss, Siemens, Rexroth, Walter, IFM, Sandvik) | Unclear; Canada only, and the goods are EU-made |
| Energospetsmontazh (7718083574), Trest Rosspetsenergomontazh (6916013425) | US 24 Feb 2023; Australia 18 May 2023 | 2022 to Jan 2023, priced in Bangladeshi taka, Egyptian pounds and US dollars | Before, but see section 4 |
| Atomenergomash (7706614573) | US 20 Jul 2023 | Nov 2022 (Lenovo PCs, Intel) | Before |

## 2. The cases that survive

**1. Tochmash, January 2024: Walter and Röhm tooling for euros (procedure 525926, ATOM10012400203).**
- Items: Walter indexable inserts and a Röhm chuck, both German.
- Final price €104,648.83, published 10 January 2024.
- This came three weeks after the EU listed Tochmash and nine months after the US did.
- The deal was priced in euros, organised by AO "Promyshlennye Innovatsii" (Rosatom's central procurement for its fuel and machine-building companies), and has a single recorded winner (ID 1060043).
- For an EU case it is the cleanest in the dataset: EU-made goods, an EU-listed buyer, after listing, in euros. Making funds or economic resources available to a listed company is banned under Regulation 269/2014. Tooling of this kind is likely also covered by the 833/2014 export bans, but check the exact codes.

**2. Tochmash, December 2023: Iscar tooling priced in Chinese yuan (519033, ATOM06122300030).**
- Items: Iscar inserts and heads, plus Carmex and Somta items.
- Final price CNY 3,612,696, published 6 December 2023. That is after the US listing and twelve days before the EU listing.
- The yuan price points to a Chinese supply channel.
- Iscar is the Israeli core of IMC Group, which is owned by Berkshire Hathaway in the US. US sanctions under EO 14024 don't automatically bind a foreign subsidiary, so the angle is the parent company's compliance and diversion controls, not a direct breach.
- The winner (ID 104769) won four lots in 2021–2023 for Tochmash and OKBM, priced in both rubles and yuan.

**3. NIKIMT-Atomstroy, December 2023: Siemens S7-1500 controllers, Rittal and Schneider (525093, ATOM28122300239).**
- Final price RUB 29.2 million, published 28 December 2023. That is eight months after the US listing.
- The goods are German and French, so a US designation alone doesn't reach Siemens or Schneider. The stronger angle is the EU and UK export bans, which most likely cover these controllers whoever the Russian buyer is.
- The winner (ID 416769) also won two Schneider Electric lots for Centrotech: 422498 (Dec 2022, RUB 45.3m) and 521529 (Dec 2023, RUB 66.5m).
- That ID has won five lots worth RUB 162.6 million in total since 2019, all switchgear and automation. It is the single most interesting supplier to identify.

**4. Tochmash, January 2023: Walter, Sandvik and Tungaloy tooling, €986,291 (423594).**
- This came before any listing, so there is no asset-freeze case.
- It is on the list for scale: nearly a million euros of EU and Japanese cutting tools went to a weapons plant eleven months into the war.
- The winner (ID 196957) has won five Tochmash-related lots since 2019, worth about RUB 50 million, in both rubles and euros.

Other repeat winners worth tracing:
- ID 631413 supplied Sandvik tooling to both Centrotech (RUB 18.3m) and Chepetsk (RUB 11.3m) in 2023.
- ID 230835 won 21 lots, worth RUB 110 million, across the Rosatom construction trusts up to March 2022.

## 3. How to put names to the winner IDs (manual, with opsec)

The registry numbers above (ATOM…) map to pages on zakupki.rosatom.ru, which normally show the winner and the final protocol. Under the standing opsec rule I haven't opened them. Ways to get the names:

- **Rosatom's procurement site.** Open the zakupki.rosatom.ru page for each ATOM number. Use a clean browser profile behind a VPN or Tor, with no login. Only six pages are needed: 525926, 519033, 525093, 422498, 521529 and 423594.
- **The federal contract register (EIS).** Most of these are not under the federal procurement law 223-FZ (only 429465 is), so many contracts won't appear there. It is still worth a search by buyer INN and date.
- **A later leak or the full JSON dump.** The dump records the company ID of each tender's organiser. If any of these winners also ran tenders of their own, their IDs would resolve to a name. I didn't pull this field for the whole dump, but it's possible from the mirror if you want it.

## 4. Third-country site purchases

The construction trusts building Rooppur in Bangladesh and El Dabaa in Egypt buy Western tools locally, priced in taka, Egyptian pounds and dollars.
- Hilti tools: 429465 (USD 365,920, Jan 2023) and 420238.
- Bosch, Schneider, ESAB and Binzel items: 347457, 395250 and 342876.

These purchases came just before the US designations of February 2023. Distributors in Egypt and Bangladesh selling to Rosatom's site contractors after that date would be a live US secondary-sanctions question. The leak has only the pre-designation slice, so this is a lead to watch, not a finding.

## 5. Zaporizhzhia NPP operator

None of its 25 tenders recorded an award. Two were simplified purchases with prices but no winner; the rest are price surveys. The Kemppi, Fronius, Binzel and Camozzi names from doc 09 therefore stay at the level of specifications. Under the award-evidence rule it drops out.

## 6. Tochmash's suppliers

Every one of Tochmash's 69 front-line purchases (drones, jammers, radios and so on) is a price survey, so none recorded a winner. The supplier names below come from the draft contracts Tochmash attached.

| Supplier | Where it appears | What it tells us |
|---|---|---|
| **ООО «Крона-КС»** (Krona-KS) | Reconciliation-statement form inside the draft contract for three Baofeng radio surveys: 647393, 647946 and 655270 (Feb 2025, 50 radios each) | The template was copied from an existing contract with Krona-KS, so it is a current Tochmash supplier, most likely of the radios. No INN is given in the leak. |
| **ООО «Магистраль»** (Magistral) | Reconciliation statement in the draft contract for 718346 (Sep 2025: NanoVNA-F V3, TinySA Ultra spectrum analyser, 5.8 GHz FPV antennas) | The same pattern: an existing counterparty whose contract was reused as the template. This is the FPV and radio-test kit. |
| **ООО ГК «ЛДЛ-НН»** (LDL-NN), INN 5262307790, Nizhny Novgorod | Filled supplier details in the sample contract for 583111 (Jul 2024, Bulat v4 drone detectors) and the Fanuc servomotor surveys 569245 and 572034 (May 2024) | A previous supplier with full registration details. It ties a Japanese brand (Fanuc), sought from a then US- and Canada-listed buyer, to a named Russian intermediary. |
| **ООО «Интехника»** (Intekhnika) | Supplier block in 369410 (Jun 2022, Sumitomo cutting inserts) | A pre-designation supplier of Japanese tooling. |

**Caveat.** A reconciliation-statement form left in a template shows a prior contracting relationship. It doesn't prove that company won that particular survey. Even so, the same Krona-KS template appearing on three radio surveys in one month is a strong signal.

**What else the documents show.**
- **Template sharing with Kovrov.** Two of Tochmash's 2025 documents carry the company name OAO "Kovrovsky Mekhanichesky Zavod" in their file properties, and several contact blocks give @kvmz.ru addresses next to @vpotochmash.ru. KMZ Kovrov is US-sanctioned. Procurement staff or systems appear to be shared between the two Vladimir-region plants. That fits KMZ's own drone purchases noted in doc 09.
- **Possible military unit numbers.** Five-digit numbers appear in Tochmash file names: 41611 (quadcopters and monoculars), 91726 (quadcopters, the "Klassik 7", an "incubator"), 41698 (a generator) and 78978 (a generator). Their format matches Russian military unit numbers, which would make them the recipients of the donated kit. That is a hypothesis only; the text never says "в/ч". It is worth checking against published unit-number lists before anyone relies on it.

**Public lookups.** A web search on INN 5262307790 and on "Krona-KS" returned no matching registry page. Both need a direct check in the Russian company register (egrul.nalog.ru) or a commercial registry such as Rusprofile, Kontur.Focus or SPARK.

**Sanctions screening.** None of the four suppliers appears in OpenSanctions by INN or by name.

## 7. Assessment

The cross-check narrows the "Western goods to sanctioned Rosatom buyers" story to three post-designation awards with documents: Tochmash January 2024 (EU-made, in euros), Tochmash December 2023 (Iscar, in yuan) and NIKIMT December 2023 (Siemens). There are also a handful of repeat winners whose names sit one manual lookup away. These are small sums. The strongest version of the story is not any single purchase. It is that the same platform winner IDs keep supplying Western industrial brands to several listed Rosatom companies through the central buyer Promyshlennye Innovatsii.

For Tochmash, the leak gives four named counterparties, one with an INN, and a probable link to unit numbers. That is enough to start a supplier profile, but each name needs a registry check before it goes anywhere.

## 8. Aleph (OCCRP) checks, December 2026

I searched aleph.occrp.org through the connected proxy, using the API only. Company officers' names are left out of this file. They are in the Aleph records cited.

### Tochmash's suppliers

- **LDL-NN (ООО ГК «ЛДЛ-НН»), INN 5262307790.**
  - Confirmed in the Russian company register (EGRUL): OGRN 1145262012158, registered 15 October 2014, Vaneeva st. 205, Nizhny Novgorod. Its registered activity is wholesale of other machinery and equipment (46.69).
  - It is a small, single-person company: one individual is both its only owner and its director.
  - That person holds no other company in Aleph.
  - The company appears in no leak and in no sanctions list in Aleph.
  - In short, it is a one-person trading company used by Tochmash as a supplier, including for the Fanuc servomotors.
- **Krona-KS (ООО «Крона-КС»).**
  - The only active company of that name in Aleph is INN 6674186017 (OGRN 1069674068815) in Yekaterinburg. Its activity is wholesale of household electrical goods.
  - It belongs to the "Krona" computer and electronics retail group. The same director runs or owns Krona Labs, AM Office, ABSM, Exakt and the older Krona Computer Salon.
  - It appears in the 2022 VGTRK email leak as a supplier in the state broadcaster's purchase ledgers, and once in a 2013 Promsvyazbank table.
  - The Tochmash drafts give no INN, so it isn't proven that this is Tochmash's counterparty. An electronics wholesaler selling Baofeng radios would fit, though. One Aleph procurement record links the name to INN 6671255713, which EGRUL shows is a Yekaterinburg chess school, so that record is a data error.
- **Intekhnika (ООО «Интехника»).** Aleph has 24 companies of this name. The likeliest matches for a seller of cutting tools are two Moscow machinery wholesalers, INN 7717620201 and INN 7729471667. Without an INN in the draft, this can't be narrowed down.
- **Magistral (ООО «Магистраль»).** The name is too common to resolve without an INN or address. I didn't attempt it.

### Buyers and winners

- **Tochmash.** Aleph's copy of Ukraine's procurement register shows two contracts from the state holding company Artem (Kyiv) with Tochmash:
  - 16 November 2010, about UAH 4.8 million, for radar and radio components for the R-27 missile and "Strizh-M" item 9-G-1103;
  - 28 April 2012, about UAH 85.2 million, for 400 units of 9-G-1103 "Strizh-M" and 340 units of 9-D-1023.

  This is historical context: Tochmash was a component supplier to Ukraine's air-to-air missile production before 2014.

  EGRUL also lists four Tochmash subsidiaries: Prompark-Servis, Tochmash-Avto, Stankomash and Instrumental Firm "Pioner".
- **Promyshlennye Innovatsii (7725524660).** This is Rosatom's central procurement organiser for most of the awarded lots in sections 2 and 3. It appears in the 2022 Tendertech leak, which comes from a broker of the bank guarantees bidders post to enter tenders. Those 2019–2020 guarantee files name the organiser and its Gazprombank account. None of the leak's registry or zakupki numbers for our repeat winners' tenders (2019–2022) match anything in Aleph, so this route didn't name any winner.
- **NIKIMT-Atomstroy (7715719854).** It appears in the Tendertech leak (24 files), in VGTRK emails, and in the leaked Emergencies Ministry fire-risk categorisation lists. Nothing there bears on the Siemens purchase.
- **Chepetsk (1829008035).** It appears in the Tendertech leak (12 files), in Bashkortostan Roskomnadzor emails and in a Promsvyazbank table. Nothing there bears on the Western-brand purchases.
- **Centrotech (6629020796).** It appears only in sanctions lists and registry entries.

### What this changes

Aleph gives LDL-NN a confirmed identity: a one-person Nizhny Novgorod machinery trader. It also gives a plausible but unproven identity for Krona-KS, the Yekaterinburg Krona electronics group. It doesn't put names to any of the platform winner IDs. That still needs the zakupki.rosatom.ru protocol pages, checked manually under opsec, or a source that links platform company IDs to INNs.
