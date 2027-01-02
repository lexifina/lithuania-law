<!-- lawwatch: written from data/checks by the check trail; edit the records, not this page -->

# Monitoring: what is read and what came of it

[Lietuvių kalba](README.md)

How global-law monitors every country: [global-law monitoring/](https://github.com/lexifina/global-law/tree/main/monitoring). This page is the same for Lithuania only: every time an official source is read, when, and what came of it (acts added, changed and removed). The machine-readable form is [data/checks/](../data/checks/) (JSON Lines, schema `lexifina-check/1`), in `git log` as `Kind: check` commits, and month by month in [checks/](checks/).

**Last check:** 2027-01-02 15:02 UTC, Seimas: the Constitution (lrs.lt): 1 addresses read; 0 added, 0 changed, 0 removed; the source did not answer; 0 not published, 0 of them with no reason.

## Sources

| Source | Folders | How often | Last successful check | Last result | State |
| --- | --- | --- | --- | --- | --- |
| [Register of Legal Acts (Teisės aktų registras): open data](https://get.data.gov.lt/datasets/gov/lrsk/teises_aktai) | `konstitucija/`, `kodeksai/`, `istatymai/`, `kiti-aktai/` | daily | 2027-01-02 08:10 UTC | changes found | watched: read through an EU address: data.gov.lt refuses this watcher's own by a geographic rule. www.e-tar.lt and e-seimas.lrs.lt answer automated requests with a Cloudflare challenge and are not read |
| [Seimas: the Constitution (lrs.lt)](https://www.lrs.lt/home/Konstitucija/Konstitucija.htm) | `konstitucija/` | daily | 2026-12-18 05:12 UTC | the source did not answer | watched: a second check of the Constitution: the parliament's copy, today's text only; robots.txt asks for 20 s between requests |
| [EU Publications Office (Lithuania's measures transposing EU directives)](https://publications.europa.eu/webapi/rdf/sparql) | `eu-nim/` | daily | 2027-01-02 08:11 UTC | no change | watched: records of the measures only; their texts are in the Register of Legal Acts |
| [EU Publications Office: the laws Lithuania notified (amending laws, consolidated texts)](https://publications.europa.eu/webapi/rdf/sparql) | `kodeksai/`, `istatymai/`, `kiti-aktai/` | daily | 2027-01-02 08:11 UTC | no change | watched: a second check beside the Register: only the acts a notification names are compared (laws transposing EU directives), and they are not counted again in the freshness totals |
| [Competition Council: resolutions (kt.gov.lt)](https://kt.gov.lt/lt/teisine-informacija/nutarimai) | `konkurencijos-taryba/` | daily | 2027-01-02 08:14 UTC | no change | watched: decision records (metadata only); the list has no feed or API, so each year is re-read about once a month |

## The last 30 days

| Started (UTC) | Source | Read | Added | Changed | Removed | Not published (no reason) | Result | Commits |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- | ---: |
| [2027-01-02 15:02](checks/2027-01.md#lt-lrs-konstitucija-20270102t150212z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2027-01-02 14:02](checks/2027-01.md#lt-lrs-konstitucija-20270102t140211z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2027-01-02 13:02](checks/2027-01.md#lt-lrs-konstitucija-20270102t130213z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2027-01-02 12:02](checks/2027-01.md#lt-lrs-konstitucija-20270102t120208z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2027-01-02 11:02](checks/2027-01.md#lt-lrs-konstitucija-20270102t110203z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2027-01-02 10:02](checks/2027-01.md#lt-lrs-konstitucija-20270102t100203z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2027-01-02 08:11](checks/2027-01.md#lt-kt-nutarimai-20270102t081104z) | kt-nutarimai | 195 | 0 | 0 | 0 | 121 (0) | no change | — |
| [2027-01-02 08:11](checks/2027-01.md#lt-eu-nim-laws-20270102t081102z) | eu-nim-laws | 1 | 0 | 0 | 0 | 5 (0) | no change `publish-lag` | — |
| [2027-01-02 08:10](checks/2027-01.md#lt-eu-nim-20270102t081002z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | no change | — |
| [2027-01-02 08:10](checks/2027-01.md#lt-lrs-konstitucija-20270102t081001z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2027-01-02 08:02](checks/2027-01.md#lt-tar-20270102t080203z) | tar | 92 | 0 | 0 | 0 | 16 (0) | changes found `source-lag` `audit-disagrees` | [154](https://github.com/lexifina/lithuania-law/compare/edc22e1506e7...a7306ae65a68) |
| [2027-01-01 14:10](checks/2027-01.md#lt-lrs-konstitucija-20270101t141031z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2027-01-01 14:02](checks/2027-01.md#lt-tar-20270101t140203z) | tar | 25 | 0 | 0 | 0 | 109 (0) | the source did not answer `source-lag` | — |
| [2027-01-01 13:10](checks/2027-01.md#lt-lrs-konstitucija-20270101t131030z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2027-01-01 13:02](checks/2027-01.md#lt-tar-20270101t130203z) | tar | 25 | 0 | 0 | 0 | 109 (0) | the source did not answer `source-lag` | — |
| [2027-01-01 12:10](checks/2027-01.md#lt-lrs-konstitucija-20270101t121033z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2027-01-01 12:02](checks/2027-01.md#lt-tar-20270101t120203z) | tar | 25 | 0 | 0 | 0 | 109 (0) | the source did not answer `source-lag` | — |
| [2027-01-01 11:10](checks/2027-01.md#lt-lrs-konstitucija-20270101t111029z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2027-01-01 11:02](checks/2027-01.md#lt-tar-20270101t110203z) | tar | 25 | 0 | 0 | 0 | 109 (0) | the source did not answer `source-lag` | — |
| [2027-01-01 10:10](checks/2027-01.md#lt-lrs-konstitucija-20270101t101028z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2027-01-01 10:02](checks/2027-01.md#lt-tar-20270101t100203z) | tar | 25 | 0 | 0 | 0 | 109 (0) | the source did not answer `source-lag` | — |
| [2027-01-01 09:10](checks/2027-01.md#lt-lrs-konstitucija-20270101t091029z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2027-01-01 09:02](checks/2027-01.md#lt-tar-20270101t090203z) | tar | 25 | 0 | 0 | 0 | 109 (0) | the source did not answer `source-lag` | — |
| [2027-01-01 08:16](checks/2027-01.md#lt-lrs-konstitucija-20270101t081635z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2027-01-01 08:02](checks/2027-01.md#lt-tar-20270101t080203z) | tar | 38 | 0 | 0 | 0 | 109 (0) | the source did not answer `source-lag` | — |
| [2027-01-01 05:13](checks/2027-01.md#lt-kt-nutarimai-20270101t051355z) | kt-nutarimai | 195 | 0 | 0 | 0 | 121 (0) | no change | — |
| [2027-01-01 05:13](checks/2027-01.md#lt-eu-nim-laws-20270101t051352z) | eu-nim-laws | 1 | 0 | 0 | 0 | 6 (0) | no change `publish-lag` | — |
| [2027-01-01 05:10](checks/2027-01.md#lt-eu-nim-20270101t051031z) | eu-nim | 18 | 0 | 0 | 0 | 3 (0) | changes found | [3](https://github.com/lexifina/lithuania-law/compare/fd18d36e5fb8...8bb177ce19a7) |
| [2027-01-01 05:10](checks/2027-01.md#lt-lrs-konstitucija-20270101t051030z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2027-01-01 05:02](checks/2027-01.md#lt-tar-20270101t050204z) | tar | 25 | 0 | 0 | 0 | 109 (0) | the source did not answer `source-lag` | — |
| [2026-12-31 11:07](checks/2026-12.md#lt-lrs-konstitucija-20261231t110716z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-31 11:02](checks/2026-12.md#lt-tar-20261231t110203z) | tar | 60 | 0 | 0 | 0 | 16 (0) | changes found `source-lag` `audit-disagrees` | [3](https://github.com/lexifina/lithuania-law/compare/7662b4757391...01ede804c94b) |
| [2026-12-31 05:12](checks/2026-12.md#lt-kt-nutarimai-20261231t051217z) | kt-nutarimai | 195 | 0 | 0 | 0 | 121 (0) | no change | — |
| [2026-12-31 05:12](checks/2026-12.md#lt-eu-nim-laws-20261231t051214z) | eu-nim-laws | 1 | 0 | 0 | 0 | 5 (0) | no change `publish-lag` | — |
| [2026-12-31 05:10](checks/2026-12.md#lt-eu-nim-20261231t051041z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | no change | — |
| [2026-12-31 05:10](checks/2026-12.md#lt-lrs-konstitucija-20261231t051040z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-31 05:02](checks/2026-12.md#lt-tar-20261231t050208z) | tar | 25 | 0 | 0 | 0 | 18 (0) | the source did not answer `source-lag` | — |
| [2026-12-29 15:10](checks/2026-12.md#lt-lrs-konstitucija-20261229t151035z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-29 15:02](checks/2026-12.md#lt-tar-20261229t150203z) | tar | 26 | 0 | 0 | 0 | 16 (0) | the source did not answer `source-lag` | — |
| [2026-12-29 14:10](checks/2026-12.md#lt-lrs-konstitucija-20261229t141035z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-29 14:02](checks/2026-12.md#lt-tar-20261229t140204z) | tar | 26 | 0 | 0 | 0 | 16 (0) | the source did not answer `source-lag` | — |
| [2026-12-29 13:12](checks/2026-12.md#lt-lrs-konstitucija-20261229t131215z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-29 13:02](checks/2026-12.md#lt-tar-20261229t130203z) | tar | 28 | 0 | 0 | 0 | 16 (0) | the source did not answer `source-lag` | — |
| [2026-12-29 12:10](checks/2026-12.md#lt-lrs-konstitucija-20261229t121042z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-29 12:02](checks/2026-12.md#lt-tar-20261229t120209z) | tar | 25 | 0 | 0 | 0 | 16 (0) | the source did not answer `source-lag` | — |
| [2026-12-29 11:10](checks/2026-12.md#lt-lrs-konstitucija-20261229t111030z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-29 11:02](checks/2026-12.md#lt-tar-20261229t110203z) | tar | 25 | 0 | 0 | 0 | 16 (0) | the source did not answer `source-lag` | — |
| [2026-12-29 10:10](checks/2026-12.md#lt-lrs-konstitucija-20261229t101031z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-29 10:02](checks/2026-12.md#lt-tar-20261229t100203z) | tar | 25 | 0 | 0 | 0 | 16 (0) | the source did not answer `source-lag` | — |
| [2026-12-29 08:10](checks/2026-12.md#lt-lrs-konstitucija-20261229t081029z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-29 08:02](checks/2026-12.md#lt-tar-20261229t080203z) | tar | 25 | 0 | 0 | 0 | 16 (0) | the source did not answer `source-lag` | — |
| [2026-12-29 05:12](checks/2026-12.md#lt-kt-nutarimai-20261229t051251z) | kt-nutarimai | 195 | 0 | 0 | 0 | 121 (0) | no change | — |
| [2026-12-29 05:12](checks/2026-12.md#lt-eu-nim-laws-20261229t051249z) | eu-nim-laws | 1 | 0 | 0 | 0 | 5 (0) | no change `publish-lag` | — |
| [2026-12-29 05:11](checks/2026-12.md#lt-eu-nim-20261229t051100z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | no change | — |
| [2026-12-29 05:10](checks/2026-12.md#lt-lrs-konstitucija-20261229t051059z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-29 05:02](checks/2026-12.md#lt-tar-20261229t050207z) | tar | 30 | 0 | 0 | 0 | 16 (0) | the source did not answer `source-lag` | — |
| [2026-12-26 21:06](checks/2026-12.md#lt-kt-nutarimai-20261226t210642z) | kt-nutarimai | 4 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-26 21:06](checks/2026-12.md#lt-eu-nim-laws-20261226t210639z) | eu-nim-laws | 1 | 0 | 0 | 0 | 5 (0) | no change `publish-lag` | — |
| [2026-12-26 21:05](checks/2026-12.md#lt-eu-nim-20261226t210551z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | no change | — |
| [2026-12-26 21:05](checks/2026-12.md#lt-lrs-konstitucija-20261226t210550z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-26 20:58](checks/2026-12.md#lt-tar-20261226t205822z) | tar | 59 | 0 | 0 | 0 | 16 (0) | no change `source-lag` `audit-disagrees` | — |
| [2026-12-23 08:10](checks/2026-12.md#lt-lrs-konstitucija-20261223t081031z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-23 08:02](checks/2026-12.md#lt-tar-20261223t080205z) | tar | 25 | 0 | 0 | 0 | 16 (0) | the source did not answer `source-lag` | — |
| [2026-12-23 05:12](checks/2026-12.md#lt-kt-nutarimai-20261223t051222z) | kt-nutarimai | 195 | 1 | 0 | 0 | 121 (0) | changes found | [1](https://github.com/lexifina/lithuania-law/compare/827b762e88a2...90b770e49db8) |
| [2026-12-23 05:12](checks/2026-12.md#lt-eu-nim-laws-20261223t051220z) | eu-nim-laws | 1 | 0 | 0 | 0 | 5 (0) | no change `publish-lag` | — |
| [2026-12-23 05:10](checks/2026-12.md#lt-eu-nim-20261223t051055z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | no change | — |
| [2026-12-23 05:10](checks/2026-12.md#lt-lrs-konstitucija-20261223t051055z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-23 05:02](checks/2026-12.md#lt-tar-20261223t050208z) | tar | 29 | 0 | 0 | 0 | 16 (0) | the source did not answer `source-lag` | — |
| [2026-12-22 15:06](checks/2026-12.md#lt-lrs-konstitucija-20261222t150600z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-22 15:02](checks/2026-12.md#lt-tar-20261222t150203z) | tar | 46 | 0 | 0 | 0 | 16 (0) | no change `source-lag` `audit-disagrees` | — |
| [2026-12-22 14:10](checks/2026-12.md#lt-lrs-konstitucija-20261222t141040z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-22 14:02](checks/2026-12.md#lt-tar-20261222t140203z) | tar | 27 | 0 | 0 | 0 | 16 (0) | the source did not answer `source-lag` | — |
| [2026-12-22 13:10](checks/2026-12.md#lt-lrs-konstitucija-20261222t131039z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-22 13:02](checks/2026-12.md#lt-tar-20261222t130203z) | tar | 27 | 0 | 0 | 0 | 16 (0) | the source did not answer `source-lag` | — |
| [2026-12-22 12:10](checks/2026-12.md#lt-lrs-konstitucija-20261222t121039z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-22 12:02](checks/2026-12.md#lt-tar-20261222t120203z) | tar | 27 | 0 | 0 | 0 | 16 (0) | the source did not answer `source-lag` | — |
| [2026-12-22 11:14](checks/2026-12.md#lt-lrs-konstitucija-20261222t111434z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-22 11:02](checks/2026-12.md#lt-tar-20261222t110203z) | tar | 37 | 0 | 0 | 0 | 16 (0) | the source did not answer `source-lag` | — |
| [2026-12-22 10:14](checks/2026-12.md#lt-lrs-konstitucija-20261222t101400z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-22 10:02](checks/2026-12.md#lt-tar-20261222t100203z) | tar | 30 | 0 | 0 | 0 | 16 (0) | the source did not answer `source-lag` | — |
| [2026-12-22 09:10](checks/2026-12.md#lt-lrs-konstitucija-20261222t091031z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-22 09:02](checks/2026-12.md#lt-tar-20261222t090203z) | tar | 25 | 0 | 0 | 0 | 16 (0) | the source did not answer `source-lag` | — |
| [2026-12-22 08:09](checks/2026-12.md#lt-lrs-konstitucija-20261222t080937z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-22 08:02](checks/2026-12.md#lt-tar-20261222t080203z) | tar | 25 | 0 | 0 | 0 | 16 (0) | the source did not answer `source-lag` | — |
| [2026-12-22 05:12](checks/2026-12.md#lt-kt-nutarimai-20261222t051224z) | kt-nutarimai | 195 | 0 | 34 | 0 | 121 (0) | changes found | — |
| [2026-12-22 05:12](checks/2026-12.md#lt-eu-nim-laws-20261222t051222z) | eu-nim-laws | 1 | 0 | 0 | 0 | 5 (0) | no change `publish-lag` | — |
| [2026-12-22 05:10](checks/2026-12.md#lt-eu-nim-20261222t051035z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | no change | — |
| [2026-12-22 05:10](checks/2026-12.md#lt-lrs-konstitucija-20261222t051034z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-22 05:02](checks/2026-12.md#lt-tar-20261222t050207z) | tar | 25 | 0 | 0 | 0 | 16 (0) | the source did not answer `source-lag` | — |
| [2026-12-21 15:02](checks/2026-12.md#lt-lrs-konstitucija-20261221t150202z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-21 14:02](checks/2026-12.md#lt-lrs-konstitucija-20261221t140207z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-21 13:02](checks/2026-12.md#lt-lrs-konstitucija-20261221t130202z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-21 12:02](checks/2026-12.md#lt-lrs-konstitucija-20261221t120202z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-21 11:02](checks/2026-12.md#lt-lrs-konstitucija-20261221t110203z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-21 10:02](checks/2026-12.md#lt-lrs-konstitucija-20261221t100202z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-21 09:08](checks/2026-12.md#lt-lrs-konstitucija-20261221t090844z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-21 09:02](checks/2026-12.md#lt-tar-20261221t090207z) | tar | 54 | 0 | 0 | 0 | 16 (0) | no change `source-lag` `audit-disagrees` | — |
| [2026-12-21 08:10](checks/2026-12.md#lt-lrs-konstitucija-20261221t081043z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-21 08:02](checks/2026-12.md#lt-tar-20261221t080204z) | tar | 27 | 0 | 0 | 0 | 16 (0) | the source did not answer `source-lag` | — |
| [2026-12-21 05:12](checks/2026-12.md#lt-kt-nutarimai-20261221t051250z) | kt-nutarimai | 195 | 0 | 37 | 0 | 121 (0) | changes found | — |
| [2026-12-21 05:12](checks/2026-12.md#lt-eu-nim-laws-20261221t051248z) | eu-nim-laws | 1 | 0 | 0 | 0 | 5 (0) | no change `publish-lag` | — |
| [2026-12-21 05:11](checks/2026-12.md#lt-eu-nim-20261221t051116z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | no change | — |
| [2026-12-21 05:11](checks/2026-12.md#lt-lrs-konstitucija-20261221t051116z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-21 05:02](checks/2026-12.md#lt-tar-20261221t050207z) | tar | 33 | 0 | 0 | 0 | 16 (0) | the source did not answer `source-lag` | — |
| [2026-12-20 16:58](checks/2026-12.md#lt-lrs-konstitucija-20261220t165826z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-20 16:46](checks/2026-12.md#lt-tar-20261220t164612z) | tar | 33 | 0 | 0 | 0 | 16 (0) | the source did not answer | — |
| [2026-12-20 12:23](checks/2026-12.md#lt-lrs-konstitucija-20261220t122341z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-20 12:11](checks/2026-12.md#lt-tar-20261220t121152z) | tar | 30 | 0 | 0 | 0 | 16 (0) | the source did not answer | — |
| [2026-12-20 09:10](checks/2026-12.md#lt-lrs-konstitucija-20261220t091031z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-20 09:02](checks/2026-12.md#lt-tar-20261220t090205z) | tar | 25 | 0 | 0 | 0 | 16 (0) | the source did not answer | — |
| [2026-12-20 05:11](checks/2026-12.md#lt-kt-nutarimai-20261220t051140z) | kt-nutarimai | 195 | 0 | 58 | 0 | 121 (0) | changes found | — |
| [2026-12-20 05:11](checks/2026-12.md#lt-eu-nim-laws-20261220t051138z) | eu-nim-laws | 1 | 0 | 0 | 0 | 5 (0) | no change `publish-lag` | — |
| [2026-12-20 05:10](checks/2026-12.md#lt-eu-nim-20261220t051041z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | no change | — |
| [2026-12-20 05:10](checks/2026-12.md#lt-lrs-konstitucija-20261220t051040z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-20 05:02](checks/2026-12.md#lt-tar-20261220t050208z) | tar | 26 | 0 | 0 | 0 | 16 (0) | the source did not answer | — |
| [2026-12-19 15:02](checks/2026-12.md#lt-lrs-konstitucija-20261219t150208z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-19 12:02](checks/2026-12.md#lt-lrs-konstitucija-20261219t120209z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-19 11:02](checks/2026-12.md#lt-lrs-konstitucija-20261219t110204z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-19 10:02](checks/2026-12.md#lt-lrs-konstitucija-20261219t100204z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-19 09:02](checks/2026-12.md#lt-lrs-konstitucija-20261219t090204z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-19 08:06](checks/2026-12.md#lt-lrs-konstitucija-20261219t080634z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-19 08:02](checks/2026-12.md#lt-tar-20261219t080204z) | tar | 53 | 0 | 0 | 0 | 16 (0) | no change `audit-disagrees` | — |
| [2026-12-19 05:11](checks/2026-12.md#lt-kt-nutarimai-20261219t051135z) | kt-nutarimai | 195 | 0 | 47 | 0 | 121 (0) | changes found | — |
| [2026-12-19 05:11](checks/2026-12.md#lt-eu-nim-laws-20261219t051131z) | eu-nim-laws | 1 | 0 | 0 | 0 | 5 (0) | no change `publish-lag` | — |
| [2026-12-19 05:10](checks/2026-12.md#lt-eu-nim-20261219t051035z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | no change | — |
| [2026-12-19 05:10](checks/2026-12.md#lt-lrs-konstitucija-20261219t051032z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-19 05:02](checks/2026-12.md#lt-tar-20261219t050210z) | tar | 30 | 0 | 0 | 0 | 16 (0) | the source did not answer | — |
| [2026-12-18 12:02](checks/2026-12.md#lt-tar-20261218t120204z) | tar | 53 | 0 | 0 | 0 | 16 (0) | no change `audit-disagrees` | — |
| [2026-12-18 11:02](checks/2026-12.md#lt-tar-20261218t110212z) | tar | 2 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-18 09:02](checks/2026-12.md#lt-tar-20261218t090204z) | tar | 2 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-18 08:02](checks/2026-12.md#lt-tar-20261218t080204z) | tar | 2 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-18 05:13](checks/2026-12.md#lt-kt-nutarimai-20261218t051301z) | kt-nutarimai | 195 | 1 | 41 | 0 | 121 (0) | changes found | [1](https://github.com/lexifina/lithuania-law/compare/d26773ccd61f...96493652d98b) |
| [2026-12-18 05:12](checks/2026-12.md#lt-eu-nim-laws-20261218t051257z) | eu-nim-laws | 1 | 0 | 0 | 0 | 5 (0) | no change `publish-lag` | — |
| [2026-12-18 05:12](checks/2026-12.md#lt-eu-nim-20261218t051204z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | no change | — |
| [2026-12-18 05:12](checks/2026-12.md#lt-lrs-konstitucija-20261218t051201z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | no change `verify-differ` | — |
| [2026-12-18 05:02](checks/2026-12.md#lt-tar-20261218t050208z) | tar | 27 | 0 | 0 | 0 | 16 (0) | the source did not answer | — |
| [2026-12-17 09:16](checks/2026-12.md#lt-tar-20261217t091606z) | tar | 53 | 0 | 0 | 0 | 16 (0) | no change `source-lag` `audit-disagrees` | — |
| [2026-12-17 05:12](checks/2026-12.md#lt-kt-nutarimai-20261217t051200z) | kt-nutarimai | 195 | 0 | 55 | 0 | 121 (0) | changes found | [52](https://github.com/lexifina/lithuania-law/compare/9f79d7df814d...ce47fceb17f0) |
| [2026-12-17 05:11](checks/2026-12.md#lt-eu-nim-laws-20261217t051157z) | eu-nim-laws | 1 | 0 | 0 | 0 | 5 (0) | no change `publish-lag` | — |
| [2026-12-17 05:11](checks/2026-12.md#lt-eu-nim-20261217t051105z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | no change | — |
| [2026-12-17 05:11](checks/2026-12.md#lt-lrs-konstitucija-20261217t051103z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | no change `verify-differ` | — |
| [2026-12-17 05:02](checks/2026-12.md#lt-tar-20261217t050211z) | tar | 30 | 0 | 0 | 0 | 16 (0) | the source did not answer `source-lag` | — |
| [2026-12-16 08:02](checks/2026-12.md#lt-tar-20261216t080205z) | tar | 53 | 0 | 0 | 0 | 16 (0) | no change `audit-disagrees` | — |
| [2026-12-16 05:11](checks/2026-12.md#lt-kt-nutarimai-20261216t051155z) | kt-nutarimai | 195 | 0 | 0 | 0 | 121 (0) | no change `verify-differ` | — |
| [2026-12-16 05:11](checks/2026-12.md#lt-eu-nim-laws-20261216t051152z) | eu-nim-laws | 1 | 0 | 0 | 0 | 5 (0) | no change `publish-lag` | — |
| [2026-12-16 05:10](checks/2026-12.md#lt-eu-nim-20261216t051043z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | no change | — |
| [2026-12-16 05:10](checks/2026-12.md#lt-lrs-konstitucija-20261216t051040z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | no change `verify-differ` | — |
| [2026-12-16 05:02](checks/2026-12.md#lt-tar-20261216t050209z) | tar | 26 | 0 | 0 | 0 | 16 (0) | the source did not answer | — |
| [2026-12-15 05:08](checks/2026-12.md#lt-kt-nutarimai-20261215t050821z) | kt-nutarimai | 195 | 0 | 0 | 0 | 121 (0) | no change `verify-differ` | — |
| [2026-12-15 05:08](checks/2026-12.md#lt-eu-nim-laws-20261215t050818z) | eu-nim-laws | 1 | 0 | 0 | 0 | 5 (0) | no change `publish-lag` | — |
| [2026-12-15 05:06](checks/2026-12.md#lt-eu-nim-20261215t050658z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | no change | — |
| [2026-12-15 05:06](checks/2026-12.md#lt-lrs-konstitucija-20261215t050656z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | no change `verify-differ` | — |
| [2026-12-15 05:02](checks/2026-12.md#lt-tar-20261215t050208z) | tar | 57 | 0 | 0 | 0 | 16 (0) | no change `audit-disagrees` | — |
| [2026-12-14 15:02](checks/2026-12.md#lt-tar-20261214t150204z) | tar | 29 | 0 | 0 | 0 | 16 (0) | the source did not answer | — |
| [2026-12-14 14:02](checks/2026-12.md#lt-tar-20261214t140204z) | tar | 26 | 0 | 0 | 0 | 16 (0) | the source did not answer | — |
| [2026-12-14 13:02](checks/2026-12.md#lt-tar-20261214t130209z) | tar | 28 | 0 | 0 | 0 | 16 (0) | the source did not answer | — |
| [2026-12-14 12:02](checks/2026-12.md#lt-tar-20261214t120204z) | tar | 26 | 0 | 0 | 0 | 16 (0) | the source did not answer | — |
| [2026-12-14 11:02](checks/2026-12.md#lt-tar-20261214t110205z) | tar | 26 | 0 | 0 | 0 | 16 (0) | the source did not answer | — |
| [2026-12-14 10:31](checks/2026-12.md#lt-tar-20261214t103149z) | tar | 26 | 0 | 0 | 0 | 16 (0) | the source did not answer | — |
| [2026-12-14 09:02](checks/2026-12.md#lt-tar-20261214t090204z) | tar | 26 | 0 | 0 | 0 | 16 (0) | the source did not answer | — |
| [2026-12-14 08:02](checks/2026-12.md#lt-tar-20261214t080205z) | tar | 40 | 0 | 0 | 0 | 16 (0) | the source did not answer | — |
| [2026-12-14 05:13](checks/2026-12.md#lt-kt-nutarimai-20261214t051301z) | kt-nutarimai | 195 | 0 | 0 | 0 | 117 (0) | no change `verify-differ` | — |
| [2026-12-14 05:12](checks/2026-12.md#lt-eu-nim-laws-20261214t051259z) | eu-nim-laws | 1 | 0 | 0 | 0 | 5 (0) | no change `publish-lag` | — |
| [2026-12-14 05:10](checks/2026-12.md#lt-eu-nim-20261214t051037z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | no change | — |
| [2026-12-14 05:10](checks/2026-12.md#lt-lrs-konstitucija-20261214t051034z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | no change `verify-differ` | — |
| [2026-12-14 05:02](checks/2026-12.md#lt-tar-20261214t050208z) | tar | 25 | 0 | 0 | 0 | 16 (0) | the source did not answer | — |
| [2026-12-13 12:02](checks/2026-12.md#lt-tar-20261213t120209z) | tar | 59 | 0 | 0 | 0 | 16 (0) | no change `audit-disagrees` | — |
| [2026-12-13 05:05](checks/2026-12.md#lt-kt-nutarimai-20261213t050509z) | kt-nutarimai | 195 | 0 | 0 | 0 | 112 (0) | no change `verify-differ` | — |
| [2026-12-13 05:05](checks/2026-12.md#lt-eu-nim-laws-20261213t050505z) | eu-nim-laws | 1 | 0 | 0 | 0 | 5 (0) | no change `publish-lag` | — |
| [2026-12-13 05:02](checks/2026-12.md#lt-eu-nim-20261213t050254z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | no change | — |
| [2026-12-13 05:02](checks/2026-12.md#lt-lrs-konstitucija-20261213t050251z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | no change `verify-differ` | — |
| [2026-12-13 05:02](checks/2026-12.md#lt-tar-20261213t050210z) | tar | 4 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-12 05:08](checks/2026-12.md#lt-kt-nutarimai-20261212t050826z) | kt-nutarimai | 195 | 0 | 0 | 0 | 109 (0) | no change `verify-differ` | — |
| [2026-12-12 05:08](checks/2026-12.md#lt-eu-nim-laws-20261212t050823z) | eu-nim-laws | 1 | 0 | 0 | 0 | 5 (0) | no change `publish-lag` | — |
| [2026-12-12 05:06](checks/2026-12.md#lt-eu-nim-20261212t050657z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | no change | — |
| [2026-12-12 05:06](checks/2026-12.md#lt-lrs-konstitucija-20261212t050654z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | no change `verify-differ` | — |
| [2026-12-12 05:02](checks/2026-12.md#lt-tar-20261212t050210z) | tar | 55 | 0 | 0 | 0 | 16 (0) | changes found `audit-disagrees` | [1](https://github.com/lexifina/lithuania-law/compare/e8a77ddf24a5...b6c228700dac) |
| [2026-12-11 05:08](checks/2026-12.md#lt-kt-nutarimai-20261211t050825z) | kt-nutarimai | 180 | 0 | 0 | 0 | 108 (0) | no change | — |
| [2026-12-11 05:08](checks/2026-12.md#lt-eu-nim-laws-20261211t050823z) | eu-nim-laws | 1 | 0 | 0 | 0 | 5 (0) | no change `publish-lag` | — |
| [2026-12-11 05:07](checks/2026-12.md#lt-eu-nim-20261211t050707z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | no change | — |
| [2026-12-11 05:07](checks/2026-12.md#lt-lrs-konstitucija-20261211t050706z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | no change `verify-differ` | — |
| [2026-12-11 05:02](checks/2026-12.md#lt-tar-20261211t050211z) | tar | 58 | 0 | 0 | 0 | 16 (0) | no change `audit-disagrees` | — |
| [2026-12-10 08:02](checks/2026-12.md#lt-lrs-konstitucija-20261210t080204z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | no change | — |
| [2026-12-10 05:08](checks/2026-12.md#lt-kt-nutarimai-20261210t050849z) | kt-nutarimai | 181 | 0 | 0 | 0 | 104 (0) | no change | — |
| [2026-12-10 05:08](checks/2026-12.md#lt-eu-nim-laws-20261210t050846z) | eu-nim-laws | 1 | 0 | 0 | 0 | 5 (0) | no change `publish-lag` | — |
| [2026-12-10 05:07](checks/2026-12.md#lt-eu-nim-20261210t050744z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | no change | — |
| [2026-12-10 05:06](checks/2026-12.md#lt-lrs-konstitucija-20261210t050640z) | lrs-konstitucija | 4 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-10 05:02](checks/2026-12.md#lt-tar-20261210t050212z) | tar | 53 | 0 | 0 | 0 | 15 (0) | no change `audit-disagrees` | — |
| [2026-12-09 15:04](checks/2026-12.md#lt-kt-nutarimai-20261209t150439z) | kt-nutarimai | 173 | 0 | 0 | 0 | 101 (0) | no change | — |
| [2026-12-09 15:04](checks/2026-12.md#lt-eu-nim-laws-20261209t150436z) | eu-nim-laws | 1 | 0 | 0 | 0 | 5 (0) | no change `publish-lag` | — |
| [2026-12-09 15:03](checks/2026-12.md#lt-eu-nim-20261209t150328z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | no change | — |
| [2026-12-09 15:03](checks/2026-12.md#lt-lrs-konstitucija-20261209t150326z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | no change | — |
| [2026-12-09 14:58](checks/2026-12.md#lt-tar-20261209t145812z) | tar | 57 | 0 | 0 | 0 | 15 (0) | changes found `source-lag` `audit-disagrees` | [2](https://github.com/lexifina/lithuania-law/compare/9ae813aa51db...cb5ce772d9f6) |
| [2026-12-08 16:02](checks/2026-12.md#lt-tar-20261208t160205z) | tar | 0 | 0 | 0 | 0 | 0 (0) | the check failed | — |
| [2026-12-08 09:08](checks/2026-12.md#lt-tar-20261208t090801z) | tar | 0 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-08 08:02](checks/2026-12.md#lt-tar-20261208t080207z) | tar | 26 | 0 | 0 | 0 | 15 (0) | the source did not answer `source-lag` | — |
| [2026-12-08 05:15](checks/2026-12.md#lt-kt-nutarimai-20261208t051559z) | kt-nutarimai | 165 | 0 | 0 | 0 | 94 (0) | changes found | [1](https://github.com/lexifina/lithuania-law/compare/3df7c0314a47...df921ce56006) |
| [2026-12-08 05:15](checks/2026-12.md#lt-eu-nim-laws-20261208t051556z) | eu-nim-laws | 1 | 0 | 0 | 0 | 5 (0) | no change `publish-lag` | — |
| [2026-12-08 05:14](checks/2026-12.md#lt-eu-nim-20261208t051404z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | no change | — |
| [2026-12-08 05:14](checks/2026-12.md#lt-lrs-konstitucija-20261208t051402z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | no change | — |
| [2026-12-08 05:02](checks/2026-12.md#lt-tar-20261208t050213z) | tar | 47 | 0 | 0 | 0 | 15 (0) | the source did not answer `source-lag` | — |
| [2026-12-07 15:02](checks/2026-12.md#lt-tar-20261207t150224z) | tar | 26 | 0 | 0 | 0 | 15 (0) | the source did not answer | — |
| [2026-12-07 14:02](checks/2026-12.md#lt-tar-20261207t140211z) | tar | 5 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-07 12:13](checks/2026-12.md#lt-tar-20261207t121311z) | tar | 26 | 0 | 0 | 0 | 15 (0) | the source did not answer | — |
| [2026-12-07 11:02](checks/2026-12.md#lt-tar-20261207t110223z) | tar | 26 | 0 | 0 | 0 | 15 (0) | the source did not answer | — |
| [2026-12-07 10:19](checks/2026-12.md#lt-tar-20261207t101902z) | tar | 26 | 0 | 0 | 0 | 15 (0) | the source did not answer | — |
| [2026-12-07 09:02](checks/2026-12.md#lt-tar-20261207t090207z) | tar | 26 | 0 | 0 | 0 | 15 (0) | the source did not answer | — |
| [2026-12-07 08:11](checks/2026-12.md#lt-eu-nim-laws-20261207t081143z) | eu-nim-laws | 1 | 0 | 0 | 0 | 5 (0) | no change `publish-lag` | — |
| [2026-12-07 08:10](checks/2026-12.md#lt-eu-nim-20261207t081038z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | no change | — |
| [2026-12-07 08:02](checks/2026-12.md#lt-tar-20261207t080205z) | tar | 26 | 0 | 0 | 0 | 15 (0) | the source did not answer | — |
| [2026-12-07 05:18](checks/2026-12.md#lt-kt-nutarimai-20261207t051826z) | kt-nutarimai | 156 | 0 | 0 | 0 | 92 (0) | no change `verify-differ` | — |
| [2026-12-07 05:17](checks/2026-12.md#lt-eu-nim-laws-20261207t051710z) | eu-nim-laws | 4 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-07 05:15](checks/2026-12.md#lt-eu-nim-20261207t051554z) | eu-nim | 4 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-12-07 05:15](checks/2026-12.md#lt-lrs-konstitucija-20261207t051552z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | no change | — |
| [2026-12-07 05:02](checks/2026-12.md#lt-tar-20261207t050214z) | tar | 50 | 0 | 0 | 0 | 15 (0) | the source did not answer | — |
| [2026-12-06 09:02](checks/2026-12.md#lt-eu-nim-20261206t090206z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | no change | — |
| [2026-12-06 05:15](checks/2026-12.md#lt-kt-nutarimai-20261206t051554z) | kt-nutarimai | 147 | 0 | 0 | 0 | 87 (0) | changes found `verify-differ` | [1](https://github.com/lexifina/lithuania-law/compare/6a6195f967f6...912beec351c8) |
| [2026-12-06 05:15](checks/2026-12.md#lt-eu-nim-laws-20261206t051508z) | eu-nim-laws | 1 | 0 | 0 | 0 | 5 (0) | no change `publish-lag` | — |
| [2026-12-06 05:10](checks/2026-12.md#lt-eu-nim-20261206t051056z) | eu-nim | 8 | 0 | 0 | 0 | 3 (2) | the source did not answer `unexplained-gap` | — |
| [2026-12-06 05:10](checks/2026-12.md#lt-lrs-konstitucija-20261206t051054z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | no change | — |
| [2026-12-06 05:04](checks/2026-12.md#lt-tar-20261206t050426z) | tar | 54 | 0 | 0 | 0 | 15 (0) | no change `audit-disagrees` | — |
| [2026-12-05 08:02](checks/2026-12.md#lt-tar-20261205t080207z) | tar | 53 | 0 | 0 | 0 | 15 (0) | no change `audit-disagrees` | — |
| [2026-12-05 05:19](checks/2026-12.md#lt-kt-nutarimai-20261205t051953z) | kt-nutarimai | 135 | 1 | 0 | 0 | 81 (0) | changes found `verify-differ` | [1](https://github.com/lexifina/lithuania-law/compare/b98368805c9f...3f1ef53a1959) |
| [2026-12-05 05:19](checks/2026-12.md#lt-eu-nim-laws-20261205t051948z) | eu-nim-laws | 2 | 0 | 4 | 0 | 5 (0) | changes found `publish-lag` | — |
| [2026-12-05 05:14](checks/2026-12.md#lt-eu-nim-20261205t051418z) | eu-nim | 19 | 7 | 0 | 0 | 3 (0) | changes found | [7](https://github.com/lexifina/lithuania-law/compare/ca514d927f61...b98368805c9f) |
| [2026-12-05 05:14](checks/2026-12.md#lt-lrs-konstitucija-20261205t051416z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | no change | — |
| [2026-12-05 05:02](checks/2026-12.md#lt-tar-20261205t050212z) | tar | 32 | 0 | 0 | 0 | 15 (0) | the source did not answer | — |
| [2026-12-04 05:09](checks/2026-12.md#lt-kt-nutarimai-20261204t050924z) | kt-nutarimai | 114 | 0 | 0 | 0 | 73 (0) | changes found | [49](https://github.com/lexifina/lithuania-law/compare/39d32ba3649a...e4c6b5abd071) |
| [2026-12-04 05:09](checks/2026-12.md#lt-eu-nim-laws-20261204t050922z) | eu-nim-laws | 1 | 0 | 0 | 0 | 1 (0) | no change | — |
| [2026-12-04 05:06](checks/2026-12.md#lt-eu-nim-20261204t050655z) | eu-nim | 17 | 0 | 0 | 0 | 3 (0) | no change | — |
| [2026-12-04 05:06](checks/2026-12.md#lt-lrs-konstitucija-20261204t050653z) | lrs-konstitucija | 1 | 0 | 0 | 0 | 0 (0) | no change | — |
| [2026-12-04 05:02](checks/2026-12.md#lt-tar-20261204t050209z) | tar | 56 | 0 | 0 | 0 | 15 (0) | no change `audit-disagrees` | — |

## Check it yourself

```
python tools/checktrail.py                      # the latest check of every source
python tools/checktrail.py --day 2026-11-23     # every check of a day
python tools/checktrail.py --act <id>           # when an act was seen and published
git log --grep='^Kind: check' --format='%ci %s'  # the checks in the history
```

Only the official publication has legal force; the texts here are copies for reading and searching.
