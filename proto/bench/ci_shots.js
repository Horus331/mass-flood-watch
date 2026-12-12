// Screenshots of the test page for a visual check (25 Nov 2026). One page at a time, each in its own try, so one crash does not lose
// the rest.   node proto/bench/ci_shots.js http://localhost:8080 OUTDIR
const { chromium } = require('playwright'); const fs = require('fs');
const BASE = process.argv[2], OUT = process.argv[3]; fs.mkdirSync(OUT, { recursive: true });
const SHOTS = [
  ['desk_forecast', { width: 1440, height: 900 }, false, 'fc'],
  ['phone_forecast', { width: 390, height: 844 }, true, 'fc'],
  ['desk_town', { width: 1440, height: 900 }, false, [12.5, -71.76, 42.53]],
  ['desk_street', { width: 1440, height: 900 }, false, [16.2, -71.7578, 42.5275]],
  ['desk_district', { width: 1440, height: 900 }, false, [9.3, -71.75, 42.35]],
  ['phone', { width: 390, height: 844 }, true, null],
];
if (/^[0-9.]+,-?[0-9.]+,-?[0-9.]+$/.test(process.env.VIEW || '')) SHOTS.splice(4, 0, ['desk_custom', { width: 1440, height: 900 }, false, process.env.VIEW.split(',').map(Number)]);
// QS with run=: the forecast shots are skipped; with a custom view only it and the phone are shot (heavy District replay)
const QRUN = /(^|&)run=/.test(process.env.QS || '');
if (QRUN) for (let i = SHOTS.length - 1; i >= 0; i--) if (SHOTS[i][3] === 'fc' || (process.env.VIEW && Array.isArray(SHOTS[i][3]) && SHOTS[i][0] !== 'desk_custom')) SHOTS.splice(i, 1);
(async () => {
  for (const [name, vp, mobile, view] of SHOTS) {
    let tick = null;
    const b = await chromium.launch({ args: ['--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
    try {
      const ctx = await b.newContext({ viewport: vp, deviceScaleFactor: 1, isMobile: mobile, hasTouch: mobile });
      const p = await ctx.newPage(); p.on('crash', () => console.log('page crashed', name));
      let nReq = 0, nCon = 0; const hosts = {};   // what the page is doing, printed while waiting (a District replay once ran the driver out of memory)
      p.on('request', (r) => { nReq++; const h = r.url().split('/').slice(0, 4).join('/'); hosts[h] = (hosts[h] || 0) + 1; });
      p.on('console', (m) => { if (++nCon <= 5) console.log('console', m.type(), m.text().slice(0, 200)); });
      tick = setInterval(() => console.log(name, 'requests', nReq, 'console', nCon, JSON.stringify(Object.entries(hosts).sort((a, b) => b[1] - a[1]).slice(0, 4)), 'rss MB', Math.round(process.memoryUsage().rss / 1e6)), 10000);
      await p.goto(BASE + (view === 'fc' ? '/' + (process.env.PAGE || 'next.html') + '?debug=1' : '/' + (process.env.PAGE || 'next.html') + (/(^|&)run=/.test(process.env.QS || '') ? '?debug=1' : '?run=leominster_sep2023&debug=1')) + (process.env.QS ? '&' + process.env.QS : ''), { waitUntil: 'load', timeout: 120000 });
      await p.waitForFunction(() => !!window.__mfwMap, null, { timeout: 120000 });
      await p.waitForTimeout(15000);
      if (view && view !== 'fc') { await p.evaluate(([z, lon, lat]) => { window.__mfwMap.jumpTo({ zoom: z, center: [lon, lat] }); }, view); await p.waitForTimeout(15000); }
      await p.screenshot({ path: `${OUT}/${name}.png`, timeout: 60000 }); console.log('shot', name);
    } catch (e) { console.log('failed', name, String(e).slice(0, 300)); }
    clearInterval(tick);
    await b.close();
  }
})();
