# Monitoring: what is read and what came of it

[Čeština](README.md)

How global-law monitors every country: [global-law monitoring/](https://github.com/lexifina/global-law/tree/main/monitoring). This page is the same for Czechia only: every time an official source is read, when, and what came of it (acts added, changed and removed). The machine-readable form is [data/checks/](../data/checks/) (JSON Lines, schema `lexifina-check/1`), in `git log` as `Kind: check` commits, and month by month in [checks/](checks/).

**Last check:** 2026-12-10 05:41 UTC, e-Sbírka open data (Ministry of the Interior): 11 addresses read; 0 added, 7 changed, 3 removed; changes published; 5 not published, 0 of them with no reason. Flags: `flip-flop`.

## Sources

| Source | Folders | How often | Last successful check | Last result | State |
| --- | --- | --- | --- | --- | --- |
| [e-Sbírka open data (Ministry of the Interior)](https://opendata.eselpoint.gov.cz/datove-sady-esbirka/) | `sb/` | daily | 2026-12-10 05:41 UTC | changes published | watched |
| [e-Sbírka: international treaties and the Official Journal](https://opendata.eselpoint.gov.cz/datove-sady-esbirka/) | `sbms/`, `ul/`, `sb/` | daily | 2026-12-10 06:57 UTC | no change | watched |
| [Collection of Legal Regulations of Local and Regional Authorities](https://sbirkapp.gov.cz) | `local/` | daily | 2026-11-22 20:04 UTC | the check failed | watched: census once a week; regulations whose detail page has not been read yet are listed with no reason |
| [EU Publications Office (Cellar)](https://publications.europa.eu) | `eu/` | weekly | — | — | not watched yet |
| [Chamber of Deputies (open data and prints) and e-Legislativa](https://www.psp.cz) | `navrhy/`, `usneseni-vlady/` | weekly | 2026-12-07 07:08 UTC | changes published | watched: ODOK materials and government resolutions are not read: odok.gov.cz's robots.txt disallows bots; e-Legislativa: dataset headers only |
| [Ministry of Finance, ERÚ, ČTU, Financial Administration, ministries and MPSV](https://www.mf.gov.cz) | `regulator/`, `metodika/`, `vestnik/`, `kolektivni-smlouvy/` | weekly | — | — | not watched yet |
| [National Digital Library](https://ndk.cz) | `historicke/` | — | — | — | closed source |
| [Supreme Court and the court decisions database](https://rozhodnuti.nsoud.cz) | `caselaw/` | — | — | — | paused: case law waits until legislation is fully monitored |

## The last 30 days

| Started (UTC) | Source | Read | Added | Changed | Removed | Not published (no reason) | Result | Commits |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- | ---: |
| [2026-12-10 06:50](checks/2026-12.md#cz-e-sbirka-extra-20261210t065001z) | e-sbirka-extra | 7 | 0 | 0 | 0 | 0 (0) | no change | — |
| [2026-12-10 05:30](checks/2026-12.md#cz-e-sbirka-20261210t053001z) | e-sbirka | 11 | 0 | 7 | 3 | 5 (0) | changes published `flip-flop` | [13](https://github.com/lexifina/czechia-law/compare/76063dcd8521...ec9dd8d3be5e) |
| [2026-12-09 15:55](checks/2026-12.md#cz-e-sbirka-extra-20261209t155556z) | e-sbirka-extra | 6 | 0 | 1 | 0 | 0 (0) | changes published | [1](https://github.com/lexifina/czechia-law/compare/16b4536b7cfd...37a95ed4e155) |
| [2026-12-09 14:55](checks/2026-12.md#cz-e-sbirka-20261209t145559z) | e-sbirka | 12 | 0 | 19 | 3 | 5 (0) | changes published `flip-flop` | [25](https://github.com/lexifina/czechia-law/compare/d319888a8937...661be9cff7fb) |
| [2026-12-09 14:55](checks/2026-12.md#cz-e-sbirka-extra-20261209t145559z) | e-sbirka-extra | 0 | 0 | 0 | 0 | 0 (0) | the check failed | — |
| [2026-12-08 06:50](checks/2026-12.md#cz-e-sbirka-extra-20261208t065001z) | e-sbirka-extra | 6 | 1 | 0 | 0 | 0 (0) | changes published | [1](https://github.com/lexifina/czechia-law/compare/5416de9443c7...00cceff5126e) |
| [2026-12-08 05:30](checks/2026-12.md#cz-e-sbirka-20261208t053001z) | e-sbirka | 12 | 3 | 3 | 3 | 9 (0) | changes published `flip-flop` | [11](https://github.com/lexifina/czechia-law/compare/943113cc016c...c7efaa7359d8) |
| [2026-12-07 07:00](checks/2026-12.md#cz-legislative-process-20261207t070000z) | legislative-process | 117 | 3 | 15 | 0 | 3 (0) | changes published | [16](https://github.com/lexifina/czechia-law/compare/57c855aa394e...a90929dac00a) |
| [2026-12-07 06:50](checks/2026-12.md#cz-e-sbirka-extra-20261207t065001z) | e-sbirka-extra | 6 | 0 | 0 | 0 | 0 (0) | no change | — |
| [2026-12-07 05:30](checks/2026-12.md#cz-e-sbirka-20261207t053001z) | e-sbirka | 12 | 0 | 1 | 3 | 9 (0) | changes published `flip-flop` | [6](https://github.com/lexifina/czechia-law/compare/6566497388cb...732c815c8406) |
| [2026-12-06 06:50](checks/2026-12.md#cz-e-sbirka-extra-20261206t065001z) | e-sbirka-extra | 6 | 0 | 0 | 0 | 0 (0) | no change | — |
| [2026-12-06 05:30](checks/2026-12.md#cz-e-sbirka-20261206t053001z) | e-sbirka | 12 | 0 | 1 | 3 | 9 (0) | changes published `flip-flop` | [6](https://github.com/lexifina/czechia-law/compare/ddcb724f4c73...12a29edc2710) |
| [2026-12-05 06:50](checks/2026-12.md#cz-e-sbirka-extra-20261205t065002z) | e-sbirka-extra | 6 | 1 | 0 | 0 | 0 (0) | changes published | [1](https://github.com/lexifina/czechia-law/compare/8710a3f81f2a...b89cb5c816f2) |
| [2026-12-05 05:30](checks/2026-12.md#cz-e-sbirka-20261205t053002z) | e-sbirka | 12 | 0 | 2 | 4 | 9 (0) | changes published `flip-flop` | [9](https://github.com/lexifina/czechia-law/compare/ea5f6b5ed640...e493baa7a119) |
| [2026-12-04 06:50](checks/2026-12.md#cz-e-sbirka-extra-20261204t065001z) | e-sbirka-extra | 6 | 3 | 0 | 0 | 0 (0) | changes published | [3](https://github.com/lexifina/czechia-law/compare/f49975696480...44d19a1ed450) |
| [2026-12-04 05:30](checks/2026-12.md#cz-e-sbirka-20261204t053001z) | e-sbirka | 12 | 3 | 3 | 3 | 9 (0) | changes published `flip-flop` | [11](https://github.com/lexifina/czechia-law/compare/dd4f3311e59e...15c55eca80c0) |
| [2026-12-03 06:50](checks/2026-12.md#cz-e-sbirka-extra-20261203t065001z) | e-sbirka-extra | 6 | 0 | 0 | 0 | 0 (0) | no change | — |
| [2026-12-03 05:30](checks/2026-12.md#cz-e-sbirka-20261203t053001z) | e-sbirka | 12 | 1 | 3 | 4 | 9 (0) | changes published `flip-flop` | [12](https://github.com/lexifina/czechia-law/compare/5255d6d70539...4780cf29a5be) |
| [2026-12-02 06:50](checks/2026-12.md#cz-e-sbirka-extra-20261202t065001z) | e-sbirka-extra | 6 | 0 | 0 | 0 | 0 (0) | no change | — |
| [2026-12-02 05:30](checks/2026-12.md#cz-e-sbirka-20261202t053001z) | e-sbirka | 12 | 0 | 5 | 3 | 8 (0) | changes published `flip-flop` | [17](https://github.com/lexifina/czechia-law/compare/30452bb72444...34299a2ffab3) |
| [2026-12-01 06:50](checks/2026-12.md#cz-e-sbirka-extra-20261201t065002z) | e-sbirka-extra | 6 | 0 | 0 | 0 | 0 (0) | no change | — |
| [2026-12-01 05:30](checks/2026-12.md#cz-e-sbirka-20261201t053001z) | e-sbirka | 12 | 0 | 14 | 1 | 9 (0) | changes published `flip-flop` | [6](https://github.com/lexifina/czechia-law/compare/bd34f45b3335...2aebf7cc79f4) |
| [2026-11-30 07:00](checks/2026-11.md#cz-legislative-process-20261130t070001z) | legislative-process | 150 | 4 | 14 | 0 | 3 (0) | changes published | [19](https://github.com/lexifina/czechia-law/compare/d3f5dcebe9f6...f688a1e37d88) |
| [2026-11-30 06:50](checks/2026-11.md#cz-e-sbirka-extra-20261130t065002z) | e-sbirka-extra | 6 | 1 | 0 | 0 | 0 (0) | changes published | [1](https://github.com/lexifina/czechia-law/compare/51a48127ee14...fd826d9f6d70) |
| [2026-11-30 05:30](checks/2026-11.md#cz-e-sbirka-20261130t053001z) | e-sbirka | 12 | 0 | 2 | 4 | 11 (0) | changes published `flip-flop` | [17](https://github.com/lexifina/czechia-law/compare/bed5653715f5...9c108fe7ac97) |
| [2026-11-29 14:50](checks/2026-11.md#cz-e-sbirka-extra-20261129t145002z) | e-sbirka-extra | 6 | 0 | 0 | 0 | 0 (0) | the source had not refreshed its data yet | — |
| [2026-11-29 14:30](checks/2026-11.md#cz-e-sbirka-20261129t143002z) | e-sbirka | 6 | 0 | 0 | 0 | 0 (0) | the source had not refreshed its data yet | — |
| [2026-11-29 13:50](checks/2026-11.md#cz-e-sbirka-extra-20261129t135002z) | e-sbirka-extra | 6 | 0 | 0 | 0 | 0 (0) | the source had not refreshed its data yet | — |
| [2026-11-29 13:30](checks/2026-11.md#cz-e-sbirka-20261129t133002z) | e-sbirka | 6 | 0 | 0 | 0 | 0 (0) | the source had not refreshed its data yet | — |
| [2026-11-29 12:50](checks/2026-11.md#cz-e-sbirka-extra-20261129t125002z) | e-sbirka-extra | 6 | 0 | 0 | 0 | 0 (0) | the source had not refreshed its data yet | — |
| [2026-11-29 12:40](checks/2026-11.md#cz-e-sbirka-20261129t124037z) | e-sbirka | 0 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-11-29 10:50](checks/2026-11.md#cz-e-sbirka-extra-20261129t105002z) | e-sbirka-extra | 6 | 0 | 0 | 0 | 0 (0) | the source had not refreshed its data yet | — |
| [2026-11-29 10:30](checks/2026-11.md#cz-e-sbirka-20261129t103002z) | e-sbirka | 6 | 0 | 0 | 0 | 0 (0) | the source had not refreshed its data yet | — |
| [2026-11-29 09:50](checks/2026-11.md#cz-e-sbirka-extra-20261129t095002z) | e-sbirka-extra | 6 | 0 | 0 | 0 | 0 (0) | the source had not refreshed its data yet | — |
| [2026-11-29 09:30](checks/2026-11.md#cz-e-sbirka-20261129t093002z) | e-sbirka | 6 | 0 | 0 | 0 | 0 (0) | the source had not refreshed its data yet | — |
| [2026-11-29 08:50](checks/2026-11.md#cz-e-sbirka-extra-20261129t085002z) | e-sbirka-extra | 6 | 0 | 0 | 0 | 0 (0) | the source had not refreshed its data yet | — |
| [2026-11-29 08:30](checks/2026-11.md#cz-e-sbirka-20261129t083002z) | e-sbirka | 6 | 0 | 0 | 0 | 0 (0) | the source had not refreshed its data yet | — |
| [2026-11-29 07:50](checks/2026-11.md#cz-e-sbirka-extra-20261129t075002z) | e-sbirka-extra | 6 | 0 | 0 | 0 | 0 (0) | the source had not refreshed its data yet | — |
| [2026-11-29 07:30](checks/2026-11.md#cz-e-sbirka-20261129t073002z) | e-sbirka | 6 | 0 | 0 | 0 | 0 (0) | the source had not refreshed its data yet | — |
| [2026-11-29 06:50](checks/2026-11.md#cz-e-sbirka-extra-20261129t065001z) | e-sbirka-extra | 6 | 0 | 0 | 0 | 0 (0) | the source had not refreshed its data yet | — |
| [2026-11-29 06:30](checks/2026-11.md#cz-e-sbirka-20261129t063002z) | e-sbirka | 6 | 0 | 0 | 0 | 0 (0) | the source had not refreshed its data yet | — |
| [2026-11-29 05:30](checks/2026-11.md#cz-e-sbirka-20261129t053001z) | e-sbirka | 6 | 0 | 0 | 0 | 0 (0) | the source had not refreshed its data yet | — |
| [2026-11-28 14:50](checks/2026-11.md#cz-e-sbirka-extra-20261128t145003z) | e-sbirka-extra | 6 | 0 | 0 | 0 | 0 (0) | the source had not refreshed its data yet | — |
| [2026-11-28 13:50](checks/2026-11.md#cz-e-sbirka-extra-20261128t135003z) | e-sbirka-extra | 6 | 0 | 0 | 0 | 0 (0) | the source had not refreshed its data yet | — |
| [2026-11-28 13:30](checks/2026-11.md#cz-e-sbirka-20261128t133002z) | e-sbirka | 6 | 0 | 0 | 0 | 0 (0) | the source had not refreshed its data yet | — |
| [2026-11-28 13:06](checks/2026-11.md#cz-e-sbirka-20261128t130615z) | e-sbirka | 0 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-11-28 11:50](checks/2026-11.md#cz-e-sbirka-extra-20261128t115007z) | e-sbirka-extra | 6 | 0 | 0 | 0 | 0 (0) | the source had not refreshed its data yet | — |
| [2026-11-28 11:30](checks/2026-11.md#cz-e-sbirka-20261128t113002z) | e-sbirka | 6 | 0 | 0 | 0 | 0 (0) | the source had not refreshed its data yet | — |
| [2026-11-28 10:50](checks/2026-11.md#cz-e-sbirka-extra-20261128t105002z) | e-sbirka-extra | 6 | 0 | 0 | 0 | 0 (0) | the source had not refreshed its data yet | — |
| [2026-11-28 10:30](checks/2026-11.md#cz-e-sbirka-20261128t103002z) | e-sbirka | 6 | 0 | 0 | 0 | 0 (0) | the source had not refreshed its data yet | — |
| [2026-11-28 09:50](checks/2026-11.md#cz-e-sbirka-extra-20261128t095002z) | e-sbirka-extra | 6 | 0 | 0 | 0 | 0 (0) | the source had not refreshed its data yet | — |
| [2026-11-28 09:30](checks/2026-11.md#cz-e-sbirka-20261128t093002z) | e-sbirka | 6 | 0 | 0 | 0 | 0 (0) | the source had not refreshed its data yet | — |
| [2026-11-28 08:50](checks/2026-11.md#cz-e-sbirka-extra-20261128t085002z) | e-sbirka-extra | 6 | 0 | 0 | 0 | 0 (0) | the source had not refreshed its data yet | — |
| [2026-11-28 08:30](checks/2026-11.md#cz-e-sbirka-20261128t083002z) | e-sbirka | 6 | 0 | 0 | 0 | 0 (0) | the source had not refreshed its data yet | — |
| [2026-11-28 07:50](checks/2026-11.md#cz-e-sbirka-extra-20261128t075002z) | e-sbirka-extra | 0 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-11-28 07:30](checks/2026-11.md#cz-e-sbirka-20261128t073002z) | e-sbirka | 0 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-11-28 06:50](checks/2026-11.md#cz-e-sbirka-extra-20261128t065002z) | e-sbirka-extra | 0 | 0 | 0 | 0 | 0 (0) | the source did not answer | — |
| [2026-11-28 06:30](checks/2026-11.md#cz-e-sbirka-20261128t063002z) | e-sbirka | 6 | 0 | 0 | 0 | 0 (0) | the source had not refreshed its data yet | — |
| [2026-11-28 05:30](checks/2026-11.md#cz-e-sbirka-20261128t053002z) | e-sbirka | 6 | 0 | 0 | 0 | 0 (0) | the source had not refreshed its data yet | — |
| [2026-11-27 06:50](checks/2026-11.md#cz-e-sbirka-extra-20261127t065002z) | e-sbirka-extra | 6 | 1 | 0 | 0 | 1 (0) | changes published | [1](https://github.com/lexifina/czechia-law/compare/26355b7a2ed1...60fc48d32aab) |
| [2026-11-27 05:30](checks/2026-11.md#cz-e-sbirka-20261127t053002z) | e-sbirka | 12 | 2 | 1 | 0 | 11 (0) | changes published `flip-flop` | [3](https://github.com/lexifina/czechia-law/compare/75374e8b89b3...87cf75b5f829) |
| [2026-11-26 06:50](checks/2026-11.md#cz-e-sbirka-extra-20261126t065002z) | e-sbirka-extra | 6 | 4 | 0 | 0 | 1 (0) | changes published | [4](https://github.com/lexifina/czechia-law/compare/86dcbde1bbcc...03f3437e6386) |
| [2026-11-26 05:30](checks/2026-11.md#cz-e-sbirka-20261126t053002z) | e-sbirka | 12 | 1 | 1 | 0 | 11 (0) | changes published | [13](https://github.com/lexifina/czechia-law/compare/874127703dc5...18b45a76748e) |
| [2026-11-25 12:20](checks/2026-11.md#cz-sppsu-20261125t122002z) | sppsu | 22 | 0 | 0 | 0 | 0 (0) | the check failed | — |
| [2026-11-25 11:20](checks/2026-11.md#cz-sppsu-20261125t112002z) | sppsu | 23 | 0 | 0 | 0 | 0 (0) | the check failed | — |
| [2026-11-25 10:20](checks/2026-11.md#cz-sppsu-20261125t102002z) | sppsu | 36 | 0 | 0 | 0 | 0 (0) | the check failed | — |
| [2026-11-25 09:20](checks/2026-11.md#cz-sppsu-20261125t092001z) | sppsu | 58 | 0 | 0 | 0 | 0 (0) | the check failed | — |
| [2026-11-25 08:20](checks/2026-11.md#cz-sppsu-20261125t082002z) | sppsu | 26 | 0 | 0 | 0 | 0 (0) | the check failed | — |
| [2026-11-25 07:20](checks/2026-11.md#cz-sppsu-20261125t072001z) | sppsu | 27 | 0 | 0 | 0 | 0 (0) | the check failed | — |
| [2026-11-25 06:50](checks/2026-11.md#cz-e-sbirka-extra-20261125t065001z) | e-sbirka-extra | 6 | 0 | 1 | 0 | 1 (0) | changes published | [1](https://github.com/lexifina/czechia-law/compare/3617e1d20de1...341655338e07) |
| [2026-11-25 05:30](checks/2026-11.md#cz-e-sbirka-20261125t053001z) | e-sbirka | 12 | 1 | 1 | 0 | 11 (0) | changes published | [3](https://github.com/lexifina/czechia-law/compare/99c093c55f52...6bcf4277c22f) |
| [2026-11-24 15:20](checks/2026-11.md#cz-sppsu-20261124t152007z) | sppsu | 23 | 0 | 0 | 0 | 0 (0) | the check failed | — |
| [2026-11-24 14:20](checks/2026-11.md#cz-sppsu-20261124t142004z) | sppsu | 33 | 0 | 0 | 0 | 0 (0) | the check failed | — |
| [2026-11-24 13:20](checks/2026-11.md#cz-sppsu-20261124t132003z) | sppsu | 29 | 0 | 0 | 0 | 0 (0) | the check failed | — |
| [2026-11-24 12:20](checks/2026-11.md#cz-sppsu-20261124t122004z) | sppsu | 26 | 0 | 0 | 0 | 0 (0) | the check failed | — |
| [2026-11-24 11:20](checks/2026-11.md#cz-sppsu-20261124t112002z) | sppsu | 26 | 0 | 0 | 0 | 0 (0) | the check failed | — |
| [2026-11-24 10:20](checks/2026-11.md#cz-sppsu-20261124t102003z) | sppsu | 22 | 0 | 0 | 0 | 0 (0) | the check failed | — |
| [2026-11-24 09:20](checks/2026-11.md#cz-sppsu-20261124t092002z) | sppsu | 34 | 0 | 0 | 0 | 0 (0) | the check failed | — |
| [2026-11-24 08:20](checks/2026-11.md#cz-sppsu-20261124t082002z) | sppsu | 23 | 0 | 0 | 0 | 0 (0) | the check failed | — |
| [2026-11-24 07:20](checks/2026-11.md#cz-sppsu-20261124t072002z) | sppsu | 39 | 0 | 0 | 0 | 0 (0) | the check failed | — |
| [2026-11-24 06:50](checks/2026-11.md#cz-e-sbirka-extra-20261124t065001z) | e-sbirka-extra | 6 | 0 | 0 | 0 | 1 (0) | no change | — |
| [2026-11-24 05:30](checks/2026-11.md#cz-e-sbirka-20261124t053001z) | e-sbirka | 12 | 0 | 1 | 0 | 10 (0) | changes published | [1](https://github.com/lexifina/czechia-law/compare/0d4cdb16805c...47009f20be95) |
| [2026-11-23 15:20](checks/2026-11.md#cz-sppsu-20261123t152003z) | sppsu | 18 | 0 | 0 | 0 | 0 (0) | the check failed | — |
| [2026-11-23 14:20](checks/2026-11.md#cz-sppsu-20261123t142003z) | sppsu | 24 | 0 | 0 | 0 | 0 (0) | the check failed | — |
| [2026-11-23 13:20](checks/2026-11.md#cz-sppsu-20261123t132003z) | sppsu | 25 | 0 | 0 | 0 | 0 (0) | the check failed | — |
| [2026-11-23 12:20](checks/2026-11.md#cz-sppsu-20261123t122003z) | sppsu | 34 | 0 | 0 | 0 | 0 (0) | the check failed | — |
| [2026-11-23 11:20](checks/2026-11.md#cz-sppsu-20261123t112003z) | sppsu | 19 | 0 | 0 | 0 | 0 (0) | the check failed | — |
| [2026-11-23 10:20](checks/2026-11.md#cz-sppsu-20261123t102018z) | sppsu | 18 | 0 | 0 | 0 | 0 (0) | the check failed | — |
| [2026-11-23 09:50](checks/2026-11.md#cz-sppsu-20261123t095026z) | sppsu | 29 | 0 | 0 | 0 | 0 (0) | the check failed | — |
| [2026-11-23 08:20](checks/2026-11.md#cz-sppsu-20261123t082002z) | sppsu | 27 | 0 | 0 | 0 | 0 (0) | the check failed | — |
| [2026-11-23 07:20](checks/2026-11.md#cz-sppsu-20261123t072002z) | sppsu | 22 | 0 | 0 | 0 | 0 (0) | the check failed | — |
| [2026-11-23 07:00](checks/2026-11.md#cz-legislative-process-20261123t070000z) | legislative-process | 40 | 0 | 0 | 0 | 0 (0) | no change | — |
| [2026-11-23 06:50](checks/2026-11.md#cz-e-sbirka-extra-20261123t065001z) | e-sbirka-extra | 6 | 0 | 0 | 0 | 1 (0) | no change | — |
| [2026-11-23 05:30](checks/2026-11.md#cz-e-sbirka-20261123t053001z) | e-sbirka | 12 | 0 | 0 | 0 | 11 (0) | no change | — |
| [2026-11-22 19:50](checks/2026-11.md#cz-sppsu-20261122t195010z) | sppsu | 19 | 2 | 0 | 0 | 0 (0) | changes published | [2](https://github.com/lexifina/czechia-law/compare/40a9a83079c8...2e1979749470) |
| [2026-11-22 19:30](checks/2026-11.md#cz-sppsu-20261122t193032z) | sppsu | 167 | 2430 | 107 | 10 | 24664 (24188) | changes published, flagged `unexplained-gap` `mass-change` | [2569](https://github.com/lexifina/czechia-law/compare/f0c4e82f3221...3082f98884a3) |
| [2026-11-22 19:22](checks/2026-11.md#cz-legislative-process-20261122t192211z) | legislative-process | 75 | 5 | 8 | 0 | 0 (0) | changes published | [10](https://github.com/lexifina/czechia-law/compare/a6e6a0fde696...88f80d3e2512) |
| [2026-11-22 19:11](checks/2026-11.md#cz-e-sbirka-extra-20261122t191152z) | e-sbirka-extra | 6 | 1 | 7301 | 0 | 1 (0) | changes published, flagged `mass-change` | [7302](https://github.com/lexifina/czechia-law/compare/ea10ea6fb741...1a0481c885e3) |
| [2026-11-22 18:12](checks/2026-11.md#cz-e-sbirka-20261122t181234z) | e-sbirka | 6 | 0 | 0 | 0 | 11 (0) | no change | — |
| [2026-11-22 08:30](checks/2026-11.md#cz-e-sbirka-20261122t083006z) | e-sbirka | 6† | 0 | 3 | 0 | — | changes published `flip-flop` | [3](https://github.com/lexifina/czechia-law/compare/1143aee17299...523a83a18b6d) |
| [2026-11-21 08:30](checks/2026-11.md#cz-e-sbirka-20261121t083003z) | e-sbirka | 5† | 0 | 2533 | 0 | — | changes published, flagged `mass-change` `flip-flop` | [7202](https://github.com/lexifina/czechia-law/compare/88a0ce927dde...1143aee17299) |
| [2026-11-20 08:30](checks/2026-11.md#cz-e-sbirka-20261120t083003z) | e-sbirka | 6† | 0 | 0 | 0 | — | no change | — |
| [2026-11-19 08:30](checks/2026-11.md#cz-e-sbirka-20261119t083002z) | e-sbirka | 6† | 0 | 0 | 0 | — | no change | — |
| [2026-11-18 08:30](checks/2026-11.md#cz-e-sbirka-20261118t083002z) | e-sbirka | 6† | 0 | 3 | 0 | — | changes published `flip-flop` | [19](https://github.com/lexifina/czechia-law/compare/b22ffa38cfd9...88a0ce927dde) |
| [2026-11-17 08:30](checks/2026-11.md#cz-e-sbirka-20261117t083003z) | e-sbirka | 6† | 0 | 0 | 0 | — | no change | — |
| [2026-11-16 08:30](checks/2026-11.md#cz-e-sbirka-20261116t083003z) | e-sbirka | 6† | 0 | 1 | 0 | — | changes published `flip-flop` | [18](https://github.com/lexifina/czechia-law/compare/bdab4ddf45fb...109e39f00a11) |
| [2026-11-15 08:30](checks/2026-11.md#cz-e-sbirka-20261115t083003z) | e-sbirka | 5† | 0 | 0 | 0 | — | the source did not answer | — |
| [2026-11-14 13:02](checks/2026-11.md#cz-e-sbirka-20261114t130255z) | e-sbirka | 6† | 0 | 1 | 0 | — | changes published | [18](https://github.com/lexifina/czechia-law/compare/da664d61daae...3ad0b8914b91) |
| [2026-11-13 18:10](checks/2026-11.md#cz-e-sbirka-20261113t181010z) | e-sbirka | 0† | 0 | 0 | 0 | — | the source had not refreshed its data yet | — |

† Backfilled on 2026-11-22 from the run's log: its HEAD requests and census were not recorded, so only the downloads are listed.

## Check it yourself

```
python tools/checktrail.py                      # the latest check of every source
python tools/checktrail.py --day 2026-11-21     # every check of a day
python tools/checktrail.py --act sb/2026/220    # when an act was seen and published
git log --grep='^Kind: check' --format='%ci %s'  # the checks in the history
```

Only the text promulgated in the Collection of Laws and International Treaties (e-Sbírka, Ministry of the Interior of the Czech Republic) is legally binding; e-Sbírka's consolidated versions are informative.
