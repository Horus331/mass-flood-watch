// One data file (data/run.json) feeds the headline, the list and the map, so they cannot disagree. The list needs nothing else; the map loads after it.
const $ = (s) => document.querySelector(s), esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const NY = (t, o) => new Intl.DateTimeFormat('en-US', { timeZone: 'America/New_York', ...o }).format(new Date(t));
const day = (t) => NY(t, { weekday: 'long', month: 'long', day: 'numeric', year: 'numeric' }), hour = (t) => NY(t, { hour: 'numeric', weekday: 'short' });
const ago = (t) => { const h = (Date.now() - new Date(t)) / 36e5; return h < 1 ? 'less than an hour ago' : h < 48 ? `${Math.round(h)} hours ago` : `${Math.round(h / 24)} days ago`; };
const depth = (cm) => cm >= 60 ? 'over 60 cm' : cm >= 30 ? '30 to 60 cm' : '15 to 30 cm';
const line = (e) => { const p = []; let x = 0, y = 0; for (let i = 0; i < e.length; i += 2) { x += e[i]; y += e[i + 1]; p.push([x / 1e5, y / 1e5]); } return p; };   // first point whole, then steps, in 1/100000 degree

async function forecast() {
  let R; try { R = await (await fetch('data/run.json')).json(); } catch { $('#head').textContent = 'The latest run could not be loaded'; $('#sub').textContent = 'Check your connection and open the page again.'; return; }
  const F = R.roads, towns = [...new Set(F.map((r) => r.town))].sort();
  $('#head').textContent = F.length ? `${F.length.toLocaleString('en-US')} roads in ${towns.length} towns may hold 15 cm of water or more` : 'No road is expected to flood';
  $('#sub').innerHTML = `${esc(R.storm.name)}, ${day(R.storm.start)}. ${R.storm.rain_mm} mm of rain in ${R.storm.hours} hours. Worked out ${ago(R.made)}.`;
  if (R.trial) $('#trial').hidden = false, $('#trial').textContent = R.trial;
  const no = R.not_computed; $('#cover').innerHTML = !no.length ? 'Every town of District 3 was worked out.' : no.length < 9 ? `Not worked out, so nothing is known there: ${esc(no.join(', '))}.` : `<details><summary>${no.length} towns were not worked out, so nothing is known there</summary>${esc(no.join(', '))}</details>`;
  const pick = $('#town'); pick.innerHTML = `<option value="">All ${towns.length} towns, worst first</option>` + R.towns.map((t) => { const n = F.filter((r) => r.town === t).length; return `<option value="${esc(t)}">${esc(t)} (${R.not_computed.includes(t) ? 'not worked out' : n || 'none'})</option>`; }).join('');
  const show = () => {
    const t = pick.value, L = t ? F.filter((r) => r.town === t) : F.slice(0, 60);
    $('#list').innerHTML = L.length ? L.map((r) => `<li><button data-id="${r.id}"><span class="n">${esc(r.name || 'Unnamed road')}</span><span class="d">${depth(r.cm)}</span><span class="w">${t ? '' : esc(r.town) + '. '}${esc(r.why)}${r.when ? ', most around ' + hour(r.when) : ''}</span></button></li>`).join('') : `<li><p class="soft" style="padding:12px 4px">${R.not_computed.includes(t) ? `${esc(t)} was not worked out in this run. This does not mean that its roads are safe.` : `No road in ${esc(t)} is flagged in this run.`}</p></li>`;
    $('#more').textContent = !t && F.length > 60 ? `The worst 60 are shown. Pick a town to see all of its roads.` : ''; if (window.fly) window.fly(L);
    history.replaceState(0, '', t ? '#' + encodeURIComponent(t) : location.pathname);
  };
  pick.onchange = show; pick.value = decodeURIComponent(location.hash.slice(1)); if (pick.selectedIndex < 0) pick.value = ''; show();
  $('#list').onclick = (e) => { const b = e.target.closest('button'); if (b && window.fly) { window.fly(F.filter((r) => r.id == b.dataset.id)); $('.map').scrollIntoView({ block: 'nearest', behavior: 'smooth' }); } };
  setTimeout(() => map(R), 50);
}

async function map(R) {
  const add = (t, a) => new Promise((ok, no) => { const e = Object.assign(document.createElement(t), a); e.onload = ok; e.onerror = no; document.head.append(e); }), V = 'https://unpkg.com/maplibre-gl@4.7.1/dist/maplibre-gl';
  try { await Promise.all([add('link', { rel: 'stylesheet', href: V + '.css' }), add('script', { src: V + '.js' })]); } catch { $('.map').innerHTML = '<p>The map could not be loaded. The list has every road.</p>'; return; }
  const css = getComputedStyle(document.documentElement), C = (n) => css.getPropertyValue(n).trim(), dark = matchMedia('(prefers-color-scheme:dark)').matches; $('.map').innerHTML = '';
  const m = new maplibregl.Map({ container: $('.map'), bounds: R.bounds, fitBoundsOptions: { padding: 16 }, attributionControl: { compact: true }, style: { version: 8, sources: { base: { type: 'raster', tileSize: 256, maxzoom: 19, tiles: ['a', 'b', 'c'].map((s) => `https://${s}.basemaps.cartocdn.com/${dark ? 'dark_all' : 'light_all'}/{z}/{x}/{y}@2x.png`), attribution: '© OpenStreetMap contributors © CARTO' } }, layers: [{ id: 'base', type: 'raster', source: 'base' }] } });
  m.addControl(new maplibregl.NavigationControl({ showCompass: false }));
  const line2 = (r) => ({ type: 'Feature', id: r.id, properties: { cm: r.cm, id: r.id }, geometry: { type: 'MultiLineString', coordinates: r.geo.map(line) } });
  window.fly = (L) => { const b = new maplibregl.LngLatBounds(); L.forEach((r) => r.geo.map(line).flat().forEach((p) => b.extend(p))); if (!b.isEmpty()) m.fitBounds(b, { padding: 40, maxZoom: 16, duration: 600 }); };
  m.on('load', () => {
    m.addSource('gap', { type: 'geojson', data: R.gap }); m.addLayer({ id: 'gap', type: 'fill', source: 'gap', paint: { 'fill-color': C('--none'), 'fill-opacity': .35 } });
    m.addSource('roads', { type: 'geojson', data: { type: 'FeatureCollection', features: R.roads.map(line2) } });
    m.addLayer({ id: 'roads', type: 'line', source: 'roads', layout: { 'line-cap': 'round' }, paint: { 'line-color': C('--flood'), 'line-width': ['interpolate', ['linear'], ['zoom'], 8, 1.5, 12, 3, 16, 8] } });
    m.on('click', 'roads', (e) => { const r = R.roads.find((x) => x.id === e.features[0].properties.id); new maplibregl.Popup().setLngLat(e.lngLat).setHTML(`<b>${esc(r.name || 'Unnamed road')}</b><br>${esc(r.town)}<br>${depth(r.cm)}. ${esc(r.why)}`).addTo(m); }); m.on('mouseenter', 'roads', () => { m.getCanvas().style.cursor = 'pointer'; }); m.on('mouseleave', 'roads', () => { m.getCanvas().style.cursor = ''; });
    if ($('#town').value) $('#town').onchange();
  });
}

async function results() {
  const S = await (await fetch('data/results.json')).json(), top = Math.max(...S.models.flatMap((m) => [m.headline, m.fair, m.length]));
  $('#rows').innerHTML = S.models.map((m) => `<tr><td>${esc(m.name)}<br><span class="soft">${esc(m.note)}</span></td>${['headline', 'fair', 'length'].map((k) => `<td class="num">${m[k]}%</td><td style="width:18%"><span class="bar${m.new ? ' new' : ''}" style="width:${100 * m[k] / top}%"></span></td>`).join('')}</tr>`).join(''); $('#when').textContent = `${S.sites} reported spots in ${S.storms} past storms. Last counted ${day(S.made)}.`;
  const beats = (m) => `<tr><td>${esc(m.name)}<br><span class="soft">${esc(m.note)}</span></td><td class="num">${m.beats}%</td><td style="width:30%"><span class="bar${m.new ? ' new' : ''}" style="width:${m.beats}%"></span></td><td class="num">${m.low} to ${m.high}%</td></tr>`;
  if (S.seen) { $('#seen').hidden = false; $('#seenrows').innerHTML = S.seen.rows.map(beats).join(''); $('#seentop').innerHTML = S.seen.top.map((m) => `<tr><td>${esc(m.name)}</td><td class="num">${m.headline}%</td><td class="num">${m.fair}%</td><td class="num">${m.length}%</td></tr>`).join(''); $('#seenwhen').textContent = `${S.seen.places} places in ${S.seen.storms} storms, 2005 to 2024 (${S.seen.old_places} for the old model). One fixed storm does as well as the storm itself: the model shows where water gathers, not yet when.`; }
  if (S.own) { $('#own').hidden = false; $('#ownrows').innerHTML = S.own.rows.map(beats).join(''); $('#ownwhen').textContent = `${S.own.places} places in ${S.own.towns} towns, all under the same 10-year storm. The list has no dates, so it tests where, not when.`; }
}
async function past() {
  const S = await (await fetch('data/past.json')).json(), all = S.storms.flatMap((s) => s.spots), n = Math.round(all.reduce((a, p) => a + p.hit, 0));
  $('#head').textContent = `${n} of ${all.length} reported flood spots were caught`; if (S.trial) $('#trial').hidden = false, $('#trial').textContent = S.trial;
  $('#storms').innerHTML = S.storms.map((s) => { const c = s.spots.filter((p) => p.hit >= .5).length; return `<details class="storm"><summary><span class="n">${NY(s.start, { month: 'long', day: 'numeric', year: 'numeric' })}</span><span>${c} of ${s.spots.length} caught</span><span class="w">${s.rain_mm} mm of rain on average. ${s.top} roads picked out of ${s.roads.toLocaleString('en-US')}</span></summary><ul>${s.spots.map((p) => `<li><b class="${p.hit >= .5 ? 'ok' : 'miss'}">${p.hit >= .5 ? 'Caught' : 'Missed'}</b> ${esc(p.road)}, ${esc(p.town)}</li>`).join('')}</ul></details>`; }).join('');
}
if ($('#list')) forecast(); if ($('#storms')) past(); if ($('#rows')) results();
