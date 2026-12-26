"""The 2021 lidar stops at the line where map zone 19 begins (72 degrees west); west of it lie Sturbridge, Southbridge, the Brookfields and more. Lists the older tiles there (MassGIS, 1 m, 2015 and 2013-14), zone 18.
Also the 2021 tiles that our river basins need outside the district line.
-> flood/data/lidar_older.json: tiles = [x, y, side in m, address], lower left corner in EPSG:26918, newest first; more = 2021 tiles as in lidar_tiles.json. Run: python -m flood.prep.older_lidar"""
import json, re, urllib.request as U
from urllib.parse import quote
from pyproj import Transformer
B = 'https://s3.us-east-1.amazonaws.com/download.massgis.digital.mass.gov/'; OUT = []


def names(prefix):
    more = ''
    while True:
        x = U.urlopen(f'{B}?list-type=2&prefix={prefix}&max-keys=1000{more}', timeout=60).read().decode(); yield from re.findall('<Key>([^<]*)', x); m = re.search('<NextContinuationToken>([^<]*)', x)
        if not m: return
        more = '&continuation-token=' + quote(m[1], safe='')


back = Transformer.from_crs(26918, 4326, always_xy=True).transform; seen = set()
for folder, unit in (('2015_Mass', 1000), ('2013_2014_Sandy', 100)):
    for k in names(f'lidar/{folder}/dem_img/'):
        m = re.search(r'18TY([MN])(\d{3})(\d{3})(_[NS][EW])?\.img\.bz2$', k)
        if not m: continue
        x, y = int(m[2]) * unit, int(m[3]) * unit; y += (4000000 if unit == 1000 else 4600000 if m[1] == 'M' else 4700000); x += 0 if unit == 1000 else 700000; x, y = -(-x // 1500) * 1500, -(-y // 1500) * 1500      # names cut the last digits off; tiles sit on a 1500 m grid
        side = 750 if m[4] else 1500; x += 750 * ('E' in (m[4] or '')); y += 750 * ('N' in (m[4] or '')); lo, la = back(x + side / 2, y + side / 2)
        if -72.5 < lo < -71.95 and 41.93 < la < 42.85 and (folder, x, y, side) not in seen: seen.add((folder, x, y, side)); OUT.append([x, y, side, k])
from shapely.geometry import box, shape; from shapely.ops import transform, unary_union; from flood import places
have = {(x, y) for x, y, *_ in json.load(open('flood/data/lidar_tiles.json'))['tiles']}; to = Transformer.from_crs(4326, 6348, always_xy=True).transform; land = unary_union([transform(to, shape(places.place(n)[0]).buffer(0)) for n in places.order(places.names())]).buffer(100); more = []
for k in names('lidar/2021_LIDAR/be_rasters/'):
    m = re.search(r'be_(19T([BC])([FGH])(\d{3})(\d{3}))\.zip$', k)
    if not m: continue
    i, j = -(-int(m[4]) * 1000 // 1500), -(-(4000000 + int(m[5]) * 1000) // 1500)
    if (i, j) not in have and land.intersects(box(i * 1500, j * 1500, i * 1500 + 1500, j * 1500 + 1500)): more.append([i, j, m[1], m[1][3:] + '.zip'])
json.dump(dict(about='1 m lidar tiles west of the 2021 survey, newest first: [x, y, side], lower left corner, EPSG:26918. more: 2021 tiles that our basins need outside the district', url=B, tiles=OUT, more=more), open('flood/data/lidar_older.json', 'w'), separators=(',', ':')); print(len(OUT), 'older tiles', sum('2015' in t[3] for t in OUT), 'of 2015;', len(more), 'more of 2021')
