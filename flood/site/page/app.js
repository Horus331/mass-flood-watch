/* Mass Flood Watch, the page. One map, one clock: forecast and replay differ only in the storm file they open.
   Order of the sheets: land (hills, ponds, streets), wet (rain and water, on the graphics card), over (houses, closed roads, names), fall (the arrows of running water).
   Places are metres in UTM 19N. View: x, y the middle of the map, s pixels per metre. */
'use strict';
const $ = s => document.querySelector(s), DATA = 'data/', INK = '#16202B', RED = '#C8102E', OLD = '#66727E';
const RAIN = [[.5, '#ECE6FA'], [1, '#D3C3F2'], [2.5, '#B697E6'], [5, '#976AD6'], [7.5, '#FFD400'], [10, '#FFA800'], [15, '#FF7A00'], [25, '#E04A00'], [50, '#8E2600']];
const WORDS = ['Light', 'Light', 'Moderate', 'Moderate', 'Heavy', 'Heavy', 'Very heavy', 'Very heavy', 'Extreme'];
const CM = Float32Array.from({length: 256}, (_, c) => c <= 40 ? 3 * c : 120 + 6 * (c - 40));      // pack.py
const rainClass = v => { let k = -1; for (const r of RAIN) if (v >= r[0]) k++; return k; };
/* whole hours, or ten minutes where a street view is open */
const clockTime = () => S.storm && layer().fine ? Math.floor(S.t * 6 + 1e-6) / 6 : Math.floor(S.t);
const clamp = (v, a, b) => Math.min(b, Math.max(a, v)), esc = s => String(s).replace(/[&<>"']/g, c => `&#${c.charCodeAt()};`);
const calmMotion = matchMedia('(prefers-reduced-motion: reduce)').matches, phone = () => innerWidth < 760;

/* ---------- files ---------- */
const TYPES = {u1: Uint8Array, i1: Int8Array, u2: Uint16Array, i2: Int16Array, i4: Int32Array, f4: Float32Array};
async function unpack(url) {
  const r = await fetch(url); if (!r.ok) throw Error(url + ' ' + r.status);
  const b = await r.arrayBuffer(), n = new DataView(b).getUint32(0, true), list = JSON.parse(new TextDecoder().decode(new Uint8Array(b, 4, n))), out = {};
  await Promise.all(Object.entries(list).map(async ([k, [at, len, type]]) => {
    const part = new Uint8Array(b, 4 + n + at, len);
    if (type === 'raw') { out[k] = await createImageBitmap(new Blob([part], {type: 'image/webp'})); return; }
    const raw = await new Response(new Blob([part]).stream().pipeThrough(new DecompressionStream('deflate'))).arrayBuffer();
    out[k] = type === 'json' ? JSON.parse(new TextDecoder().decode(raw)) : new TYPES[type](raw);
  }));
  return out;
}
/* undo pack.steps along the last axis */
function unrow(a, w) { for (let i = 0; i < a.length; i += w) for (let j = i + 1; j < i + w; j++) a[j] += a[j - 1]; return a; }
/* undo pack.slopes: rows of w numbers, each kept as the distance from a guess by its neighbours */
function unslope(a, w) {
  for (let j = 1; j < w; j++) a[j] += a[j - 1];
  for (let i = w; i < a.length; i += w) { a[i] += a[i - w]; for (let j = i + 1; j < i + w; j++) { const l = a[j - 1], u = a[j - w], c = a[j - w - 1]; a[j] += c >= l && c >= u ? (l < u ? l : u) : c <= l && c <= u ? (l > u ? l : u) : l + u - c; } }
  return a;
}
/* chained lines -> one Float32Array of x, y for each */
function lines(n, xy, q) { let at = 0; return Array.from(n, k => { const p = new Float32Array(k * 2); let x = 0, y = 0; for (let i = 0; i < k; i++) { x += xy[at++]; y += xy[at++]; p[2 * i] = x / q; p[2 * i + 1] = y / q; } return p; }); }

/* ---------- state ---------- */
const V = {x: 275000, y: 4694000, s: .009}, S = {storm: null, t: 0, play: false, pick: null, top: 150, on: {rain: true, water: true, roads: true}, up: false};
let OVER, LIST, NAMES, W = 0, H = 0, DPR = 1;
const wide = () => W / V.s, isTown = () => wide() < (phone() ? 9000 : 15000), isStreet = () => V.s > .9;
const X = x => (x - V.x) * V.s + mid()[0], Y = y => mid()[1] - (y - V.y) * V.s;
/* the free middle of the map, between the panels */
function mid() { return phone() ? [W / 2, (H - sheet()) / 2 + 20] : [isTown() ? W / 2 + 60 : W / 2 + 8, (H - 140) / 2]; }
const sheet = () => S.up ? Math.round(innerHeight * .66) : S.pick ? 366 : 316;
const ground = (px, py) => [(px - mid()[0]) / V.s + V.x, V.y - (py - mid()[1]) / V.s];

/* ---------- blocks of 9 km: the map under it, and the water of the storm ---------- */
const land = new Map(), water = new Map();
function inView(pad = 0) { const [x0, y1] = ground(-pad, -pad), [x1, y0] = ground(W + pad, H + pad); return OVER.about.blocks.filter(([i, j]) => i * 9000 < x1 && (i + 1) * 9000 > x0 && j * 9000 < y1 && (j + 1) * 9000 > y0); }
async function landBlock(k) {
  const b = await unpack(`${DATA}map/b_${k}.bin`); if (b.ground8) { unslope(b.low, 452); b.ground = unslope(b.ground8, 2252); delete b.ground8; const g = b.ground; for (let q = 0; q < g.length; q++) if (g[q] < 255) g[q] *= 2; } else { unrow(b.low, 452); unrow(b.ground, 2252); }
  const [i, j] = k.split('_').map(Number); b.x0 = i * 9000; b.y0 = j * 9000; b.line = lines(b.road_n, b.road_xy, 10);
  b.street = [new Path2D(), new Path2D(), new Path2D()];
  b.line.forEach((p, k) => { const q = b.street[b.cls[k]]; q.moveTo(p[0], p[1]); for (let i = 2; i < p.length; i += 2) q.lineTo(p[i], p[i + 1]); });
  b.house = []; let at = 0, sx = 0, sy = 0;      // houses in 36 patches of 1.5 km, so that a street view draws only what it sees
  for (const n of b.house_n) { let x = sx += b.house_xy[at++], y = sy += b.house_xy[at++]; const g = Math.min(5, Math.max(0, x / 15000 | 0)) + 6 * Math.min(5, Math.max(0, y / 15000 | 0)), q = b.house[g] ||= new Path2D(); q.moveTo(x / 10, y / 10); for (let i = 1; i < n; i++) { x += b.house_xy[at++]; y += b.house_xy[at++]; q.lineTo(x / 10, y / 10); } q.closePath(); }
  delete b.road_xy; delete b.house_xy; b.tex = groundTexture(b); return b;
}
async function waterBlock(k, storm) { const b = await unpack(`${DATA}s_${storm.id}/w_${k}.bin`); b.hours = b.depth.length / (452 * 452); unrow(b.depth, b.hours); b.tex = new Map(); return b; }
function want(store, k, make) { if (!store.has(k)) { const e = {at: 0}; store.set(k, e); make().then(b => { e.b = b; moved(); }, err => { e.lost = true; console.warn(err.message); draw(); }); } const e = store.get(k); e.at = performance.now(); return e.b; }
function tidy() {      // keep what was seen last, drop the rest
  for (const [store, most] of [[land, phone() ? 6 : 14], [water, phone() ? 6 : 14], [spots, phone() ? 5 : 12]]) if (store.size > most) for (const [k, e] of [...store].sort((a, b) => a[1].at - b[1].at).slice(0, store.size - most)) { if (!e.b) continue; const t = e.b.tex; if (e.b.G) gl.deleteTexture(e.b.G); e.b.Q && gl.deleteTexture(e.b.Q); t instanceof Map ? t.forEach(q => gl.deleteTexture(q)) : t && Object.values(t).forEach(q => gl.deleteTexture(q)); store.delete(k); }
}

/* ---------- street views: 800 m windows with the buildings as walls, every ten minutes ---------- */
const spots = new Map(), nearStreet = () => V.s > .62;
async function spotFile(k, st) {
  const b = await unpack(`${DATA}s_${st.id}/p_${k}.bin`), a = b.about, [ny, nx] = a.net, T = Object.entries(a.roads), L = {fine: true, x0: a.x0, y0: a.y0, ny, nx, frames: a.frames, tex: new Map(), corner: st.corner, minute: b.minute};
  unrow(b.depth, a.frames); L.depth = b.depth; L.level = b.slopes ? unslope(b.slopes, nx) : unrow(b.ground, nx); L.G = gl && byte2(nx, ny, L.level); if (gl) { const q = new Uint8Array(nx * ny); if (b.pond) for (let i = 0; i < q.length; i++) q[i] = b.pond[i >> 3] >> (7 - (i & 7)) & 1; L.Q = byte1(nx, ny, q); } const at = new Map(T.map(([id], r) => [+id, r])); L.own = Array.from(b.span_road, id => at.get(id)); L.ids = T.map(t => +t[0]); L.nameOf = r => T[r][1][0] || 'Unnamed road'; L.townOf = r => T[r][1][1]; L.cars = T.map(t => t[1][2]); L.cls = T.map(t => t[1][3]);
  L.line = lines(b.span_n, b.span_xy, 10); shapeSpans(L, b.piece, a.frames); aside(L, st); const w = a.frames, c = b.span_cm.length ? unrow(b.span_cm, w) : []; L.cmAt = (r, i) => Math.max(0, ...L.spansOf[r].map(k => c[k * w + i])); L.timeOf = i => L.minute[i] / 60; L.index = t => clamp(Math.round((t * 60 - L.minute[0]) / 10), 0, w - 1); return L;
}
/* the pieces of the roads that only hold old water become a kind of their own: 3 */
function aside(L, st) { for (const A of L.byHour) for (const p of A) if (st.old.has(L.ids[L.own[p[0]]])) p[4] = p[4] === 2 ? 3 : 0; }
/* boxes, pieces by time, pieces by road: the same for the storm and for a street view */
function shapeSpans(L, piece, n) {
  L.nh = n; L.bb = L.line.map(p => { const q = [1e9, 1e9, -1e9, -1e9]; for (let i = 0; i < p.length; i += 2) { q[0] = Math.min(q[0], p[i]); q[2] = Math.max(q[2], p[i]); q[1] = Math.min(q[1], p[i + 1]); q[3] = Math.max(q[3], p[i + 1]); } return [q[0] + L.corner[0], q[1] + L.corner[1], q[2] + L.corner[0], q[3] + L.corner[1]]; });
  L.spansOf = []; L.own.forEach((r, k) => (L.spansOf[r] ||= []).push(k)); L.deepest = new Float32Array(L.line.length); L.byHour = Array.from({length: n}, () => []); for (let i = 0; i < piece.length; i += 6) { const p = piece.subarray(i, i + 6); L.byHour[p[1]].push(p); L.deepest[p[0]] = Math.max(L.deepest[p[0]], p[5]); }
}
/* the street views in sight, and the one that holds the middle of the map */
function spotsInView(from = .62) { const st = S.storm; if (!st?.spots.length || V.s <= from) return []; const [x0, y1] = ground(0, 0), [x1, y0] = ground(W, H), o = []; st.spots.forEach(([x, y], k) => { if (x < x1 && x + 800 > x0 && y < y1 && y + 800 > y0) { const b = want(spots, st.id + k, () => spotFile(k, st)); if (b) o.push(b); } }); return o; }
const inSpot = (L, x, y) => x > L.x0 && y > L.y0 && x < L.x0 + 2 * L.nx && y < L.y0 + 2 * L.ny;
const layer = () => spotsInView().find(L => inSpot(L, V.x, V.y) && S.t * 60 >= L.minute[0] && S.t * 60 <= L.minute.at(-1) + 10) || S.storm;

/* ---------- rain and water on the graphics card ---------- */
let gl, P = {};
const VERT = `#version 300 es
in vec2 a; uniform vec4 box; uniform vec4 view; out vec2 p; void main(){ p = a * box.zw; vec2 q = (box.xy + p) * view.xy + view.zw; gl_Position = vec4(q, 0., 1.); }`;
const RAMP = `vec3 blue(float d){ const vec3 c0=vec3(196,224,248),c1=vec3(122,184,240),c2=vec3(52,128,222),c3=vec3(20,78,178),c4=vec3(10,40,110); return (d<15.?mix(c0,c1,clamp((d-2.)/13.,0.,1.)):d<30.?mix(c1,c2,(d-15.)/15.):d<60.?mix(c2,c3,(d-30.)/30.):mix(c3,c4,clamp((d-60.)/60.,0.,1.)))/255.; }
vec4 paint(float d, float calm, float pond, float calmer){ float a = max(clamp((calm-3.)/5.,0.,1.), pond), rise = clamp((d-calm-10.-10.*pond)/50.,0.,1.), m = a*(1.-rise*calmer); vec3 c = mix(blue(d), vec3(150,182,204)/255., m); float al = d<4.?0.:d<10.?mix(130.,215.,(d-4.)/6.):mix(215.,238.,clamp((d-10.)/20.,0.,1.)); al = max(al/255., max(pond, a*step(2.,d))); return vec4(c*al, al); }`;
/* how much of a place belongs to street view k: all of it 60 m from its edge, nothing at the edge */
const SHARE = `uniform vec4 gap[8]; uniform int own; float inside(int k){ vec4 g = gap[k]; float d = min(min(p.x-g.x, g.z-p.x), min(p.y-g.y, g.w-p.y)); return smoothstep(0., 60., d); }
float total(){ float s = 0.; for (int k = 0; k < 8; k++) s += inside(k); return s; }`;
const SHEET = `#version 300 es
precision highp float; out vec4 o; uniform sampler2D T; void main(){ o = texelFetch(T, ivec2(gl_FragCoord.xy), 0); }`;
const WATER = `#version 300 es
precision highp float; precision highp int; precision highp usampler2D; in vec2 p; out vec4 o; uniform usampler2D low, A, B, C, G; uniform float mixed;
float cm(uint c){ float f = float(c); return f <= 40. ? 3.*f : 6.*f - 120.; }
float level(usampler2D D){ vec2 q = p/20. + .5; ivec2 i = ivec2(floor(q)); vec2 f = fract(q); float n = 0., w = 0., b[4], l[4]; bool on[4];
 for (int k = 0; k < 4; k++){ ivec2 e = i + ivec2(k&1, k>>1); uint d = texelFetch(D, e, 0).r; b[k] = ((k&1)==1?f.x:1.-f.x)*((k>>1)==1?f.y:1.-f.y); l[k] = float(texelFetch(low, e, 0).r); on[k] = d > 0u; if (on[k]){ l[k] += cm(d); n += b[k]*l[k]; w += b[k]; } }
 if (w < .05) return -1.; float m = n/w, t = 0.; for (int k = 0; k < 4; k++) t += b[k]*(on[k] ? l[k] : l[k] > 0. ? min(l[k], m) : m); return t; }      // towards a dry square the water falls to its lowest ground, and never climbs
${RAMP}
${SHARE}
void main(){ float mine = 1. - min(1., total()); if (mine <= 0.) discard; vec2 q = p/4. + .5; ivec2 i = ivec2(floor(q)); vec2 f = fract(q); uvec2 here = texelFetch(G, ivec2(floor(p/4.)) + 1, 0).rg; if (here.r == 255u) discard; float h = 0., pond = 0.;
 float own = float(texelFetch(low, ivec2(floor(p/20.)) + 1, 0).r) + 4.*float(here.r);
 for (int k = 0; k < 4; k++){ ivec2 e = i + ivec2(k&1, k>>1); uvec2 g = texelFetch(G, e, 0).rg; float b = ((k&1)==1?f.x:1.-f.x)*((k>>1)==1?f.y:1.-f.y); h += b*(g.r == 255u ? own + 30. : float(texelFetch(low, (e+4)/5, 0).r) + 4.*float(g.r)); pond += b*float(g.g); }
 float a = level(A), b2 = level(B), c = level(C); float da = a < 0. ? 0. : max(a-h, 0.), db = b2 < 0. ? 0. : max(b2-h, 0.); float d = mix(da, db, mixed), calm = c < 0. ? 0. : max(c-h, 0.); o = paint(d, calm, clamp(pond*1.6-.3, 0., 1.), .7)*mine; }`;
const FINE = `#version 300 es
precision highp float; precision highp int; precision highp usampler2D; in vec2 p; out vec4 o; uniform usampler2D A, B, C, G, Q; uniform float mixed, res;
float cm(uint c){ float f = float(c); return f <= 40. ? 3.*f : 6.*f - 120.; }
float g(ivec2 e){ return float(texelFetch(G, clamp(e, ivec2(0), textureSize(G,0)-1), 0).r); }
float depth(usampler2D D, float h){ vec2 q = p/res - .5; ivec2 i = ivec2(floor(q)); vec2 f = fract(q); float n = 0., w = 0.; for (int k = 0; k < 4; k++){ ivec2 e = clamp(i + ivec2(k&1, k>>1), ivec2(0), textureSize(D,0)-1); uint d = texelFetch(D, e, 0).r; if (d > 0u){ float b = ((k&1)==1?f.x:1.-f.x)*((k>>1)==1?f.y:1.-f.y); n += b*(g(e) + cm(d)); w += b; } } return w > .25 ? max(n/w - h, 0.) : 0.; }
${RAMP}
${SHARE}
void main(){ vec2 q = p/res - .5; ivec2 i = ivec2(floor(q)); vec2 f = fract(q); float h = mix(mix(g(i),g(i+ivec2(1,0)),f.x), mix(g(i+ivec2(0,1)),g(i+ivec2(1,1)),f.x), f.y); float d = mix(depth(A,h), depth(B,h), mixed); o = paint(d, depth(C,h), float(texelFetch(Q, clamp(ivec2(p/res), ivec2(0), textureSize(Q,0)-1), 0).r), 1.)*inside(own)/max(1., total()); }`;
const SKY = `#version 300 es
precision highp float; in vec2 p; out vec4 o; uniform sampler2D A, B, E; uniform float mixed, side, strong, edge; uniform vec3 color[9]; uniform float from[9];
float cubic(sampler2D T, vec2 q){ vec2 z = vec2(textureSize(T,0)), i = floor(q-.5)+.5, f = q-i, w0 = f*(f*(-f+3.)-3.)+1., w1 = f*f*(3.*f-6.)+4., w2 = f*(f*(-3.*f+3.)+3.)+1., w3 = f*f*f, g0 = w0+w1, g1 = w2+w3, h0 = i-1.+w1/g0, h1 = i+1.+w3/g1; return (g0.y*(g0.x*texture(T,h0/z).r+g1.x*texture(T,vec2(h1.x,h0.y)/z).r)+g1.y*(g0.x*texture(T,vec2(h0.x,h1.y)/z).r+g1.x*texture(T,h1/z).r))/36.; }
void main(){ vec2 q = p/side + .5; float v = mix(cubic(A,q), cubic(B,q), mixed), near = texture(E, q/vec2(textureSize(E,0))).r; int k = -1; for (int i = 0; i < 9; i++) if (v >= from[i]) k = i; vec4 c = k < 0 ? vec4(0.) : vec4(color[k], 1.)*strong; float w = fwidth(v), l = 0.; for (int i = 0; i < 9; i++) l = max(l, 1.-smoothstep(.4,.9,abs(v-from[i])/max(w,1e-5))); c = mix(c, vec4(1.), l*edge*step(from[0]*.98,v)); o = c*near; }`;
function program(f) { const p = gl.createProgram(); for (const [t, s] of [[gl.VERTEX_SHADER, VERT], [gl.FRAGMENT_SHADER, f]]) { const h = gl.createShader(t); gl.shaderSource(h, s); gl.compileShader(h); if (!gl.getShaderParameter(h, gl.COMPILE_STATUS)) throw Error(gl.getShaderInfoLog(h)); gl.attachShader(p, h); } gl.bindAttribLocation(p, 0, 'a'); gl.linkProgram(p); const u = {}; for (let i = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); i--;) { const n = gl.getActiveUniform(p, i).name; u[n.replace('[0]', '')] = gl.getUniformLocation(p, n); } return {p, u}; }
function startGL() {
  gl = $('#wet').getContext('webgl2', {premultipliedAlpha: true, antialias: false, preserveDrawingBuffer: true}); if (!gl) return;
  P = {water: program(WATER), fine: program(FINE), sky: program(SKY), sheet: program(SHEET)}; const b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([0, 0, 1, 0, 0, 1, 1, 1]), gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0); gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA); gl.pixelStorei(gl.UNPACK_ALIGNMENT, 1);
}
function texture(inner, format, type, w, h, data, soft) { const t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t); gl.texImage2D(gl.TEXTURE_2D, 0, inner, w, h, 0, format, type, data); const f = soft ? gl.LINEAR : gl.NEAREST; gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, f); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, f); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE); return t; }
const byte1 = (w, h, d) => texture(gl.R8UI, gl.RED_INTEGER, gl.UNSIGNED_BYTE, w, h, d), byte2 = (w, h, d) => texture(gl.R16UI, gl.RED_INTEGER, gl.UNSIGNED_SHORT, w, h, d);
function groundTexture(b) { if (!gl) return null; const n = b.ground.length, a = new Uint8Array(2 * n); for (let i = 0; i < n; i++) { a[2 * i] = b.ground[i]; a[2 * i + 1] = b.pond[i >> 3] >> (7 - (i & 7)) & 1; } return {low: byte2(452, 452, b.low), G: texture(gl.RG8UI, gl.RG_INTEGER, gl.UNSIGNED_BYTE, 2252, 2252, a)}; }
/* 0 the quiet hour, 1 the first hour we show */
function hourTexture(b, h) { h = clamp(h, 0, b.hours - 1); if (!b.tex.has(h)) { if (b.tex.size > 8) { const [o, t] = [...b.tex].find(([q]) => q && Math.abs(q - h) > 1) || []; if (t) { gl.deleteTexture(t); b.tex.delete(o); } } const a = new Uint8Array(452 * 452); for (let i = 0, j = h; i < a.length; i++, j += b.hours) a[i] = b.depth[j]; b.tex.set(h, byte1(452, 452, a)); } return b.tex.get(h); }
function frameTexture(L, k) { k = clamp(k, 0, L.frames - 1); if (!L.tex.has(k)) { if (L.tex.size > 8) { const [o, t] = [...L.tex].find(([q]) => q && Math.abs(q - k) > 1); gl.deleteTexture(t); L.tex.delete(o); } const a = new Uint8Array(L.nx * L.ny); for (let i = 0, j = k; i < a.length; i++, j += L.frames) a[i] = L.depth[j]; L.tex.set(k, byte1(L.nx, L.ny, a)); } return L.tex.get(k); }
function quad(p, x, y, w, h, tex, nums) { gl.useProgram(p.p); const [mx, my] = mid(); gl.uniform4f(p.u.box, x - V.x, y - V.y, w, h); gl.uniform4f(p.u.view, 2 * V.s / W, 2 * V.s / H, 2 * mx / W - 1, 1 - 2 * my / H); Object.entries(tex).forEach(([n, t], i) => { gl.activeTexture(gl.TEXTURE0 + i); gl.bindTexture(gl.TEXTURE_2D, t); gl.uniform1i(p.u[n], i); }); for (const [n, v] of Object.entries(nums)) gl.uniform1f(p.u[n], v); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4); }
/* the number of an hour belongs to its middle; between two middles rain and water pass from one to the other */
function clockAt() { const t = Math.max(S.t - .5, 0), h = Math.floor(t); return [h, t - h]; }
function drawWet() {
  if (!gl) return; const st = S.storm; gl.viewport(0, 0, gl.canvas.width, gl.canvas.height); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT); if (!st) return; const [h, f] = clockAt(), last = st.hours - 1;
  if (S.on.rain || isTown()) { const sky = i => st.sky.get(clamp(i, 0, last)) || (st.sky.set(clamp(i, 0, last), texture(gl.R16F, gl.RED, gl.FLOAT, st.nx, st.ny, st.rainOf(clamp(i, 0, last)), true)), st.sky.get(clamp(i, 0, last))); const far = clamp((wide() - 9000) / 32000, 0, 1), p = P.sky; gl.useProgram(p.p); gl.uniform3fv(p.u.color, RAIN.flatMap(r => [1, 3, 5].map(i => parseInt(r[1].slice(i, i + 2), 16) / 255))); gl.uniform1fv(p.u.from, RAIN.map(r => r[0])); quad(p, st.corner[0] - 500, st.corner[1] - 500, st.nx * 1000, st.ny * 1000, {A: sky(h), B: sky(h + 1), E: st.edgeTex}, {mixed: f, side: 1000, strong: .13 + far * .655, edge: far * .43}); }
  if (!(S.on.water && isTown())) return; const m = S.t * 60, F = spotsInView(phone() ? .4 : .28).filter(L => m >= L.minute[0] && m <= L.minute.at(-1) + 10).slice(0, 8), w = gl.canvas.width, h0 = gl.canvas.height;
  if (!P.film || P.w !== w || P.h !== h0) { P.film && gl.deleteTexture(P.film); P.film = texture(gl.RGBA8, gl.RGBA, gl.UNSIGNED_BYTE, w, h0, null); P.frame ||= gl.createFramebuffer(); P.w = w; P.h = h0; gl.bindFramebuffer(gl.FRAMEBUFFER, P.frame); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, P.film, 0); }
  gl.bindFramebuffer(gl.FRAMEBUFFER, P.frame); gl.clear(gl.COLOR_BUFFER_BIT); gl.blendFunc(gl.ONE, gl.ONE); const share = (p, x, y, own) => { gl.useProgram(p.p); gl.uniform4fv(p.u.gap, [...Array(8).keys()].flatMap(k => { const L = F[k]; return L ? [L.x0 - x, L.y0 - y, L.x0 - x + 2 * L.nx, L.y0 - y + 2 * L.ny] : [1, 1, 0, 0]; })); if (own != null) gl.uniform1i(p.u.own, own); };
  F.forEach((L, k) => { const i = clamp((m - L.minute[0]) / 10, 0, L.frames - 1), a = Math.floor(i); share(P.fine, L.x0, L.y0, k); quad(P.fine, L.x0, L.y0, 2 * L.nx, 2 * L.ny, {G: L.G, Q: L.Q, A: frameTexture(L, a), B: frameTexture(L, a + 1), C: frameTexture(L, 0)}, {mixed: i - a, res: 2}); });
  for (const [i, j] of inView()) { const k = i + '_' + j, b = land.get(k)?.b, w = st.dry.has(k) ? null : want(water, k, () => waterBlock(k, st)); if (b && w) { share(P.water, b.x0, b.y0); quad(P.water, i * 9000, j * 9000, 9000, 9000, {low: b.tex.low, G: b.tex.G, A: hourTexture(w, h - st.first + 1), B: hourTexture(w, h - st.first + 2), C: hourTexture(w, 0)}, {mixed: f}); } }
  gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA); quad(P.sheet, V.x - W / V.s * 2, V.y - H / V.s * 2, W / V.s * 4, H / V.s * 4, {T: P.film}, {});
}

/* ---------- land and streets ---------- */
const cLand = $('#land').getContext('2d'), cOver = $('#over').getContext('2d'), cFall = $('#fall').getContext('2d');
const clean = c => { c.setTransform(DPR, 0, 0, DPR, 0, 0); c.clearRect(0, 0, W, H); };
const metres = (c, x0, y0) => c.setTransform(DPR * V.s, 0, 0, -DPR * V.s, DPR * X(x0), DPR * Y(y0));
const pathOf = (ps, close) => { const q = new Path2D(); for (const p of ps) { q.moveTo(p[0], p[1]); for (let i = 2; i < p.length; i += 2) q.lineTo(p[i], p[i + 1]); if (close) q.closePath(); } return q; };
const WIDE = [8.5, 13, 24];
function drawLand() {
  const c = cLand, A = OVER.about; clean(c); c.fillStyle = '#F1F0EB'; c.fillRect(0, 0, W, H); c.imageSmoothingQuality = 'high';
  c.drawImage(OVER.hills, X(A.x0), Y(A.y1), (A.x1 - A.x0) * V.s, (A.y1 - A.y0) * V.s); const near = isTown() ? inView(60) : [], B = [];
  for (const [i, j] of near) { const b = want(land, i + '_' + j, () => landBlock(i + '_' + j)); if (b) { B.push(b); c.drawImage(b.hills, X(b.x0) - .3, Y(b.y0 + 9000) - .3, 9000 * V.s + .6, 9000 * V.s + .6); } }
  metres(c, A.x0, A.y0); c.fillStyle = '#C3D9E8'; if (!(gl && S.on.water && V.s > .2 && S.storm)) { c.fill(OVER.p.lakes); c.strokeStyle = '#C3D9E8'; c.lineWidth = 1.1 / V.s; c.stroke(OVER.p.rivers); }      /* closer in, ponds and brooks come from the laser ground and the water itself */ c.lineCap = c.lineJoin = 'round';
  if (!isTown()) return; const least = 1.1 / V.s, casing = 2 / V.s;
  for (const k of [0, 1, 2]) for (const b of B) { metres(c, b.x0, b.y0); c.strokeStyle = '#CFD3D6'; c.lineWidth = Math.max(WIDE[k], least) + casing; c.stroke(b.street[k]); }
  for (const k of [0, 1, 2]) for (const b of B) { metres(c, b.x0, b.y0); c.strokeStyle = '#FFF'; c.lineWidth = Math.max(WIDE[k], least); c.stroke(b.street[k]); }
}

/* ---------- houses, closed roads, reports, names ---------- */
function halo(c, s, x, y, size, weight = 500, align = 'center', w = 3.4) { c.font = `${weight} ${size}px Inter,system-ui,sans-serif`; c.textAlign = align; c.lineJoin = 'round'; c.strokeStyle = 'rgba(255,255,255,.92)'; c.lineWidth = w; c.strokeText(s, x, y); c.fillStyle = INK; c.fillText(s, x, y); }
function screen(p, x0, y0, a = 0, b = p.length / 2 - 1) { const q = new Path2D(); q.moveTo(X(x0 + p[2 * a]), Y(y0 + p[2 * a + 1])); for (let i = a + 1; i <= b; i++) q.lineTo(X(x0 + p[2 * i]), Y(y0 + p[2 * i + 1])); return q; }
function mark(c, q, kind, w) { c.lineCap = 'round'; c.setLineDash([]); c.strokeStyle = '#FFF'; c.lineWidth = w + 3.2; c.stroke(q); c.strokeStyle = kind === 3 ? OLD : RED; c.lineWidth = w; if (kind === 1) { c.lineCap = 'butt'; c.setLineDash([w * .9, w * .9]); } c.stroke(q); c.setLineDash([]); }
/* the street in red between two bars, when it is wide enough to see */
function band(c, st, k, a, b, kind, w) {
  const p = st.line[k], q = screen(p, ...st.corner, a, b); c.lineCap = 'butt'; c.strokeStyle = '#FFF'; c.lineWidth = w + 5; c.stroke(q);
  if (kind === 1) { c.strokeStyle = RED; c.globalAlpha = .9; c.lineWidth = Math.min(w * .55, 9); c.setLineDash([6, 6]); c.stroke(q); c.setLineDash([]); c.globalAlpha = 1; return; }
  const ink = kind === 3 ? OLD : RED; c.strokeStyle = ink; c.globalAlpha = .59; c.lineWidth = w; c.stroke(q); c.globalAlpha = 1; c.lineWidth = 2.2; c.stroke(q);
  if ((b - a) * 2 * V.s < 26) return;
  for (const [i, j] of [[a, Math.min(a + 3, b)], [b, Math.max(b - 3, a)]]) { const x = X(st.corner[0] + p[2 * i]), y = Y(st.corner[1] + p[2 * i + 1]); let u = X(st.corner[0] + p[2 * j]) - x, v = Y(st.corner[1] + p[2 * j + 1]) - y; const d = Math.hypot(u, v) || 1, l = w / 2 + 5; u = -v / d * l; v = (X(st.corner[0] + p[2 * j]) - x) / d * l; c.lineCap = 'round'; for (const [col, wd] of [['#FFF', 9], [ink, 5.5]]) { c.strokeStyle = col; c.lineWidth = wd; c.beginPath(); c.moveTo(x - u, y - v); c.lineTo(x + u, y + v); c.stroke(); } }
}
const sees = (bb, pad = 10) => { const x0 = X(bb[0]), x1 = X(bb[2]), y0 = Y(bb[3]), y1 = Y(bb[1]); return x1 > -pad && x0 < W + pad && y1 > -pad && y0 < H + pad; };
function drawOver() {
  const c = cOver, A = OVER.about, st = S.storm; clean(c); c.lineJoin = 'round'; const town = isTown(), taken = panels(); S.hits = []; S.tags = [];
  if (!town) {
    c.save(); metres(c, A.x0, A.y0); c.fillStyle = 'rgba(241,240,235,.65)'; c.fill(OVER.p.outside, 'evenodd'); c.strokeStyle = 'rgba(51,64,77,.37)'; c.lineWidth = .7 / V.s; c.stroke(OVER.p.town);
    c.clip(OVER.p.out); if (V.s > .02) { c.strokeStyle = 'rgba(255,255,255,.8)'; c.lineWidth = 2.6 / V.s; c.stroke(OVER.p.mid); c.strokeStyle = 'rgba(93,107,120,.55)'; c.lineWidth = 1 / V.s; c.stroke(OVER.p.mid); }
    c.lineCap = 'round'; c.strokeStyle = 'rgba(255,255,255,.88)'; c.lineWidth = 3.8 / V.s; c.stroke(OVER.p.big); c.strokeStyle = '#5D6B78'; c.lineWidth = 1.6 / V.s; c.stroke(OVER.p.big); c.restore();
  } else {
    const up = clamp(V.s * 1.2, .5, 1), tall = V.s > .9;
    for (const [i, j] of inView(40)) { const b = land.get(i + '_' + j)?.b; if (!b || V.s < .12) continue; b.house.forEach((q, g) => { const x = b.x0 + g % 6 * 1500, y = b.y0 + (g / 6 | 0) * 1500; if (!q || !sees([x - 60, y - 60, x + 1560, y + 1560])) return; const at = (dx, dy, f, a) => { metres(c, b.x0, b.y0); c.translate(dx / V.s, -dy / V.s); c.globalAlpha = a; c.fillStyle = f; c.fill(q, 'evenodd'); c.globalAlpha = 1; };
      if (tall) for (let k = Math.round(4.6 * V.s); k > 0; k--) at(k * .32, k * .5, k > 1 ? '#8F8474' : '#9C907F', 1); else at(1.1 * up, 1.6 * up, '#2B3440', .24);
      at(0, 0, tall ? '#E9E3D9' : '#D9D0C4', 1); c.strokeStyle = tall ? '#A99D8C' : '#B9AD9D'; c.lineWidth = (tall ? .9 : .7 * up) / V.s; c.stroke(q); }); }
  }
  c.setTransform(DPR, 0, 0, DPR, 0, 0); if (!town) { c.save(); metres(c, A.x0, A.y0); c.strokeStyle = '#FFF'; c.lineWidth = 5 / V.s; c.stroke(OVER.p.out); c.strokeStyle = INK; c.lineWidth = 2 / V.s; c.stroke(OVER.p.out); c.restore(); }
  if (st && S.on.roads) town ? townRoads(c, st) : districtRoads(c, st);
  if (st && town && V.s > .1) for (const [x, y] of reports(c, st)) taken.push([X(x) - 11, Y(y) - 11, X(x) + 11, Y(y) + 11]);
  if (st && S.on.roads && layer().fine && V.s > .75 && !phone()) tags(c, layer(), taken);
  if (town && OVER.gapIn()) { c.save(); metres(c, A.x0, A.y0); c.clip(OVER.p.gap); c.setTransform(DPR, 0, 0, DPR, 0, 0); c.strokeStyle = 'rgba(82,96,110,.45)'; c.lineWidth = 1.2; c.beginPath(); for (let i = -H; i < W; i += 11) { c.moveTo(i, H); c.lineTo(i + H, 0); } c.stroke(); c.restore(); }      // no water was computed here
  if (town) V.s > .16 ? streetNames(c, taken) : placeNames(c, taken); else placeNames(c, taken);
}
function districtRoads(c, st) {
  const first = [], dot = new Path2D(); for (let r = 0; r < st.road.length; r++) { if (st.most[r] < 30 || st.isOld(r)) continue; const x = X(st.spot[2 * r]), y = Y(st.spot[2 * r + 1]); if (x < -9 || y < -9 || x > W + 9 || y > H + 9) continue; if (st.rank[r] && st.rank[r] <= S.top) first.push(r); else { dot.moveTo(x + 1.6, y); dot.arc(x, y, 1.6, 0, 7); } S.hits.push([x, y, r, st, 0]); }
  c.strokeStyle = 'rgba(255,255,255,.8)'; c.lineWidth = 1.4; c.stroke(dot); c.fillStyle = RED; c.fill(dot); const q = new Path2D();
  for (const r of first) for (const k of st.spansOf[r]) { if (st.deepest[k] < 30) continue; const p = st.line[k], n = p.length / 2 - 1, x = X(st.corner[0] + p[0]), y = Y(st.corner[1] + p[1]), u = X(st.corner[0] + p[2 * n]), v = Y(st.corner[1] + p[2 * n + 1]); if (Math.hypot(u - x, v - y) < 3.8) { const mx = (x + u) / 2, my = (y + v) / 2; q.moveTo(mx - 1.9, my); q.lineTo(mx + 1.9, my); } else { q.moveTo(x, y); for (let i = 1; i <= n; i += Math.max(1, Math.floor(1 / V.s / 2))) q.lineTo(X(st.corner[0] + p[2 * i]), Y(st.corner[1] + p[2 * i + 1])); q.lineTo(u, v); } }
  c.lineCap = 'round'; c.strokeStyle = '#FFF'; c.lineWidth = 6.4; c.stroke(q); c.strokeStyle = RED; c.lineWidth = 4; c.stroke(q);
  if (S.pick) { c.strokeStyle = INK; c.lineWidth = 2; c.beginPath(); c.arc(X(S.pick.x), Y(S.pick.y), 11, 0, 7); c.stroke(); }
}
function townRoads(c, st) {
  const F = spotsInView().filter(L => S.t * 60 >= L.minute[0] && S.t * 60 <= L.minute.at(-1) + 10), mids = (L, p) => { const l = L.line[p[0]], i = p[2] + p[3] >> 1; return [L.corner[0] + l[2 * i], L.corner[1] + l[2 * i + 1]]; }, wideRoad = V.s > .75;
  const all = [st, ...F].flatMap(L => L.byHour[L.index(S.t)].filter(p => sees(L.bb[p[0]]) && (L.fine || !F.some(f => inSpot(f, ...mids(L, p))))).map(p => [L, p]));
  for (const kind of [3, 1, 2]) for (const [L, p] of all) if (p[4] === kind) { const r = L.own[p[0]], w = WIDE[L.cls[r]] * V.s; if (kind === 1 && all.some(([M, o]) => M === L && o !== p && o[0] === p[0] && o[4] === 2 && o[2] <= p[2] && o[3] >= p[3])) continue; wideRoad ? band(c, L, p[0], p[2], p[3], kind, clamp(w, 7, 40)) : mark(c, screen(L.line[p[0]], ...L.corner, p[2], p[3]), kind, kind === 1 ? 4 : 5); S.hits.push([p[0], p[2], p[3], r, L]); }
}
/* a tag for the two longest closed pieces in a street view, beside the street and clear of the panels */
function tags(c, L, taken) {
  const seen = new Set(S.pick ? [S.pick.n] : []), dots = L.byHour[L.index(S.t)].flatMap(p => { const l = L.line[p[0]], o = []; for (let i = p[2]; i <= p[3]; i += 3) o.push([X(L.corner[0] + l[2 * i]), Y(L.corner[1] + l[2 * i + 1])]); return o; }); let n = 0;
  for (const p of L.byHour[L.index(S.t)].filter(p => p[4] === 2 && sees(L.bb[p[0]], -60)).sort((a, b) => b[3] - b[2] - a[3] + a[2])) {
    const name = L.nameOf(L.own[p[0]]); if (n > 1 || seen.has(name) || name === 'Unnamed road' || p[3] - p[2] < 15) continue; const l = L.line[p[0]], a = `${short(name)} closed, ${metre(2 * (p[3] - p[2] + 1))}`, b = `${cmText(p[5])} deep`; c.font = '600 12.5px Inter,sans-serif'; const w = c.measureText(a).width + 26, h = 42;
    let best = [1e9]; for (const f of [.5, .3, .7]) { const i = Math.round(p[2] + f * (p[3] - p[2])), x = X(L.corner[0] + l[2 * i]), y = Y(L.corner[1] + l[2 * i + 1]); if (x < 10 || y < 10 || x > W - 10 || y > H - 10 || hit([x - 2, y - 2, x + 2, y + 2], taken)) continue;
      for (let k = 0; k < 16; k++) for (const far of [70, 110, 150]) { const a = k * Math.PI / 8, u = x + Math.cos(a) * (far + w / 2) - w / 2, v = y + Math.sin(a) * far - h / 2, r = [u, v, u + w, v + h]; if (r[0] < 8 || r[1] < 8 || r[2] > W - 8 || r[3] > H - 150 || hit(r, taken)) continue; const cost = far / 12 + 6 * dots.filter(d => d[0] > r[0] - 9 && d[0] < r[2] + 9 && d[1] > r[1] - 9 && d[1] < r[3] + 9).length; if (cost < best[0]) best = [cost, r, x, y]; } }
    if (!best[1]) continue; const [, r, x, y] = best; taken.push([r[0] - 4, r[1] - 4, r[2] + 4, r[3] + 4]); S.tags.push(r); c.lineCap = 'round'; const q = [clamp(x, r[0] + 6, r[2] - 6), clamp(y, r[1] + 6, r[3] - 6)]; for (const [f, k] of [['#FFF', 4], [RED, 1.8]]) { c.strokeStyle = f; c.lineWidth = k; c.beginPath(); c.moveTo(x, y); c.lineTo(...q); c.stroke(); }
    c.save(); c.shadowColor = 'rgba(22,32,43,.35)'; c.shadowBlur = 10; c.shadowOffsetY = 2; c.fillStyle = '#FFF'; c.beginPath(); c.roundRect(r[0], r[1], w, h, 5); c.fill(); c.restore(); c.fillStyle = RED; c.fillRect(r[0], r[1] + 3, 3.5, h - 6); c.textAlign = 'left'; c.fillStyle = INK; c.fillText(a, r[0] + 13, r[1] + 18); c.font = '400 11.5px Inter,sans-serif'; c.fillStyle = '#52606E'; c.fillText(b, r[0] + 13, r[1] + 33); seen.add(name); n++;
  }
}
function reports(c, st) {
  const got = []; for (const a of st.reports) { const x = X(a.x), y = Y(a.y); if (x < -9 || y < -9 || x > W + 9 || y > H + 9 || got.some(g => Math.hypot(g[0] - a.x, g[1] - a.y) < 25)) continue; got.push([a.x, a.y]); const d = (r, f) => { c.fillStyle = f; c.beginPath(); c.moveTo(x, y - r); c.lineTo(x + r, y); c.lineTo(x, y + r); c.lineTo(x - r, y); c.fill(); }; d(9.9, '#FFF'); d(7.5, INK); c.strokeStyle = '#FFF'; c.lineCap = 'round'; c.lineWidth = 2; c.beginPath(); c.moveTo(x, y - 3.1); c.lineTo(x, y + .6); c.stroke(); c.fillStyle = '#FFF'; c.beginPath(); c.arc(x, y + 3.2, 1.2, 0, 7); c.fill(); }
  return got;
}
/* what the panels cover, so that no name hides there */
function panels() { const m = $('#map').getBoundingClientRect(); return ['#panel', '#key', '#time', '#layers', '#zoom', '#chip', '#scale'].map(q => $(q)).filter(e => e && e.offsetParent !== null && !e.hidden).map(e => { const r = e.getBoundingClientRect(); return [r.left - m.left, r.top - m.top, r.right - m.left, r.bottom - m.top]; }); }
const hit = (a, L) => L.some(b => a[0] < b[2] && a[2] > b[0] && a[1] < b[3] && a[3] > b[1]);
const BIG = ['Worcester', 'Leominster', 'Fitchburg', 'Framingham', 'Marlborough', 'Gardner', 'Milford', 'Southbridge', 'Webster', 'Groton', 'Natick', 'Clinton', 'Ayer', 'Uxbridge', 'Sturbridge', 'Barre', 'Winchendon', 'Westborough', 'Spencer'];
function placeNames(c, taken) { const T = [...OVER.about.towns].sort((a, b) => (BIG.indexOf(a.n) + 99) % 99 - (BIG.indexOf(b.n) + 99) % 99); for (const t of T) { const x = X(t.x), y = Y(t.y), k = BIG.indexOf(t.n), main = k >= 0 && k < 6, z = phone() ? (main ? 12.5 : 10.6) : main ? 13.5 : 11.2; c.font = `${main ? 600 : 500} ${z}px Inter,sans-serif`; const w = c.measureText(t.n).width / 2, b = [x - w - 3, y - z, x + w + 3, y + z * .35]; if (b[0] < 4 || b[2] > W - 4 || b[1] < 0 || hit(b, taken)) continue; taken.push(b); halo(c, t.n, x, y, z, main ? 600 : 500); } }
const short = n => { n = n.replace(/(\d)(St|Nd|Rd|Th)\b/, (_, d, t) => d + t.toLowerCase()).replace('(Route', '(Rte').replace('Street (', 'St (').replace('Road (', 'Rd (').replace('Avenue (', 'Ave ('); for (const [a, b] of [['Street', 'St'], ['Avenue', 'Ave'], ['Road', 'Rd'], ['Drive', 'Dr'], ['Lane', 'Ln'], ['Boulevard', 'Blvd'], ['Highway', 'Hwy'], ['Court', 'Ct'], ['Place', 'Pl'], ['Terrace', 'Ter'], ['Circle', 'Cir']]) if (n.endsWith(' ' + a)) return n.slice(0, -a.length) + b; return n; };
/* pieces of one street joined end to end, once for each block */
function joined(b) {
  if (b.joined) return b.joined; const G = new Map(); b.line.forEach((p, k) => { const n = b.names[b.name[k]]; if (n) (G.get(n) || G.set(n, {cars: 0, L: []}).get(n)).L.push(p); const g = G.get(n); if (g) g.cars = Math.max(g.cars, b.cars[k]); });
  for (const g of G.values()) { const E = new Map(), key = (p, i) => Math.round(p[i]) + ',' + Math.round(p[i + 1]); let L = g.L.map(p => Array.from(p)); for (let again = true, n = 0; again && n < 9; n++) { again = false; E.clear(); const out = []; for (let p of L) { let q; if ((q = E.get(key(p, 0))) && q !== p) { q = q.dead ? null : q; } if (q) { if (key(q, 0) === key(p, 0)) flip(q); if (key(q, q.length - 2) === key(p, 0)) { q.push(...p.slice(2)); E.set(key(q, q.length - 2), q); again = true; continue; } } const e = key(p, p.length - 2); if ((q = E.get(e)) && !q.dead) { flip(p); if (key(q, 0) === key(p, 0)) flip(q); if (key(q, q.length - 2) === key(p, 0)) { q.push(...p.slice(2)); E.set(key(q, q.length - 2), q); again = true; continue; } } out.push(p); E.set(key(p, 0), p); E.set(key(p, p.length - 2), p); } L = out; } g.L = L; }
  return b.joined = [...G].map(([n, g]) => ({n: short(n), cars: g.cars, L: g.L})).sort((a, b) => b.cars - a.cars);
}
const flip = p => { for (let i = 0, j = p.length - 2; i < j; i += 2, j -= 2) { [p[i], p[j]] = [p[j], p[i]]; [p[i + 1], p[j + 1]] = [p[j + 1], p[i + 1]]; } return p; };
function streetNames(c, taken) {
  const size = V.s > .9 ? 12.5 : 11, put = {}, gap = V.s > .9 ? 330 : 260; c.font = `500 ${size}px Inter,sans-serif`; let n = 0;
  for (const [i, j] of inView()) { const b = land.get(i + '_' + j)?.b; if (!b) continue;
    for (const g of joined(b)) { if (n > (phone() ? 40 : 110)) break; const w = c.measureText(g.n).width, P_ = put[g.n] ||= []; if (P_.length >= 2) continue;
      for (const p of g.L) { if (P_.length >= 2) break; let d = 0, on = false; const D = [0]; for (let k = 2; k < p.length; k += 2) { d += Math.hypot(p[k] - p[k - 2], p[k + 1] - p[k - 1]) * V.s; D.push(d); } if (d < w + 12) continue; const at = t => { let k = 1; while (k < D.length - 1 && D[k] < t) k++; const f = (t - D[k - 1]) / (D[k] - D[k - 1] || 1); return [X(b.x0 + p[2 * k - 2] + f * (p[2 * k] - p[2 * k - 2])), Y(b.y0 + p[2 * k - 1] + f * (p[2 * k + 1] - p[2 * k - 1]))]; };
        const T = []; for (let t = 0; t + w + 4 < d; t += Math.max(14, d / 60)) T.push(t); T.sort((u, v) => Math.abs(u + w / 2 - d / 2) - Math.abs(v + w / 2 - d / 2));
        for (const t of T) { const u = at(t), v = at(t + w + 4), l = Math.hypot(v[0] - u[0], v[1] - u[1]); if (l < (w + 4) * .955) continue; const x = (u[0] + v[0]) / 2, y = (u[1] + v[1]) / 2; let a = Math.atan2(v[1] - u[1], v[0] - u[0]); if (a > Math.PI / 2) a -= Math.PI; if (a <= -Math.PI / 2) a += Math.PI; const hx = Math.abs(Math.cos(a)) * w / 2 + 7, hy = Math.abs(Math.sin(a)) * w / 2 + 7, r = [x - hx, y - hy, x + hx, y + hy]; if (r[0] < 6 || r[1] < 6 || r[2] > W - 6 || r[3] > H - 6 || hit(r, taken) || P_.some(z => Math.hypot(z[0] - x, z[1] - y) < gap)) continue; taken.push(r); P_.push([x, y]); c.save(); c.translate(x, y); c.rotate(a); halo(c, g.n, 0, size * .36, size, 500, 'center', 3); c.restore(); n++; on = true; break; } if (on && P_.length >= 2) break; } } }
}

/* ---------- which way the water runs, in a street view and close to the ground ---------- */
let RUN = [], runKey = '';
function soften(a, w, h, r) { const b = new Float32Array(a.length); for (let pass = 0; pass < 2; pass++) { for (let y = 0; y < h; y++) { let t = 0; for (let x = -r; x < w; x++) { if (x + r < w) t += a[y * w + x + r]; if (x - r - 1 >= 0) t -= a[y * w + x - r - 1]; if (x >= 0) b[y * w + x] = t; } } for (let x = 0; x < w; x++) { let t = 0; for (let y = -r; y < h; y++) { if (y + r < h) t += b[(y + r) * w + x]; if (y - r - 1 >= 0) t -= b[(y - r - 1) * w + x]; if (y >= 0) a[y * w + x] = t / (2 * r + 1) ** 2; } } } return a; }
/* depth and level (cm) of the water at one place, from the arrays, as the graphics card draws it; null where dry */
function waterAt(x, y, F, hour) {
  const L = F.find(L => inSpot(L, x, y)); if (L) { const i = (x - L.x0) / 2 | 0, j = (y - L.y0) / 2 | 0, d = CM[L.depth[(j * L.nx + i) * L.frames + L.index(S.t)]]; return d ? [d, L.level[j * L.nx + i] + d] : null; }
  const k = Math.floor(x / 9000) + '_' + Math.floor(y / 9000), b = land.get(k)?.b, w = water.get(k)?.b; if (!b || !w) return null; const u = x - b.x0, v = y - b.y0, g = b.ground[(Math.floor(v / 4) + 1) * 2252 + Math.floor(u / 4) + 1]; if (g === 255) return null; const own = (Math.floor(v / 20) + 1) * 452 + Math.floor(u / 20) + 1, p = u / 20 + .5, q = v / 20 + .5, i = p | 0, j = q | 0, f = p - i, e = q - j, h = clamp(hour - S.storm.first + 1, 0, w.hours - 1); let n = 0, t = 0; const four = [[j * 452 + i, (1 - f) * (1 - e)], [j * 452 + i + 1, f * (1 - e)], [(j + 1) * 452 + i, (1 - f) * e], [(j + 1) * 452 + i + 1, f * e]]; for (const [o, c] of four) { const d = w.depth[o * w.hours + h]; if (d) { n += c * (b.low[o] + CM[d]); t += c; } }
  if (t < .05) return null; const m = n / t; let l = 0; for (const [o, c] of four) { const d = w.depth[o * w.hours + h]; l += c * (d ? b.low[o] + CM[d] : b.low[o] ? Math.min(b.low[o], m) : m); } const d = l - b.low[own] - 4 * g; return d > 6 ? [d, l] : null;
}
function findRuns() {
  const st = S.storm; if (!st || !nearStreet() || !S.on.water) { RUN = []; runKey = ''; return; } const key = [V.x, V.y, V.s, clockTime(), spotsInView().length, water.size].join(); if (key === runKey) return; runKey = key;
  const F = spotsInView(), r = Math.max(2, 2.6 / V.s), [x0, y1] = ground(0, 0), w = Math.ceil(W / V.s / r), h = Math.ceil(H / V.s / r), n = w * h, D = new Float32Array(n), A = new Float32Array(n), M = new Float32Array(n), hour = Math.floor(S.t); let base = 0;
  for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { const q = waterAt(x0 + (i + .5) * r, y1 - (j + .5) * r, F, hour); if (q) { base ||= q[1]; const k = j * w + i; D[k] = q[0] / 100; A[k] = (q[1] - base) / 100; M[k] = 1; } }
  const wet = M.slice(), rad = Math.max(2, Math.round(6 / r)); soften(A, w, h, rad); soften(M, w, h, rad); for (let k = 0; k < n; k++) A[k] = M[k] > .02 ? A[k] / M[k] : 0;
  const U = new Float32Array(n), Z = new Float32Array(n); for (let j = 1; j < h - 1; j++) for (let i = 1; i < w - 1; i++) { const k = j * w + i; if (!(wet[k] && wet[k - 1] && wet[k + 1] && wet[k - w] && wet[k + w]) || D[k] < .04) continue; const gx = (A[k + 1] - A[k - 1]) / 2 / r, gy = (A[k + w] - A[k - w]) / 2 / r, sl = Math.hypot(gx, gy); if (sl < 1e-6) continue; const v = Math.min(D[k] ** (2 / 3) * Math.sqrt(sl) / .045, 2.5); U[k] = -gx / sl * v; Z[k] = -gy / sl * v; }
  const cell = Math.max(3, Math.round(15 / V.s / r)), used = new Set(), out = []; let seed = 7; const rnd = () => (seed = seed * 16807 % 2147483647) / 2147483647, most = phone() ? 110 : 260;
  for (let g = 0; g < 7000 && out.length < most; g++) { let x = rnd() * w, y = rnd() * h, k = (y | 0) * w + (x | 0), q = Math.hypot(U[k], Z[k]); if (q < .12 || used.has((y / cell | 0) * 999 + (x / cell | 0))) continue; const P_ = [[x, y]]; let v = 0; for (let c = 0; c < 70; c++) { k = (y | 0) * w + (x | 0); q = Math.hypot(U[k], Z[k]); if (!(q > .08)) break; v += q; x += U[k] / q * .6; y += Z[k] / q * .6; P_.push([x, y]); if (P_.length * .6 * r * V.s > 16 + 40 * Math.min(v / P_.length, 1.4)) break; } if (P_.length * .6 * r * V.s < 13) continue; for (const [a, b] of P_) used.add((b / cell | 0) * 999 + (a / cell | 0)); const line = P_.filter((_, i) => i % 2 === 0 || i === P_.length - 1).map(([a, b]) => [x0 + a * r, y1 - b * r]); out.push({p: line, v: v / P_.length, at: rnd()}); }
  RUN = out;
}
function drawRuns(c, dt) {
  c.lineCap = c.lineJoin = 'round'; const faint = new Path2D(), head = new Path2D(), tail = new Path2D();
  for (const l of RUN) { if (!calmMotion) l.at = (l.at + dt * (.35 + .5 * l.v)) % 1; const Q = l.p.map(([x, y]) => [X(x), Y(y)]), n = Q.length - 1, t = calmMotion ? n : l.at * n, i = Math.min(t | 0, n - 1), f = t - i, x = Q[i][0] + f * (Q[i + 1][0] - Q[i][0]), y = Q[i][1] + f * (Q[i + 1][1] - Q[i][1]), a = Math.atan2(Q[i + 1][1] - Q[i][1], Q[i + 1][0] - Q[i][0]); faint.moveTo(...Q[0]); for (let k = 1; k <= n; k++) faint.lineTo(...Q[k]); tail.moveTo(...Q[Math.max(0, i - (n * .4 | 0))]); for (let k = Math.max(0, i - (n * .4 | 0)); k <= i; k++) tail.lineTo(...Q[k]); tail.lineTo(x, y); const u = Math.cos(a), w = Math.sin(a); head.moveTo(x + 4.6 * u, y + 4.6 * w); head.lineTo(x - 1.4 * u - 3 * w, y - 1.4 * w + 3 * u); head.lineTo(x - 1.4 * u + 3 * w, y - 1.4 * w - 3 * u); head.closePath(); }
  c.strokeStyle = 'rgba(255,255,255,.3)'; c.lineWidth = 1.4; c.stroke(faint); c.strokeStyle = 'rgba(255,255,255,.75)'; c.lineWidth = 1.6; c.stroke(tail); c.fillStyle = 'rgba(255,255,255,.95)'; c.fill(head);
}

/* ---------- the rain at one place, and what moves on the map ---------- */
let raf = 0, before = 0;
function rainAt(x, y, t = S.t - .5) { const st = S.storm; if (!st) return 0; const u = clamp((x - st.corner[0]) / 1000, 0, st.nx - 1.001), v = clamp((y - st.corner[1]) / 1000, 0, st.ny - 1.001), i = u | 0, j = v | 0, f = u - i, g = v - j, h = Math.floor(t = Math.max(t, 0)), one = k => { const q = clamp(k, 0, st.hours - 1) * st.nx * st.ny + j * st.nx + i, R = st.rain; return (R[q] * (1 - f) * (1 - g) + R[q + 1] * f * (1 - g) + R[q + st.nx] * (1 - f) * g + R[q + st.nx + 1] * f * g) / 10; }; return one(h) * (1 - t + h) + one(h + 1) * (t - h); }
function drawMoving(now) {
  const c = cFall, dt = Math.min(.05, (now - before) / 1000 || 0); before = now; clean(c); if (RUN.length && nearStreet() && S.on.water) drawRuns(c, dt);
  for (const r of S.tags || []) c.clearRect(r[0], r[1], r[2] - r[0], r[3] - r[1]);
  raf = requestAnimationFrame(tick);
}
let lastDraw = 0;
function tick(now) { if (S.play && S.storm) { const dt = Math.min(.1, (now - lastTick) / 1000); S.t += dt * (layer().fine ? .45 : isTown() ? 1.1 : 2.2); if (S.t >= S.storm.last + .999) { S.t = S.storm.last + .5; setPlay(false); } moved(true); } lastTick = now; drawMoving(now); }
let lastTick = 0;

/* ---------- the storm file ---------- */
async function openStorm(id, keep) {
  const m = LIST.find(s => s.id === id); $('#wait').classList.remove('done'); const b = await unpack(`${DATA}s_${id}/storm.bin`), a = b.about, [ny, nx] = a.net, st = {...m, ...a, ny, nx}; if (S.storm) { S.storm.sky.forEach(t => gl?.deleteTexture(t)); water.forEach(e => e.b?.tex.forEach(t => gl.deleteTexture(t))); water.clear(); spots.forEach(e => { if (!e.b) return; gl.deleteTexture(e.b.G); e.b.Q && gl.deleteTexture(e.b.Q); e.b.tex.forEach(t => gl.deleteTexture(t)); }); spots.clear(); }
  st.spots = m.spots ? await fetch(`${DATA}s_${id}/spots.json`).then(r => r.json()).catch(() => []) : [];
  st.rain = unrow(b.rain, nx); st.rainOf = h => Float32Array.from(st.rain.subarray(h * nx * ny, (h + 1) * nx * ny), v => v / 10); st.heavy = Float32Array.from(b.heavy, v => v / 10); st.sky = new Map(); st.edgeTex = gl && texture(gl.R8, gl.RED, gl.UNSIGNED_BYTE, nx, ny, b.edge, true); st.dry = new Set(a.dry.map(([i, j]) => i + '_' + j));
  Object.assign(st, {at: new Map(Array.from(b.road, (id, r) => [id, r])), road: b.road, cls: b.cls, cars: b.cars, rank: b.rank, spot: b.spot, own: b.span_road, townOf: r => a.towns[b.town[r]], nameOf: r => a.names[b.name[r]] || 'Unnamed road'}); const nh = b.cm.length / b.road.length; st.nh = nh; st.cm = Float32Array.from(unrow(b.cm, nh)); st.most = Float32Array.from(b.road, (_, r) => Math.max(...st.cm.subarray(r * nh, (r + 1) * nh)));
  /* roads that already held 30 cm when the page begins, and to which the storm adds less than 30 cm: not closed by this storm. They are drawn in gray, not counted, and the list closes up behind them */
  st.old = new Set(); for (let r = 0; r < b.road.length; r++) { const c = st.cm[r * nh + a.first]; if (c >= 30 && st.most[r] - c < 30) st.old.add(b.road[r]); }
  st.rank = new Uint16Array(b.road.length); Array.from(b.road.keys()).filter(r => b.rank[r] && !st.old.has(b.road[r])).sort((u, v) => b.rank[u] - b.rank[v]).forEach((r, i) => st.rank[r] = i + 1); st.deep -= [...st.old].length; st.isOld = r => st.old.has(b.road[r]);
  st.line = lines(b.span_n, b.span_xy, 10); shapeSpans(st, b.piece, nh); st.ids = b.road; aside(st, st); st.cmAt = (r, i) => st.cm[r * nh + i]; st.timeOf = i => i - .5; st.index = t => clamp(Math.floor(t) + 1, 0, nh - 1);
  const at = new Date(a.t0.slice(0, 13) + ':00:00Z'); st.time = h => new Date(+at + h * 36e5); S.storm = st; S.pick = null; if (!keep) S.t = (m.show ?? st.first) + .5; $('#repkey').hidden = !st.reports.length; $('#oldkey').hidden = !st.old.size; $('#storm b').textContent = st.title; $('#storm span').textContent = st.sub; header(); $('#wait').classList.add('done'); moved();
}
const WEEK = new Intl.DateTimeFormat('en-US', {timeZone: 'America/New_York', weekday: 'short'}), FMT = o => new Intl.DateTimeFormat('en-US', {timeZone: 'America/New_York', ...o}), HOUR = FMT({hour: 'numeric'}), MINUTE = FMT({hour: 'numeric', minute: '2-digit'}), CLOCK = FMT({weekday: 'short', hour: 'numeric', minute: '2-digit'}), DAY = FMT({weekday: 'short', month: 'short', day: 'numeric'}), H24 = FMT({hour: 'numeric', hourCycle: 'h23'});
const clock = d => CLOCK.format(d).replace(',', ''), day = d => DAY.format(d).replace(',', '');

/* ---------- the strip: rain bars, closed road, the clock ---------- */
/* the hours on the strip: the whole storm, or those of the open street view */
function range() { const st = S.storm, L = layer(), a = L.fine ? Math.max(st.first, Math.floor(L.minute[0] / 60)) : st.first, b = L.fine ? Math.min(st.last, Math.ceil(L.minute.at(-1) / 60) - 1) : st.last; return L.fine && S.t >= a && S.t < b + 1 ? [a, b] : [st.first, st.last]; }
function seen(st) { if (!isTown()) return null; const L = layer(), [from, to] = range(), n = to - from + 1, o = new Float32Array(L.fine ? n * 6 : n); o.from = from; if (L.fine) { o.each = 6; L.byHour.forEach((A, i) => { const h = Math.floor(L.timeOf(i) * 6 + .01) - from * 6; if (h >= 0 && h < n * 6) o[h] = Math.max(o[h], A.reduce((a, p) => a + (p[4] === 2 && sees(L.bb[p[0]], 0) ? 2 * (p[3] - p[2] + 1) : 0), 0)); }); return o; } for (let h = 0; h < n; h++) for (const p of st.byHour[h + from + 1] || []) if (p[4] === 2 && sees(st.bb[p[0]], 0)) o[h] += 2 * (p[3] - p[2] + 1); return o; }
function drawStrip() {
  const e = $('#strip'), st = S.storm, w = e.clientWidth, h = e.clientHeight; if (!st || !w) return; if (e.width !== w * DPR | 0 || e.height !== h * DPR | 0) { e.width = w * DPR | 0; e.height = h * DPR | 0; } const c = e.getContext('2d'); c.setTransform(DPR, 0, 0, DPR, 0, 0); c.clearRect(0, 0, w, h); const [first, last] = range(), n = last - first + 1, b = w / n, town = isTown(), wet = town && S.wet?.from === first ? S.wet : null, font = (s, k = 600) => c.font = `${k} ${s}px Inter,sans-serif`;
  const road = phone() ? 'Closed road' : 'Closed road in view', bars = Array.from({length: n}, (_, i) => town ? rainAt(V.x, V.y, i + first) : st.heavy[i + first]), hw = town ? (phone() ? 19 : 26) : 0, by = h - 24 - hw - (hw ? 6 : 0), bh = by - 30, mx = Math.max(10, ...bars); font(11.5); c.fillStyle = INK; const head = phone() ? 'Rain, mm/h' : town ? 'Rain here, mm per hour' : 'Heaviest rain in the District, mm per hour', far = clamp(S.t - first, 0, n) * b < c.measureText(head).width + 66; c.textAlign = far ? 'right' : 'left'; c.fillText(head, far ? w : 0, 20);
  bars.forEach((v, i) => { const k = rainClass(v), t = v > .1 ? Math.max(1.5, bh * (v / mx) ** .6) : 1.5; c.fillStyle = k >= 0 ? RAIN[k][1] : '#DDE2E7'; c.beginPath(); c.roundRect(i * b + .8, by - t, Math.max(b - 1.6, 1), t, 2); c.fill(); }); c.fillStyle = '#DDE2E7'; c.fillRect(0, by, w, .8);
  if (wet) { const y0 = by + 6 + hw, m = Math.max(...wet, 1); c.beginPath(); c.moveTo(0, y0); wet.forEach((v, i) => c.lineTo((i + .5) * b / (wet.each || 1), y0 - (hw - 2) * v / m)); c.lineTo(w, y0); c.closePath(); c.globalAlpha = .8; c.fillStyle = RED; c.fill(); c.globalAlpha = 1; c.fillStyle = '#DDE2E7'; c.fillRect(0, y0, w, .8); font(11.5); c.textAlign = 'left'; c.lineWidth = 3; c.strokeStyle = '#FFF'; c.strokeText(road, 0, by + 18); c.fillStyle = RED; c.fillText(road, 0, by + 18); }
  const every = [1, 2, 3, 6, 12].find(k => k * b > 62) || 24; let free = -9; for (let i = 0; i < n; i++) { const d = st.time(i + first), g = +H24.format(d) % 24; if (g % every) continue; const x = i * b; c.fillStyle = '#6B7986'; c.fillRect(x, h - 22, .8, 4); c.textAlign = x > 22 ? 'center' : 'left'; font(10.5, g ? 500 : 600); c.fillStyle = g ? '#52606E' : INK; const t = g ? HOUR.format(d) : day(d), m = c.measureText(t).width, l = x > 22 ? x - m / 2 : x; if (x < w - 26 && (!g || l > free)) { c.fillText(t, x, h - 7); free = l + m + 6; } }
  const x = clamp(S.t - first, 0, n) * b, s = clock(st.time(clockTime())); c.fillStyle = INK; c.fillRect(x - 1, 25, 2, h - 47); font(11.5); const z = c.measureText(s).width / 2 + 8, px = clamp(x, z, w - z); c.beginPath(); c.roundRect(px - z, 8, 2 * z, 20, 8); c.fill(); c.fillStyle = '#FFF'; c.textAlign = 'center'; c.fillText(s, px, 22); e.setAttribute('aria-valuetext', s); e.setAttribute('aria-valuemin', first); e.setAttribute('aria-valuemax', st.last); e.setAttribute('aria-valuenow', Math.floor(S.t));
}

/* ---------- panels ---------- */
const metre = m => m >= 1000 ? (m / 1000).toFixed(1) + ' km' : Math.round(m) + ' m', cmText = v => v >= 255 ? (v / 100).toFixed(1) + ' m' : Math.round(v) + ' cm';
/* the hours or frames of a layer that the page shows */
const shown = (L, h) => L.fine || h > S.storm.first && h <= S.storm.last + 1;
function streets(L) {      // every street with a closed piece in view at any time: length and depth for each hour, or ten minutes in a street view
  const o = new Map(); L.byHour.forEach((A, h) => { if (shown(L, h)) for (const p of A) if (p[4] === 2 && sees(L.bb[p[0]], 0)) { const r = L.own[p[0]], n = L.nameOf(r) + '|' + L.townOf(r); let s = o.get(n); if (!s) o.set(n, s = {name: L.nameOf(r), town: L.townOf(r), r, k: p[0], m: {}, cm: 0, own: new Set()}); s.own.add(r); const now = h === L.index(S.t) ? 1e5 : 0, z = now + p[3] - p[2]; if (z > (s.z || 0)) { s.z = z; s.k = p[0]; s.r = r; } s.m[h] = (s.m[h] || 0) + 2 * (p[3] - p[2] + 1); s.cm = Math.max(s.cm, p[5]); } }); return o;
}
/* water that has not moved for the last six hours: it stands in a low spot, and nothing in the model takes it away */
function stands(L, R) { const b = L.fine ? L.nh - 1 : S.storm.last + 1, n = L.fine ? 36 : 6, d = i => Math.max(0, ...[...R].map(r => L.cmAt(r, i))), v = Array.from({length: n}, (_, k) => d(b - k)); return b > n && Math.min(...v) >= 30 && Math.max(...v) - Math.min(...v) <= 3; }
/* from when to when; the weekday as soon as another day comes in */
function spanText(L, hs, R) {
  const st = S.storm, a = Math.min(...hs), b = Math.max(...hs), from = L.fine ? L.timeOf(Math.max(a - 1, 0)) : a - 1, to = L.fine ? L.timeOf(b) : b, T0 = st.time(from), T1 = st.time(to), days = DAY.format(T0) !== DAY.format(T1), z = (d, w) => (w ? WEEK.format(d) + ' ' : '') + (L.fine ? MINUTE : HOUR).format(d), early = a <= (L.fine ? 0 : st.first + 1) ? 'before ' : '', head = early + z(T0, to - from > 24);
  if (b < (L.fine ? L.nh - 1 : st.last + 1)) return `${head} to ${z(T1, days)}`; return early ? `since before ${z(T0, true)}` : R && stands(L, R) ? `${z(T0, true)} on, then stands` : `${z(T0, true)} to the end`;
}
function townHere() { let best; for (const t of OVER.about.towns) { const d = Math.hypot(t.x - V.x, t.y - V.y); if (OVER.inTown(t.n, V.x, V.y)) return t.n; if (!best || d < best[0]) best = [d, t.n]; } return best[0] < 9000 ? best[1] : 'Outside District 3'; }
function panel() {
  const st = S.storm, e = $('#panel'); if (!st) return; const keep = e.scrollTop; let h;
  if (S.pick) h = piecePanel(st); else if (isTown()) h = townPanel(st); else h = districtPanel(st);
  if (document.body.classList.contains('one') !== !!S.pick) size(); e.innerHTML = h; e.scrollTop = keep; if (S.pick) drawCurve(st);
}
function districtPanel(st) {
  const n = S.top > 1e4 ? st.deep : Math.min(S.top, st.deep), C = {}; for (let r = 0; r < st.road.length; r++) if (st.most[r] >= 30 && !st.isOld(r) && (S.top > 1e4 || (st.rank[r] && st.rank[r] <= S.top))) C[st.townOf(r)] = (C[st.townOf(r)] || 0) + 1; const T = Object.entries(C).sort((a, b) => b[1] - a[1]), most = T[0]?.[1] || 1, fc = st.kind === 'forecast', shown = S.all ? T : T.slice(0, 9);
  return `<h2>All of District 3</h2><p class="sub">${st.lead ? esc(st.lead) : fc ? 'The whole 48 hours, by the worst water we expect' : 'The whole storm, by the worst water computed'}</p><div class="big"><b>${n.toLocaleString('en-US')}</b><div><strong>${S.top > 1e4 ? 'roads with deep water' : fc ? 'roads most likely to close' : 'roads most likely closed'}</strong><span>${S.top > 1e4 ? '30 cm or more somewhere on them' : st.deep.toLocaleString('en-US') + ' have deep water somewhere'}</span></div></div><div class="seg" data-top>${[[50, 'Top 50'], [150, 'Top 150'], [1e5, 'All']].map(([v, t]) => `<button data-n="${v}" aria-selected="${S.top === v}">${t}</button>`).join('')}</div><p class="cap"><b>By town</b><span>${S.top > 1e4 ? 'of all of them' : 'of the top ' + S.top}</span></p><div class="towns">${shown.map(([t, k]) => `<button data-town="${esc(t)}"><span>${esc(t)}</span><b>${k}</b><i style="--w:${100 * k / most}%"></i></button>`).join('')}</div>${T.length > shown.length ? `<button class="more" data-all>${T.length - shown.length} more town${T.length - shown.length === 1 ? "" : "s"}</button>` : ''}<p class="foot">Closed means 30 cm (1 ft) of water or more somewhere on the road. The model marks more roads than really close, so trust the order more than the number. ${st.old.size ? `${st.old.size} more held water before the storm: gray, not counted. ` : ''}${esc(st.note || '')}</p>`;
}
function townPanel(st) {
  const L = layer(), h = L.index(S.t), o = [...streets(L).entries()], plain = a => a[1].name === 'Unnamed road', now = o.filter(([, s]) => s.m[h]).sort((a, b) => plain(a) - plain(b) || b[1].m[h] - a[1].m[h]), tot = now.reduce((a, [, s]) => a + s.m[h], 0), later = o.filter(([, s]) => !s.m[h]).sort((a, b) => Math.max(...Object.values(b[1].m)) - Math.max(...Object.values(a[1].m))), n = S.all ? 200 : 8;
  const li = ([k, s], v) => `<button data-road="${esc(k)}"><b>${esc(short(s.name))}</b><b>${v ? metre(v) : metre(Math.max(...Object.values(s.m)))}</b><span>${spanText(L, Object.keys(s.m).map(Number), s.own)}</span><span>up to ${cmText(s.cm)} deep</span></button>`;
  return `<h2>${esc(townHere())}</h2><p class="sub">${esc(clock(st.time(clockTime())))}</p><div class="big"><b>${metre(tot)}</b><div><strong>of road closed now</strong><span>${now.length ? `on ${now.length} street${now.length === 1 ? '' : 's'} ` : ''}in this view</span></div></div>${now.length ? `<p class="cap" style="border-top:.8px solid var(--line);padding-top:11px;margin-top:0"><b>Closed now</b><span>closed piece</span></p><div class="list">${now.slice(0, n).map(a => li(a, a[1].m[h])).join('')}</div>` : ''}${now.length > n ? `<button class="more" data-all>${now.length - n} more street${now.length - n === 1 ? "" : "s"}</button>` : later.length ? `<p class="cap"><b>At another hour</b><span>longest piece</span></p><div class="list">${later.slice(0, Math.max(3, n - now.length)).map(a => li(a)).join('')}</div>` : ''}${o.length ? '' : `<p class="sub">No road in this view gets 30 cm of water or more in this ${st.kind === 'forecast' ? 'forecast' : 'storm'}.</p>`}<p class="foot">${L.fine ? 'Water on 2 m squares, with buildings as walls. Opening times are rough: low city streets empty too slowly in the model.' : `Water on 20 m squares, without buildings${st.spots.length ? `; in the ${st.spots.length} likeliest places on 2 m squares, with them` : ''}. Opening times are rough: low city streets empty too slowly in the model.`}</p>`;
}
/* the roads of one layer that belong to the chosen street */
function group(L) { const p = S.pick; if (p.key !== L) { p.key = L; p.R = new Set(); L.own.forEach((r, k) => { if (L.nameOf(r) === p.n && L.townOf(r) === p.t && (p.n !== 'Unnamed road' || L.ids[r] === p.id) && Math.hypot((L.bb[k][0] + L.bb[k][2]) / 2 - p.x, (L.bb[k][1] + L.bb[k][3]) / 2 - p.y) < 1500) p.R.add(r); }); } return p.R; }
function piecePanel(st) {
  let L = layer(); if (!group(L).size) L = st; const R = group(L), h = L.index(S.t), A = L.byHour[h].filter(p => R.has(L.own[p[0]])), shut = A.filter(p => p[4] === 2), was = [...R].some(r => st.old.has(L.ids[r])), risk = A.some(p => p[4] === 1) && !shut.length, all = L.byHour.flatMap((A, h) => shown(L, h) && A.some(p => p[4] === 2 && R.has(L.own[p[0]])) ? [h] : []), any = [...R], deep = i => Math.max(0, ...any.map(r => L.cmAt(r, i))), now = deep(h), most = Math.max(...L.byHour.map((_, i) => deep(i))), len = shut.reduce((a, p) => a + 2 * (p[3] - p[2] + 1), 0), big = shut.sort((a, b) => b[3] - b[2] - a[3] + a[2])[0], ends = big && between(L, big), row = (a, b) => b ? `<dt>${a}</dt><dd>${esc(b)}</dd>` : '', rank = Math.min(...any.map(r => { const i = st.at.get(L.ids[r]); return i != null && st.rank[i] || 1e6; }));
  return `<button class="back" data-back>&lsaquo; ${isTown() ? 'Closings in this view' : 'All of District 3'}</button><div class="row"><h2>${esc(short(S.pick.n))}</h2><span class="tag ${shut.length ? '' : risk ? 'r' : 'o'}">${shut.length ? 'Closed now' : was ? 'Old water' : risk ? 'Risky now' : 'Open now'}</span></div><p class="sub">${esc(S.pick.t)}</p><div class="three"><p><b>${len ? metre(len) : 'none'}</b>closed now</p><p><b>${cmText(now)}</b>deepest now</p><p><b>${all.length ? spanText(L, all, R).split(' to ')[0] : 'never'}</b>closed ${shut.length ? 'since' : 'from'}</p></div><dl>${row('Closed piece', len ? metre(len) + (shut.length > 1 ? ` in ${shut.length} parts` : '') : '')}${row('Between', ends)}${row('Deepest now', cmText(now))}${row('Deepest', cmText(most) + (all.length ? '' : ', never closed'))}${row('Closed from', all.length ? spanText(L, all, R) : '')}${row('Cars a day', any.length ? Math.max(...any.map(r => L.cars[r])).toLocaleString('en-US') : '')}${row('On the list', rank <= 500 ? `number ${rank} of ${st.deep.toLocaleString('en-US')}` : '')}</dl><h3>Water on this street, cm</h3><canvas id="curve"></canvas><div class="two"><button data-worst>Go to worst ${L.fine ? 'time' : 'hour'}</button><button data-share>Share this place</button></div>${was ? '<p class="foot">Water stood here before this storm, and the storm adds less than 30 cm. It is probably not real: the model drains low streets too slowly. So this street is not counted as closed.</p>' : ''}${all.length && stands(L, R) ? '<p class="foot">At the end the water stands in a low spot. The model has nothing there that pumps or drains it away, so the street may open sooner.</p>' : ''}${L.fine ? '<p class="foot">Computed on 2 m squares, with buildings as walls. Opening times are rough: low city streets empty too slowly in the model.</p>' : ''}`;
}
/* the streets nearest to both ends of a piece */
function between(L, p) { const l = L.line[p[0]], own = L.nameOf(L.own[p[0]]), end = i => { const x = L.corner[0] + l[2 * i], y = L.corner[1] + l[2 * i + 1]; let best = [220, '']; const b = land.get(Math.floor(x / 9000) + '_' + Math.floor(y / 9000))?.b; if (b) b.line.forEach((q, k) => { const n = b.names[b.name[k]]; if (!n || n === own) return; for (let i = 0; i < q.length; i += 2) { const d = Math.hypot(b.x0 + q[i] - x, b.y0 + q[i + 1] - y); if (d < best[0]) best = [d, n]; } }); return best[1]; }; return [...new Set([end(p[2]), end(p[3])])].filter(Boolean).map(short).join(' and '); }
function drawCurve(st) {
  const e = $('#curve'); if (!e) return; let L = layer(); if (!group(L).size) L = st; const R = [...group(L)], w = e.clientWidth, h0 = e.clientHeight; e.width = w * DPR; e.height = h0 * DPR; const c = e.getContext('2d'); c.scale(DPR, DPR);
  const I = L.fine ? [...L.minute.keys()] : Array.from({length: st.last - st.first + 1}, (_, i) => st.first + i + 1), d = I.map(i => Math.max(0, ...R.map(r => L.cmAt(r, i)))), t0 = L.timeOf(I[0]), t1 = L.timeOf(I.at(-1)), h = h0 - 22, top = Math.max(60, Math.ceil(Math.max(...d) / 20) * 20 + 10), x = t => 30 + (w - 30) * (t - t0) / (t1 - t0), y = v => h - h * v / top, on = y(30), T = (s, a, b, f, al = 'right', k = 400) => { c.font = `${k} 11px Inter,sans-serif`; c.textAlign = al; c.fillStyle = f; c.fillText(s, a, b); };
  S.curve = [t0, t1]; c.fillStyle = 'rgba(200,16,46,.063)'; c.fillRect(30, 0, w - 30, on); c.beginPath(); c.moveTo(30, h); d.forEach((v, i) => c.lineTo(x(L.timeOf(I[i])), y(v))); c.lineTo(w, h); c.closePath(); c.fillStyle = 'rgba(52,128,222,.275)'; c.fill(); c.beginPath(); d.forEach((v, i) => c[i ? 'lineTo' : 'moveTo'](x(L.timeOf(I[i])), y(v))); c.strokeStyle = '#14509E'; c.lineWidth = 2.2; c.lineJoin = 'round'; c.stroke(); c.setLineDash([4, 3]); c.strokeStyle = RED; c.lineWidth = 1.2; c.beginPath(); c.moveTo(30, on); c.lineTo(w, on); c.stroke(); c.setLineDash([]);
  T('30', 24, on + 4, RED, 'right', 600); T('0', 24, h + 2, '#52606E'); T(top - 10, 24, y(top - 10) + 4, '#52606E'); T('closed', w - 6, 14, RED, 'right', 600); const every = [1, 2, 3, 6, 12, 24].find(k => k * (w - 30) / (t1 - t0) > 46); for (let t = Math.ceil(t0); t <= t1; t++) if (+H24.format(st.time(t)) % 24 % every === 0) T(HOUR.format(st.time(t)), clamp(x(t), 44, w - 16), h + 17, '#52606E', 'center');
  const at = clamp(S.t, t0, t1), i = L.index(S.t), v = d[I.indexOf(i)] ?? 0; c.fillStyle = INK; c.fillRect(x(at) - .7, 0, 1.4, h); c.fillStyle = '#FFF'; c.beginPath(); c.arc(x(at), y(v), 4.5, 0, 7); c.fill(); c.fillStyle = INK; c.beginPath(); c.arc(x(at), y(v), 3.4, 0, 7); c.fill();
}

/* ---------- around the map ---------- */
function header() { $('#mode').innerHTML = [['forecast', 'Forecast'], ['replay', 'Storm replay']].map(([k, t]) => `<button role="tab" data-kind="${k}" aria-selected="${S.storm.kind === k}"${LIST.some(s => s.kind === k) ? '' : ' disabled title="Still being computed"'}>${t}${LIST.some(s => s.kind === k) ? '' : ' <small>soon</small>'}</button>`).join(''); $('#storms').innerHTML = LIST.filter(s => s.kind === S.storm.kind).map(s => `<li role="option" data-storm="${esc(s.id)}" aria-selected="${s.id === S.storm.id}"><b>${esc(s.title)}</b><span>${esc(s.sub)}</span></li>`).join(''); }
function furniture() {
  const st = S.storm; if (!st) return; const town = isTown(), mm = town ? rainAt(V.x, V.y) : 0, chip = $('#chip'); chip.hidden = !town; if (town) { const k = rainClass(mm); chip.children[0].style.background = k < 0 ? '#EEF0F2' : RAIN[k][1]; chip.children[1].textContent = `${mm < 10 && mm >= .5 ? mm.toFixed(1) : Math.round(mm)} mm/h`; chip.children[2].textContent = k < 0 ? 'No rain' : WORDS[k] + ' rain'; }
  const nowE = $('#now'); nowE.hidden = !town || mm < .5; if (!nowE.hidden) { const j = rainClass(mm), lim = [...RAIN.map(r => r[0]), 100]; nowE.style.left = (j + clamp((mm - lim[j]) / (lim[j + 1] - lim[j]), 0, 1)) / 9 * 100 + '%'; }
  const L = [10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000, 20000].filter(m => m * V.s < (phone() ? 90 : 130)).pop() || 10; $('#scale i').style.width = L * V.s + 'px'; $('#scale span').textContent = L >= 1000 ? L / 1000 + ' km' : L + ' m';
  const lost = town && inView().filter(([i, j]) => st.dry.has(i + '_' + j) || water.get(i + '_' + j)?.lost).length, waiting = town && inView().some(([i, j]) => !land.get(i + '_' + j)?.b && !land.get(i + '_' + j)?.lost), n = $('#note'), s = !gl ? 'This browser cannot draw the water. Roads and rain figures still work.' : waiting ? 'Loading this place' : lost || town && OVER.gapIn() ? 'The water has not been computed in the hatched part of this view.' : ''; n.hidden = !s; n.textContent = s;
  $('#layers').querySelectorAll('button').forEach(b => { const k = b.dataset.k; b.setAttribute('aria-pressed', S.on[k] && (k !== 'water' || town)); b.hidden = k === 'rain' && town; });
}
let due = 0, full = 0;
function draw() { if (!due) due = requestAnimationFrame(() => { due = 0; drawLand(); drawWet(); drawOver(); furniture(); }); }
/* the clock or the view has moved: draw now, count again when it rests */
function moved(clockOnly) { if (!clockOnly) draw(); else { drawWet(); if (clockTime() !== S.hour) { drawOver(); panel(); } furniture(); } S.hour = clockTime(); drawStrip(); clearTimeout(full); full = setTimeout(() => { S.wet = S.storm && seen(S.storm); drawStrip(); if (!S.play) panel(); findRuns(); tidy(); link(); }, clockOnly ? 160 : 180); }
function setPlay(v) { S.play = v; $('#tri').toggleAttribute('hidden', v); $('#two').toggleAttribute('hidden', !v); $('#play').setAttribute('aria-label', v ? 'Pause' : 'Play the storm'); }
let flight;
function fly(x, y, s, ms = 700) { cancelAnimationFrame(flight); if (calmMotion) ms = 0; const a = {...V}, t0 = performance.now(), z = Math.log(s / a.s), far = Math.hypot(x - a.x, y - a.y) * Math.min(a.s, s) / Math.max(W, 1), dip = far > 1.5 ? Math.min(2.2, Math.log(far)) : 0; const go = now => { const u = ms ? clamp((now - t0) / ms, 0, 1) : 1, e = u * u * (3 - 2 * u); V.s = a.s * Math.exp(z * e - dip * Math.sin(Math.PI * u)); const k = z ? (Math.exp(z * e) - 1) / (Math.exp(z) - 1) * Math.exp(z * (1 - e)) : e; V.x = a.x + (x - a.x) * clamp(z > 0 ? k : e, 0, 1); V.y = a.y + (y - a.y) * clamp(z > 0 ? k : e, 0, 1); if (u === 1) Object.assign(V, {x, y, s}); moved(); if (u < 1) flight = requestAnimationFrame(go); }; go(t0); }
function home(ms) { const b = OVER.box, w = phone() ? W - 24 : W - 700, h = phone() ? H - sheet() - 60 : H - 175, s = Math.min(Math.max(w, 300) / (b[2] - b[0]), Math.max(h, 200) / (b[3] - b[1])); S.pick = null; fly((b[0] + b[2]) / 2, (b[1] + b[3]) / 2, s, ms); }
function select(L, r, k) {
  const q = L.bb[k ?? L.spansOf[r].reduce((a, b) => L.deepest[b] > L.deepest[a] ? b : a)]; S.pick = {n: L.nameOf(r), t: L.townOf(r), id: L.ids[r], x: (q[0] + q[2]) / 2, y: (q[1] + q[3]) / 2}; S.up = false; size(); const R = group(L), b = [q[0], q[1], q[2], q[3]];
  L.own.forEach((o, k) => { const z = L.bb[k]; if (R.has(o) && L.deepest[k] >= 30 && Math.hypot((z[0] + z[2]) / 2 - S.pick.x, (z[1] + z[3]) / 2 - S.pick.y) < 420) { b[0] = Math.min(b[0], z[0]); b[1] = Math.min(b[1], z[1]); b[2] = Math.max(b[2], z[2]); b[3] = Math.max(b[3], z[3]); } }); const s = clamp(Math.min(W * (phone() ? .8 : .42) / (b[2] - b[0] + 60), H * .42 / (b[3] - b[1] + 60)), .7, 1.95);
  if (!L.byHour[L.index(S.t)].some(p => p[4] === 2 && R.has(L.own[p[0]]))) worst(L); fly((b[0] + b[2]) / 2, (b[1] + b[3]) / 2, s, 900);
}
function worst(L = layer()) { if (!group(L).size) L = S.storm; let b = [-1, 0]; L.byHour.forEach((_, i) => { const v = Math.max(...[...group(L)].map(r => L.cmAt(r, i))); if (v > b[0]) b = [v, i]; }); S.t = clamp(L.timeOf(b[1]), S.storm.first, S.storm.last + .99); moved(true); panel(); }
function under(px, py) { if (!S.storm || !S.hits) return null; let best = [phone() ? 26 : 12, null]; for (const q of S.hits) { let d; if (!q[4]) d = Math.hypot(q[0] - px, q[1] - py); if (q[4]) { const L = q[4], p = L.line[q[0]]; d = 1e9; for (let i = q[1]; i <= q[2]; i++) d = Math.min(d, Math.hypot(X(L.corner[0] + p[2 * i]) - px, Y(L.corner[1] + p[2 * i + 1]) - py)); } if (d < best[0]) best = [d, q[4] ? [q[4], q[3], q[0]] : [q[3], q[2]]]; } return best[1]; }
/* the address keeps the storm, the middle of the map, its width in metres and the minute of the storm */
const link = () => { const st = S.storm; if (!st) return; const h = `#${st.id}-${Math.round(V.x)}-${Math.round(V.y)}-${Math.round(wide())}-${Math.round(S.t * 60)}`; if (h !== location.hash) try { history.replaceState(null, '', h); } catch { } };
function size() { document.body.style.setProperty('--sheet', sheet() + 'px'); $('#panel').classList.toggle('up', S.up); document.body.classList.toggle('one', !!S.pick); const m = $('#map'); W = m.clientWidth; H = m.clientHeight; DPR = Math.min(devicePixelRatio || 1, 2); for (const c of m.querySelectorAll('canvas')) if (c.width !== Math.round(W * DPR) || c.height !== Math.round(H * DPR)) { c.width = Math.round(W * DPR); c.height = Math.round(H * DPR); } }

/* ---------- hands ---------- */
function hands() {
  const m = $('#map'), F = new Map(); let gone = 0, pinch = 0, was;
  const zoomAt = (k, px, py) => { const [x, y] = ground(px, py), s = clamp(V.s * k, .003, 4); V.s = s; const [a, b] = ground(px, py); V.x += x - a; V.y += y - b; const o = OVER.box; V.x = clamp(V.x, o[0] - 2e4, o[2] + 2e4); V.y = clamp(V.y, o[1] - 2e4, o[3] + 2e4); moved(); };
  m.addEventListener('pointerdown', e => { if (e.target.closest('.card,#layers')) return; m.setPointerCapture(e.pointerId); F.set(e.pointerId, [e.offsetX, e.offsetY]); gone = 0; cancelAnimationFrame(flight); was = null; m.classList.add('drag'); });
  m.addEventListener('pointermove', e => { const r = m.getBoundingClientRect(), p = [e.clientX - r.left, e.clientY - r.top], o = F.get(e.pointerId); if (!o) { if (e.pointerType === 'mouse') m.classList.toggle('hit', !e.target.closest('.card,#layers') && under(...p) != null); return; } if (F.size === 1) { gone += Math.hypot(p[0] - o[0], p[1] - o[1]); if (gone > 5) { V.x -= (p[0] - o[0]) / V.s; V.y += (p[1] - o[1]) / V.s; moved(); } } F.set(e.pointerId, p); if (F.size === 2) { gone = 99; const [a, b] = [...F.values()], d = Math.hypot(a[0] - b[0], a[1] - b[1]), c = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]; if (was) { V.x -= (c[0] - was[1]) / V.s; V.y += (c[1] - was[2]) / V.s; zoomAt(d / was[0], ...c); } was = [d, ...c]; } });
  const up = e => { if (!F.delete(e.pointerId)) return; was = null; if (!F.size) m.classList.remove('drag'); if (e.type === 'pointerup' && gone <= 5) { const r = m.getBoundingClientRect(), k = under(e.clientX - r.left, e.clientY - r.top); if (k) select(...k); } }; m.addEventListener('pointerup', up); m.addEventListener('pointercancel', up);
  m.addEventListener('wheel', e => { if (e.target.closest('.card')) return; e.preventDefault(); const r = m.getBoundingClientRect(); zoomAt(Math.exp(-clamp(e.deltaY * (e.deltaMode ? 30 : 1), -200, 200) * .0022), e.clientX - r.left, e.clientY - r.top); }, {passive: false});
  m.addEventListener('dblclick', e => { if (!e.target.closest('.card')) { const r = m.getBoundingClientRect(), [x, y] = ground(e.clientX - r.left, e.clientY - r.top); fly(x, y, Math.min(4, V.s * 2.5), 450); } });
  const zoomBy = k => fly(V.x, V.y, clamp(V.s * k, .003, 4), 260); $('#in').onclick = () => zoomBy(1.8); $('#out').onclick = () => zoomBy(1 / 1.8);
  m.addEventListener('keydown', e => { const d = {ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, 1], ArrowDown: [0, -1]}[e.key]; if (d) { V.x += d[0] * 90 / V.s; V.y += d[1] * 90 / V.s; moved(); e.preventDefault(); } if (e.key === '+' || e.key === '=') zoomBy(1.8); if (e.key === '-') zoomBy(1 / 1.8); if (e.key === ' ') { setPlay(!S.play); e.preventDefault(); } });
  $('#play').onclick = () => { if (S.t >= S.storm.last + .45) S.t = S.storm.first; setPlay(!S.play); };
  const s = $('#strip'); let hold = false, span = null; const to = e => { const r = s.getBoundingClientRect(), st = S.storm; const [a, b] = span || range(), u = clamp((e.clientX - r.left) / r.width, 0, .9999) * (b - a + 1); S.t = a + (layer().fine ? Math.floor(u * 6) / 6 + .01 : Math.floor(u) + .5); moved(true); panel(); }; s.addEventListener('pointerdown', e => { hold = true; span = range(); s.setPointerCapture(e.pointerId); setPlay(false); to(e); }); s.addEventListener('pointermove', e => hold && to(e)); s.addEventListener('pointerup', () => { hold = false; span = null; }); s.addEventListener('pointercancel', () => { hold = false; span = null; });
  let on = null; const drag = e => { const [r, a, b] = on; S.t = clamp(a + (b - a) * clamp((e.clientX - r.left - 30) / (r.width - 30), 0, 1), S.storm.first, S.storm.last + .99); setPlay(false); moved(true); panel(); };      // the curve moves the clock too
  $('#panel').addEventListener('pointerdown', e => { if (e.target.id !== 'curve' || !S.curve) return; on = [e.target.getBoundingClientRect(), ...S.curve]; drag(e); e.preventDefault(); }); addEventListener('pointermove', e => on && drag(e)); for (const k of ['pointerup', 'pointercancel']) addEventListener(k, () => on = null);
  s.addEventListener('keydown', e => { const d = {ArrowLeft: -1, ArrowRight: 1, PageUp: -6, PageDown: 6}[e.key]; if (d) { setPlay(false); S.t = layer().fine ? clamp(S.t + d / 6, S.storm.first, S.storm.last + .99) : clamp(Math.floor(S.t) + d, S.storm.first, S.storm.last) + .5; moved(true); panel(); e.preventDefault(); } });
  $('#panel').addEventListener('click', e => { const b = e.target.closest('button'), d = b?.dataset; if (!b) return; if (d.n) { S.top = +d.n; S.all = false; draw(); panel(); } if (d.town) { const t = OVER.about.towns.find(t => t.n === d.town); S.all = false; if (t) busiest(t); } if ('all' in d) { S.all = true; S.up = true; size(); panel(); } if (d.road) { const L = layer(), s = streets(L).get(d.road); if (s) select(L, s.r, s.k); } if ('back' in d) { S.pick = null; S.up = false; size(); if (nearStreet()) fly(V.x, V.y, W / (phone() ? 2200 : 4100), 700); panel(); draw(); } if ('worst' in d) worst(); if ('share' in d) { link(); navigator.clipboard?.writeText(location.href).then(() => b.textContent = 'Link copied', () => b.textContent = 'Copy the address'); } });
  $('#layers').addEventListener('click', e => { const b = e.target.closest('button'); if (b) { S.on[b.dataset.k] = !S.on[b.dataset.k]; draw(); } }); $('#key').addEventListener('click', () => { if (phone()) { $('#key').classList.toggle('open'); draw(); } });
  $('#mode').addEventListener('click', e => { const b = e.target.closest('button'); if (b && b.dataset.kind !== S.storm.kind) { const s = LIST.find(s => s.kind === b.dataset.kind); if (s) { setPlay(false); openStorm(s.id).then(() => home(0)); } } });
  const menu = (b, l) => { l.hidden = !l.hidden; b.setAttribute('aria-expanded', !l.hidden); const r = b.getBoundingClientRect(); l.style.left = r.left + 'px'; l.style.width = r.width + 'px'; }; $('#storm').onclick = e => { e.stopPropagation(); menu($('#storm'), $('#storms')); }; $('#storms').onclick = e => { const l = e.target.closest('li'); if (l) { setPlay(false); openStorm(l.dataset.storm).then(() => home(0)); } }; document.addEventListener('click', e => { if (!e.target.closest('#storms')) $('#storms').hidden = true; if (!e.target.closest('#find,#found')) $('#found').hidden = true; });
  const q = $('#q'), f = $('#found'); let cur = 0, got = []; const look = async () => { NAMES ||= (await unpack(DATA + 'map/names.bin')).names; const T = OVER.about.towns, s = q.value.trim().toLowerCase(); cur = 0; if (s.length < 2) { f.hidden = true; return; } const [a, b] = s.split(/\s*,\s*/), full = n => n.toLowerCase(); got = [...T.filter(t => full(t.n).startsWith(a) && !b).map(t => ({t: t.n, s: 'Town', town: t})), ...NAMES.filter(n => (full(n[0]).startsWith(a) || full(short(n[0])).startsWith(a)) && (!b || full(T[n[1]].n).startsWith(b))).sort((x, y) => x[0].length - y[0].length || y[4] - x[4]).slice(0, 12).map(n => ({t: n[0], s: T[n[1]].n, x: n[2], y: n[3]}))].slice(0, 12); f.innerHTML = got.map((g, i) => `<li role="option" data-i="${i}" aria-selected="${!i}"><b>${esc(g.t)}</b><span>${esc(g.s)}</span></li>`).join('') || '<li><span>Nothing in District 3 has this name</span></li>'; f.hidden = false; }; const pick = i => { const g = got[i]; if (!g) return; f.hidden = true; q.blur(); q.value = ''; S.pick = null; g.town ? fly(g.town.x, g.town.y, W / (phone() ? 3500 : 6000), 900) : fly(g.x, g.y, 1, 900); }; q.addEventListener('input', look); q.addEventListener('keydown', e => { if (e.key === 'Enter') pick(cur); if (e.key === 'Escape') { f.hidden = true; q.blur(); } if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { cur = clamp(cur + (e.key === 'ArrowDown' ? 1 : -1), 0, got.length - 1); [...f.children].forEach((l, i) => l.setAttribute('aria-selected', i === cur)); e.preventDefault(); } }); f.onclick = e => { const l = e.target.closest('li'); if (l?.dataset.i) pick(+l.dataset.i); };
  $('#home').onclick = e => { e.preventDefault(); home(); };
  const g = $('#grip'); let y0 = null; g.addEventListener('pointerdown', e => { y0 = e.clientY; g.setPointerCapture(e.pointerId); }); g.addEventListener('pointerup', e => { if (y0 == null) return; const d = e.clientY - y0; S.up = Math.abs(d) < 8 ? !S.up : d < 0; y0 = null; size(); moved(); });
  new ResizeObserver(() => { size(); moved(); }).observe(m); addEventListener('hashchange', fromLink);
}
/* a town opens on the part of it with the most closed road */
function busiest(t) { const st = S.storm, C = new Map(); st.line.forEach((p, k) => { const r = st.own[k]; if (st.townOf(r) !== t.n || st.deepest[k] < 30) return; const b = st.bb[k], q = Math.round((b[0] + b[2]) / 2400) + ',' + Math.round((b[1] + b[3]) / 2400), g = C.get(q) || C.set(q, [0, 0, 0]).get(q), w = p.length * (st.rank[r] && st.rank[r] <= 150 ? 4 : 1); g[0] += w; g[1] += w * (b[0] + b[2]) / 2; g[2] += w * (b[1] + b[3]) / 2; }); const g = [...C.values()].sort((a, b) => b[0] - a[0])[0]; fly(g ? g[1] / g[0] : t.x, g ? g[2] / g[0] : t.y, W / (phone() ? 2200 : 4100), 1000); }
async function fromLink() { const a = location.hash.slice(1).split('-'), id = a[0], m = LIST.find(s => s.id === id), v = a.slice(1).map(Number); if (!m) return false; if (S.storm?.id !== id) await openStorm(id); if (v.length >= 3 && v.every(Number.isFinite)) { Object.assign(V, {x: v[0], y: v[1], s: clamp(W / v[2], .003, 4)}); if (v.length > 3) S.t = clamp(v[3] / 60, S.storm.first, S.storm.last + .99); moved(); return true; } home(0); return true; }

async function start() {
  $('#rainkey').innerHTML = '<div id="now" hidden></div>' + RAIN.map(r => `<i style="background:${r[1]}"></i>`).join('') + RAIN.map(r => `<em>${String(r[0]).replace(/^0/, '')}</em>`).join('').replace('.5<', '0.5<') + ['.02', '.04', '.1', '.2', '.3', '.4', '.6', '1', '2 in/h'].map(t => `<u>${t}</u>`).join('') + [['Light', 2], ['Moderate', 2], ['Heavy', 2], ['Very heavy', 2], ['Extreme', 1]].map(([t, n]) => `<s style="grid-column:span ${n}">${t}</s>`).join('');
  $('#layers').innerHTML = [['rain', 'Rain', '#6A35B0'], ['water', 'Water', '#3480DE'], ['roads', 'Closed roads', RED]].map(([k, t, c]) => `<button data-k="${k}" aria-pressed="true" style="--c:${c}"><i></i>${t}</button>`).join(''); const g = document.createElement('div'); g.id = 'grip'; document.body.append(g);
  size(); startGL(); [LIST, OVER] = await Promise.all([fetch(DATA + 'storms.json').then(r => r.json()), unpack(DATA + 'map/over.bin')]); const A = OVER.about, L = k => OVER[k] ? lines(OVER[k + '_n'], OVER[k], 1) : [], gap = L('gap'), town = L('town'), out = L('out'); OVER.p = {lakes: pathOf(L('lakes'), true), rivers: pathOf(L('rivers')), big: pathOf(L('big')), mid: pathOf(L('mid')), town: pathOf(town, true), out: pathOf(out, true), gap: pathOf(gap, true)}; OVER.gapIn = () => gap.some(p => { let b = [1e9, 1e9, -1e9, -1e9]; for (let i = 0; i < p.length; i += 2) b = [Math.min(b[0], p[i]), Math.min(b[1], p[i + 1]), Math.max(b[2], p[i]), Math.max(b[3], p[i + 1])]; return sees([b[0] + A.x0, b[1] + A.y0, b[2] + A.x0, b[3] + A.y0], 0); }); const o = OVER.p.outside = new Path2D(); o.rect(-1e6, -1e6, 3e6, 3e6); o.addPath(OVER.p.out);
  OVER.box = [1e9, 1e9, -1e9, -1e9]; for (let i = 0; i < out[0].length; i += 2) { const x = out[0][i] + A.x0, y = out[0][i + 1] + A.y0; OVER.box = [Math.min(OVER.box[0], x), Math.min(OVER.box[1], y), Math.max(OVER.box[2], x), Math.max(OVER.box[3], y)]; }
  OVER.inTown = (n, x, y) => { x -= A.x0; y -= A.y0; let on = false; town.forEach((p, k) => { if (A.towns[A.town_of[k]].n !== n) return; for (let i = 0, j = p.length - 2; i < p.length; j = i, i += 2) if (p[i + 1] > y !== p[j + 1] > y && x < (p[j] - p[i]) * (y - p[i + 1]) / (p[j + 1] - p[i + 1]) + p[i]) on = !on; }); return on; };
  hands(); if (!await fromLink()) { await openStorm(LIST[0].id); home(0); } document.fonts?.ready.then(() => moved()); requestAnimationFrame(tick); window.ready = true;
}
start().catch(e => { console.error(e); $('#wait span').textContent = 'The map could not be opened. Please load the page again.'; });
