// Screenshot every published page of the live site (all docs/**/*.html), for a before/after check of a site change (site-size trim,
// 8 Dec 2026).  One browser per page, so one crash does not lose the rest.  Also records, per page: HTTP status, console errors and every
// failed or 4xx/5xx request (a page that loaded a moved file would show it here).
//   node proto/bench/site_shots.js https://horus331.github.io/mass-flood-watch OUTDIR pages.txt
const { chromium } = require('playwright'); const fs = require('fs');
const BASE = process.argv[2].replace(/\/$/, ''), OUT = process.argv[3]; fs.mkdirSync(OUT, { recursive: true });
const PAGES = fs.readFileSync(process.argv[4], 'utf8').split('\n').map(s => s.trim()).filter(Boolean);
(async () => {
  const M = [];
  for (const pg of PAGES) {
    const rec = { page: pg, status: null, console_errors: [], bad_requests: [] };
    const b = await chromium.launch({ args: ['--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
    try {
      const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 });
      const p = await ctx.newPage();
      p.on('console', m => { if (m.type() === 'error' && rec.console_errors.length < 20) rec.console_errors.push(m.text().slice(0, 200)); });
      p.on('requestfailed', r => { if (rec.bad_requests.length < 40) rec.bad_requests.push(['failed', r.url().slice(0, 200)]); });
      p.on('response', r => { if (r.status() >= 400 && rec.bad_requests.length < 40) rec.bad_requests.push([r.status(), r.url().slice(0, 200)]); });
      const resp = await p.goto(BASE + '/' + pg, { waitUntil: 'load', timeout: 90000 }); rec.status = resp ? resp.status() : null;
      await p.waitForTimeout(8000);
      const file = pg.replace(/\//g, '__').replace(/\.html$/, '') + '.png'; rec.shot = file;
      await p.screenshot({ path: `${OUT}/${file}`, timeout: 60000 }); console.log('shot', pg, rec.status);
    } catch (e) { rec.error = String(e).slice(0, 300); console.log('failed', pg, rec.error); }
    await b.close(); M.push(rec);
  }
  fs.writeFileSync(`${OUT}/manifest.json`, JSON.stringify({ base: BASE, taken: new Date().toISOString(), pages: M }, null, 1));
})();
