"""Opens the page in Chromium and saves pictures of it. look.txt, one line per picture: name | width x height x sharpness | address after # | script to run first (may be empty).
-> shots/<name>.jpg and shots/log.txt with every error and how long the page took."""
import functools, http.server, threading, time
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).parent; OUT = HERE / 'shots'; OUT.mkdir(exist_ok=True); [f.unlink() for f in OUT.glob('*')]


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


srv = http.server.ThreadingHTTPServer(('127.0.0.1', 8123), functools.partial(Quiet, directory=str(HERE / 'page'))); threading.Thread(target=srv.serve_forever, daemon=True).start(); log = []
if '# with tend.json' in (HERE / 'look.txt').read_text(): (HERE / 'page/data/tend.json').write_bytes((HERE / 'tend/tend.json').read_bytes())      # the list waits outside the page until it is wanted there
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome', args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    for line in (HERE / 'look.txt').read_text().splitlines():
        if not line.strip() or line.startswith('#'): continue
        name, size, address, script = ([s.strip() for s in line.split('|', 3)] + [''] * 3)[:4]; w, h, s = (size.split('x') + ['1'])[:3]; phone = int(w) < 760
        c = b.new_context(viewport=dict(width=int(w), height=int(h)), device_scale_factor=float(s), is_mobile=phone, has_touch=phone, timezone_id='America/New_York'); g = c.new_page(); g.on('console', lambda m, n=name: log.append(f'{n} {m.type}: {m.text}') if m.type in ('error', 'warning', 'log') else None); g.on('pageerror', lambda e, n=name: log.append(f'{n} ERROR {e}'))
        t = time.time()
        try:
            g.goto('http://127.0.0.1:8123/index.html' + (('#' + address) if address else '')); g.wait_for_function('window.ready === true', timeout=60000); log.append(f'{name} open after {time.time() - t:.1f} s'); g.wait_for_function("document.querySelector('#note').hidden || !document.querySelector('#note').textContent.startsWith('Loading')", timeout=60000); g.wait_for_function("document.querySelector('#panel h2')", timeout=20000); g.wait_for_timeout(700)
            for q in [q for q in script.split(';;') if q.strip()]: r = g.evaluate(q); g.wait_for_timeout(1500); r is not None and log.append(f'{name} -> {str(r)[:400]}')
            g.wait_for_timeout(1200); g.evaluate('cancelAnimationFrame(raf)')      # the falling rain would keep a slow test machine busy for ever
        except Exception as e: log.append(f'{name} FAILED {str(e)[:300]}')
        try: g.screenshot(path=str(OUT / f'{name}.jpg'), type='jpeg', quality=72, timeout=90000); log.append(f'{name} taken after {time.time() - t:.1f} s')
        except Exception as e: log.append(f'{name} NO PICTURE {str(e)[:200]}')
        c.close()
    b.close()
(OUT / 'log.txt').write_text('\n'.join(log)); print('\n'.join(log))
