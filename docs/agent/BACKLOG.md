# Backlog

## The queue (one ranked list; at most 3 in progress; set 20 Dec 2026, Mo agreed on a call)

Work the top of the list. An item moves into "in progress" only when one of the three finishes or is blocked. Missing data stays on
the list so it is never forgotten. Updated by the thread at least daily, with AUTOPILOT_LOG.md.

In progress (3):
1. 24 Dec forward test: run it as pre-registered (shadow runs ahead of other Turing work from 22 Dec 12Z), then score.
2. Is the model short of water? Evidence so far: small streams barely rise at gauges (DEPTH1, inflow ruled out there; that inflow test is to rerun with EDGE1, it put water at river exits in 7 storms); HWM2010's
   1.2 m low bias came from runs with no river inflow, so it is not yet evidence (inflow arm, PREREG_HWM2010 amendment 1). Next:
   the HWM2010 inflow arm (running), VOL1 (rain volume vs routing), HAND v2. Only then re-tune soak-in with the other settings (CAL1).
   SGC2 step 0 (21 Dec): channel drawing is not the main cause (check 2 failed: Otter, Quinebaug and Quinsigamond stay dry with a
   full-width channel), so SGC2 stops (docs/proto/depth/SGC2_STEP0.md). The Sep 2023 case study (below) is the test bed for VOL1.
3. Design-storm road list (10- and 100-year): drop trails and unnamed non-roads; hold Ash Street Clinton until the
   Wachusett dike check (DEM_CREST1) says whether its water is a reservoir leak in the 20 m terrain.

Note (21 Dec): the DCIA "no" (docs/proto/urban/DCIA.md) and the ROADMAP section 4 line on loss variants were tested with the 2 mm/h
soak-in still on every cell and only on flash storms, so they are retested inside VOL1 (docs/proto/vol/PREREG_VOL1.md), not cited as settled.
B0 (INFIL 0 alone, 1 Nov) gave 22.4 % on the held-out storms and is not retested.
21 Dec ~14:15Z (corrected 14:55Z): SITEDIST1 (step 1 beds; check beds pending): pooled reading "threshold or ranking", decided by
sep2023; by storm it is mixed. In sep2023, 14 of 53 missed sites have 0.10 m+ on their own road (lose on rank), 18 more touch a wet road
at a junction, 46 are within 100 m. On the dry beds arm C brings water within about
60 m of 9 of 14 missed sites (ev20231218) and 2-3 of 3 (ev20230702). 96 of 108 sites have HAND 0 (stream-mask flaw), so HAND says
nothing at report sites until HAND v2 (stays at the top of winter plan A). RANK1 (depth vs hours at 0.10 m+, or rise over the road's
own pre-storm level; tuning storms only; one held-out test vs 32 %) is queued after VOL1 step 2, not beside it (3-item cap). The sep2023
3 % cut sits at 0.205 m; its ranked misses at 0.12-0.18 m.
21 Dec ~13:00Z: MISS1 decided (short of water, 65 vs 204). VOL1 step 1: only arm C (Ia 0.05, no 2 mm/h) passes (B, D 32 of 86 on
sep2023 vs 33 needed); gauges improve on 3 of 4 gauged beds (mean miss 0.62 -> 0.40 m). Step 2 (A and C on 58 open runs) on Turing.
CAL1 Amendment 1: loss family follows VOL1 (CN scale 0.85-1.00 tuned if C is adopted); tuning on corrected windows only.
Done 21 Dec (later): MISS1 provisional verdict "model short of water" (Amendment 2; 18 reruns pending, decision 23 Dec). VOL1 step 0:
median 3 % of rain left for the solver in dry storms (curve number then 2 mm/h); next: pre-register VOL1 (test beds sep2023, ev20170712,
ev20221222, ev20230702, ev20231218; budget closure vs MRMS within 10 %; does dropping the double loss move the wet threshold from about
70 mm to 50 mm or less, sep2023 hits held at 33 of 86 or better), tune on open storms, judge once on the 23 held-out storms vs 32 %.
Done 21 Dec: CASE1, the Sep 2023 Leominster case study Mo asked for (docs/proto/case/SEP2023_LEOMINSTER.md and .png): 33 of 86
sites caught at 3 %; of the 53 misses, 14 had water on the road but ranked 153-247 (cut 136), 3 had water beside the road, 17 sit on a
small stream or culvert, 1 by a larger stream, 18 have no mapped stream nearby (street drainage, upper bound). Follow-ups, on item 2:
MRMS rain hour by hour at each missed site; a wet-start rerun of this storm. Mo's end goal (20 Dec): a finished product he could sell;
weigh priorities toward that.
Done 20 Dec: District shadow runs start dry (SPINUP_D3, live); DRAIN1 not adopted (drain_eval.md); scorer gap traced (LIT1_GEOM.md);
ladder breaks explained (LADDER1.md).

Winter plan after the three above (20 Dec, from Mo's call; thread notes on order in brackets):
A. Fix the model being short of water: rain input, roughness, small-channel shape and inflow, and the HAND stream-mask flaw (HAND
   also feeds the static score and the learned model, so it goes first).
B. Tune the settings together (CAL1, docs/proto/calib/PREREG_CAL1.md: Ax on the open storms, soak-in + roughness + red-line cut-off),
   judged once by the 3 % rate on the 23 held-out storms. Runs start after the Thursday items; pairs with A.
C. Learned ranking from the physics outputs plus the static H x V x C features. [Tried before and not adopted: closure_ml LOSO,
   LEARNED_v2, EXPANDED and HYBRID_v3 (11 Nov). The static score is near chance outside District 3 (9.6 % vs 8.6 % in Districts 4-6),
   so part of its 31.6 % here may be where reports come from. Retry only after A and B, with Districts 4-6 as the second test.]
D. Then the smaller parts one at a time: drain-off, culvert undersizing ratio, road low spots, Worcester catch-basins (data).
E. HEC-RAS 2D at the 10-20 worst culverts and bridges, as a check on LISFLOOD-FP there and to answer the advisors' "why LISFLOOD-FP
   and not HEC-RAS" question. First a feasibility check: HEC-RAS 6.x ships Linux compute engines for 2D unsteady runs, but the model
   geometry is built in the Windows program; verify that a geometry can be built and run on Turing without Windows before planning more.
F. SWMM for storm pipes once pipe data arrives (blocked on data; same as the pipes line below).
Aim (Mo agreed 20 Dec): a 3 % rate of 32 % or more on held-out storms counts as a real gain (30 % could be noise), with an interval
that excludes 0, confirmed once at the end on the 38 locked storms.

Waiting, in order:
- DEM_CREST1: not reproduced (benchmark path, small box). DEM_CREST2 (forecast_d3 path, 21 Dec 12Z cycle, no rain; arms start water,
  dams, channel burn) pre-registered and queued 21 Dec ~18:00Z; behind VOL1 step 2 in priority.
- Artifact candidates (21 Dec, DEM_CREST2): Nashua valley pool spill with DAMS=1 (Pepperell 762, Groton 777, Ayer 24495); MLK Jr
  Boulevard, Worcester (45260, 45256) closes when channel burn enforcement is off.
- Forecast: the 12Z cycle runs 48 h, so 23 Dec 13Z-20Z show as missing HRRR hours; check the site does not read missing hours as zero
  rain if 24 Dec coverage starts from a 12Z cycle.
- OUTLOOK_REFRESH1 (ops; 21 Dec, ahead of FEED_RESIL1 2-3): outlook refreshes on skipped slots (newer NBM long-range run or 3 h old). Live 21 Dec ~23:59Z; checks 1-4 in docs/proto/forecast/OUTLOOK_REFRESH1.md, 48 h watch to 24 Dec 00Z.
- GND_RESIL1 (ops; 22 Dec): frost fetch retries and carries the last good reading up to 48 h. All checks pass (02:52Z slot reads thawed, fresh). Done.
- SETTINGS_PARITY1 (22 Dec): research runs still use start water on lake cells; plans now print it; held-out baseline restated with the live setting before any judgement vs 32 % (docs/proto/calib/SETTINGS_PARITY1.md). DESIGN3 (design_v3, 78 tasks) reruns the design-storm list after the VOL1 re-run.
- MRMS_SRC1 (22 Dec, blocker for every storm before Oct 2020): IEM's MRMS archive is gone; the dynamical.org copy (same products, matches AWS to 0.01 mm) is staged per plan by mrms_stage.yml onto the mrms-cache branch and read by w9. Stage the held-out and CAL1 plans before they run; other run scripts (not run_inlets) still need the fetch step.
- Added 22 Dec: (a) gauge skill thresholds: confirm Moriasi et al. (2015) and quote its exact NSE / PBIAS thresholds before any scorer uses them. (b) Validation with limited data: newspaper reports and town / DPW meeting minutes as a dated label tier below MassDOT / LSR, tier rules as SeeClickFix; nothing scored before a PREREG. (c) Impassable-road rubric: write down where the 30 cm closure depth comes from and compare with published depth-disruption curves (verified quotes only); no change to the live cut-off without a test.
- Repo privacy (22 Dec): 12 older files under docs/ and proto/ still name advisors; scrub the names (keep the technical content) in one pass.
- EDGE1 (22 Dec): box-edge entry search fixed (entry / through / exit from NLDI downstream). Rerun the 13 Dec inflow test and check the HWM2010 inflow inputs with it, after the 24 Dec shadow runs (docs/proto/inflow/PREREG_EDGE1.md).
- VOL1 done 22 Dec (VOL1_STEP2.md): no pick. C +0.55 pts on 58 open storms [-2.4, +3.4], gauge guard fails (one lake-outlet gauge); C makes boxes wet at 38 mm vs 71 mm but adds 161 flagged roads for 1.2 report sites. Next per the pre-registration: HAND v2 / routing ahead of CAL1.
- HAND2 (22 Dec, next after the 24 Dec shadow runs; ahead of CAL1): pre-registered in docs/proto/hand/PREREG_HAND2.md (D8 HAND, flowline-only streams, checks a-c).
- Gate in wet spells (22 Dec, from the advisor-notes read): after the 24 Dec score, report how many 2026 cycles the 40 mm / 25 mm gate fired on vs how many had a located report; fits the skill-thresholds item.
- DESIGN3 (22 Dec): check (a) fails: Ash Street, Clinton stays at the red line in design storms even with no lake start water (1.23 m at 2-yr); the list stays held. Next: where Ash Street's water comes from in the 2-yr run (reservoir surface vs own catchment) (docs/proto/design/DESIGN3_RESULT.md).
- HOLLOW1 done (22 Dec 15:33Z): 216 segments (0.41 %) in closed hollows deeper than 4 m with no crossing; 9.7 % have a written record, so they get a "closed hollow, unverified" flag in the design list, not an outlet rule (docs/proto/hollow/HOLLOW1_RESULT.md). Next: add the flag when the DESIGN3 list is written, after the 24 Dec score.
- HOLLOW2 done (22 Dec): deep hollows are not a miss cause (2 of 322 misses within 100 m, both Shrewsbury Street, Worcester); nothing queued (docs/proto/hollow/HOLLOW2_RESULT.md). At the 24 Dec issue cycle: list hollow roads in the rain footprint as a scoring note.
- ISSUE_LATENCY1 (Faster forecast, 22 Dec): the issue member's map comes ~2 h 10 min after the request (72 min between its solve and its post); find whether it is Slurm wait or w9 post work, fix before 23 Dec 18Z if checks pass (docs/proto/forecast/ISSUE_LATENCY1.md).
- Data scouting done 22 Dec (leads only). Lead: USGS hydraulic-model releases for 30 Massachusetts stream-crossing sites (+ Deerfield, Westfield, Housatonic): find District 3 sites, use as a check of crossing capacity (not an input; NAACC sizes made the 3 % rate worse). Ruled out: data.gov conveyance / drainage layers are Connecticut DOT's.
- Culverts check (lead, 22 Dec): USGS surveyed HEC-RAS models at 6 District 3 crossings (docs/proto/culverts/USGS_XING30.md): compare surveyed opening and 10 % AEP level with the model's notch and depth when culvert work resumes.
- ISSUE_LATENCY1 checks (b)/(c) on 23 Dec 06Z or 12Z: log m0 request-to-map time beside 22 Dec 12Z (2 h 10 min).
- MRMS_FALLBACK1 live (22 Dec): NCEP realtime MRMS behind AWS in the live feeds; check (a) passed. Left: (b)/(d) next live runs; (c) 24-25 Dec archived hourly QPE complete after 25 Dec. The other 9 scripts that read the bucket (forecast, mrms_stage, rain_timeline, ...) still have one source; add only if (c) shows a gap.
- Gauge skill words (Moriasi): 2007 Table 4 read from a secondary copy (monthly streamflow), check against the DOI; 2015 table (Trans. ASABE 58:1763) still to quote (try the PMC table via Actions). Monthly watershed criteria, not storm stage: no rating words in DEPTH1 until quoted; any scorer names paper and time step.
- HAND2 built 23 Dec (checks pass; docs/proto/hand/HAND2_RESULT.md): report sites sit at the 48th percentile of road HAND v2, so expect little gain. After the 24 Dec score: static H x V x C and SITEDIST1 rerun with v2 on open storms, then decide whether it goes to RANK1 at all.
- SITEDEP1 (after the 24 Dec score, no Turing; companion to the HAND2 rerun; pre-register first): street-drainage terrain measure = local sink depth (filled minus raw ground, 1 m where available else 20 m, reuse the sag cache and the ash_probe / hollow1 sink code) and upslope area per segment. (a) percentile of the 117 report sites vs District roads for depth, area, depth x area; (b) static 3 % list from depth x area, alone and added to H x V x C, on the open storms, with red-line rate and % roads flagged; (c) expectation: worth more only if the site median is at or below the 30th percentile and (b) reaches 32 %; else park.
- RESTORE_SITE1 (ops rule, from the 23 Dec restore): after any restore of forecast outputs, rebuild the site-only outputs (outlook.json) on current main code in the same session, so a restore never rolls back a site fix (23 Dec: the 09:47Z restore put back a pre-OUTLOOK_RAN1 outlook). Use forecast.yml outlook_only on the live prefix, never a forecast rerun.
- RANK1 (after the 24 Dec score; prereg 26-27 Dec; the next and only fix before the 7 Jan decision): rank road segments by model water together with the static H×V×C score and low-ground measures (HAND v2, SITEDEP1 sink depth x area); tune weights on the open storms only; one held-out test 5-7 Jan vs 32 %. Fallback on a miss: static H×V×C as the base, model as add-on. Candidate to consider (autopilot 25 Dec, from LIT_RANK1 EGU26-9728, summary only, no held-out evidence there): "local runoff" per segment = max 1 h and 3 h runoff excess from the model's own loss step (sim/colab/w9_lisflood.py cn_dcia_excess) summed over upslope cells within 250 m and 1 km, as ranks; new proto/rank/local_runoff.py; build check first: summed runoff equals the solver rain input within 1 % on one open storm; enters only if it beats the equal rank average of model and static on the open storms (leave one storm out); then the single held-out 3 % test. OPEN_RANK_CHECK first. 25 Dec: docs/proto/rank/RANK1_TABLE.md (open storms, 53 of 58): equal average 14.0 % vs model 10.4 %, static 9.5 %, traffic 14.0 %; +3.6 pts over model, interval includes 0; placebo 95th pct 22.0 hits vs real 28.0, so the model ranks add information to static. Local runoff stays a candidate only. 25 Dec 05Z controls: static+traffic (no model) 13.0 %, equal3 beats it +0.5 to +10.4; once-counted model+hazard+traffic 13.0 %, vs model -2.4 to +7.7 (no gain shown at 3 %): equal3's lead leans on traffic counted twice. Prereg: equal3 primary, once-counted secondary, static+traffic and traffic alone required controls. Prereg additions (25 Dec 06Z): (g) pass odds stated before the held-out run: a 23-storm resample of the open storms gives SD 4.5 pts for equal3 minus model (thread check), so a ranking with no true gain passes 40/123 about 10 % of the time, a true +5.7 about 50 %, a true +8.1 about 70 %; wording fixed: 34-39 hits = "not shown", not "no gain"; 40+ passes Mo's line, reported with its interval and the Districts 4-6 result. (h) reporting effect: score every arm within traffic tenths (each tenth its own 3 % budget) beside the normal rate, open storms only, descriptive; if equal3's lead over the model disappears there, call it better at predicting reports, not water. Lead to read in full: Qin, Jia and Farzan, latent street-flood model separating flooding from reporting (CaGIS 2026; summary only, check against the PDF); see docs/proto/latent/reporting_bias_towns.json.
  RANK1 prereg must also hold (23 Dec, from the autopilot's open-storm check, to be reproduced first): (0) OPEN_RANK_CHECK: DONE 25 Dec (docs/proto/rank/OPEN_RANK_CHECK.md: 219 sites, 24.8 hits reproduced in all 58 storms); the autopilot's exploratory table (model 11.3 %, static 10.5 %, equal rank average 15.1 %, traffic alone 43.9 % on 41 official sites) is a lead until reproduced. (a) primary candidate = equal rank average of model and static, no fitted weights; a fitted version only if it beats it in leave-one-storm-out on the open storms; (b) official and crowd sites reported apart, and the tuning set named; (c) beside the 3 % rate, traffic (AADT) alone on the same sites and the same-traffic percentile; if RANK1 does not beat traffic alone, call it a better predictor of reported closures, not better flood physics; (d) Districts 4-6 (81 storms) as a second test; (e) pass line stays 32 % = 40/123, with its interval; one miss does not prove no gain; (f) the 23 held-out storms have seen close relatives (LIT1 test C 30.9 %, HYBRID_v3 not adopted): say so, 5-7 Jan is not a first look.
- LIT_RANK1 (before the RANK1 prereg, 26-27 Dec): read the abstracts of EGUsphere preprints egusphere-2026-6041 and egusphere-2026-4082 (leads from a road-flood depth/duration ranking search, not yet read); note in RANK1's prereg only if they bear on depth vs hours over 0.10 m. Quote exactly if used. 23 Dec: 6041 = Peregrina Gonzalez, van Ginkel, van Marle, Koks, resolution and road flood exposure (abstract read from a stored copy by the autopilot; check the quote against the PDF); suggests a descriptive RANK1 side check, 20 m vs the existing 5 m test on Leominster Sep 2023 (86 report sites in the 3 % budget at each, red-line rate and % roads beside). 4082: not found. Lead (autopilot, page summary only, to read in full): EGU26-9728 (Karimi et al., SMHI), XGBoost on Swedish road-closure records 2000-2023 with hydrological-model outputs, terrain and land use; surface runoff the strongest predictor, then local runoff and groundwater storage; its 0.977 is accuracy on rare events, not comparable with our 3 % rate. Use: local surface runoff per segment as one RANK1 candidate, chosen on open storms only. egusphere-2026-3884: terrain-only screening, no road ranking, not useful.
- ENS_COVER1 (after the 24 Dec score; prereg first; changes alert counts, not the 3 % ranking, so no headline gain expected): replace the fixed 2-of-8 rule by a rule on covering members only (members whose window holds >= 80 % of the issue cycle's District rain). Files: proto/forecast_kofn.py (member_inits, ensemble), docs/proto/forecast/ENSEMBLE.md. Replay on the cycles with archived kofn.csv (5 Nov - 14 Dec) and the ENSEMBLE.md hindcast storms; compare at equal roads flagged: report sites caught, red-line rate, % roads flagged. Pass: no fewer sites caught at equal or lower % flagged. Evidence: 24 Dec PREREG check D3. Evidence 24 Dec (autopilot, to reproduce): the shadow likely count went 299 -> 611 from 00Z to 06Z; in 591 of 611 the hourly 02-05Z members add nothing (they flag 2-20 roads each, vs 650 for the 06Z member), so "2 of 8" is in effect "2 of 4". Candidate arm to pre-register after the score: likely = at least half of the covering members, beside at least 3 of 4; same replay, compared at equal roads flagged; not tuned on this storm. Also record per member the District rain over the same valid hours (24 Dec: 12Z 79.9 vs 13Z 51.4 mm one hour apart), not only window coverage. Check to write first: on the archived 5 Nov-14 Dec kofn cycles, does member spread in District rain over the same valid hours go with a higher red-line false-alarm rate at equal roads flagged (24 Dec case: 12Z-15Z members 52-81 mm over the same hours)? Not tuned on this storm; no 3 % gain expected. Pre-register (autopilot 24 Dec idea): on the archived 5 Nov-14 Dec cycles, does a newest-cycle break of 30 % or more below the older 48 h members' mean (same remaining valid hours) go with MRMS nearer the newest cycle? At least 8 storm cycles, else descriptive only; any display or weight change needs the same or more report sites caught at equal roads flagged, red-line rate and % flagged beside.
- KOFN_CAP1 (after the 24 Dec score): proto/forecast.py keeps only 200 k-of-n segments in the status file (23 Dec 18Z shadow: 697 flagged, 200 kept). Remove the cap or add a 'truncated' flag with the full count; first check what on the site reads k_of_n.segments.
- DECK1 (after the 24 Dec score; prereg first; choose on the open storms only, judged with RANK1): deck-only segments (761 of 45,099 in District 3; 3,263 of 148,504 in the 26 parity catalogue folders) get P(close) from their approaches but no depth series, so they never pass the rise rule or enter the 3 % list, while the map can paint them red. Either give them the d series of their approach points or leave them out of map, count and ranking alike. Files: proto/prototype.py (~line 869, bridge_approaches), proto/forecast.py run_summary, proto/forecast_kofn.py closures. Checks: selftests pass; the other segments keep identical p, d and class on one saved cycle; map P >= 0.5 with a rise equals the count. Autopilot's read: 13 of 261 matched labels touch one, none rests only on one, so little headline effect expected. Also for the HAND v2 static rerun: say how no-point segments are filled (now a silent hand_m 20, stream_dist 5000, area 0).
- SHADOW_PARTIAL_LABEL (after the storm; display only): while a shadow cycle has fewer than all members in, its headline reads e.g. '293 likely, 390 possible' with the member count only in the 'kind' text; add '(3 of 8 members so far)' to the headline (forecast_d3.slurm write_status / forecast.py status). Not changed during the storm.
- MAP_RACE1 (24 Dec: forecast_d3.slurm writes map_pending but no viewer reads it; while true, label the shadow map with the cycle in meta.json, check the label equals meta.json on a pending and a finished commit) (after the storm; publish code only): the 24 Dec 00Z shadow final commit (05:16Z, 8 of 8) changed only forecast_d3_status.json; roads.json/meta.json stayed the 3-member map. Probable cause (autopilot's inference, not yet seen in a Turing log): forecast_d3.slurm releases .mfw_repo_git.lock (flock -u 8) during the ~10 min map build in the shared clone, and queue_runner's half-hourly git reset --hard can land inside it. Confirm from \$QDIR local-changes-*.patch / runner.log. Fix: hold the lock through the final commit (check the frames push), and before the final commit compare meta.json kofn.finished and cycle with \$P/kofn.json; rebuild once or publish with map_pending. Checks: selftest catches a reset between pack and commit; each shadow commit's roads.json kn max and meta finished equal the status finished_members; map time within 2 min of before; no queue tick lost or it is logged as repository busy.
- FREEZE_TRIGGER1 (after the storm): for the next forward test, have forecast.yml run the freeze extras itself after its archive commit (or keep freeze24's workflow_run trigger, added 24 Dec 07:5xZ). The */20 cron never fired on 24 Dec and the bot's push fires no workflow. Check: a list (a) snapshot exists within 10 min of every public publish, with no cron involved.
- SWITCH_D3 (Mo 25 Dec: one area for the whole district; due before the 28 Dec storm if checks pass): make the whole-District 3 Turing run the public forecast, boxes as fallback. Checks fixed in docs/proto/forecast/SWITCH_D3_PREREG.md. Needs PARTIAL_HEAD1 and MAP_RACE1 first; FC_ALLBOXES1 ships anyway if the switch is not ready.
- FC_ALLBOXES1 (Mo's yes 24 Dec 09:22Z, timing 09:23Z: do after the 24 Dec storm, live before the 28 Dec storm): forecast map opens with the flagged roads of ALL boxes drawn together (today viewer-next.js sets base to the one box with most likely closures; others only via tap or ?box=). Label District 3 towns outside every box as "not computed in this forecast" (e.g. Leominster, ~90 mm/24 h in 00Z) and partly covered towns (e.g. Holden) as partly covered, from each cycle's box corners. Display only; model, outputs and 24 Dec test files unchanged. Check iPhone size and desktop on the current cycle; report with a live screenshot. Addition: when a town with likely roads in the previous cycle leaves the boxes, say "not computed in this cycle; the previous forecast had N likely roads", so the headline count does not read as a fall in risk. Check on 24 Dec 00Z -> 06Z: Worcester shows 11, Spencer 10. Second check case: 24 Dec 12Z -> 18Z, Worcester reads "not computed in this cycle; the previous forecast had 72 likely roads".
- WHY_CLOCK1 (with FC_ALLBOXES1, after the 24 Dec storm, before 28 Dec): the road popup's "Why" line says "30 cm reached N h into the storm", counted from the run start (12 h spin-up before the cycle), which reads wrong; the Closed row already gives the clock time. Fix in proto/prototype.py reason(): drop the phrase when the run has a spin-up, or print the clock time. Checks: selftest on a spin-up run and a hindcast; popup shows one closure time equal to iv[0][0]; no p, k or depth value changes in roads.json.
- REPEAT1 (diagnostic for the RANK1 prereg, open storms only, no Turing, no live change): autopilot 24 Dec reads that the top-3% list is largely the same roads every storm (median pair overlap 0.60 of the 3% lists over 267 open-storm pairs; "repeat" segments 2.4% of roads take 58% of slots and hit at 2.1 vs 4.5 per 1,000 slots). Step 1: proto/rank/repeat1.py with score_v2 site matching; reproduction checks fixed in advance: control 24.8 hits on 219 sites, median overlap 0.60 +/- 0.05, repeat slot share 0.58 +/- 0.05; any fail -> record and drop. Step 2: why they repeat (sag depth, catchment, culvert or bridge within 60 m, start-up water, DEM hollow with no outlet; join SITEDEP1, HOLLOW1, DECK1); check segments 8975 (Oxford) and 50340 (Rte 117 Lancaster) first. Step 3: "usual rank in other storms" (leave-one-storm-out) as one RANK1 candidate input. None of the five quick drop variants is shown to work (all within noise), so none is picked from that table. Step 2 addition (autopilot 24 Dec): the 200 segments in the 14 Dec list and all four 24 Dec model lists are the first "always listed" set; tabulate hollow / sag / culvert within 60 m / start-up water for them. Fixed check: call the core an artifact group only if its open-storm hit rate is at most half that of the other listed segments with a storm-bootstrap interval excluding equal; otherwise keep it. Note the list also follows rain (town slot change vs 24 h max rain change, Spearman 0.71 over 63 towns, autopilot read; to reproduce).
- PARTIAL_HEAD1 (with FC_ALLBOXES1, before 28 Dec): shadow status headline reads "0 likely, N possible" while under 2 of 8 members are in; likely cannot exceed 0 yet. Below 2 finished members write "1 of 8 runs finished, count not ready". Checks: selftest at 1, 2 and 8 members; 8-member text unchanged; no count or class in roads.json changes.
- BOX_PLACE1 (after the score; pairs with FC_ALLBOXES1 and ENS_COVER1; coverage, not ranking, so no headline gain is claimed): on 24 Dec the public map lost Worcester, Spencer and Leicester between 00Z and 06Z because the boxes moved to the southern strip, not because risk fell (autopilot: 48 of 55 dropped likely segments were outside the 06Z boxes; share of the shadow's likely inside the public boxes 49 % at 00Z, 24 % at 06Z). Cause: proto/forecast.py picks boxes greedily on rain exceedance only, and with near-even rain small differences decide. Lead: score boxes by rain exceedance x count of vulnerable segments (try the fixed STATIC_TOP3 list first: 55 % of 06Z shadow likely, vs 53-56 % from previous shadow cycles), fall back to the present rule when the list is missing, boxes only over towns that pass the gate. Checks fixed now: replay on every archived gate-fire cycle and the open storms, never tuned on the 23 held-out storms; report sites inside boxes not fewer than the live rule in total and more in at least half of storms where the rules differ; same box and job count; Sept 2023 Leominster keeps its rain core in a box; 3 % rate, red-line rate and % roads flagged beside it. Also: live boxes overlap (union 1,300-1,445 of 1,600 km2 on 18Z-12Z, so 10-19 % of compute is spent twice); add an arm with the same score and a no-overlap constraint. Third cycle of evidence (24 Dec 18Z, autopilot): public boxes hold 36.7 % of the District shadow likely; four boxes placed greedily on STATIC_TOP3 alone hold 56.4 % with Worcester inside; hindsight ceiling 70.2 %. Raise beside FC_ALLBOXES1 in the after-storm queue. Add a carry-over arm (a box with likely roads in the previous cycle stays unless its towns fall below the gate); extra checks: towns leaving and returning within one storm (24 Dec replay: Worcester must not flip), same 4-box job count, Sept 2023 Leominster rain core still covered. Target here is the shadow model, not observed floods; the open-storm checks decide.
- D10_RUN (after the 24 Dec rule-3 storm end): queue one whole-District 20 m solve on MRMS hourly QPE (1 member, same settings and scorer) behind the frozen storm outputs; Op note 44.
- SENTINEL_MASK1 (after the 24 Dec storm, before 28 Dec; do before RADAR_SPIKE1): proto/sentinel.py src_radar takes np.nanmax over the whole MRMS box (live_feeds.mrms_box), so a cell outside District 3 (24 Dec 18:45Z: 31.3 mm near 41.985,-71.355 while the District max was 12.3) holds the level at ACTIVE. Change: maximum over the live_feeds.town_index union mask, store location and town; keep the box maximum as a field that does not set the level. Checks fixed now: (a) replay 24 Dec 18:24, 18:28, 18:44Z -> District max about 16.6, 17.8, 12.3, radar level WATCH; (b) replay 17:29Z -> still about 25.7 in Franklin (mask alone does not fix the spike); (c) 11 Sep 2023 Leominster hours: level unchanged; (d) NWS Flood Warning still gives ACTIVE; (e) selftest passes. Alerting only, no effect on the 3 % score. RADAR_SPIKE1 note: the 24 Dec neighbour test passed narrowly (15.0 vs limit 15.6), so check a margin.
- RADAR_SPIKE1 (after the 24 Dec storm; live sentinel and live_feeds): one bad RadarOnly cell (Franklin, 24 Dec 16:30-18Z, 25-29 mm/h among 8-13 mm neighbours; live rain.json had max_1h 25.3 > max_3h 22.3) set the sentinel ACTIVE and the site's wettest-spot row. In proto/sentinel.py src_radar and proto/live_feeds.py rain (before levels and town maxima): ignore a cell for the maximum when it is >= 20 mm, over 2.5 x its 5x5 median, and no neighbour reaches half of it; keep max_1h_raw_mm with its location. Checks fixed now: (a) replay 24 Dec 17:16-17:42Z -> about 13-15 mm, WATCH; (b) replay 11 Sep 2023 Leominster hours and one other real >= 25 mm/h District 3 convective hour -> level unchanged; (c) both selftests pass; (d) Flood Warning alerts still give ACTIVE; also max_1h <= max_3h at the same cell. If (b) fails, do not adopt. Also trace whether FLASH's Franklin flag is the same cell.
- SPINUP_LONG1 (Soak-in; after the score, pre-register first): LF_SPINUP_H is a fixed 12 h and cn_dcia_excess uses P = cumsum(RAIN) from the run start, so in a storm longer than 12 h a later cycle forgets early rain (TR-55 by hand, CN 70: 20.5 mm earlier + 45 mm later gives 12.5 mm runoff with memory, 4.1 without; illustrative). Arms: carry earlier storm rain as starting cumulative P (cheap) vs spin-up back to storm onset (exact, slower, keeps ponded water); opt-in flag, default off. Checks fixed now: (1) spin-up 12 h or less from onset: output identical; (2) 25 Dec 06Z and 12Z shadow replays: mean excess within 5 % of a run started 24 Dec 07Z; (3) water balance closes as today; (4) solve time +30 % at most; (5) report sites caught, red-line rate and % roads flagged side by side; adopt only if no fewer sites are caught at equal roads flagged. First check whether the held-out replays start at rain onset (then the headline is not affected; no gain claimed).
- LAB_COLD1 (low priority, after the storm): the old 80 m water forecast on docs/lab.html (sim/water_sim.py, refresh.yml) rebuilt on HRRR 18Z showed 0 km2 water and 0 roads wet mid-storm, as it starts with soaked_mm 0 and no observed rain (12Z build: 39.6 km2, 156 roads; autopilot read). Seed it with MRMS since onset, or label it "starts dry, does not count rain already fallen". Not the 20 m public map.
- CULV_FIT1 (Culverts, display only; after the storm, before 28 Dec if cheap; no 3 % effect claimed): the top live culvert alarm u137299 State Rte 56 / Leicester St (one 0.914 m pipe, culvert_area A_km2 46.4, on_reach, 74.8 m from the flowline) and u61249 Turnpike Rd (0.29 m2 for 112.7 km2) look like wrong stream matches; both existing suspect rules miss them. Opening area per drainage area over 936 matched District culverts: p10 0.23 m2/km2, median 0.90 (autopilot read). Plan: in proto/live_feeds.py add barrel_too_small = total opening area (n_barrels) / A_km2 < 0.05 for on_reach and side_stream, moving the row to suspect with a reason, never deleting it. Checks fixed now: (1) exactly u61249, u137299, u129729 (I-90, 0.031) flagged, or explain each difference; (2) u55252 Sheehan Rd (0.072) and the other current exceed rows stay; (3) selftest with one flagged and one kept case; (4) crossings_all.json, culvert_area.json, flood model and frozen files unchanged; (5) look at the three on lidar or imagery before go-live; if the pipe is really on the main stream, drop the rule. Data lead: USGS Massachusetts Stream Crossing Project web map service ver. 2.0 (July 2026, doi 10.5066/P9BL9CW4; Fact Sheet 2026-3065) has watershed polygons per NAACC crossing; check whether crossings_all.json uses it, and whether its licence allows use, to test the area match independently. Look-list addition: u122392 Mendon Rd / Mumford River and neighbour u118519 Central Tpke (24 Dec: near-zero reach flow, 3.2 km2 at 60 m snap); see whether the 0.05 rule catches u122392 without tuning it.
- EARLY_RISE1 (Calibration/Soak-in diagnostic, after the storm, from the D10 solve; PREREG Op note 52 fixes the reading): early-storm runoff depth at Blackstone at Millbury and N Nashua near Leominster, observed vs modelled. Adopts nothing and does not displace RANK1; any later change is judged on the 3 % rate (32 % or more = gain) beside red-line rate and % roads flagged.
- ALERT_TOWNS1 (ops, after the storm): proto/sentinel.py src_alerts keeps towns[:12] of each alert, so status.json drops later towns (24 Dec warning: Worcester, Shrewsbury not in the stored list). Find whether the site shows that list as complete; keep all towns or add n_towns and "and N more". Checks: replay of the 24 Dec 22:32Z warning lists every District 3 town in the source alert; state, since and reasons unchanged; selftest passes. Also edge overlap: on 24 Dec a Flood Warning to 25 Dec 14Z for Hartford CT and Franklin/Hampden/Hampshire MA was listed for Brookfield and Sturbridge, which can hold the sentinel ACTIVE after the real District warning ends. Checks: town overlap share and the product's county codes; replay both 24 Dec warnings (22:32Z stays District 3, 23:59Z labelled edge or neighbour); no real Worcester County warning lost in archived alerts. Main check case (25 Dec): the 02:06Z Flash Flood Warning (Bristol/Plymouth MA and RI; 0.18 % of Douglas) must read edge or neighbour, and the 02:18Z Worcester County Flood Warning must stay District 3; use product county codes and overlap share.
- NWPS_CAT1 (display, after the storm): gauges.json gives forecast_category "minor" for N Nashua at Fitchburg with a 6.0 ft peak (minor 6.5) and for Nashua at E Pepperell with 7.5 ft (minor 8.0) (autopilot 25 Dec). proto/usgs_api.py takes the category from the status record while the peak is filled separately. Find why they disagree and whether the site shows both. Check: category agrees with peak and thresholds at every forecast gauge, or the difference is explained.
- WEBGL_MSG1 (site, after the storm, with FC_ALLBOXES1): with WebGL off, the map says "The storm data did not load. Reload the page" on every run and closure counts stay blank, though the data parse (autopilot; viewer-next.js start-up catch near line 2072). Fix: test WebGL first, say so plainly, still fill the panel numbers. Checks: WebGL off -> message names WebGL and counts show; WebGL on -> nothing changes. Also: the panel's "Ground before the next storm: Dry, 3.1 mm in 5 days" mid-storm should read as before this storm.
- RAIN_PASS2 (live feeds, after the storm; display and monitoring only, no 3 % claim): proto/live_feeds.py shows MultiSensor Pass1 as the gauge-corrected rain, but on 24-25 Dec Pass2 read about 30 % more (median cell ratio 1.34). Add storm-total and 24 h rows from Pass2 with its valid time; label Pass1 "early estimate"; keep the fast fields the sentinel uses. Checks fixed now: (1) replay 24 Dec 08Z-25 Dec 05Z gives the Pass2 District mean within 1 % of a direct sum; (2) a missing Pass2 hour is listed as missing, never zero; (3) selftest; (4) sentinel levels unchanged on the replay; (5) Pass1/Pass2 ratio tabulated on the open storms on AWS (cold-season steady rain vs general). If the gap holds in steady rain, record that the RadarOnly trigger may run late in winter storms; do not tune on this storm. Also fix: live_feeds.mrms_latest fails with a tz-aware now (naive/aware compare in mrms_recent_aws).
- EVENTS_FEED1: DONE 25 Dec 07:56Z (parser fix in proto/events_logger.py; one row per event; raw XML kept on size change; selftest). Follow-up: check storm_archive.py labels built from the old one-row-per-poll log (Oct-Dec) and mark them as possibly mixed fields.
- POST_FAIL1 (Turing, after the storm): 25 Dec 00Z District run member m1 (24 Dec 18Z) post step ended ok false 5 min after start, before post_w9. Read its log on Turing (site_readout), find the cause; rerun post only on a cycle that no newer map has replaced.
- NOWCAST_SPEED cases: 25 Dec 04:20Z 142.7 km/h and 05:16Z 140.0 km/h (06:12Z 87.3) pass the 90 km/h flag already in the backlog; add as replay cases.
- BASIN_AREA1 (after the storm): add an area-agreement column (polygon vs USGS drainage area) to docs/proto/prospective/dec2026_24/EDGE_GAUGES.csv; fix the bad polygons (Priest Brook 2.5x, French at Webster 0.70x, Clinton 1.15x, Merrimack at Nashua 1.15x); re-derive edge_starved.
- FINE1M_FLAGGED (after the 7 Jan decision; Mo asked 25 Dec when we go below 20 m; takes no Turing time before RANK1 and SWITCH_D3): 1 m runs only around segments the forecast flags (not the whole district: about 7 billion cells at 1 m). Evidence so far: RESULT_P1, 20 to 10 m kept the same closure decision on 94.6-100 % of segments in the four test boxes (L1 94.6 %, L2 100 %, W1 98.7 %, M1 100 %); 1 to 0.5 m fell to 84.6-95.3 %. Pre-register first: on the open storms, flagged-area 1 m vs 20 m at equal roads flagged, report sites caught, red-line rate and % roads flagged; goes live only if it improves the result; no live date.
- FEED_RESIL1 (ops, not a model feature; 21 Dec): (1) done 21 Dec: proto/live_feeds.py http_get retries a 404 whose body says NoSuchBucket
  (the 16:02Z AWS bucket outage) instead of reading it as a missing file. (2) NWM fallback to the Google mirror (national-water-model)
  when AWS fails, like ECMWF. (3) Sentinel: radar failed + alerts empty must not lower the state ("radar blind"; hold or WATCH if the
  HRRR gate is on). Checks: unit tests for (2)-(3); no forecast number changes on a replay of a 12Z cycle.
- DEC28 forward test: written 21 Dec (dec2026_28/PREREG.md); run if the gate fires for 28-29 Dec.
- GND1: site ground line from NWM soil in the dormant season (display only), before 23 Dec 12Z if possible.
6. Scorer gap on one aug2026 site: traced (docs/proto/lit/LIT1_GEOM.md: same geometry, different match lists); name one match
   rule and point set for every label and restate the baseline once.
7. SeeClickFix "flood" tag leaks non-drainage categories (53 of 137): tag by category, relabel archive by id.
8. Site ground line: use NWM soil wetness in the dormant season, not only 5-day rain.
9. Culvert undersizing ratio (NAACC opening vs required at 25-yr) as a ranking factor.
10. Road low spots from 1 m lidar (fill-spill), prep job on Turing.
11. Rain shapes and lengths (Huff quartiles; front vs back loaded).
12. Rain-weighted static score (after the HAND fix).
13. Curbs at 1 m (after the fine-grid start-up water fix).
- Ash Street Clinton: deep water with little rain. Corrected 21 Dec: it IS start water: channel start water on the Wachusett Reservoir
  cells plus a little HRRR rain (DEM_CREST2_RESULT.md). DEM_CREST3 (no start water on lake cells) is the fix under test.
14. Outlook: show "of which snow" from NBM (the flood model already drops snow, LF_PHASE).
15. A stall alarm: flag when no thread commit has landed in 24 h, so a stop is noticed.

Blocked on data (needs someone outside; Mo's call to contact):
- Storm pipes (sizes, inverts, outfalls) for District 3 towns: status in the Doc "PhD data requests: what's asked and what's missing".
- Worcester catch-basin work orders over several years (only Aug-Sep 2021 in hand, PRR W099082).
- MassDOT MOVIT and Woodwell's Leominster GIS (asks drafted in the literature Doc, Part 2; nothing sent).


Items the autopilot and the thread can pick up. Claim one in CLAIMS.md before starting.

## Watch every run
- **Nowcast method:** flag any `pysteps_error` in docs/site/data nowcast.json (failing since 14 Dec; fix after the storm is scored).
- **Archive health:** read docs/proto/live/archive_health.json. Flag it in the hand-off when `yesterday_complete` is false, when
  `error` is set, or when `made` is more than 30 h old (the job did not run). Plan and checks: docs/proto/live/ARCHIVE_HEALTH.md.

## Model
- Frozen-ground backtest: done 12 Dec, not adopted (docs/proto/coldseason/RESULT.md). Frozen arm stays opt-in; needs 3 frozen storms
  with radar rain (2015 onward) and gauges to be judged.
- River inflow at the box edge: done 13 Dec, not adopted (docs/proto/inflow/RESULT.md); to rerun with EDGE1 (exits got water in 7 storms), after the 24 Dec shadow runs.
- Model gaps, order set 13 Dec (Mo: "you decide what's priority"), all District 3, each with a held-out test written first:
  1. Culverts sized to the surveyed barrel (LF_BREACH_SIZED): docs/proto/culverts/PREREG_SIZED.md, runs cv1_* queued 13 Dec. Thread.
  2. Calibration across several storms (Mo asked 13 Dec why only Sept 2023): leave-one-storm-out or k-fold over the development storms,
     with a final test set kept untouched. RESULT_XV2 already shows the sep2023 fit leans on misplaced culverts. Pre-registered:
     docs/proto/recal/PREREG_LOSO1.md (13 Dec, 25 storms). DONE 15 Dec, not adopted (RESULT_LOSO1.md): 22/98 vs 23/98; 24 of 25
     folds pick the same setting; runoff settings are not what limits the model.
  3. Starting ground wetness from NASA SMAP L4 (docs/proto/obs/smap, fetched, unused) in place of fixed AMC II. Autopilot 13 Dec 19:44Z
     (read-only, held-out 23): the wetter-ground run's extra sites do not follow measured wetness (AUC 0.50; sep2022, the driest storm,
     still gained a site), so SMAP stays data only for now. If tried, it is a LOSO2 arm after LOSO1 reports, with CN refit per fold.
     Autopilot 14 Dec 03:45Z (read-only): the wetter-ground run's held-out gains (+7 sites) come mostly from flagging 51 % more segments
     (hits per flagged segment about the same); the gained sites are shallow, small-area near-misses, none at a culvert or sag. No
     wetness signal: SMAP stays data only, reopen only if LOSO1 shows a CN bias that tracks storm wetness. The site table is dropped.
     15 Dec: LOSO1 shows no such bias (one choice in 24 of 25 folds). SMAP stays data only; item closed.
  3b. Soak-in (Green-Ampt) GA1: DONE 15 Dec, not adopted (RESULT_GA1.md) but the best ranking so far: 3 % 29.6 % vs 23.5 %; fails on
     3.7x roads flagged and two single-site storms losing their site. GA2 pre-registered (PREREG_GA2.md): re-set the closure cut-off
     on the development storms only. Needs one Turing collect job writing per-segment p for the 25 GA runs. Thread.
  4. Storm pipes with outfall return and clogging, Fitchburg first (NETWORK_*.md); fix the SWMM mass balance under a new amendment first.
- Curbs at 1 m (Mo 13 Dec: "a small curb can hold water and block a road"), in the District 3 1 m boxes (L1, L2, W1, M1):
  (a) check whether the 1 m and 0.5 m lidar show the curb step: road cross-sections where MassDOT Road Inventory `Curb` >= 1
  (pulled: docs/proto/curbs/road_inventory_d3.json.gz; done 13 Dec, RESULT_LIDAR.md: the lidar shows no separate curb step, and ~70 % of
  road edges already hold a rise of 0.10 m or more) vs `Curb` = 0; (b) if not, raise road-edge cells by the curb height from Road Inventory and town
  planimetric layers, with a pre-registered box test; curbs keep water on the road, so test with and without the inlet sink.
  (c) First fix the fine-grid start-up water: finegrid/DIAG05.md shows 30 of 34 extra 0.5 m closures are water present before the rain
  or in cut channel/notch cells, the same kind of fault as the 13 Dec forecast fix.
  GPU: 1 m boxes already run on one A100 (19-60 min solver time); 0.5 m takes 4-8 h (RESULT_P1). No extra GitHub accounts for compute.
- Culvert drainage-area ratio: DONE as a report 13 Dec (docs/proto/live/RESULT_CULVERT_AREA.md, both checks pass). 129 of 502 live
  culverts are on side streams. Q_culvert = Q_reach x A / TOT went live in proto/live_feeds.py on 18 Dec (CHANGELOG).
- RDI recompute with split v2 on Turing.
- Weakness #2, crossings (thread plan 12 Dec): Leominster sep2023 lost 26 of 33 missed sites to crossing washouts. The stream-power damage
  layer (docs/proto/damage/DAMAGE.md) catches 11 of 35 vs 8 but is not adopted. Two blockers, both read-only research first:
  (a) a second storm with crossing-damage labels (FEMA Public Assistance category C sites with places, MassDOT or town DPW records;
  Vermont Jul 2023 is out of District 3 but has FEMA sites). Autopilot 13 Dec 22:44Z: the stored NOAA Storm Events and LSR files hold only
  two District 3 crossing-damage storms (Sept 2023 Leominster, already scored; Sept 2021 West Boylston, street unknown), so NOAA cannot
  supply (a); it waits on records already requested or on new storms. A same-storm spatial hold-out (MEMA sites outside the Leominster
  box) was proposed 13 Dec 17:44Z; it is not the second storm adoption needs. (b) a slope cap for big rivers (NHDPlus HR reach slope, or the structure
  span) chosen and written down before that storm is scored. Plan for (b) from the autopilot (14 Dec 01:44Z, in AUTOPILOT_LOG.md):
  S_eff = min(S_dem, max(S_reach, 0.0005)) with the NHDPlus v2 reach slope where the crossing snaps within 100 m; write it as
  docs/proto/damage/PREREG_SLOPECAP.md before computing; verdict only on the next labelled District 3 storm. Unclaimed.
- Local rain onset for the start state (autopilot 13 Dec): in a 45,000-segment District box a 1 mm District-mean onset can come hours
  after rain starts locally. Test an onset from the segment's own HRRR cell (or within 5 km) against the District mean on the Sept 2023
  District hindcast. Unclaimed.
- Recorded 14 Dec from autopilot hand-offs (all unclaimed; they wait behind culverts, soak-in, calibration and Turing):
  - Headline window: the live count "likely closed in the next 48 h" can include a closure that starts after the window (East Park
    Terrace, 00Z 14 Dec). Count only closures inside the window or name the end time. Text only; after the Dec 14-15 scoring.
    Second case 15 Dec: 00Z box forecast, Brimfield 554/555 first reach 30 cm at 00:45Z/00:49Z 17 Dec, after the window (00Z 17 Dec).
    Check fixed before the change: recounted on that cycle, possible 13 -> 11, and no 18Z or 12Z count changes.
  - Worcester sags with no reports (East Park Terrace and others closed in 3+ storms): read-only 311 evidence within 400 m and a
    "repeat suspect" list, fixed rules first; candidates for the pipe-network test set, not a model change. Worcester's pipe data
    request is Mo's to send.
    Extended 14 Dec (autopilot 21:45Z): **filling without draining.** In the 18Z Dec 14 forecast (m0), Ash Street Clinton (2 segments),
    East Park Terrace Worcester, an unnamed Oxford road and Shrewsbury Street Worcester are still rising at the last frame, hours
    after the rain ends; 5 of the run's 9 "possible" closures are these. Likely closed depressions with no outlet (DEM sink, or a
    missed culvert or pipe). Plan, checks fixed before running (read-only): (a) in m0 of 12Z and 18Z, list P >= 0.5 segments whose
    depth rose over the last 6 h while District rain was under 0.2 mm/h; (b) for each, sink depth and whether a NAACC culvert, a
    public pipe (data/drainage) or an NHD flowline lies within 100 m; (c) on the 23 held-out storms, count fillers in the top 3 % and
    their hit rate against the other top-3 % segments. Propose a Turing outlet test (closed-depression drain rate) only if fillers
    are >= 10 % of the top 3 % and hit at no more than half the rate of the rest. Scored on the 3 % rate (26.8 % with written
    records; 23.5 % published), red-line rate and roads flagged; under 5 points is noise unless fewer roads are flagged.
    15 Dec: steps (a) and (b) partly done by the autopilot (AUTOPILOT_LOG 15 Dec block). Raised above the other recorded items. Next
    read-only: step (b) on Ash St Clinton, Route 117 Lancaster and the Oxford road (sink depth; NAACC, pipe or NHD within 100 m; a
    buried brook under downtown Clinton?), then step (c) after the storm is scored. If (b) finds a sink with a missing outlet, propose a
    Clinton zone in known_artifacts.json (display wording only, after scoring). Watch list also: Cambridge St and MLK Jr Blvd, Worcester
    (>= 30 cm for 21-22 h in the 00Z 15 Dec box run, beside the Mill Brook conduit). Data candidate: a Clinton storm drain map; check the
    data-requests list before raising it with Mo.
  - Rail-embankment cascade (Hamilton St, Leominster, Sept 2023): share of missed sites with a rail culvert upstream within 1 km on
    the same flow path, against hits and matched random roads; record a candidate flag only, tested on a second storm.
  - Culvert inspection list: after the sized-culvert runs, clog the top 30 culverts one at a time (50 %, 100 %) on Sept 2023 and rank
    by extra road closed; shown only if the ranking holds on a second storm (Spearman >= 0.5). Turing, behind LOSO1.
  - Repeat-site baseline: closed 15 Dec, already answered in BENCHMARK_v3.md Test 1 (MassDOT repeat points 14.3 % at 3 % vs model 20.4 %
    and chance 6.6 %, not significant) and massdot_sites/RESULT.md.
  - Forward crossing-damage label ledger from the MassDOT events log (13 Dec 22:44Z plan). Actions only.
- Recorded 15 Dec from autopilot hand-offs:
  - **Measure context (priority, done 15 Dec read-only):** static H x V x C and chance rescored on the MEASURE.md site sets,
    docs/proto/scoring/STATIC_COMPARE.md. Shown beside the 3 % headline in MEASURE.md.
  - Red-line curve: report the red-line rule's hits and roads flagged at several cut-offs as one curve (LOSO1 shows 2/98 at 57 flagged to
    12/98 at 567 at about the same lift); a single fixed rule hides the trade-off. Recorded, not claimed.
  - Start-up filter when rain starts at issue time (00Z 15 Dec: onset = frame 0 lets start-up water through; mirror of the 13 Dec
    no-rain fix). Plan: a dry control member per District cycle (zero rain, 6 h), tagging segments that close in it; cheaper first step:
    onset floor = max(onset_frame, spin-up frames from the dry control). Files: proto/forecast.py, proto/forecast_kofn.py. Checks fixed
    before running: (1) the dry control closes Route 9 Framingham x2 and Salem End Rd and nothing outside the 6 named segments; (2) after
    the filter no likely closure in the 18Z or 00Z cycle starts before rain-driven rise; (3) held-out 3 % rate (baseline 26.8 %, 33/123)
    moves by at most 1 point, with red-line rate and roads flagged beside it. After the storm is scored. Unclaimed.
    **15 Dec, cause found:** proto/turing/forecast_d3.slurm never sets LF_SPINUP_H (forecast.yml sets 12 since 8 Nov), so District runs
    start cold. First fix, after scoring: add LF_SPINUP_H=12 there and rerun the 00Z 15 Dec District cycle as a shadow (8 members).
    Checks fixed before running: (1) at least 5 of the 6 named start-up segments fall from likely to possible or lower; (2) Ash Street
    Clinton x2 and East Park Terrace keep k-of-n within 1 (if they drop, report them as start-up water too, do not adopt); (3) the log
    shows MRMS fetched for the 12 spin-up hours (else it is a dry spin-up: report, do not adopt); (4) solve time per member +30 % at most.
    Revised check (1) for the dry-control version (15 Dec 19:45Z, before anything runs; the start-up set moves between cycles): per cycle,
    the dry control closes >= 90 % of the wet member's closures that end before rain-driven rise, and nothing the wet member does not
    also close early. Cheaper alternative: tag a segment as start-up when its onset frame matches within 1 frame in two cycles 6 h apart
    (proto/forecast_kofn.py; must tag 20776, 27813, 46437, 52428, 52497, 50340 on 00Z vs 06Z 15 Dec). Display: colour the map by the
    onset-filtered P, not raw P. Confirm Water Street Clinton 45406 (closed from 0.1 h for 30 h) is excluded by the onset rule.
  - Nowcast pysteps: pin `pysteps<2` in live_feeds.yml, nowcast_flood.yml, nowcast_hindcast.yml and forecast.yml (or do the dB step by
    hand in proto/live_feeds.py advect_pysteps). Check: next run's nowcast.json has no pysteps_error and method reads pysteps. After the
    storm is scored. Also under Watch every run: flag any pysteps_error in nowcast.json.
    15 Dec addition: phase correlation also gave 0.0 km/h (09:38Z) and 57-133 km/h earlier. When speed is 0 or over 90 km/h, fall back
    to the HRRR 700 hPa wind or the previous vector and flag it. Check: no 15 Dec archived nowcast has speed 0 after replay.
  - SeeClickFix feed: store the matched keyword on each record so street-flooding items can be told from road repairs; check: the feed's
    selftest passes and archived items keep their ids. Not a scored source.
  - Ash Street Clinton step (b), checks fixed 15 Dec 16:45Z: from 12Z member 0 on Turing, hollow depth (filled minus raw ground) at both
    segments, spill level, contributing area, and any NHD line, NAACC culvert or mapped pipe within 100 m. If the flat 1.33 m top is within
    5 cm of the spill level and no outlet lies within 100 m: a ground-model hollow with no outlet; after scoring propose a Clinton entry in
    known_artifacts.json (display wording only). Otherwise a watch site. Data candidate: Clinton's own drain map (MS4 report, ~81 %
    complete); check the data-requests list before raising it with Mo, and only after Ash Street is scored.
  - Inlets v2, depth-dependent removal (after the storm and after GA2; literature lead Annis et al. 2026, read the paper first): in
    sim/colab/lf_inlets.py add Q = k A sqrt(2 g h) per inlet cell (A = 0.4 m2, capped by the network limit) as LF_INLETS_MODE=depth, box W1
    at 1 m (CPU build). Fit k on development storms only (0.15 / 0.226 / 0.30). Write docs/proto/drains/PREREG_INLETS2.md first, checks:
    held-out W1 3 % rate no worse by more than 1 site; roads flagged falls; at least half of unreported closures that stay >= 30 cm for
    24 h after the rain are gone; sink probe ratio 1.00 with Leominster gauge error beside it.
  - Forecast history fallback (display only, after scoring): in proto/storm_archive.py cmd_history, when no storm holds the issued cycle,
    use the newest storm whose evidence end >= issued - 48 h and add the forced cycle as a row "forced, gate quiet, not archived". Checks:
    rebuilt history shows arc20261214 with all cycles plus 06Z/12Z; selftest passes; a quiet cycle with no open storm still writes an empty
    history; no archived storm.json, RESULT or PREREG changes. Separate question for after scoring: should forced cycles inside an open
    storm window be archived (changes what the prospective test counts).
  - Duplicate-cycle reruns (Faster forecast): the scheduled gate in forecast.yml re-ran the published 06Z cycle (13:03Z 3053 s, 15:06Z
    5426 s). Fix: on scheduled runs, stop with run=false when the resolved init equals forecast_status.json issued. Checks: replay of the
    14:40Z case starts no Turing job; with 12Z complete it runs; manual --init 06 still runs; backup crons still pick up 12Z.
  - Post-processing speed (Faster forecast, checks fixed 15 Dec 11:44Z): cache terrain-only sag work keyed by sha1 of z_raw and the road
    graph; closed-form flow area in critical_depth; load z_raw.npz once. Expected 442 s -> ~200 s per member. Checks: roads.json,
    stretches.json and the sag list identical on 06Z all 8 members (depths within 1 mm, no culvert status flips); self-tests pass; post
    time <= 60 % of 442 s; a mismatched hash rebuilds the cache. Speed change only, no rescore. Then, if needed, a faster priority flood.
  - Gauges: (a) stuck-gauge flag in proto/live_feeds.py (identical stage over >= 12 readings while basin rain > 0); must fire on Ware near
    Barre and East Branch Tully 14-15 Dec and on no real flat response in the committed storm files. (b) Regulated gauges (Westville,
    East Brimfield, West Hill tailwaters): no "% of reference" on the site for regulated gauges or where the reference storm is below the
    2-year flow; check selftest passes and the other gauges keep identical numbers. In the check 3 table: a separate "regulated" block,
    rises from the 14 Dec 22Z stage, outside the "closest band" count.

## 17 Dec items (from the scoring of the Dec 14-15 test)

- **Score the Dec 14-15 test, final:** RESULT_PRELIM.md is written. Still to do: LSR / Storm Events labels from archive_followup.yml
  (after ~17 Dec 22Z), the top3pct.csv collect job on the frozen 13 Dec 06Z District run (checks 6 and 13c), modelled gauge rises
  (check 3), per-member maxima (check 8). Then RESULT.md.
- **PREREG template lesson:** tie the report window to the radar rule (12 h after the last hour over 2 mm), not a fixed clock cap.
- **storm_archive.py merge:** MERGE_H = 12 folded the 16 Dec burst into arc20261214 while the radar replay window stays t0 + 48 h
  (ends 16 Dec 18Z). Either give a second burst its own entry or let the window follow the evidence end. Fix after the final score.
- **open1d failed runs:** indices 20, 25, 35, 40, 50, 62, 70 exited 1 after 2-4 min. Diag open1d_diag2 queued for their logs; rerun
  those indices and open1d_collect once the cause is known.
- **Turing runner stopped again:** STATUS.md unchanged since 16 Dec 16:51Z. The self-retry did not hold. After the restart, read the
  runner's own log for why it stopped.
