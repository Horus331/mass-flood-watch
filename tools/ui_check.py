"""Screenshots of the LIVE Forecast tab for checking the user interface while a storm is forecast (run on GitHub Actions by
.github/workflows/ui_check.yml; images go to the orphan branch ui-check).  Desktop and phone views, the side panel scrolled to the
forecast-by-forecast card, and the map zoomed on the top 'likely' roads at their peak frame.  Also writes ui_check.json with what the page
showed (headline, card text, console errors) so a check can be read without opening the images.

Regression checks: every bug fixed on the site gets a check here (`problems` in ui_check.json; the workflow fails when any is found), so
an old mistake cannot come back unnoticed.  Data checks read the published JSON; page checks read the text the pages show."""
import asyncio, json, os, urllib.request
from pyproj import Transformer
BASE = 'https://horus331.github.io/mass-flood-watch/'
OUT = 'shots'; os.makedirs(OUT, exist_ok=True)
ARGS = ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']


def get(path):
    return json.load(urllib.request.urlopen(BASE + path + ('&' if '?' in path else '?') + 'm=' + str(int(__import__('time').time()))))


def data_checks(S):
    """Published-data regressions (each line: the bug it guards against)."""
    import datetime as dt
    P = []; now = dt.datetime.now(dt.timezone.utc)
    def age_h(t): return (now - dt.datetime.fromisoformat(t.replace('Z', '+00:00'))).total_seconds() / 3600 if t else 1e9
    if age_h(S.get('built')) > 9: P.append(f"forecast not rebuilt for {age_h(S.get('built')):.0f} h (built {S.get('built')}): stale Forecast tab")
    K = S.get('k_of_n') or {}
    if K and S.get('likely_closed') is not None and sum(1 for x in K.get('segments', []) if x.get('class') == 'likely') not in (S.get('likely_closed'), min(S.get('likely_closed'), 150)):
        P.append('likely_closed in the status does not match the k-of-8 list')
    try:
        F = get('site/data/live/flash.json')
        if age_h(F.get('made')) > 3: P.append(f"flash-flood panel {age_h(F.get('made')):.0f} h old")
        mx = max([(v or {}).get('district_max') or 0 for v in (F.get('products') or {}).values()] or [0])
        if mx > 5: P.append(f'flash-flood ratio {mx} looks like percent (7 Nov bug: every town flagged)')
        if F.get('towns') and len(F.get('flagged') or []) == len(F['towns']) and len(F['towns']) > 10: P.append('flash-flood panel flags every town')
    except Exception as e: P.append(f'live/flash.json unreadable: {e!r}'[:200])
    try:
        R = get('site/data/live/rain.json')
        if age_h(R.get('made')) > 3: P.append(f"radar rain {age_h(R.get('made')):.0f} h old")
    except Exception as e: P.append(f'live/rain.json unreadable: {e!r}'[:200])
    try:
        O = get('site/data/outlook.json'); h = O.get('headline') or ''
        import re
        m = re.search(r'up to (\d+) mm', h)
        if 'Heavy rain' in h and m and int(m.group(1)) < 20: P.append(f'outlook says heavy rain for {m.group(1)} mm: "{h}"')
        if age_h(O.get('built') or O.get('made') or O.get('issued')) > 9: P.append('week outlook stale')
    except Exception as e: P.append(f'outlook.json unreadable: {e!r}'[:200])
    return P


def page_checks(shots):
    """Text the pages showed (each line: the bug it guards against)."""
    import re
    P = []
    for sh in shots:   # FC_ALLBOXES1: the other box's flagged roads are drawn and the town note is shown
        pr = sh.get('probe')
        if sh['name'].startswith('allboxes') and (not pr or not pr.get('other') or not pr.get('notes')):
            P.append(f"{sh['name']}: all-boxes map shows no other-box roads or no town note ({pr})")
        if sh['name'].startswith('allboxes') and pr and 'agree_in' in pr and not (pr['agree_in'] == pr['other_in'] == pr['agree_back'] == pr['other_back'] == 'visible'
                                                                                   and pr['agree_out'] == pr['other_out'] == 'none'
                                                                                   and pr.get('agree_tickoff', 'none') == pr.get('other_tickoff', 'none') == 'none'):
            P.append(f"{sh['name']}: agreement layers do not follow the flood window on the slider ({pr})")
    for sh in shots:
        if sh.get('stuck'): P.append(f"{sh['name']}: page never finished loading ({sh.get('loadtext')!r}): the map is dead")
        t = ' '.join((sh.get('rank') or []) + [sh.get('fhist') or '', sh.get('body') or ''])
        for bad, why in (('Closed Closed', 'repeated "Closed" on a road row (6 Nov)'), ('undefined', 'undefined in the page'), ('NaN', 'NaN in the page'),
                         (' null ', 'null in the page'), ('[object Object]', 'object printed in the page')):
            if bad in t: P.append(f"{sh['name']}: {why}")
        names = re.findall(r'([A-Z][\w .]+ \([A-Z][\w ]+\)), \1', sh.get('fhist') or '')
        if names: P.append(f"{sh['name']}: road named twice in the forecast history ({names[0]})")
    return P


def main():
    from playwright.async_api import async_playwright
    S = get('site/data/forecast_status.json')
    tr = Transformer.from_crs(26986, 4326, always_xy=True)
    segs = [s for s in (S.get('k_of_n') or {}).get('segments', []) if s.get('class') == 'likely'][:3]
    report = dict(issued=S.get('issued'), built=S.get('built'), headline=S.get('headline'), shots=[], errors=[])
    async def run():
        async with async_playwright() as p:
            b = await p.chromium.launch(args=ARGS)
            async def shot(url, name, vp=(1600, 1000), wait=20000, el=None, js=None, phone=False, probe=None):
                ctx = await (b.new_context(**p.devices['iPhone 13']) if phone else b.new_context(viewport={'width': vp[0], 'height': vp[1]}, device_scale_factor=1.5))
                pg = await ctx.new_page(); errs = []
                pg.on('console', lambda m: errs.append(m.text + (f" @ {m.location.get('url','').split('/')[-1]}:{m.location.get('lineNumber')}" if m.location else '')) if m.type == 'error' else None)
                pg.on('pageerror', lambda e: errs.append('page error: ' + str(e)))   # an uncaught exception stops the page (8 Nov: the map never loaded)
                await pg.goto(BASE + url, wait_until='load'); await pg.wait_for_timeout(wait)
                if js: await pg.evaluate(js); await pg.wait_for_timeout(4000)
                if el and await pg.query_selector(el): await (await pg.query_selector(el)).screenshot(path=f'{OUT}/{name}', timeout=180000)
                else: await pg.screenshot(path=f'{OUT}/{name}', timeout=180000)
                txt = await pg.evaluate("(()=>{var h=document.getElementById('fhist'),lt=document.getElementById('loadText');return {stuck:!!(lt&&lt.offsetParent&&!(document.getElementById('loading')||{classList:{contains:function(){return false}}}).classList.contains('done')&&(/did not load/.test(lt.innerText)||(/Loading/.test(lt.innerText)&&!/100%/.test(lt.innerText)))), loadtext:lt?lt.innerText:'',fhist:h&&!h.hidden?h.innerText.slice(0,1500):null, rank:[...document.querySelectorAll('.rank li, #rankList li')].slice(0,8).map(e=>e.innerText.replace(/\\s+/g,' ').slice(0,200)), body:document.body.innerText.slice(0,6000)}})()")
                if probe: txt['probe'] = await pg.evaluate(probe)
                report['shots'].append(dict(name=name, url=url, **txt)); report['errors'] += [f'{name}: ' + e[:200] for e in errs if '404' not in e][:5]   # the page name, so an error can be traced
                print('wrote', name); await ctx.close()
            _shot = shot
            async def shot(*a, **k):   # one slow page (software WebGL on the runner) must not lose the other images
                try: await _shot(*a, **k)
                except Exception as e: report['errors'].append(f'{a[1]}: {repr(e)[:200]}'); print('failed', a[1], repr(e)[:200])
            if os.environ.get('UI_ONLY'):   # screenshots on request (workflow input 'only'): "page|name.png|js" items separated by ';;'
                for it in os.environ['UI_ONLY'].split(';;'):
                    u_, n_, *j_ = it.split('|', 2)
                    await shot(u_.strip(), n_.strip(), wait=int(os.environ.get('UI_WAIT', '30000')), js=(j_[0] if j_ and j_[0].strip() else None))
                await b.close(); return
            await shot('viewer.html?run=forecast', 'fc_desktop.png')
            await shot('viewer.html?run=forecast', 'fc_panel_history.png', js="var h=document.getElementById('fhist'); if(h) h.scrollIntoView({block:'start'})", el='#card')
            await shot('viewer.html?run=forecast', 'fc_phone.png', phone=True)
            await shot('viewer.html?run=forecast', 'fc_click_road.png', js="var b=document.querySelector('#rankList li button, #rankList li'); if(b) b.click()")
            # FC_ALLBOXES1 (26 Dec): a two-box test cycle; every box's flagged roads drawn together and the town note shown
            PROBE = ("(async()=>{var m=window.__mfwMap,s=m&&m.getSource&&m.getSource('fc-other'),f=s&&s._data&&s._data.features||[];"
                     "var n=document.querySelectorAll('#runKind .cov-left,#runKind .cov-towns');"
                     "var r=m&&m.getSource&&m.getSource('roads'),rf=r&&r._data&&r._data.features||[];"
                     "var V=function(id){return m&&m.getLayer&&m.getLayer(id)?(m.getLayoutProperty(id,'visibility')||'visible'):'none'};"
                     "var sc=Array.prototype.map.call(document.scripts,function(x){return x.src}).filter(function(x){return x.indexOf('viewer-next.js')>=0})[0]||'';"
                     "var o={version:sc.split('?')[1]||'',other:f.length,other_k2:f.filter(function(x){return x.properties.k>=2}).length,"
                     "open_k2:rf.filter(function(x){return (x.properties.k||0)>=2}).length,notes:n.length,"
                     "note_text:Array.prototype.map.call(n,function(e){return e.textContent}).join(' | ').slice(0,400)};"
                     "if(window.__mfwFr){o.in_frame=window.__mfwFr.to('in');await new Promise(function(z){setTimeout(z,1500)});o.agree_in=V('agree');o.other_in=V('fc-other');"
                     "window.__mfwFr.to('out');await new Promise(function(z){setTimeout(z,1500)});o.agree_out=V('agree');o.other_out=V('fc-other');"
                     "window.__mfwFr.to('in');await new Promise(function(z){setTimeout(z,1500)});o.agree_back=V('agree');o.other_back=V('fc-other');"
                     "var tb=document.getElementById('lyAgree');if(tb){tb.checked=false;tb.dispatchEvent(new Event('change'));window.__mfwFr.to('out');window.__mfwFr.to('in');"
                     "await new Promise(function(z){setTimeout(z,1500)});o.agree_tickoff=V('agree');o.other_tickoff=V('fc-other');tb.checked=true;tb.dispatchEvent(new Event('change'));}}"
                     "return o;})()")
            await shot('viewer.html?fc=test_water&debug=1', 'allboxes_desktop.png', wait=30000, probe=PROBE)
            await shot('viewer.html?fc=test_water&debug=1', 'allboxes_phone.png', wait=30000, phone=True, probe=PROBE)
            await shot('viewer.html?run=leominster_sep2023', 'replay_leominster.png', wait=60000)
            await shot('viewer.html?run=whatif', 'scenarios.png')
            await shot('index.html', 'home.png')
            await shot('overview.html', 'overview.png')
            await shot('model-tree.html', 'model_tree.png')
            for i, s in enumerate(segs):
                lon, lat = tr.transform(s['x'], s['y'])
                await shot(f'viewer.html?run=forecast&c={lon:.5f},{lat:.5f}&z=16', f'fc_road{i + 1}.png')
                report['shots'][-1]['road'] = f"{s.get('road') or 'unnamed'} ({s.get('town')}) {s.get('k')}/8"
            await b.close()
    asyncio.run(run())
    if os.environ.get('UI_ONLY'):
        json.dump(report, open(f'{OUT}/ui_check.json', 'w'), indent=1); print('shots on request:', [x['name'] for x in report['shots']], report['errors'][:5]); return 0
    report['problems'] = data_checks(S) + page_checks(report['shots']) + [f'console error: {e}' for e in report['errors'] if 'net::' not in e and 'Failed to load resource' not in e and not __import__('re').search(r'status of 5\d\d', e)][:10]   # a 5xx from a tile or data host is transient, not a site bug
    for sh in report['shots']: sh.pop('body', None)
    json.dump(report, open(f'{OUT}/ui_check.json', 'w'), indent=1)
    print('problems:', len(report['problems'])); [print(' -', x) for x in report['problems']]
    return 1 if report['problems'] else 0


if __name__ == '__main__':
    raise SystemExit(main())
