"""Airport rain by the hour in one call (the quick half of c_when_inputs.py asos), and the two nearest dam rain gauges year by year, saved as they come."""
import sys, io, csv, gzip, time
sys.path[:0] = ['proto/datacol']
from web import get
I = 'https://mesonet.agron.iastate.edu/cgi-bin/request'; t = time.time()
r = get(f'{I}/asos.py?station=ORH&data=p01m&data=tmpc&year1=2014&month1=1&day1=1&year2=2027&month2=1&day2=1&tz=Etc%2FUTC&format=onlycomma&latlon=no&missing=empty&trace=empty&report_type=3&report_type=4', timeout=900)
print(r if isinstance(r, str) else (r.status_code, len(r.text), r.text[:300]), time.time() - t)
q = [x[1:4] for x in csv.reader(io.StringIO(r.text)) if len(x) > 3][1:]; f = gzip.open('docs/proto/datacol/when/orh_hourly.csv.gz', 'wt', newline=''); c = csv.writer(f); c.writerow(['utc', 'mm', 'tempC']); c.writerows(q); f.close(); print(len(q), q[:1], q[-1:])
for k, u in (('minute', f'{I}/asos1min.py?station=ORH&vars=precip&sts=2024-07-01T00:00Z&ets=2024-07-03T00:00Z&sample=1min&what=download&delim=comma&tz=UTC'), ('dam', f'{I}/hads.py?stations=HVDM3&network=MA_DCP&sts=2024-07-01T00:00Z&ets=2024-08-01T00:00Z&delim=comma&what=txt')):
    t = time.time(); r = get(u, timeout=300); print(k, r if isinstance(r, str) else (r.status_code, len(r.text), r.text[:300]), round(time.time() - t, 1))
