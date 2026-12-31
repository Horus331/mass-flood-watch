"""P5 d-ms4 (data only): EPA Region 1 MS4 annual reports (MA 2016 small MS4 general permit) for the 77 District 3 towns (73 until 29 Dec 2026).
Tries the two public EPA URL patterns per town and report year, keeps the PDF text (gzip) and the catch-basin / outfall lines.
No model use here: clogging enters only under P2 (SWMM_PLAN Amendment 2).

    python proto/ms4_fetch.py --out docs/proto/obs/ms4
"""
import argparse, gzip, io, json, os, re, time
from blank_contacts import blank      # e-mails and phone numbers are blanked before anything is saved here

# the 77 District 3 towns (proto/forecast.py d3_towns; Acton, Ayer, Medfield, Millbury added 29 Dec 2026, listed here so the fetch needs no model imports)
D3 = ['ACTON', 'ASHBURNHAM', 'ASHBY', 'ASHLAND', 'AUBURN', 'AYER', 'BELLINGHAM', 'BERLIN', 'BLACKSTONE', 'BOLTON', 'BOXBOROUGH', 'BOYLSTON', 'BROOKFIELD', 'CHARLTON', 'CLINTON', 'DOUGLAS', 'DUDLEY', 'DUNSTABLE', 'EAST BROOKFIELD', 'FITCHBURG', 'FRAMINGHAM', 'FRANKLIN', 'GARDNER', 'GRAFTON', 'GROTON', 'HARVARD', 'HOLDEN', 'HOLLISTON', 'HOPEDALE', 'HOPKINTON', 'HUBBARDSTON', 'HUDSON', 'LANCASTER', 'LEICESTER', 'LEOMINSTER', 'LITTLETON', 'LUNENBURG', 'MARLBOROUGH', 'MAYNARD', 'MEDFIELD', 'MEDWAY', 'MENDON', 'MILFORD', 'MILLBURY', 'MILLIS', 'MILLVILLE', 'NATICK', 'NORTH BROOKFIELD', 'NORTHBOROUGH', 'NORTHBRIDGE', 'OAKHAM', 'OXFORD', 'PAXTON', 'PEPPERELL', 'PRINCETON', 'RUTLAND', 'SHERBORN', 'SHIRLEY', 'SHREWSBURY', 'SOUTHBOROUGH', 'SOUTHBRIDGE', 'SPENCER', 'STERLING', 'STOW', 'STURBRIDGE', 'SUDBURY', 'SUTTON', 'TOWNSEND', 'UPTON', 'UXBRIDGE', 'WAYLAND', 'WEBSTER', 'WEST BOYLSTON', 'WESTBOROUGH', 'WESTFORD', 'WESTMINSTER', 'WORCESTER']
YEARS = range(2019, 2026)          # AR19 .. AR25 (permit year ends 30 June)


def urls(town, y):
    yy = str(y)[2:]
    t_title = '_'.join(w.capitalize() for w in town.split())
    t_up = town.replace(' ', '_')
    t_low = town.lower().replace(' ', '_')
    base = f'https://www3.epa.gov/region1/npdes/stormwater/ma/reports/{y}'
    out = [f'{base}/{t_title}_MA_AR{yy}.pdf', f'{base}/{t_up}_MA_AR{yy}.pdf', f'{base}/{t_title.replace("_", "")}_MA_AR{yy}.pdf',
           f'https://www.epa.gov/system/files/documents/2026-04/{t_low}_ma_ar{yy}.pdf',
           f'https://www.epa.gov/system/files/documents/2026-04/{t_low.replace("_", "-")}-ma-ar{yy}.pdf']
    return list(dict.fromkeys(out))


KEY = re.compile(r'catch\s*basin|outfall|street\s*sweep', re.I)


PAT = dict(cb_inspected=r'Number of catch basins inspected:\s*([\d,\.]+)', cb_cleaned=r'Number of catch basins cleaned:\s*([\d,\.]+)',
           cb_total=r'Total number of catch basins:\s*([\d,\.]+)', cb_removed=r'material removed from all catch basins:\s*([^\n]+)',
           outfalls_screened=r'Number of outfalls screened:\s*([\d,\.]+)', outfalls_pct_screened=r'Percent of (?:total )?outfalls screened(?: to date)?:\s*([\d,\.]+)')


def parse(txt):
    out = {}
    for k, rx in PAT.items():
        m = re.search(rx, txt, re.I)
        if m: out[k] = m.group(1).strip()
    return out


def main():
    import requests
    from pypdf import PdfReader
    ap = argparse.ArgumentParser(); ap.add_argument('--out', required=True); ap.add_argument('--towns', default='')
    a = ap.parse_args(); os.makedirs(os.path.join(a.out, 'text'), exist_ok=True)
    towns = list(D3)
    if a.towns: towns = [t for t in towns if t in a.towns.upper().split(',')]
    S = requests.Session(); index = []; status = {}; refused = []; n403 = 0; stop = False
    for town in towns:
        if stop: break
        for y in YEARS:
            if stop: break
            hit = None
            for u in urls(town, y):
                try:
                    r = S.get(u, timeout=90)
                except Exception as e:
                    status[repr(e)[:40]] = status.get(repr(e)[:40], 0) + 1; continue
                status[r.status_code] = status.get(r.status_code, 0) + 1
                if r.status_code == 403:   # refused: never retried or worked around; stop after 3 in a row
                    refused.append(u); n403 += 1
                    if n403 >= 3:
                        stop = True; break
                    continue
                n403 = 0
                if r.status_code == 200 and r.content[:4] == b'%PDF':
                    hit = (u, r.content); break
                time.sleep(2.0)   # polite pace
            if not hit:
                continue
            u, b = hit
            fields = {}
            try:
                R = PdfReader(io.BytesIO(b)); txt = blank('\n'.join((p.extract_text() or '') for p in R.pages))
                try:   # fillable EPA template: answers sit in form fields, not in the page text
                    fields = {k: blank(str(v.get('/V'))) for k, v in (R.get_fields() or {}).items() if v.get('/V') not in (None, '', '/Off')}
                except Exception as e:
                    print('form fields failed', town, y, repr(e)[:80])
            except Exception as e:
                txt = ''; print('pdf text failed', town, y, repr(e)[:80])
            fn = f'{town.replace(" ", "_")}_AR{str(y)[2:]}.txt.gz'
            with gzip.open(os.path.join(a.out, 'text', fn), 'wt') as f: f.write(txt)
            lines = [l.strip() for l in txt.splitlines() if KEY.search(l)][:80]
            vals = parse(txt)
            index.append(dict(town=town, report_year=y, url=u, bytes=len(b), text=f'text/{fn}', n_chars=len(txt), values_from_text=vals,
                              form_fields={k: v[:200] for k, v in fields.items() if KEY.search(k) or re.search(r'cb|basin|outfall|sweep', k, re.I)},
                              n_form_fields=len(fields), scanned=len(txt.strip()) < 200, key_lines=lines))
            print(town, y, len(b), len(txt), len(lines), flush=True)
    found = sorted({r['town'] for r in index})
    json.dump(dict(source='EPA Region 1 MS4 annual reports (public)', years=list(YEARS), n_towns=len(towns), n_reports=len(index),
                   towns_with_any=found, towns_without=[t for t in towns if t not in found], http_status={str(k): v for k, v in status.items()},
                   refused_403=refused, stopped_on_403=stop, reports=index),
              open(os.path.join(a.out, 'INDEX.json'), 'w'), indent=1)
    print('reports', len(index), 'towns', len(found), 'status', status)


if __name__ == '__main__':
    main()
