"""OpenFEMA: flood-insurance claims (NfipClaims v3; the v2 address the project used returns 404) and Individual Assistance registrations, District 3 counties.
Kept: date, town, block group / ZIP, 0.1 degree point, cause, water depth, damage. A claim is a flooded BUILDING, not a flooded road."""
import os, json, csv, gzip, time, requests
UA = {'User-Agent': 'flood-research-bot/1.0 (academic flood research)'}; OUT = 'docs/proto/datacol/fema'; os.makedirs(OUT, exist_ok=True)
def pull(ver, ent, flt, sel=None, cap=60000):
    rows, skip = [], 0
    while skip < cap:
        p = {'$filter': flt, '$top': 10000, '$skip': skip}
        if sel: p['$select'] = ','.join(sel)
        for k in range(4):
            r = requests.get(f'https://www.fema.gov/api/open/{ver}/{ent}', params=p, headers=UA, timeout=170)
            if r.status_code < 500 and r.status_code != 429: break
            time.sleep(15)
        if not r.ok: print(ent, r.status_code, r.text[:400]); return rows
        a = r.json()[ent]; rows += a; skip += len(a)
        if len(a) < 10000: break
        time.sleep(2)
    return rows
import sys
C = ['dateOfLoss', 'nfipCommunityName', 'nfipRatedCommunityNumber', 'countyCode', 'censusGeoid', 'reportedZipCode', 'latitude', 'longitude', 'causeOfDamage', 'waterDepth', 'floodWaterDuration', 'exteriorWaterDepth', 'interiorWaterDepth', 'floodEvent', 'eventDesignationNumber', 'buildingDamageAmount', 'ratedFloodZone', 'floodZoneCurrent', 'floodCharacteristicsIndicator']
def save(name, rows):
    if not rows: print(name, 'none'); return
    with gzip.open(f'{OUT}/{name}.csv.gz', 'wt', newline='') as f:
        w = csv.DictWriter(f, list(rows[0])); w.writeheader(); w.writerows(rows)
    print(name, len(rows))
R = []
for c in ('25027', '25017', '25021'): R += pull('v3', 'NfipClaims', f"countyCode eq '{c}'", C)
save('nfip_claims_v3_3counties', R)
import collections; print(collections.Counter(r['dateOfLoss'][:10] for r in R).most_common(25))
r = requests.get('https://www.fema.gov/api/open/v2/IndividualsAndHouseholdsProgramValidRegistrations', params={'$filter': "damagedStateAbbreviation eq 'MA'", '$top': 1}, headers=UA, timeout=100); print(r.status_code, r.text[:3500])
# Individual Assistance: counts per block group and disaster only (never a household row)
if r.ok:
    S = ['disasterNumber', 'declarationDate', 'incidentTypeCode', 'damagedCity', 'damagedZipCode', 'censusGeoid', 'censusYear', 'fips', 'floodDamage', 'waterLevel', 'floodDamageAmount']
    k0 = r.json()['IndividualsAndHouseholdsProgramValidRegistrations'][0]; S = [s for s in S if s in k0]; print('fields', list(k0)); A = {}
    for c in ('25027', '25017', '25021'):
        for x in pull('v2', 'IndividualsAndHouseholdsProgramValidRegistrations', f"fips eq '{c}'", S, cap=400000):
            k = tuple(x.get(s) for s in ('disasterNumber', 'declarationDate', 'incidentTypeCode', 'fips', 'damagedCity', 'damagedZipCode', 'censusGeoid', 'censusYear')); a = A.setdefault(k, [0, 0, 0]); a[0] += 1; a[1] += str(x.get('floodDamage')).lower() in ('true', '1'); a[2] += (float(x.get('waterLevel') or 0) > 0)
    save('ia_by_blockgroup', [dict(zip(('disaster', 'declared', 'type', 'county', 'city', 'zip', 'geoid', 'geoid_year'), k), registrations=v[0], flood_damage=v[1], water_level_gt0=v[2]) for k, v in A.items()])
    t = {}
    for k, v in A.items(): u = t.setdefault((k[0], k[1][:10], k[2]), [0, 0, 0]); u[0] += v[0]; u[1] += v[1]; u[2] += v[2]
    [print(a, b) for a, b in sorted(t.items())]
