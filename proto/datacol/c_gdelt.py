"""GDELT news index (free for any use with a citation): does a District 3 flood query answer, and what does it return?"""
import requests, time, json
UA = {'User-Agent': 'flood-research-bot/1.0 (academic flood research)'}
Q = ['flooded road Worcester Massachusetts', '(flooding OR flooded) (Leominster OR Fitchburg OR Worcester OR Framingham) Massachusetts', 'near10:"flooded road" Massachusetts']
def g(**p):
    for k in range(8):
        r = requests.get('https://api.gdeltproject.org/api/v2/doc/doc', params=dict(format='json', **p), headers=UA, timeout=60)
        if r.status_code == 200: return r
        time.sleep(12 + 8 * k)
    return r
for q in Q:
    for kw in (dict(timespan='14d'), dict(startdatetime='20230911000000', enddatetime='20230914000000')):
        r = g(query=q, mode='artlist', maxrecords=75, **kw); print('\n##', q, kw, r.status_code, len(r.content))
        try:
            for a in r.json().get('articles', [])[:25]: print(a['seendate'], a['domain'], a['title'][:140])
        except Exception as e: print(r.text[:300])
        time.sleep(7)
