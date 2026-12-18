"""NOAA Atlas 14 Vol. 10 (Northeast) precipitation-frequency grids, clipped to the District 3 box, in millimetres.
Data only (audit Step 3 item 5); nothing in the model reads it yet.  Source: https://hdsc.nws.noaa.gov/pub/hdsc/data/ne/ (partial-duration
series, files ne{T}yr{DUR}a.zip, ASCII grids; values are 1/1000 inch per the NA14 grid metadata, checked below against the 10-yr 1-h value
already used in the repo, 43 mm, docs/proto/forecast/GATE.md).
Run on a GitHub runner (the sandbox cannot reach NOAA): python proto/atlas14.py  ->  data/atlas14/na14_d3_pds.npz + provenance.json"""
import io, json, os, zipfile, hashlib, urllib.request, urllib.error, datetime as dt
import numpy as np
BASE = 'https://hdsc.nws.noaa.gov/pub/hdsc/data/ne/'
T = [1, 2, 5, 10, 25, 50, 100, 200, 500]
DUR = ['60m', '02h', '03h', '06h', '12h', '24h']
LON0, LAT0, LON1, LAT1 = -72.40, 41.90, -71.20, 42.80      # District 3 box (EPSG:26986 128000,856000-206000,946000) plus a margin
OUT = 'data/atlas14'

def read_asc(b):
    lines = b.decode('ascii', 'replace').splitlines(); h = {}
    for i in range(6):
        k, v = lines[i].split()[:2]; h[k.lower()] = float(v)
    a = np.loadtxt(lines[6:], dtype=np.float32); return h, a

_CTX = None


def _context():
    """Verified TLS context with the server's missing intermediate added.  hdsc.nws.noaa.gov (Dec 2026) sends its leaf certificate
    without the intermediate, so plain verification fails.  The leaf is read only to find its issuer URL (Authority Information Access);
    the intermediate fetched from there is added to the certifi roots and the connection is then verified normally."""
    import ssl, socket, certifi
    from cryptography import x509
    from cryptography.x509.oid import ExtensionOID, AuthorityInformationAccessOID
    host = BASE.split('/')[2]
    raw = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT); raw.check_hostname = False; raw.verify_mode = ssl.CERT_NONE
    with socket.create_connection((host, 443), timeout=60) as s, raw.wrap_socket(s, server_hostname=host) as w: leaf = w.getpeercert(True)
    aia = x509.load_der_x509_certificate(leaf).extensions.get_extension_for_oid(ExtensionOID.AUTHORITY_INFORMATION_ACCESS).value
    url = [a.access_location.value for a in aia if a.access_method == AuthorityInformationAccessOID.CA_ISSUERS][0]
    der = urllib.request.urlopen(url, timeout=60).read()
    try: pem = x509.load_der_x509_certificate(der).public_bytes(__import__('cryptography.hazmat.primitives.serialization', fromlist=['Encoding']).Encoding.PEM).decode()
    except ValueError: pem = der.decode()
    ctx = ssl.create_default_context(cafile=certifi.where()); ctx.load_verify_locations(cadata=pem); print('TLS: added intermediate from', url); return ctx


def fetch(url):
    global _CTX
    req = urllib.request.Request(url, headers={'User-Agent': 'MassFloodWatch research (WPI)'})
    try: return urllib.request.urlopen(req, timeout=180, context=_CTX).read()
    except urllib.error.URLError as e:
        if _CTX is not None or 'CERTIFICATE_VERIFY_FAILED' not in str(e): raise
        _CTX = _context(); return urllib.request.urlopen(req, timeout=180, context=_CTX).read()


def main():
    os.makedirs(OUT, exist_ok=True); grids = {}; prov = []; hdr = None
    for d in DUR:
        for t in T:
            name = f'ne{t}yr{d}a.zip'
            b = fetch(BASE + name)
            z = zipfile.ZipFile(io.BytesIO(b)); asc = [n for n in z.namelist() if n.lower().endswith('.asc')][0]
            h, a = read_asc(z.read(asc))
            nr, nc, cs = int(h['nrows']), int(h['ncols']), h['cellsize']; x0 = h['xllcorner']; ytop = h['yllcorner'] + nr * cs
            c0, c1 = int((LON0 - x0) / cs), int((LON1 - x0) / cs) + 1; r0, r1 = int((ytop - LAT1) / cs), int((ytop - LAT0) / cs) + 1
            sub = a[r0:r1, c0:c1].astype(np.float32); sub[sub < 0] = np.nan
            grids[f'p{t}yr_{d}'] = sub / 1000.0 * 25.4                         # 1/1000 inch -> mm
            hdr = dict(lon0=x0 + c0 * cs, lat_top=ytop - r0 * cs, cellsize_deg=cs, shape=list(sub.shape))
            prov.append(dict(file=name, bytes=len(b), sha256=hashlib.sha256(b).hexdigest(), member=asc))
            print(name, sub.shape, f'{np.nanmedian(grids[f"p{t}yr_{d}"]):.1f} mm median')
    # check against the value already used (10-yr 1-h ~43 mm near Worcester, 42.27 N, -71.80 E)
    r = int((hdr['lat_top'] - 42.27) / hdr['cellsize_deg']); c = int((-71.80 - hdr['lon0']) / hdr['cellsize_deg'])
    chk = float(grids['p10yr_60m'][r, c]); print('check 10-yr 1-h at Worcester:', round(chk, 1), 'mm')
    assert 30 < chk < 60, 'unit check failed: expected ~43 mm'
    np.savez_compressed(f'{OUT}/na14_d3_pds.npz', **grids, **{k: np.array(v) for k, v in hdr.items()})
    json.dump(dict(source='NOAA Atlas 14 Volume 10 (Northeastern States), partial-duration series, ' + BASE, units='mm (converted from 1/1000 in)',
                   grid=hdr, return_periods_yr=T, durations=DUR, check_10yr_60m_worcester_mm=round(chk, 1),
                   downloaded_utc=dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%MZ'), files=prov),
              open(f'{OUT}/provenance.json', 'w'), indent=1)

if __name__ == '__main__':
    main()
