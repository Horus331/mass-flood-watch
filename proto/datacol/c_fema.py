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
