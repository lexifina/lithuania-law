<!-- lawwatch: written from data/checks by the check trail; edit the records, not this page -->

# Stebėsena: kas skaitoma ir kas iš to paaiškėjo

[English](README.en.md)

Kaip global-law stebi visas šalis: [global-law monitoring/](https://github.com/lexifina/global-law/tree/main/monitoring). Šis puslapis – tas pats, tik apie šalį: Lietuva. Kiekvienas kartas, kai skaitomas oficialus šaltinis, kada tai įvyko ir kas paaiškėjo (pridėti, pakeisti ir panaikinti aktai). Mašininio skaitymo forma – [data/checks/](../data/checks/) (JSON Lines, schema `lexifina-check/1`), `git log` – kaip `Kind: check` įrašai (commit), o pagal mėnesius – aplanke [checks/](checks/).

**Paskutinė patikra:** 2026-12-22 15:06 UTC, Seimas: Lietuvos Respublikos Konstitucija (lrs.lt): perskaityta adresų: 1; pridėta 0, pakeista 0, panaikinta 0; šaltinis neatsakė; neskelbta čia: 0, iš jų be priežasties: 0.

## Šaltiniai

| Šaltinis | Aplankai | Kaip dažnai | Paskutinė sėkminga patikra | Paskutinis rezultatas | Būsena |
| --- | --- | --- | --- | --- | --- |
| [Teisės aktų registras: atvirieji duomenys](https://get.data.gov.lt/datasets/gov/lrsk/teises_aktai) | `konstitucija/`, `kodeksai/`, `istatymai/`, `kiti-aktai/` | kasdien | 2026-12-22 15:06 UTC | pakeitimų nėra | stebimas: skaitoma per ES adresą: data.gov.lt pagal geografinę taisyklę atmeta paties stebėtojo adresą. www.e-tar.lt ir e-seimas.lrs.lt į automatines užklausas atsako Cloudflare patikros puslapiu ir neskaitomi |
| [Seimas: Lietuvos Respublikos Konstitucija (lrs.lt)](https://www.lrs.lt/home/Konstitucija/Konstitucija.htm) | `konstitucija/` | kasdien | 2026-12-18 05:12 UTC | šaltinis neatsakė | stebimas: antra Konstitucijos patikra: parlamento kopija, tik dabartinis tekstas; robots.txt prašo 20 s tarp užklausų |
| [ES leidinių biuras (Lietuvos priemonės ES direktyvoms perkelti)](https://publications.europa.eu/webapi/rdf/sparql) | `eu-nim/` | kasdien | 2026-12-22 05:12 UTC | pakeitimų nėra | stebimas: tik priemonių įrašai; jų tekstai yra Teisės aktų registre |
| [ES leidinių biuras: Lietuvos praneštieji įstatymai (pakeitimo įstatymai, suvestinės redakcijos)](https://publications.europa.eu/webapi/rdf/sparql) | `kodeksai/`, `istatymai/`, `kiti-aktai/` | kasdien | 2026-12-22 05:12 UTC | pakeitimų nėra | stebimas: antra patikra greta Registro: lyginami tik aktai, kuriuos nurodo pranešimai (ES direktyvas perkeliantys įstatymai), ir jie dar kartą neskaičiuojami aktualumo sumose |
| [Konkurencijos taryba: nutarimai (kt.gov.lt)](https://kt.gov.lt/lt/teisine-informacija/nutarimai) | `konkurencijos-taryba/` | kasdien | 2026-12-22 05:15 UTC | rasta pakeitimų | stebimas: sprendimų įrašai (tik metaduomenys); sąrašas neturi srauto ar API, todėl kiekvieni metai perskaitomi maždaug kartą per mėnesį |

## Paskutinės 30 dienų

| Pradžia (UTC) | Šaltinis | Perskaityta | Pridėta | Pakeista | Panaikinta | Neskelbta čia (be priežasties) | Rezultatas | Įrašai (commit) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- | ---: |
| [2026-12-22 15:06](checks/2026-12.md#lt-lrs-konstitucija-20261222t150600z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-12-22 15:02](checks/2026-12.md#lt-tar-20261222t150203z) | tar | 46 | 0 | 0 | 0 | 16 (0) | pakeitimų nėra `source-lag` `audit-disagrees` | — |
| [2026-12-22 14:10](checks/2026-12.md#lt-lrs-konstitucija-20261222t141040z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-12-22 14:02](checks/2026-12.md#lt-tar-20261222t140203z) | tar | 27 | 0 | 0 | 0 | 16 (0) | šaltinis neatsakė `source-lag` | — |
| [2026-12-22 13:10](checks/2026-12.md#lt-lrs-konstitucija-20261222t131039z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-12-22 13:02](checks/2026-12.md#lt-tar-20261222t130203z) | tar | 27 | 0 | 0 | 0 | 16 (0) | šaltinis neatsakė `source-lag` | — |
| [2026-12-22 12:10](checks/2026-12.md#lt-lrs-konstitucija-20261222t121039z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-12-22 12:02](checks/2026-12.md#lt-tar-20261222t120203z) | tar | 27 | 0 | 0 | 0 | 16 (0) | šaltinis neatsakė `source-lag` | — |
| [2026-12-22 11:14](checks/2026-12.md#lt-lrs-konstitucija-20261222t111434z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-12-22 11:02](checks/2026-12.md#lt-tar-20261222t110203z) | tar | 37 | 0 | 0 | 0 | 16 (0) | šaltinis neatsakė `source-lag` | — |
| [2026-12-22 10:14](checks/2026-12.md#lt-lrs-konstitucija-20261222t101400z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-12-22 10:02](checks/2026-12.md#lt-tar-20261222t100203z) | tar | 30 | 0 | 0 | 0 | 16 (0) | šaltinis neatsakė `source-lag` | — |
| [2026-12-22 09:10](checks/2026-12.md#lt-lrs-konstitucija-20261222t091031z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-12-22 09:02](checks/2026-12.md#lt-tar-20261222t090203z) | tar | 25 | 0 | 0 | 0 | 16 (0) | šaltinis neatsakė `source-lag` | — |
| [2026-12-22 08:09](checks/2026-12.md#lt-lrs-konstitucija-20261222t080937z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-12-22 08:02](checks/2026-12.md#lt-tar-20261222t080203z) | tar | 25 | 0 | 0 | 0 | 16 (0) | šaltinis neatsakė `source-lag` | — |
| [2026-12-22 05:12](checks/2026-12.md#lt-kt-nutarimai-20261222t051224z) | kt-nutarimai | 195 | 0 | 34 | 0 | 121 (0) | rasta pakeitimų | — |
| [2026-12-22 05:12](checks/2026-12.md#lt-eu-nim-laws-20261222t051222z) | eu-nim-laws | 1 | 0 | 0 | 0 | 5 (0) | pakeitimų nėra `publish-lag` | — |
| [2026-12-22 05:10](checks/2026-12.md#lt-eu-nim-20261222t051035z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | pakeitimų nėra | — |
| [2026-12-22 05:10](checks/2026-12.md#lt-lrs-konstitucija-20261222t051034z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-12-22 05:02](checks/2026-12.md#lt-tar-20261222t050207z) | tar | 25 | 0 | 0 | 0 | 16 (0) | šaltinis neatsakė `source-lag` | — |
| [2026-12-21 15:02](checks/2026-12.md#lt-lrs-konstitucija-20261221t150202z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-12-21 14:02](checks/2026-12.md#lt-lrs-konstitucija-20261221t140207z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-12-21 13:02](checks/2026-12.md#lt-lrs-konstitucija-20261221t130202z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-12-21 12:02](checks/2026-12.md#lt-lrs-konstitucija-20261221t120202z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-12-21 11:02](checks/2026-12.md#lt-lrs-konstitucija-20261221t110203z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-12-21 10:02](checks/2026-12.md#lt-lrs-konstitucija-20261221t100202z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-12-21 09:08](checks/2026-12.md#lt-lrs-konstitucija-20261221t090844z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-12-21 09:02](checks/2026-12.md#lt-tar-20261221t090207z) | tar | 54 | 0 | 0 | 0 | 16 (0) | pakeitimų nėra `source-lag` `audit-disagrees` | — |
| [2026-12-21 08:10](checks/2026-12.md#lt-lrs-konstitucija-20261221t081043z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-12-21 08:02](checks/2026-12.md#lt-tar-20261221t080204z) | tar | 27 | 0 | 0 | 0 | 16 (0) | šaltinis neatsakė `source-lag` | — |
| [2026-12-21 05:12](checks/2026-12.md#lt-kt-nutarimai-20261221t051250z) | kt-nutarimai | 195 | 0 | 37 | 0 | 121 (0) | rasta pakeitimų | — |
| [2026-12-21 05:12](checks/2026-12.md#lt-eu-nim-laws-20261221t051248z) | eu-nim-laws | 1 | 0 | 0 | 0 | 5 (0) | pakeitimų nėra `publish-lag` | — |
| [2026-12-21 05:11](checks/2026-12.md#lt-eu-nim-20261221t051116z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | pakeitimų nėra | — |
| [2026-12-21 05:11](checks/2026-12.md#lt-lrs-konstitucija-20261221t051116z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-12-21 05:02](checks/2026-12.md#lt-tar-20261221t050207z) | tar | 33 | 0 | 0 | 0 | 16 (0) | šaltinis neatsakė `source-lag` | — |
| [2026-12-20 16:58](checks/2026-12.md#lt-lrs-konstitucija-20261220t165826z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-12-20 16:46](checks/2026-12.md#lt-tar-20261220t164612z) | tar | 33 | 0 | 0 | 0 | 16 (0) | šaltinis neatsakė | — |
| [2026-12-20 12:23](checks/2026-12.md#lt-lrs-konstitucija-20261220t122341z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-12-20 12:11](checks/2026-12.md#lt-tar-20261220t121152z) | tar | 30 | 0 | 0 | 0 | 16 (0) | šaltinis neatsakė | — |
| [2026-12-20 09:10](checks/2026-12.md#lt-lrs-konstitucija-20261220t091031z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-12-20 09:02](checks/2026-12.md#lt-tar-20261220t090205z) | tar | 25 | 0 | 0 | 0 | 16 (0) | šaltinis neatsakė | — |
| [2026-12-20 05:11](checks/2026-12.md#lt-kt-nutarimai-20261220t051140z) | kt-nutarimai | 195 | 0 | 58 | 0 | 121 (0) | rasta pakeitimų | — |
| [2026-12-20 05:11](checks/2026-12.md#lt-eu-nim-laws-20261220t051138z) | eu-nim-laws | 1 | 0 | 0 | 0 | 5 (0) | pakeitimų nėra `publish-lag` | — |
| [2026-12-20 05:10](checks/2026-12.md#lt-eu-nim-20261220t051041z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | pakeitimų nėra | — |
| [2026-12-20 05:10](checks/2026-12.md#lt-lrs-konstitucija-20261220t051040z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-12-20 05:02](checks/2026-12.md#lt-tar-20261220t050208z) | tar | 26 | 0 | 0 | 0 | 16 (0) | šaltinis neatsakė | — |
| [2026-12-19 15:02](checks/2026-12.md#lt-lrs-konstitucija-20261219t150208z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-12-19 12:02](checks/2026-12.md#lt-lrs-konstitucija-20261219t120209z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-12-19 11:02](checks/2026-12.md#lt-lrs-konstitucija-20261219t110204z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-12-19 10:02](checks/2026-12.md#lt-lrs-konstitucija-20261219t100204z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-12-19 09:02](checks/2026-12.md#lt-lrs-konstitucija-20261219t090204z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-12-19 08:06](checks/2026-12.md#lt-lrs-konstitucija-20261219t080634z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-12-19 08:02](checks/2026-12.md#lt-tar-20261219t080204z) | tar | 53 | 0 | 0 | 0 | 16 (0) | pakeitimų nėra `audit-disagrees` | — |
| [2026-12-19 05:11](checks/2026-12.md#lt-kt-nutarimai-20261219t051135z) | kt-nutarimai | 195 | 0 | 47 | 0 | 121 (0) | rasta pakeitimų | — |
| [2026-12-19 05:11](checks/2026-12.md#lt-eu-nim-laws-20261219t051131z) | eu-nim-laws | 1 | 0 | 0 | 0 | 5 (0) | pakeitimų nėra `publish-lag` | — |
| [2026-12-19 05:10](checks/2026-12.md#lt-eu-nim-20261219t051035z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | pakeitimų nėra | — |
| [2026-12-19 05:10](checks/2026-12.md#lt-lrs-konstitucija-20261219t051032z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-12-19 05:02](checks/2026-12.md#lt-tar-20261219t050210z) | tar | 30 | 0 | 0 | 0 | 16 (0) | šaltinis neatsakė | — |
| [2026-12-18 12:02](checks/2026-12.md#lt-tar-20261218t120204z) | tar | 53 | 0 | 0 | 0 | 16 (0) | pakeitimų nėra `audit-disagrees` | — |
| [2026-12-18 11:02](checks/2026-12.md#lt-tar-20261218t110212z) | tar | 2 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-12-18 09:02](checks/2026-12.md#lt-tar-20261218t090204z) | tar | 2 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-12-18 08:02](checks/2026-12.md#lt-tar-20261218t080204z) | tar | 2 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-12-18 05:13](checks/2026-12.md#lt-kt-nutarimai-20261218t051301z) | kt-nutarimai | 195 | 1 | 41 | 0 | 121 (0) | rasta pakeitimų | [1](https://github.com/lexifina/lithuania-law/compare/d26773ccd61f...96493652d98b) |
| [2026-12-18 05:12](checks/2026-12.md#lt-eu-nim-laws-20261218t051257z) | eu-nim-laws | 1 | 0 | 0 | 0 | 5 (0) | pakeitimų nėra `publish-lag` | — |
| [2026-12-18 05:12](checks/2026-12.md#lt-eu-nim-20261218t051204z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | pakeitimų nėra | — |
| [2026-12-18 05:12](checks/2026-12.md#lt-lrs-konstitucija-20261218t051201z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | pakeitimų nėra `verify-differ` | — |
| [2026-12-18 05:02](checks/2026-12.md#lt-tar-20261218t050208z) | tar | 27 | 0 | 0 | 0 | 16 (0) | šaltinis neatsakė | — |
| [2026-12-17 09:16](checks/2026-12.md#lt-tar-20261217t091606z) | tar | 53 | 0 | 0 | 0 | 16 (0) | pakeitimų nėra `source-lag` `audit-disagrees` | — |
| [2026-12-17 05:12](checks/2026-12.md#lt-kt-nutarimai-20261217t051200z) | kt-nutarimai | 195 | 0 | 55 | 0 | 121 (0) | rasta pakeitimų | [52](https://github.com/lexifina/lithuania-law/compare/9f79d7df814d...ce47fceb17f0) |
| [2026-12-17 05:11](checks/2026-12.md#lt-eu-nim-laws-20261217t051157z) | eu-nim-laws | 1 | 0 | 0 | 0 | 5 (0) | pakeitimų nėra `publish-lag` | — |
| [2026-12-17 05:11](checks/2026-12.md#lt-eu-nim-20261217t051105z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | pakeitimų nėra | — |
| [2026-12-17 05:11](checks/2026-12.md#lt-lrs-konstitucija-20261217t051103z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | pakeitimų nėra `verify-differ` | — |
| [2026-12-17 05:02](checks/2026-12.md#lt-tar-20261217t050211z) | tar | 30 | 0 | 0 | 0 | 16 (0) | šaltinis neatsakė `source-lag` | — |
| [2026-12-16 08:02](checks/2026-12.md#lt-tar-20261216t080205z) | tar | 53 | 0 | 0 | 0 | 16 (0) | pakeitimų nėra `audit-disagrees` | — |
| [2026-12-16 05:11](checks/2026-12.md#lt-kt-nutarimai-20261216t051155z) | kt-nutarimai | 195 | 0 | 0 | 0 | 121 (0) | pakeitimų nėra `verify-differ` | — |
| [2026-12-16 05:11](checks/2026-12.md#lt-eu-nim-laws-20261216t051152z) | eu-nim-laws | 1 | 0 | 0 | 0 | 5 (0) | pakeitimų nėra `publish-lag` | — |
| [2026-12-16 05:10](checks/2026-12.md#lt-eu-nim-20261216t051043z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | pakeitimų nėra | — |
| [2026-12-16 05:10](checks/2026-12.md#lt-lrs-konstitucija-20261216t051040z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | pakeitimų nėra `verify-differ` | — |
| [2026-12-16 05:02](checks/2026-12.md#lt-tar-20261216t050209z) | tar | 26 | 0 | 0 | 0 | 16 (0) | šaltinis neatsakė | — |
| [2026-12-15 05:08](checks/2026-12.md#lt-kt-nutarimai-20261215t050821z) | kt-nutarimai | 195 | 0 | 0 | 0 | 121 (0) | pakeitimų nėra `verify-differ` | — |
| [2026-12-15 05:08](checks/2026-12.md#lt-eu-nim-laws-20261215t050818z) | eu-nim-laws | 1 | 0 | 0 | 0 | 5 (0) | pakeitimų nėra `publish-lag` | — |
| [2026-12-15 05:06](checks/2026-12.md#lt-eu-nim-20261215t050658z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | pakeitimų nėra | — |
| [2026-12-15 05:06](checks/2026-12.md#lt-lrs-konstitucija-20261215t050656z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | pakeitimų nėra `verify-differ` | — |
| [2026-12-15 05:02](checks/2026-12.md#lt-tar-20261215t050208z) | tar | 57 | 0 | 0 | 0 | 16 (0) | pakeitimų nėra `audit-disagrees` | — |
| [2026-12-14 15:02](checks/2026-12.md#lt-tar-20261214t150204z) | tar | 29 | 0 | 0 | 0 | 16 (0) | šaltinis neatsakė | — |
| [2026-12-14 14:02](checks/2026-12.md#lt-tar-20261214t140204z) | tar | 26 | 0 | 0 | 0 | 16 (0) | šaltinis neatsakė | — |
| [2026-12-14 13:02](checks/2026-12.md#lt-tar-20261214t130209z) | tar | 28 | 0 | 0 | 0 | 16 (0) | šaltinis neatsakė | — |
| [2026-12-14 12:02](checks/2026-12.md#lt-tar-20261214t120204z) | tar | 26 | 0 | 0 | 0 | 16 (0) | šaltinis neatsakė | — |
| [2026-12-14 11:02](checks/2026-12.md#lt-tar-20261214t110205z) | tar | 26 | 0 | 0 | 0 | 16 (0) | šaltinis neatsakė | — |
| [2026-12-14 10:31](checks/2026-12.md#lt-tar-20261214t103149z) | tar | 26 | 0 | 0 | 0 | 16 (0) | šaltinis neatsakė | — |
| [2026-12-14 09:02](checks/2026-12.md#lt-tar-20261214t090204z) | tar | 26 | 0 | 0 | 0 | 16 (0) | šaltinis neatsakė | — |
| [2026-12-14 08:02](checks/2026-12.md#lt-tar-20261214t080205z) | tar | 40 | 0 | 0 | 0 | 16 (0) | šaltinis neatsakė | — |
| [2026-12-14 05:13](checks/2026-12.md#lt-kt-nutarimai-20261214t051301z) | kt-nutarimai | 195 | 0 | 0 | 0 | 117 (0) | pakeitimų nėra `verify-differ` | — |
| [2026-12-14 05:12](checks/2026-12.md#lt-eu-nim-laws-20261214t051259z) | eu-nim-laws | 1 | 0 | 0 | 0 | 5 (0) | pakeitimų nėra `publish-lag` | — |
| [2026-12-14 05:10](checks/2026-12.md#lt-eu-nim-20261214t051037z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | pakeitimų nėra | — |
| [2026-12-14 05:10](checks/2026-12.md#lt-lrs-konstitucija-20261214t051034z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | pakeitimų nėra `verify-differ` | — |
| [2026-12-14 05:02](checks/2026-12.md#lt-tar-20261214t050208z) | tar | 25 | 0 | 0 | 0 | 16 (0) | šaltinis neatsakė | — |
| [2026-12-13 12:02](checks/2026-12.md#lt-tar-20261213t120209z) | tar | 59 | 0 | 0 | 0 | 16 (0) | pakeitimų nėra `audit-disagrees` | — |
| [2026-12-13 05:05](checks/2026-12.md#lt-kt-nutarimai-20261213t050509z) | kt-nutarimai | 195 | 0 | 0 | 0 | 112 (0) | pakeitimų nėra `verify-differ` | — |
| [2026-12-13 05:05](checks/2026-12.md#lt-eu-nim-laws-20261213t050505z) | eu-nim-laws | 1 | 0 | 0 | 0 | 5 (0) | pakeitimų nėra `publish-lag` | — |
| [2026-12-13 05:02](checks/2026-12.md#lt-eu-nim-20261213t050254z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | pakeitimų nėra | — |
| [2026-12-13 05:02](checks/2026-12.md#lt-lrs-konstitucija-20261213t050251z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | pakeitimų nėra `verify-differ` | — |
| [2026-12-13 05:02](checks/2026-12.md#lt-tar-20261213t050210z) | tar | 4 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-12-12 05:08](checks/2026-12.md#lt-kt-nutarimai-20261212t050826z) | kt-nutarimai | 195 | 0 | 0 | 0 | 109 (0) | pakeitimų nėra `verify-differ` | — |
| [2026-12-12 05:08](checks/2026-12.md#lt-eu-nim-laws-20261212t050823z) | eu-nim-laws | 1 | 0 | 0 | 0 | 5 (0) | pakeitimų nėra `publish-lag` | — |
| [2026-12-12 05:06](checks/2026-12.md#lt-eu-nim-20261212t050657z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | pakeitimų nėra | — |
| [2026-12-12 05:06](checks/2026-12.md#lt-lrs-konstitucija-20261212t050654z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | pakeitimų nėra `verify-differ` | — |
| [2026-12-12 05:02](checks/2026-12.md#lt-tar-20261212t050210z) | tar | 55 | 0 | 0 | 0 | 16 (0) | rasta pakeitimų `audit-disagrees` | [1](https://github.com/lexifina/lithuania-law/compare/e8a77ddf24a5...b6c228700dac) |
| [2026-12-11 05:08](checks/2026-12.md#lt-kt-nutarimai-20261211t050825z) | kt-nutarimai | 180 | 0 | 0 | 0 | 108 (0) | pakeitimų nėra | — |
| [2026-12-11 05:08](checks/2026-12.md#lt-eu-nim-laws-20261211t050823z) | eu-nim-laws | 1 | 0 | 0 | 0 | 5 (0) | pakeitimų nėra `publish-lag` | — |
| [2026-12-11 05:07](checks/2026-12.md#lt-eu-nim-20261211t050707z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | pakeitimų nėra | — |
| [2026-12-11 05:07](checks/2026-12.md#lt-lrs-konstitucija-20261211t050706z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | pakeitimų nėra `verify-differ` | — |
| [2026-12-11 05:02](checks/2026-12.md#lt-tar-20261211t050211z) | tar | 58 | 0 | 0 | 0 | 16 (0) | pakeitimų nėra `audit-disagrees` | — |
| [2026-12-10 08:02](checks/2026-12.md#lt-lrs-konstitucija-20261210t080204z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | pakeitimų nėra | — |
| [2026-12-10 05:08](checks/2026-12.md#lt-kt-nutarimai-20261210t050849z) | kt-nutarimai | 181 | 0 | 0 | 0 | 104 (0) | pakeitimų nėra | — |
| [2026-12-10 05:08](checks/2026-12.md#lt-eu-nim-laws-20261210t050846z) | eu-nim-laws | 1 | 0 | 0 | 0 | 5 (0) | pakeitimų nėra `publish-lag` | — |
| [2026-12-10 05:07](checks/2026-12.md#lt-eu-nim-20261210t050744z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | pakeitimų nėra | — |
| [2026-12-10 05:06](checks/2026-12.md#lt-lrs-konstitucija-20261210t050640z) | lrs-konstitucija | 4 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-12-10 05:02](checks/2026-12.md#lt-tar-20261210t050212z) | tar | 53 | 0 | 0 | 0 | 15 (0) | pakeitimų nėra `audit-disagrees` | — |
| [2026-12-09 15:04](checks/2026-12.md#lt-kt-nutarimai-20261209t150439z) | kt-nutarimai | 173 | 0 | 0 | 0 | 101 (0) | pakeitimų nėra | — |
| [2026-12-09 15:04](checks/2026-12.md#lt-eu-nim-laws-20261209t150436z) | eu-nim-laws | 1 | 0 | 0 | 0 | 5 (0) | pakeitimų nėra `publish-lag` | — |
| [2026-12-09 15:03](checks/2026-12.md#lt-eu-nim-20261209t150328z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | pakeitimų nėra | — |
| [2026-12-09 15:03](checks/2026-12.md#lt-lrs-konstitucija-20261209t150326z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | pakeitimų nėra | — |
| [2026-12-09 14:58](checks/2026-12.md#lt-tar-20261209t145812z) | tar | 57 | 0 | 0 | 0 | 15 (0) | rasta pakeitimų `source-lag` `audit-disagrees` | [2](https://github.com/lexifina/lithuania-law/compare/9ae813aa51db...cb5ce772d9f6) |
| [2026-12-08 16:02](checks/2026-12.md#lt-tar-20261208t160205z) | tar | 0 | 0 | 0 | 0 | 0 (0) | patikra nepavyko | — |
| [2026-12-08 09:08](checks/2026-12.md#lt-tar-20261208t090801z) | tar | 0 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-12-08 08:02](checks/2026-12.md#lt-tar-20261208t080207z) | tar | 26 | 0 | 0 | 0 | 15 (0) | šaltinis neatsakė `source-lag` | — |
| [2026-12-08 05:15](checks/2026-12.md#lt-kt-nutarimai-20261208t051559z) | kt-nutarimai | 165 | 0 | 0 | 0 | 94 (0) | rasta pakeitimų | [1](https://github.com/lexifina/lithuania-law/compare/3df7c0314a47...df921ce56006) |
| [2026-12-08 05:15](checks/2026-12.md#lt-eu-nim-laws-20261208t051556z) | eu-nim-laws | 1 | 0 | 0 | 0 | 5 (0) | pakeitimų nėra `publish-lag` | — |
| [2026-12-08 05:14](checks/2026-12.md#lt-eu-nim-20261208t051404z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | pakeitimų nėra | — |
| [2026-12-08 05:14](checks/2026-12.md#lt-lrs-konstitucija-20261208t051402z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | pakeitimų nėra | — |
| [2026-12-08 05:02](checks/2026-12.md#lt-tar-20261208t050213z) | tar | 47 | 0 | 0 | 0 | 15 (0) | šaltinis neatsakė `source-lag` | — |
| [2026-12-07 15:02](checks/2026-12.md#lt-tar-20261207t150224z) | tar | 26 | 0 | 0 | 0 | 15 (0) | šaltinis neatsakė | — |
| [2026-12-07 14:02](checks/2026-12.md#lt-tar-20261207t140211z) | tar | 5 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-12-07 12:13](checks/2026-12.md#lt-tar-20261207t121311z) | tar | 26 | 0 | 0 | 0 | 15 (0) | šaltinis neatsakė | — |
| [2026-12-07 11:02](checks/2026-12.md#lt-tar-20261207t110223z) | tar | 26 | 0 | 0 | 0 | 15 (0) | šaltinis neatsakė | — |
| [2026-12-07 10:19](checks/2026-12.md#lt-tar-20261207t101902z) | tar | 26 | 0 | 0 | 0 | 15 (0) | šaltinis neatsakė | — |
| [2026-12-07 09:02](checks/2026-12.md#lt-tar-20261207t090207z) | tar | 26 | 0 | 0 | 0 | 15 (0) | šaltinis neatsakė | — |
| [2026-12-07 08:11](checks/2026-12.md#lt-eu-nim-laws-20261207t081143z) | eu-nim-laws | 1 | 0 | 0 | 0 | 5 (0) | pakeitimų nėra `publish-lag` | — |
| [2026-12-07 08:10](checks/2026-12.md#lt-eu-nim-20261207t081038z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | pakeitimų nėra | — |
| [2026-12-07 08:02](checks/2026-12.md#lt-tar-20261207t080205z) | tar | 26 | 0 | 0 | 0 | 15 (0) | šaltinis neatsakė | — |
| [2026-12-07 05:18](checks/2026-12.md#lt-kt-nutarimai-20261207t051826z) | kt-nutarimai | 156 | 0 | 0 | 0 | 92 (0) | pakeitimų nėra `verify-differ` | — |
| [2026-12-07 05:17](checks/2026-12.md#lt-eu-nim-laws-20261207t051710z) | eu-nim-laws | 4 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-12-07 05:15](checks/2026-12.md#lt-eu-nim-20261207t051554z) | eu-nim | 4 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-12-07 05:15](checks/2026-12.md#lt-lrs-konstitucija-20261207t051552z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | pakeitimų nėra | — |
| [2026-12-07 05:02](checks/2026-12.md#lt-tar-20261207t050214z) | tar | 50 | 0 | 0 | 0 | 15 (0) | šaltinis neatsakė | — |
| [2026-12-06 09:02](checks/2026-12.md#lt-eu-nim-20261206t090206z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | pakeitimų nėra | — |
| [2026-12-06 05:15](checks/2026-12.md#lt-kt-nutarimai-20261206t051554z) | kt-nutarimai | 147 | 0 | 0 | 0 | 87 (0) | rasta pakeitimų `verify-differ` | [1](https://github.com/lexifina/lithuania-law/compare/6a6195f967f6...912beec351c8) |
| [2026-12-06 05:15](checks/2026-12.md#lt-eu-nim-laws-20261206t051508z) | eu-nim-laws | 1 | 0 | 0 | 0 | 5 (0) | pakeitimų nėra `publish-lag` | — |
| [2026-12-06 05:10](checks/2026-12.md#lt-eu-nim-20261206t051056z) | eu-nim | 8 | 0 | 0 | 0 | 3 (2) | šaltinis neatsakė `unexplained-gap` | — |
| [2026-12-06 05:10](checks/2026-12.md#lt-lrs-konstitucija-20261206t051054z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | pakeitimų nėra | — |
| [2026-12-06 05:04](checks/2026-12.md#lt-tar-20261206t050426z) | tar | 54 | 0 | 0 | 0 | 15 (0) | pakeitimų nėra `audit-disagrees` | — |
| [2026-12-05 08:02](checks/2026-12.md#lt-tar-20261205t080207z) | tar | 53 | 0 | 0 | 0 | 15 (0) | pakeitimų nėra `audit-disagrees` | — |
| [2026-12-05 05:19](checks/2026-12.md#lt-kt-nutarimai-20261205t051953z) | kt-nutarimai | 135 | 1 | 0 | 0 | 81 (0) | rasta pakeitimų `verify-differ` | [1](https://github.com/lexifina/lithuania-law/compare/b98368805c9f...3f1ef53a1959) |
| [2026-12-05 05:19](checks/2026-12.md#lt-eu-nim-laws-20261205t051948z) | eu-nim-laws | 2 | 0 | 4 | 0 | 5 (0) | rasta pakeitimų `publish-lag` | — |
| [2026-12-05 05:14](checks/2026-12.md#lt-eu-nim-20261205t051418z) | eu-nim | 19 | 7 | 0 | 0 | 3 (0) | rasta pakeitimų | [7](https://github.com/lexifina/lithuania-law/compare/ca514d927f61...b98368805c9f) |
| [2026-12-05 05:14](checks/2026-12.md#lt-lrs-konstitucija-20261205t051416z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | pakeitimų nėra | — |
| [2026-12-05 05:02](checks/2026-12.md#lt-tar-20261205t050212z) | tar | 32 | 0 | 0 | 0 | 15 (0) | šaltinis neatsakė | — |
| [2026-12-04 05:09](checks/2026-12.md#lt-kt-nutarimai-20261204t050924z) | kt-nutarimai | 114 | 0 | 0 | 0 | 73 (0) | rasta pakeitimų | [49](https://github.com/lexifina/lithuania-law/compare/39d32ba3649a...e4c6b5abd071) |
| [2026-12-04 05:09](checks/2026-12.md#lt-eu-nim-laws-20261204t050922z) | eu-nim-laws | 1 | 0 | 0 | 0 | 1 (0) | pakeitimų nėra | — |
| [2026-12-04 05:06](checks/2026-12.md#lt-eu-nim-20261204t050655z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | pakeitimų nėra | — |
| [2026-12-04 05:06](checks/2026-12.md#lt-lrs-konstitucija-20261204t050653z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | pakeitimų nėra | — |
| [2026-12-04 05:02](checks/2026-12.md#lt-tar-20261204t050209z) | tar | 56 | 0 | 0 | 0 | 15 (0) | pakeitimų nėra `audit-disagrees` | — |
| [2026-12-03 05:10](checks/2026-12.md#lt-kt-nutarimai-20261203t051041z) | kt-nutarimai | 115 | 0 | 0 | 0 | 69 (0) | rasta pakeitimų | [30](https://github.com/lexifina/lithuania-law/compare/b1b080a70b9f...cd6631eff902) |
| [2026-12-03 05:10](checks/2026-12.md#lt-eu-nim-laws-20261203t051039z) | eu-nim-laws | 1 | 0 | 0 | 0 | 1 (0) | pakeitimų nėra | — |
| [2026-12-03 05:07](checks/2026-12.md#lt-eu-nim-20261203t050732z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | pakeitimų nėra | — |
| [2026-12-03 05:07](checks/2026-12.md#lt-lrs-konstitucija-20261203t050730z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | pakeitimų nėra | — |
| [2026-12-03 05:02](checks/2026-12.md#lt-tar-20261203t050211z) | tar | 61 | 1 | 0 | 0 | 15 (0) | rasta pakeitimų | [2](https://github.com/lexifina/lithuania-law/compare/efaa7962debc...b1b080a70b9f) |
| [2026-12-02 09:02](checks/2026-12.md#lt-tar-20261202t090204z) | tar | 57 | 0 | 0 | 0 | 15 (0) | rasta pakeitimų `verify-differ` `audit-disagrees` | [1](https://github.com/lexifina/lithuania-law/compare/9bba7006d2a0...21a86711bcb0) |
| [2026-12-02 08:02](checks/2026-12.md#lt-tar-20261202t080204z) | tar | 25 | 0 | 0 | 0 | 16 (0) | šaltinis neatsakė | — |
| [2026-12-02 05:13](checks/2026-12.md#lt-kt-nutarimai-20261202t051338z) | kt-nutarimai | 111 | 0 | 0 | 0 | 64 (0) | rasta pakeitimų `verify-differ` | [30](https://github.com/lexifina/lithuania-law/compare/2a51d3490fa4...179dcc242a85) |
| [2026-12-02 05:13](checks/2026-12.md#lt-eu-nim-laws-20261202t051334z) | eu-nim-laws | 1 | 0 | 0 | 0 | 1 (0) | pakeitimų nėra | — |
| [2026-12-02 05:10](checks/2026-12.md#lt-eu-nim-20261202t051038z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | rasta pakeitimų | [1](https://github.com/lexifina/lithuania-law/compare/e71d669059dc...2a51d3490fa4) |
| [2026-12-02 05:10](checks/2026-12.md#lt-lrs-konstitucija-20261202t051036z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | pakeitimų nėra | — |
| [2026-12-02 05:02](checks/2026-12.md#lt-tar-20261202t050209z) | tar | 25 | 0 | 1 | 0 | 16 (0) | šaltinis neatsakė | — |
| [2026-12-01 08:02](checks/2026-12.md#lt-lrs-konstitucija-20261201t080206z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | pakeitimų nėra | — |
| [2026-12-01 05:11](checks/2026-12.md#lt-kt-nutarimai-20261201t051108z) | kt-nutarimai | 99 | 1 | 0 | 0 | 52 (0) | rasta pakeitimų `verify-differ` | [22](https://github.com/lexifina/lithuania-law/compare/6f891dcacd57...2bd4aab4ea30) |
| [2026-12-01 05:11](checks/2026-12.md#lt-eu-nim-laws-20261201t051105z) | eu-nim-laws | 1 | 0 | 0 | 0 | 1 (0) | pakeitimų nėra | — |
| [2026-12-01 05:08](checks/2026-12.md#lt-eu-nim-20261201t050811z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | pakeitimų nėra | — |
| [2026-12-01 05:07](checks/2026-12.md#lt-lrs-konstitucija-20261201t050706z) | lrs-konstitucija | 4 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-12-01 05:02](checks/2026-12.md#lt-tar-20261201t050210z) | tar | 57 | 0 | 0 | 0 | 16 (0) | rasta pakeitimų `audit-disagrees` | [3](https://github.com/lexifina/lithuania-law/compare/17e52152167e...6f891dcacd57) |
| [2026-11-30 05:08](checks/2026-11.md#lt-kt-nutarimai-20261130t050828z) | kt-nutarimai | 90 | 0 | 0 | 0 | 33 (0) | rasta pakeitimų `verify-differ` | [21](https://github.com/lexifina/lithuania-law/compare/55d0189bbd5b...8473a05294c5) |
| [2026-11-30 05:08](checks/2026-11.md#lt-eu-nim-laws-20261130t050826z) | eu-nim-laws | 1 | 0 | 0 | 0 | 0 (0) | pakeitimų nėra | — |
| [2026-11-30 05:06](checks/2026-11.md#lt-eu-nim-20261130t050642z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | pakeitimų nėra | — |
| [2026-11-30 05:06](checks/2026-11.md#lt-lrs-konstitucija-20261130t050640z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | pakeitimų nėra | — |
| [2026-11-30 05:02](checks/2026-11.md#lt-tar-20261130t050207z) | tar | 54 | 0 | 0 | 0 | 16 (0) | pakeitimų nėra `audit-disagrees` | — |
| [2026-11-29 05:10](checks/2026-11.md#lt-kt-nutarimai-20261129t051005z) | kt-nutarimai | 79 | 0 | 0 | 0 | 24 (0) | rasta pakeitimų `verify-differ` | [51](https://github.com/lexifina/lithuania-law/compare/476c54fa2869...9312641ab40e) |
| [2026-11-29 05:10](checks/2026-11.md#lt-eu-nim-laws-20261129t051003z) | eu-nim-laws | 1 | 0 | 0 | 0 | 0 (0) | pakeitimų nėra | — |
| [2026-11-29 05:06](checks/2026-11.md#lt-eu-nim-20261129t050656z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | pakeitimų nėra | — |
| [2026-11-29 05:06](checks/2026-11.md#lt-lrs-konstitucija-20261129t050655z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | pakeitimų nėra | — |
| [2026-11-29 05:02](checks/2026-11.md#lt-tar-20261129t050207z) | tar | 57 | 0 | 0 | 0 | 16 (0) | pakeitimų nėra `audit-disagrees` | — |
| [2026-11-28 09:02](checks/2026-11.md#lt-eu-nim-20261128t090203z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | pakeitimų nėra | — |
| [2026-11-28 08:02](checks/2026-11.md#lt-eu-nim-20261128t080204z) | eu-nim | 0 | 0 | 0 | 0 | 0 (0) | patikra nepavyko | — |
| [2026-11-28 07:02](checks/2026-11.md#lt-eu-nim-20261128t070203z) | eu-nim | 0 | 0 | 0 | 0 | 0 (0) | patikra nepavyko | — |
| [2026-11-28 05:17](checks/2026-11.md#lt-kt-nutarimai-20261128t051722z) | kt-nutarimai | 72 | 1 | 0 | 0 | 23 (0) | rasta pakeitimų `verify-differ` | [36](https://github.com/lexifina/lithuania-law/compare/a14fa4250861...84ccf3362792) |
| [2026-11-28 05:13](checks/2026-11.md#lt-eu-nim-laws-20261128t051318z) | eu-nim-laws | 3 | 0 | 0 | 0 | 0 (0) | pakeitimų nėra | — |
| [2026-11-28 05:06](checks/2026-11.md#lt-eu-nim-20261128t050640z) | eu-nim | 4 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-11-28 05:06](checks/2026-11.md#lt-lrs-konstitucija-20261128t050638z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | pakeitimų nėra | — |
| [2026-11-28 05:02](checks/2026-11.md#lt-tar-20261128t050206z) | tar | 54 | 0 | 0 | 0 | 16 (0) | pakeitimų nėra `audit-disagrees` | — |
| [2026-11-27 05:08](checks/2026-11.md#lt-kt-nutarimai-20261127t050834z) | kt-nutarimai | 65 | 0 | 0 | 0 | 20 (0) | rasta pakeitimų | [51](https://github.com/lexifina/lithuania-law/compare/cfd91a6b92df...f5daf01f9ec7) |
| [2026-11-27 05:08](checks/2026-11.md#lt-eu-nim-laws-20261127t050832z) | eu-nim-laws | 1 | 0 | 0 | 0 | 0 (0) | pakeitimų nėra | — |
| [2026-11-27 05:07](checks/2026-11.md#lt-eu-nim-20261127t050717z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | pakeitimų nėra | — |
| [2026-11-27 05:07](checks/2026-11.md#lt-lrs-konstitucija-20261127t050716z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | pakeitimų nėra | — |
| [2026-11-27 05:02](checks/2026-11.md#lt-tar-20261127t050205z) | tar | 60 | 0 | 0 | 0 | 16 (0) | pakeitimų nėra `audit-disagrees` | — |
| [2026-11-26 05:09](checks/2026-11.md#lt-kt-nutarimai-20261126t050906z) | kt-nutarimai | 71 | 0 | 0 | 0 | 15 (0) | rasta pakeitimų | [35](https://github.com/lexifina/lithuania-law/compare/01094a1c2f06...21951bf52e22) |
| [2026-11-26 05:09](checks/2026-11.md#lt-eu-nim-laws-20261126t050903z) | eu-nim-laws | 1 | 0 | 0 | 0 | 0 (0) | pakeitimų nėra | — |
| [2026-11-26 05:08](checks/2026-11.md#lt-eu-nim-20261126t050821z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | pakeitimų nėra | — |
| [2026-11-26 05:08](checks/2026-11.md#lt-lrs-konstitucija-20261126t050818z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | pakeitimų nėra | — |
| [2026-11-26 05:03](checks/2026-11.md#lt-tar-20261126t050337z) | tar | 54 | 0 | 0 | 0 | 16 (0) | pakeitimų nėra | — |
| [2026-11-25 05:07](checks/2026-11.md#lt-kt-nutarimai-20261125t050752z) | kt-nutarimai | 70 | 0 | 12 | 0 | 13 (0) | rasta pakeitimų `verify-differ` | [250](https://github.com/lexifina/lithuania-law/compare/f8785592b097...1512130cbab0) |
| [2026-11-25 05:07](checks/2026-11.md#lt-eu-nim-laws-20261125t050750z) | eu-nim-laws | 1 | 0 | 0 | 0 | 0 (0) | pakeitimų nėra | — |
| [2026-11-25 05:07](checks/2026-11.md#lt-eu-nim-20261125t050704z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | pakeitimų nėra | — |
| [2026-11-25 05:07](checks/2026-11.md#lt-lrs-konstitucija-20261125t050701z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | pakeitimų nėra | — |
| [2026-11-25 05:02](checks/2026-11.md#lt-tar-20261125t050203z) | tar | 59 | 0 | 0 | 0 | 16 (0) | pakeitimų nėra `audit-disagrees` | — |
| [2026-11-24 08:04](checks/2026-11.md#lt-lrs-konstitucija-20261124t080402z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | pakeitimų nėra | — |
| [2026-11-24 05:17](checks/2026-11.md#lt-kt-nutarimai-20261124t051737z) | kt-nutarimai | 59 | 0 | 0 | 0 | 12 (0) | pakeitimų nėra `verify-differ` | — |
| [2026-11-24 05:17](checks/2026-11.md#lt-eu-nim-laws-20261124t051736z) | eu-nim-laws | 1 | 0 | 0 | 0 | 0 (0) | pakeitimų nėra | — |
| [2026-11-24 05:16](checks/2026-11.md#lt-eu-nim-20261124t051650z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | pakeitimų nėra | — |
| [2026-11-24 05:15](checks/2026-11.md#lt-lrs-konstitucija-20261124t051546z) | lrs-konstitucija | 4 | 0 | 0 | 0 | 0 (0) | šaltinis neatsakė | — |
| [2026-11-24 05:11](checks/2026-11.md#lt-tar-20261124t051117z) | tar | 53 | 0 | 0 | 0 | 16 (0) | pakeitimų nėra `audit-disagrees` | — |
| [2026-11-23 23:26](checks/2026-11.md#lt-kt-nutarimai-20261123t232634z) | kt-nutarimai | 46 | 0 | 0 | 0 | 9 (0) | pakeitimų nėra | — |
| [2026-11-23 23:26](checks/2026-11.md#lt-eu-nim-laws-20261123t232632z) | eu-nim-laws | 1 | 0 | 0 | 0 | 0 (0) | pakeitimų nėra | — |
| [2026-11-23 23:25](checks/2026-11.md#lt-eu-nim-20261123t232543z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | pakeitimų nėra | — |
| [2026-11-23 23:25](checks/2026-11.md#lt-lrs-konstitucija-20261123t232541z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | pakeitimų nėra | — |
| [2026-11-23 23:23](checks/2026-11.md#lt-tar-20261123t232342z) | tar | 23 | 0 | 0 | 0 | 16 (0) | pakeitimų nėra | — |
| [2026-11-23 23:20](checks/2026-11.md#lt-kt-nutarimai-20261123t232043z) | kt-nutarimai | 35 | 0 | 0 | 0 | 7 (0) | pakeitimų nėra | — |
| [2026-11-23 23:20](checks/2026-11.md#lt-eu-nim-laws-20261123t232041z) | eu-nim-laws | 1 | 0 | 0 | 0 | 0 (0) | pakeitimų nėra | — |
| [2026-11-23 23:19](checks/2026-11.md#lt-eu-nim-20261123t231953z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | pakeitimų nėra | — |
| [2026-11-23 23:19](checks/2026-11.md#lt-lrs-konstitucija-20261123t231951z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | pakeitimų nėra | — |
| [2026-11-23 23:15](checks/2026-11.md#lt-tar-20261123t231540z) | tar | 30 | 1 | 24 | 0 | 20 (0) | rasta pakeitimų `verify-differ` `audit-disagrees` | [235](https://github.com/lexifina/lithuania-law/compare/07eb86ea70a3...3911574bee11) |
| [2026-11-23 23:10](checks/2026-11.md#lt-kt-nutarimai-20261123t231029z) | kt-nutarimai | 33 | 0 | 0 | 0 | 4 (0) | rasta pakeitimų | [2](https://github.com/lexifina/lithuania-law/compare/7340dbde4fe8...6ca44fbb4e01) |
| [2026-11-23 23:10](checks/2026-11.md#lt-eu-nim-laws-20261123t231024z) | eu-nim-laws | 1 | 23 | 0 | 0 | 0 (0) | rasta pakeitimų `verify-differ` | — |
| [2026-11-23 23:09](checks/2026-11.md#lt-eu-nim-20261123t230925z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | rasta pakeitimų | [9](https://github.com/lexifina/lithuania-law/compare/4688ee57ffe8...7340dbde4fe8) |
| [2026-11-23 23:09](checks/2026-11.md#lt-lrs-konstitucija-20261123t230923z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | pakeitimų nėra | — |
| [2026-11-23 22:53](checks/2026-11.md#lt-tar-20261123t225355z) | tar | 169 | 0 | 0 | 0 | 92 (0) | rasta pakeitimų `verify-differ` `audit-disagrees` | [1388](https://github.com/lexifina/lithuania-law/compare/030078693038...4688ee57ffe8) |
| [2026-11-23 02:36](checks/2026-11.md#lt-kt-nutarimai-20261123t023630z) | kt-nutarimai | 5 | 0 | 0 | 0 | 5 (3) | rasta pakeitimų, pažymėta `unexplained-gap` | — |
| [2026-11-23 02:36](checks/2026-11.md#lt-eu-nim-laws-20261123t023628z) | eu-nim-laws | 1 | 0 | 0 | 0 | 25 (0) | pakeitimų nėra `publish-lag` | — |
| [2026-11-23 02:36](checks/2026-11.md#lt-eu-nim-20261123t023626z) | eu-nim | 1 | 0 | 0 | 0 | 11 (2) | rasta pakeitimų, pažymėta `unexplained-gap` | — |
| [2026-11-23 02:36](checks/2026-11.md#lt-lrs-konstitucija-20261123t023625z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | pakeitimų nėra | — |
| [2026-11-23 02:34](checks/2026-11.md#lt-tar-20261123t023445z) | tar | 20 | 0 | 0 | 0 | 253 (34) | rasta pakeitimų, pažymėta `publish-lag` `unexplained-gap` | — |
| [2026-11-23 02:17](checks/2026-11.md#lt-kt-nutarimai-20261123t021725z) | kt-nutarimai | 7 | 0 | 0 | 0 | 2 (0) | pakeitimų nėra | — |
| [2026-11-23 02:17](checks/2026-11.md#lt-eu-nim-laws-20261123t021722z) | eu-nim-laws | 1 | 0 | 0 | 0 | 25 (0) | pakeitimų nėra `publish-lag` | — |
| [2026-11-23 02:17](checks/2026-11.md#lt-eu-nim-20261123t021720z) | eu-nim | 1 | 0 | 0 | 0 | 11 (2) | rasta pakeitimų, pažymėta `unexplained-gap` | — |
| [2026-11-23 02:17](checks/2026-11.md#lt-lrs-konstitucija-20261123t021718z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | pakeitimų nėra | — |

## Patikrinkite patys

```
python tools/checktrail.py                      # paskutinė kiekvieno šaltinio patikra
python tools/checktrail.py --day 2026-11-23     # visos tos dienos patikros
python tools/checktrail.py --act <id>           # kada aktas pastebėtas ir paskelbtas čia
git log --grep='^Kind: check' --format='%ci %s'  # patikros istorijoje
```

Teisinę galią turi tik oficialiai paskelbti tekstai (Teisės aktų registras); čia esantys tekstai – kopijos skaitymui ir paieškai.
