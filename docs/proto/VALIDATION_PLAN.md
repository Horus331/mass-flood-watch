# Validation plan: which storms set the model, which test it, and how much is enough (draft, 2 Dec 2026)

Status: **draft for Mo and the advisors** (Dec 1 action item 7). It collects what already exists and proposes the next two test cases and
a stopping rule. Nothing is run or changed by this file. Splits are those of `PROTOCOL_v3.md` §4; nothing here alters them.

## 1. What sets the model (calibration, in-sample)
| Storm | Used for | Note |
|---|---|---|
| Leominster 11 Sep 2023 (sep2023) | curve-number factor 0.88, closure settings, probability maps | the only tuning storm; every result on it is in-sample |
| Worcester Aug 2021 (aug2021) | second development storm (October decisions) | reported separately, never pooled with tests |

Damage lists from the calibration storm (Leominster DPW 54 points; Lunenburg DPW 39 points) are **in-sample for the flood model**.
Lunenburg is out of sample only for the Paper 2 washout index, which was frozen before the list arrived.

## 2. What tests it (existing, frozen before scoring)
| Tier | Set | Labels | Status |
|---|---|---|---|
| T1 held-out, same district | 23 District 3 storms 2018–2026 | NWS storm reports, NOAA Storm Events, MassDOT events | scored; skill is a large-storm skill |
| T2 transfer, other districts | 81 District 4–6 storms | same sources | scored, model frozen |
| T3 locked | aug2015, aug2018, aug2020, jul2018, oct2016 | same sources | **opened once**, only after the settings are frozen for submission |
| T4 forward | every forecast issued Nov 2026 – Oct 2027 | same + MassDOT events check | running; 4 storms so far, all false alarms |
| Gauges | USGS stream gauges in every storm box | river rise | reported per storm (bias negative on 22 of 24) |

## 3. Case studies with town records (site-level checks)
| Case | Storm | Status for the deployed model | Use |
|---|---|---|---|
| Leominster DPW | sep2023 | in-sample | shows the mechanism; not evidence of skill |
| **Marlborough City Engineer (7 sites)** | 8 Aug and **18 Aug 2023** (18 Aug confirmed 1 Dec as the worse event) | **held-out; scored once before any change: 0 of 7 caught on both storms** (rules frozen in `marlborough/PREREG.md`) | a valid held-out result for the deployed model (a miss, explained by the absence of storm drains and debris-clogged culverts). The sites have since been used in three drainage development checks, so they **cannot** test a drainage or blockage version of the model |
| Worcester 311 / DPW / closed streets (records request W099082-113026, due ~14 Dec) | aug2021 and **sep2021** | not yet received | sep2021 is a held-out storm: **the cleanest next test case**; aug2021 only as development |
| MEMA damage records | sep2023 (DR-4780) | due ~7 Dec | in-sample for the flood model; second inventory for Paper 2 |

## 4. Proposed next steps (each needs Mo's yes)
1. **Second test case = Worcester sep2021**, scored with the Marlborough site rules (30 m match, P ≥ 0.5, crest readout) frozen in a new
   pre-registration **before** the records are opened. Deployed model only. **Done 2 Dec:** `docs/proto/worcester/PREREG_SEP2021_SITES.md` (frozen before the records arrive).
2. **Any model change** (drainage, blockage, antecedent wetness) is tested on storms and sites not used in its development: the remaining
   held-out storms, Worcester sep2021, the forward test, and finally the locked storms.
3. Report Marlborough 0 of 7 in the slides as a held-out miss with its cause, next to the Leominster in-sample result, so the advisors see
   one storm where the model works and one where it does not.

## 5. How much is enough (working plan from 2 Dec, D4 Mo-delegated; goes to the advisors on Dec 15 for agreement)
Validation of a version is considered sufficient for the dissertation when, all fixed in advance:
- it beats the named baselines (static flood maps, traffic-weighted static score, random) on T1 **and** T2 with paired 95 % intervals
  excluding zero, or the result is reported as not significant;
- at least **two** independent town record sets on held-out storms have been scored (Marlborough is one; Worcester sep2021 would be the
  second);
- the forward test has covered at least **one** storm with a 1-year or rarer peak hour over District 3 (none so far), since the skill is
  a large-storm skill;
- the locked storms are scored once, after freezing, and reported whatever the result.

## 6. Caveats
- Report labels are incomplete: a site with no report is not a dry road.
- The 23 held-out storms' report sites were inspected in the 30 Nov miss diagnosis; any method built after that date carries that caveat.
