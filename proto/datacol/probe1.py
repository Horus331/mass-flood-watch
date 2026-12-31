"""One look at each candidate's own terms / robots / shape. Prints only; no records kept."""
import sys, os, re, json; sys.path.insert(0, os.path.dirname(__file__)); import web, requests
H = {'User-Agent': web.UA}
def show(u, n=2500, pat=None, **k):
    r = web.get(u, **k)
    if isinstance(r, str): print('\n##', u, '->', r); return None
    t = r.text if 'html' not in r.headers.get('content-type', '') else web.text(r.text)
    if pat:
        t = ' ... '.join(t[max(0, m.start() - 300):m.end() + 500] for m in list(re.finditer(pat, t, re.I))[:4]) or t[:600]
    print('\n##', u, r.status_code, r.headers.get('content-type'), len(r.content), '\n', t[:n]); return r
for h in ['www.fema.gov', 'zenodo.org', 'eeaonline.eea.state.ma.us', 'www.mass.gov', 'api-v3.mbta.com', 'performancedata.mbta.com', 'www.cocorahs.org', 'data.cocorahs.org', 'therta.com', 'www.mwrta.com', 'www.mrta.us', 'www.dudleyma.gov', 'seeclickfix.com', 'dev.seeclickfix.com', 'mping.ou.edu', 'events.massdot.evbg.net', 'mesonet.agron.iastate.edu', 'apps.impact.dot.state.ma.us', 'icejam.sec.usace.army.mil', 'www.mass511.com', 'mhd.public.ms2soft.com', 'api.gdeltproject.org', 'massdot-swzm.com']:
    p, st, t = web.robots(h, 'http' if 'evbg' in h else 'https'); print('\n== robots', h, st, '\n', t[:900] if '<html' not in t[:300].lower() else '(html)')
show('https://www.fema.gov/about/openfema/terms-conditions', 6000)
show('https://www.fema.gov/about/reports-and-data/openfema/terms-conditions', 6000)
show('https://www.fema.gov/api/open/v3/NfipClaims?$top=2&$filter=state%20eq%20%27MA%27', 5000)
show('https://www.fema.gov/openfema-data-page/nfip-claims-v3', 5000)
show('https://www.fema.gov/api/open/v1/IndividualAssistanceMultipleLossFloodProperties?$top=2&$filter=state%20eq%20%27MA%27', 3000)
show('https://api.mbta.com/alerts?page[limit]=2', 1500); show('https://api-v3.mbta.com/alerts?page[limit]=2', 2500)
show('https://performancedata.mbta.com/', 4000)
show('https://www.cocorahs.org/content.aspx?page=datausagepolicy', 5000)
show('https://data.cocorahs.org/', 2000)
show('https://dev.seeclickfix.com/', 4000, 'licen|reuse|storage')
show('https://seeclickfix.com/terms_of_use', 6000, 'robot|scrap|automat|copy|store')
show('https://mping.ou.edu/static/mping/access.html', 4000)
show('https://www.westminster-ma.gov/police-department/pages/police-log', 5000)
show('https://www.holdenma.gov/node/15091', 4000)
show('https://www.dudleyma.gov/Archive.aspx?ADID=93', 1500)
show('https://mesonet.agron.iastate.edu/disclaimer.php', 3000)
show('https://apps.impact.dot.state.ma.us/cdp/home', 2000)
show('https://icejam.sec.usace.army.mil/', 2000)
show('https://eeaonline.eea.state.ma.us/portal/dep/cso-data-portal/', 1500)
show('https://therta.com/developers/', 3000); show('https://www.mwrta.com/', 800, 'developer|gtfs|terms'); show('https://www.mrta.us/', 800, 'developer|gtfs|terms')
show('https://mhd.public.ms2soft.com/tcds/tsearch.asp?loc=mhd', 2000, 'terms|disclaim|copyright')
show('https://zenodo.org/api/records/18647054', 4000)
show('https://www.mass.gov/terms-of-use', 6000); show('https://www.mass.gov/massgov-terms-of-use-policy', 6000)
