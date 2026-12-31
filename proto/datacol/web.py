"""Shared polite fetcher for the data-collection work: robots.txt first, one request a second per host, generic client name, no retries on refusals."""
import re, time, threading, urllib.parse as up, urllib.robotparser as rp, requests
UA = 'flood-research-bot/1.0 (academic flood research; follows robots.txt)'
_rob, _last, _lk = {}, {}, threading.Lock()


def robots(host, scheme='https'):
    if host in _rob: return _rob[host]
    p = rp.RobotFileParser(); txt, st = '', None
    try:
        r = requests.get(f'{scheme}://{host}/robots.txt', headers={'User-Agent': UA}, timeout=25); st = r.status_code; txt = r.text if st == 200 else ''
    except Exception as e: st = type(e).__name__
    if st == 200 and '<html' not in txt[:500].lower(): p.parse(txt.splitlines())
    elif st in (401, 403) or not isinstance(st, int) or st >= 500: p.disallow_all = True      # refused or unreachable: treat as no
    else: p.allow_all = True
    p.modified(); _rob[host] = (p, st, txt); return _rob[host]


def allowed(url):
    h = up.urlsplit(url).netloc; p, st, _ = robots(h); return p.can_fetch(UA, url)


def get(url, timeout=40, force=False, **kw):
    """GET if robots allow. Returns response or a string saying why not."""
    h = up.urlsplit(url).netloc
    if not force and not allowed(url): return f'robots:{robots(h)[1]}'
    d = robots(h)[0].crawl_delay(UA) or 1.0; d = min(float(d), 30)
    with _lk: w = max(0, _last.get(h, 0) + d - time.time()); _last[h] = time.time() + w
    time.sleep(w)
    try: r = requests.get(url, headers={'User-Agent': UA}, timeout=timeout, **kw)
    except Exception as e: return type(e).__name__
    return r


A = re.compile(r'<a\b[^>]*?href\s*=\s*["\']([^"\'#]+)[^>]*>(.*?)</a>', re.I | re.S)
def links(html, base):
    out = []
    for h, t in A.findall(html):
        t = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', t)).strip()
        try: out.append((up.urljoin(base, h.strip()), t[:120]))
        except ValueError: pass
    return out


def text(html):
    html = re.sub(r'(?is)<(script|style|noscript)\b.*?</\1>', ' ', html); return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', html)).strip()
