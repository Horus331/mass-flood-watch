"""The first version of the model, step by step (what and why: rules/flow.md). Each step is one swappable piece; the order is in experiments/base.yaml."""
import json
from pathlib import Path
import numpy as np
from scipy.signal import lfilter
from scipy.ndimage import binary_dilation, binary_erosion, maximum_filter, minimum_filter, uniform_filter
from .. import places, water
from ..core import piece
from . import terrain as T

ROOT = Path(__file__).resolve().parents[2]; LAND = 9000.


def _squares(grid): low = grid['s'][..., 0]; on = low < LAND; y, x = np.nonzero(on); return low, on, y * on.shape[1] + x, x, y


@piece('shape.lidar', needs=['place'], gives=['street_m', 'ground_m', 'box', 'road_points'])
def lidar(tray, side=20, whole=False, edges=False):
    """2 m ground of one basin, and points along its roads. whole: with the older lidar west of 72 degrees and the 2021 tiles beyond the district line (prep/older_lidar.py).
    edges: a road that crosses into another basin is read in both, each its own part; the metres are added when the basins are put together (checks/flow_score.py)."""
    outline, roads = places.place(tray['place']); roads = places.touching(tray['place']) if edges else roads; x0, y0, w, h = T.box(outline, step=side * 5); Z = T.mosaic(x0, y0, w // 2, h // 2, whole=whole); inside = T.inside(outline, x0, y0, w // 2, h // 2, 2); R, P = places.road_points(roads)
    return dict(street_m=Z, ground_m=np.where(inside, Z, np.nan), box=(x0, y0, w, h), road_points=(R, P))


def _land(x, y, land=False):
    """Paved share, paved per cent within 250 m and soil group at points (UTM 19N). land: every point is ground we run, so the map must reach it."""
    from pyproj import Transformer
    L = np.load(ROOT / 'flood/data/land20.npz'); X, Y = Transformer.from_crs(T.CRS, 26986, always_xy=True).transform(x, y); B = L['box']; c, r = ((X - B[0]) // 20).astype(int), ((Y - B[1]) // 20).astype(int); off = (c < 0) | (r < 0) | (c >= L['paved'].shape[1]) | (r >= L['paved'].shape[0]); assert not (land and off.any()), f'{off.sum()} squares lie outside the map of paving and soil'; c, r = np.where(off, 0, c), np.where(off, 0, r)
    p = L['paved'].astype('f4') / 100; return tuple(np.where(off, 0, v) for v in (p[r, c], np.clip(uniform_filter(p, 25)[r, c] * 100, 0, 100), L['group'][r, c]))


def _entries(place, low, D, x0, y0):
    """Where the rivers from the basins just above come in: the lowest square along the shared border. -> [(basin, row, column)], and True on every square beside a basin above"""
    on = np.isfinite(low) & (low < LAND); got = []; up = np.zeros(on.shape, bool)
    for a in places.above(place):
        m = T.inside(places.place(a)[0], x0, y0, on.shape[1], on.shape[0], D); up |= m; q = on & binary_dilation(m, np.ones((3, 3)), iterations=2)
        if q.any(): got.append((a, *(int(v) for v in np.unravel_index(np.where(q, low, np.inf).argmin(), low.shape))))
    return got, up


def _flood_dams(ground, street, x0, y0, owners=('Corps',)):
    """The dams of these owners whose pool lies in this basin. The outlet is cut open as a path for the brooks; where the foot lies in the next basin, the ground around the dam is added. -> ground, dams"""
    from shapely.geometry import MultiPoint, mapping
    ny, nx = ground.shape; at = lambda q: (int((q[1] - y0) // 2), int((q[0] - x0) // 2)); on = lambda q: 0 <= at(q)[0] < ny and 0 <= at(q)[1] < nx and np.isfinite(ground[at(q)]); D = [d for d in json.loads((ROOT / 'flood/data/flood_dams.json').read_text())['dams'] if d.get('owner', 'Corps') in owners and on(d['pool'])]
    for d in D:
        a, b = np.array(d['pool']), np.array(d['foot'])
        if not on(b):
            from rasterio.features import rasterize; from affine import Affine
            m = rasterize([(mapping(MultiPoint([d['pool'], d['foot'], *d['wall']]).convex_hull.buffer(100)), 1)], ground.shape, transform=Affine(2, 0, x0, 0, 2, y0), dtype='uint8') > 0; ground = np.where(m & ~np.isfinite(ground), street[:ny, :nx], ground)
        low = [float(np.nanmin(ground[r - 4:r + 5, c - 4:c + 5])) if np.isfinite(ground[max(r - 4, 0):r + 5, max(c - 4, 0):c + 5]).any() else np.nan for r, c in (at(a), at(b))]; low[1] = min(low[0] - .1, low[1]) if np.isfinite(low[1]) else low[0] - 1
        for f in np.linspace(0, 1, 2 + int(np.hypot(*(b - a)) // 2)): r, c = at(a + f * (b - a)); w = ground[max(r - 2, 0):r + 3, max(c - 2, 0):c + 3]; w[:] = np.minimum(w, low[0] + f * (low[1] - low[0]))
    return ground, D


def _walls(Z, D, x0, y0, k, most='most_m3s'):
    """Puts the crest back over the cut. A square has one water level, so every square under the crest is filled up to it. -> [row and column above the dam, below it, most m3/s]"""
    out = []; S = k * 2; sq = lambda P: (((P[:, 1] - y0) // S).astype(int), ((P[:, 0] - x0) // S).astype(int)); ny, nx = Z.shape[0] // k, Z.shape[1] // k
    for d in D:
        W = np.array(d['wall'], float); s = np.r_[0, np.hypot(*np.diff(W, axis=0).T).cumsum()]; t = np.arange(0, s[-1], 2.); r, c = sq(np.stack([np.interp(t, s, W[:, i]) for i in (0, 1)], 1)); ok = (r >= 0) & (c >= 0) & (r < ny) & (c < nx); w = np.unique(np.stack([r[ok], c[ok]], 1), axis=0); H = float(d['crest_m']); wall = {tuple(q) for q in w.tolist()}
        for r, c in wall: q = Z[r * k:r * k + k, c * k:c * k + k]; q[:] = np.where(np.isfinite(q), np.maximum(q, H), q)
        a, b = np.array(d['pool']), np.array(d['foot']); r, c = sq(a + np.linspace(0, 1, 400)[:, None] * (b - a)); way = [q for q in dict.fromkeys(zip(r.tolist(), c.tolist())) if 0 <= q[0] < ny and 0 <= q[1] < nx and np.isfinite(Z[q[0] * k:q[0] * k + k, q[1] * k:q[1] * k + k]).any()]; hit = [i for i, q in enumerate(way) if q in wall]; assert hit, d['name'] + ': the outlet does not cross the wall'
        assert hit[-1] + 1 < len(way), d['name'] + ': no land below the wall'; out.append([*way[max(hit[0] - 1, 0)], *way[-1], np.nan if d.get('owner') == 'Lake' else d[most]])
    return np.array(out, float).reshape(-1, 5)


def _city_ground(Z, built, k):
    """[2 m] True on built-up land that is not a pond"""
    on = np.zeros(Z.shape, bool); ny, nx = built.shape; on[:ny * k, :nx * k] = np.repeat(np.repeat(built, k, 0), k, 1); return on & ~T.ponds(Z)


@piece('openings.culverts_and_beds', needs=['street_m', 'ground_m', 'box', 'place'], gives=['ground_m', 'sags', 'brooks', 'built', 'standing_m', 'flood_dams', 'lid'])
def culverts_and_beds(tray, side=20, brook_ha=25, dig=True, city=30., city_deeper=1., city_depth_m=0., pond_m=0., flood_dams=False, tunnels=False, city_hollows=False, far=0):
    """Mapped crossings and hidden culverts are cut open. Brooks and rivers get a bed that runs down all the way, as wide and deep as a Massachusetts river of that size (terrain.channel).
    Where more than `city` per cent within 250 m is paved, a brook counts as built; it can be made `city_deeper` times as deep and at least `city_depth_m` deep (experiments/built.yaml), and smoother (fine_inside). Street sags get a drain.
    pond_m: ponds and lakes are this deep, start full, and keep their level behind their dam (0: they count as flat ground, and brooks are dug through them).
    flood_dams: the dams of the Army Corps hold water back and let out only so much (data/flood_dams.json, rules/second.md): true, the most they ever do; storm, what they do in the first 60 hours of a storm; state, only the small ones of the Commonwealth above Maynard, with a fixed outlet; lake, only Wachusett Reservoir, which goes on letting out what it let out before the storm (data/release.json); state+lake, both (rules/when.md).
    tunnels: brooks that a town's own map shows in a tunnel run there, below the streets (data/tunnels.npz, rules/sealed.md): true, as a cut that is open to the street; lid, covered: only drains and the brooks at its upper ends let water in, and it comes out where the tunnel ends; the tunnel itself is never too small (rules/when.md, 1 January 2027). city_hollows: where more than `city` per cent is paved, every closed hollow has a drain, not only one whose lowest spot is on a road; a pond keeps its water. far: metres that a drain may run where nothing lower lies within 400 m (0: such a hollow has none)."""
    x0, y0, w, h = tray['box']; k = side // 2; Z, _ = T.openings(tray['street_m'].copy(), x0, y0); road = T.roads(x0, y0, w // 2, h // 2); ground, dams = _flood_dams(tray['ground_m'].copy(), tray['street_m'], x0, y0, {'state': ('State',), 'lake': ('Lake',), 'state+lake': ('State', 'Lake')}.get(flood_dams, ('Corps',))) if flood_dams else (tray['ground_m'], []); Z, _ = T.hidden_culverts(np.where(np.isfinite(ground), np.minimum(Z, ground) if dams else Z, np.nan), road)
    pipe, over, lid = None, Z, None
    if tunnels: Z, pipe = T.tunnels(np.where(np.isfinite(Z), Z, np.nan), x0, y0, k)
    ny, nx = Z.shape[0] // k, Z.shape[1] // k; low = np.where(np.isfinite(Z[:ny * k, :nx * k]), Z[:ny * k, :nx * k], np.inf).reshape(ny, k, nx, k).min((1, 3)); come = [(y, x, places.km2(a) * 1e6) for a, y, x in _entries(tray['place'], low, side, x0, y0)[0]]
    r, c = np.indices((ny, nx)); built = _land((x0 + (c + .5) * side).ravel(), (y0 + (r + .5) * side).ravel())[1].reshape(ny, nx) > city
    inner = binary_erosion(np.isfinite(low), np.ones((3, 3)), 2); wet = (T.ponds(Z) if pond_m else np.zeros(Z.shape, bool))[:ny * k, :nx * k].reshape(ny, k, nx, k) & inner[:, None, :, None]      # not at the rim, where water leaves the model
    Z, _, brooks = T.brook_beds(Z, k, brook_m2=brook_ha * 1e4, dig=dig, comes_in=come, deeper=np.where(built, city_deeper, 1.), least=np.where(built, city_depth_m, 0.), pond=wet.mean((1, 3)) > .5 if pond_m else None, tunnel=pipe); dams = _walls(Z, dams, x0, y0, k, 'storm_m3s' if flood_dams == 'storm' else 'most_m3s'); cut = None
    if tunnels == 'lid':
        cut = Z.copy(); below, low_, end, goes = T.lidded(cut, k, pipe, brook_ha * 1e4, come); covered = np.repeat(np.repeat(below, k, 0), k, 1); q = Z[:ny * k, :nx * k]; q[:] = np.where(covered, over[:ny * k, :nx * k], q); brooks = brooks & ~below; lid = (low_, end)      # the street above is whole again
        if goes: dams = np.concatenate([dams, [[*divmod(int(a), nx), *divmod(int(b), nx), 500.] for a, b in goes]])
    sags = T.street_drains(Z, road | _city_ground(Z, built, k) if city_hollows else road, k, far=far, under=cut)[0]
    if lid: sags[:, 2], sags[:, 3] = np.divmod(lid[1][sags[:, 2] * nx + sags[:, 3]], nx); sags = sags[(sags[:, :2] != sags[:, 2:]).any(1)]
    if pond_m: w = wet.reshape(ny * k, nx * k); q = Z[:ny * k, :nx * k]; shore = maximum_filter(np.where(w, q, -999.), 7); shore = np.maximum(shore, np.repeat(np.repeat(np.where(wet, q.reshape(ny, k, nx, k), -999.).max((1, 3)), k, 0), k, 1)); q[:] = np.where(np.isfinite(q), np.maximum(q, shore), q)      # nothing within 6 m of a pond, or in the same square, lies below its water: a dam inside a square would not hold
    Z[:ny * k, :nx * k] -= (wet * pond_m).reshape(ny * k, nx * k); still = (wet * pond_m).mean((1, 3)).astype('f4')
    return dict(ground_m=Z, sags=sags[still[sags[:, 0], sags[:, 1]] == 0], brooks=brooks, built=built, standing_m=still, flood_dams=dams, lid=lid)      # no street drain empties a pond


@piece('grid.fine_inside', needs=['ground_m', 'street_m', 'brooks', 'built', 'box'], gives=['grid'])
def fine_inside(tray, side=20, rough=.08, rough_brook=.04, rough_built=.04, rough_paved=None, rough_woods=None, whole_river=False, open_beds=False):
    """Squares of `side` m that keep the 2 m heights inside. Roughness (Manning): land, squares with a brook or river in them, and built channels in towns.
    rough_paved: roughness of paving; a square's own is the mean by its paved share. rough_woods: open land, where thin water creeps through litter and roots; less and less of it up to 30 per cent paved within 250 m.
    whole_river: a river wider than one square is as smooth in all of its squares as in the middle one (left out: only the row of squares its path takes, as in every run up to 29 December 2026; rules/rivers.md).
    open_beds: no wall between two squares of a brook (terrain.open_beds; every run up to 31 December 2026 had some)."""
    ny, nx = tray['brooks'].shape; x0, y0 = tray['box'][:2]; r, c = np.indices((ny, nx))
    if rough_woods: near = _land((x0 + (c + .5) * side).ravel(), (y0 + (r + .5) * side).ravel())[1].reshape(ny, nx); rough = rough_woods + (rough - rough_woods) * np.clip(near / 30, 0, 1)
    if rough_paved: p = _land((x0 + (c + .5) * side).ravel(), (y0 + (r + .5) * side).ravel())[0].reshape(ny, nx); rough = rough + (rough_paved - rough) * p
    river = tray['brooks'] | T.river_squares(tray['ground_m'], tray['street_m'], tray['brooks'], side // 2) if whole_river else tray['brooks']
    G = water.prepare(tray['ground_m'], k=side // 2, rough=np.where(river, np.where(tray['built'], rough_built, rough_brook), rough)); return dict(grid=T.open_beds(G, tray['brooks']) if open_beds else G)


@piece('surface.paving_and_soil', needs=['grid', 'box'], gives=['joined_share', 'paved_near', 'soil_group'])
def paving_and_soil(tray):
    """Paving joined to pipes grows with how built-up the 250 m around are (Sutherland's rule for average basins)."""
    _, _, _, x, y = _squares(tray['grid']); D = tray['grid']['dx']; x0, y0 = tray['box'][:2]; p, near, group = _land(x0 + (x + .5) * D, y0 + (y + .5) * D, land=True); return dict(joined_share=p * np.minimum(1, .1 * np.sqrt(near)), paved_near=near, soil_group=group)



@piece('drains.town_pipes', needs=['paved_near', 'road_points', 'grid', 'box'], gives=['pipe_mmh'])
def town_pipes(tray, inlets=100.):
    """The tightest street in the square, from the drains piece; with no street, the middle of streets with as much paving around."""
    _, on, flat, _, _ = _squares(tray['grid']); D = tray['grid']['dx']; x0, y0 = tray['box'][:2]; d = {}
    for l in (ROOT / 'flood/data/road_drains.csv').read_text().split('\n')[1:]:
        if l: a = l.split(','); d[int(a[0])] = float(a[1])
    R, P = tray['road_points']; r, c = ((P[:, 1] - y0) // D).astype(int), ((P[:, 0] - x0) // D).astype(int); ok = (r >= 0) & (c >= 0) & (r < on.shape[0]) & (c < on.shape[1]); own = np.full(on.size, np.inf); np.minimum.at(own, r[ok] * on.shape[1] + c[ok], np.array([d.get(s, np.inf) for s in R[ok]])); own = own[flat]; near = tray['paved_near']
    return dict(pipe_mmh=np.minimum(np.where(np.isfinite(own), own, np.where(near < 10, 220, np.where(near <= 30, 148, 88))), inlets))


@piece('runoff.store', needs=['storm', 'grid', 'box', 'soil_group', 'paved_near'], gives=['rain_mm', 'paved_mm', 'soil_mm'])
def store(tray, folder='storms', slow_h=0, town=0, under_mmh=None, after=False):
    """Hourly water from paving and from each soil group, worked out before on the 1 km rain grid (prep/storm_runoff.py, rules/ground.md).
    slow_h: hours that soil water takes on its way through the ground before it comes out (a store that empties with this time constant).
    town: where this per cent or more within 250 m is paved, soil water runs off on top at once, as it does from short lawns between streets; below it, a share in proportion.
    under_mmh: the ground can carry no more than this per hour; what the soil sheds above it runs off on top at once.
    after: go on for the 24 hours after the storm (prep/storm_after.py), for checks against river gauges; to80: to hour 80 (prep/storm_to80.py)."""
    from pyproj import Transformer
    _, _, _, x, y = _squares(tray['grid']); D = tray['grid']['dx']; x0, y0 = tray['box'][:2]; z = np.load(ROOT / f'flood/data/{folder}/{tray["storm"]}.npz'); lo, la = Transformer.from_crs(T.CRS, 4326, always_xy=True).transform(x0 + (x + .5) * D, y0 + (y + .5) * D); i = np.abs(z['lat'][:, None] - la).argmin(0); j = np.abs(z['lon'][:, None] - lo).argmin(0)
    more = [np.load(f)] if after and (f := ROOT / f'flood/data/{"to80" if after == "to80" else "after"}/{tray["storm"]}.npz').exists() else []; all_ = lambda n: np.concatenate([z[n], *(m[n] for m in more)])
    soil = all_('soil')[:, tray['soil_group'], i, j] / 100.; k = np.exp(-1 / slow_h) if slow_h else 0; q = np.clip(tray['paved_near'] / town, 0, 1) if town else 0; under = (1 - q) * (np.minimum(soil, under_mmh) if under_mmh else soil); soil = soil - under + lfilter([1 - k], [1, -k], under, axis=0) if slow_h else soil
    return dict(rain_mm=float(z['rain'].sum(0)[i, j].mean() / 100), paved_mm=all_('paved')[:, i, j] / 100., soil_mm=soil)


def _out(tray, low, on, brook_ha):
    """[land square] where the pipes of each square come out: where its brook starts, and where that lies in a covered tunnel, at the end of the tunnel."""
    lid = tray.get('lid'); out = T.outfalls(lid[0] if lid else low, on, tray['grid']['dx'], brook_m2=brook_ha * 1e4); return np.where(out >= 0, lid[1][out], out) if lid else out


@piece('pipes.to_brook', needs=['grid', 'paved_mm', 'soil_mm', 'joined_share', 'pipe_mmh', 'standing_m', 'sags', 'lid'], gives=['water_in_mm', 'street_pipes'])
def to_brook(tray, brook_ha=25, soil_under=0., take_standing=False, sag_trunk=False):
    """Joined paving drains to where a brook starts, as fast as the pipes allow. Inside an hour rain is uneven (exponential), so p x exp(-C / p) is above the rate C and stays on the street.
    take_standing: when the pipes have room left, they take in water that stands on the paving (left out: rules/squares.md). soil_under: share of the soil's water that walks through the ground and comes out where the brook starts, not on top of the square it left.
    sag_trunk: the pipe under a street hollow is as large as the paved land that drains to it asks for; what the inlets higher up leave free takes the water that stands in the hollow (rules/sealed.md, "A drain that fits the hollow")."""
    low, on, flat, _, _ = _squares(tray['grid']); out = _out(tray, low, on, brook_ha)[flat]; p, a = tray['paved_mm'], tray['joined_share']; over = np.where(p > 0, p * np.exp(-tray['pipe_mmh'] / np.maximum(p, 1e-6)), 0); w = np.zeros((len(p), on.size)); soil = tray['soil_mm'] * (1 - a); w[:, flat] = over * a + soil * (1 - soil_under)
    for h in range(len(p)): np.add.at(w[h], out, (p[h] - over[h]) * a + soil[h] * soil_under)
    i = np.nonzero((a > .02) & (out != flat) & (tray['standing_m'].ravel()[flat] == 0) & take_standing)[0]; room = np.maximum(tray['pipe_mmh'][i] - (p - over)[:, i], 0) * a[i] * tray['grid']['dx'] ** 2 / 3.6e6
    ways = np.stack([*np.divmod(flat[i], on.shape[1]), *np.divmod(out[i], on.shape[1])], 1)
    if sag_trunk and len(tray['sags']): more, free = _sag_trunks(tray, low, on, flat, out, p); ways, room = np.concatenate([ways, more]), np.concatenate([room, free], 1)
    return dict(water_in_mm=w.reshape(len(p), *on.shape), street_pipes=(ways, room))


def _sag_trunks(tray, low, on, flat, out, p):
    """-> [from and to square of the pipe under every street hollow], its room hour by hour in m3/s"""
    nx = on.shape[1]; D = tray['grid']['dx']; full = lambda v: (lambda A: (A.__setitem__(flat, v), A.reshape(on.shape))[1])(np.zeros(on.size)); Z = np.where(on, low, np.nan).astype('f4'); a = tray['joined_share'] * D * D
    land = T._downhill(Z, full(a))[1]; rate = T._downhill(Z, full(a * tray['pipe_mmh']))[1]; at = np.unique(tray['sags'][:, 0] * nx + tray['sags'][:, 1]); of = np.full(on.size, -1); of[flat] = np.arange(len(flat)); k = of[at]; ok = (k >= 0) & (land[at] > 0); ok[ok] &= out[k[ok]] != at[ok]; at, k = at[ok], k[ok]
    return np.stack([*np.divmod(at, nx), *np.divmod(out[k], nx)], 1), np.maximum(rate[at] - p[:, k] * land[at], 0) / 3.6e6


@piece('start.dry', needs=['grid'], gives=['river_start'])
def dry(tray): return dict(river_start=(np.zeros(tray['grid']['s'].shape[:2]), 0))


@piece('start.flowing', needs=['storm', 'grid', 'lid'], gives=['river_start'])
def flowing(tray, warm_h=24, brook_ha=25):
    """Rivers are not empty when a storm comes. Every square sends the flow measured just before the storm (prep/base_flow.py) to where its brook starts, all through the storm, and for warm_h hours before it so that the beds fill."""
    low, on, flat, _, _ = _squares(tray['grid']); D = tray['grid']['dx']; b = json.loads((ROOT / 'flood/data/base_flow.json').read_text())[tray['storm']]; m = np.zeros(on.size); np.add.at(m, _out(tray, low, on, brook_ha)[flat], b * D * D / 1e6); return dict(river_start=(m.reshape(on.shape), warm_h))


@piece('inflow.none', needs=['grid'], gives=['inflow', 'closed_edge'])
def none(tray): return dict(inflow=[], closed_edge=np.zeros(tray['grid']['s'].shape[:2], bool))


def release(storm):
    """m3/s that Wachusett Reservoir let out just before this storm (prep/release.py). A storm without a value stops the run: with 0 the Nashua would silently lose a river."""
    W = json.loads((ROOT / 'flood/data/release.json').read_text())
    if storm not in W['m3s']: raise KeyError(f'no release of Wachusett Reservoir known for {storm} (flood/data/release.json)')
    return W['m3s'][storm]


def before(basin, storm):
    """m3/s that leave this basin before the storm: the land above gives the measured flow per km2, but the land behind Wachusett ends in the lake; the Nashua gets what the dam lets out (release)."""
    b = json.loads((ROOT / 'flood/data/base_flow.json').read_text())[storm]; W = json.loads((ROOT / 'flood/data/release.json').read_text()); below = W['place'] in places.order([basin]); return b * (places.km2(basin) - W['km2'] * below) + (release(storm) if below else 0.)


def border(tray, open_low_m=0):
    """-> where the rivers from the basins above come in [(basin, row, column)], and True where the edge towards them is closed (from_above)"""
    low, on, _, _, _ = _squares(tray['grid']); at, up = _entries(tray['place'], low, tray['grid']['dx'], *tray['box'][:2])
    edge = lambda out: on & binary_dilation(np.pad(out, 1, constant_values=True), np.ones((3, 3)))[1:-1, 1:-1]; shut = edge(~on) & ~edge(~on & ~up)
    if open_low_m and at:
        Z = tray['street_m']; ny, nx = on.shape; k = tray['grid']['k']; Z = Z[:ny * k, :nx * k]; beyond = np.where(on, np.inf, np.where(np.isfinite(Z), Z, np.inf).reshape(ny, k, nx, k).min((1, 3))); y, x = np.indices(on.shape); far = np.min([np.hypot(y - r, x - c) for _, r, c in at], 0) * tray['grid']['dx'] > open_low_m; shut &= ~(far & (minimum_filter(beyond, 3) < low - .05))
    return at, shut


@piece('inflow.from_above', needs=['storm', 'place', 'grid', 'box', 'street_m'], gives=['inflow', 'closed_edge'])
def from_above(tray, folder='work/outflow', open_low_m=0, steady=False):
    """What the river basins just above this one sent down in the same storm. Each comes in at the lowest square along the shared border (run places in the order of places.order).
    Along the border with a basin above, the edge is closed: a river that has just come in must not fall out again there.
    open_low_m: further than this from where a river comes in, the edge is open wherever the ground beyond it lies lower: a highway cut that crosses the line keeps no pool behind it (0: closed all along, as in every run up to 29 December 2026).
    steady: a river never brings less than the land above it gave before the storm (prep/base_flow.py). After one day of filling a river that has come through four basins still held a third of its water (the Charles at Natick, 28 December 2026: 12 m3/s, measured 34)."""
    at, shut = border(tray, open_low_m); got = [(y, x, np.load(Path(folder, f'{a}_{tray["storm"]}.npz'))['m3s']) for a, y, x in at]
    if steady: got = [(y, x, np.maximum(q, before(a, tray['storm']))) for (y, x, q), (a, _, _) in zip(got, at)]
    return dict(inflow=got, closed_edge=shut)


@piece('water.moving', needs=['storm', 'place', 'grid', 'box', 'water_in_mm', 'street_pipes', 'sags', 'flood_dams', 'inflow', 'closed_edge', 'standing_m', 'river_start'], gives=['level_m', 'flow_m3s', 'outflow'])
def moving(tray, sag_drain_m3s=.03, fast=3., outlet_m=0, fill=0.):
    """Shallow water hour by hour (water.py). Water that reaches the rim of the basin leaves it, except along a closed edge.
    outlet_m: count as outflow only what leaves within so many metres of the lowest square of the rim, as a river gauge there would (0: all of it).
    fill: the beds fill day by day until this share of the water that comes in leaves again, four days at most, and the storm starts from there (0: one fixed day, as in every run up to 1 January 2027)."""
    g = tray['grid']; _, on, _, _, _ = _squares(g); D = g['dx']; rim = on & binary_dilation(~np.pad(on, 1))[1:-1, 1:-1] & ~tray['closed_edge']; mm = 3.6e6 / D ** 2; w = tray['water_in_mm'].astype('f4'); base, early = tray['river_start']; quiet = np.array(base * mm, 'f4'); w += quiet
    for y, x, q in tray['inflow']: n = min(len(q), len(w)); w[:n, y, x] += (np.asarray(q[:n]) * mm).astype('f4'); quiet[y, x] += q[0] * mm
    at, room = tray['street_pipes']; dam = np.array(tray['flood_dams'], float); still = tray['standing_m']
    if np.isnan(dam).any(): dam[np.isnan(dam[:, 4]), 4] = release(tray['storm'])      # a lake nobody lets down during the storm
    if fill and early:
        come = quiet[on].sum() / mm; come = min(come, before(tray['place'], tray['storm'])) if len(tray['place']) == 12 else come; still = np.array(still, float); edge_ = np.where(rim, 1e7, 0).astype('f4'); ways = np.r_[tray['sags'], dam[:, :4].astype(int)]; most = np.r_[np.full(len(tray['sags']), sag_drain_m3s), dam[:, 4]]
        for day in range(4):
            o = water.run(g, np.repeat(quiet[None], early, 0), early, sink=edge_, pipes=ways, pipe_m3s=most[None], fast=fast, start=still); still = o['left']; print(f'filled {early * (day + 1)} h: {o["out_m3s"][-1]:.1f} of {come:.1f} m3/s leave', flush=True)
            if o['out_m3s'][-1] >= fill * come: break
        early = 1
    w = np.concatenate([np.repeat(quiet[None], early, 0), w]); room = np.pad(room, ((early, 0), (0, 0))); ry, rx = np.nonzero(rim); low = np.argmin(g['s'][ry, rx, 0]); Y, X = np.indices(on.shape); here = np.hypot(Y - ry[low], X - rx[low]) * D <= outlet_m if outlet_m else np.ones(on.shape, bool)
    o = water.run(g, w, len(w), sink=np.where(rim, 1e7, 0).astype('f4'), pipes=np.r_[tray['sags'], at, dam[:, :4].astype(int)], pipe_m3s=np.c_[np.full((len(w), len(tray['sags'])), sag_drain_m3s), room, np.tile(dam[:, 4], (len(w), 1))], fast=fast, start=still if still.any() else None, counts=here.astype('f4')); y, x = np.unravel_index(o['taken'].argmax(), on.shape)
    return dict(level_m=o['top'], flow_m3s=o['flow_m3s'], outflow=dict(x=tray['box'][0] + (x + .5) * D, y=tray['box'][1] + (y + .5) * D, m3s=o['out_m3s'][early:], elsewhere=float(o['taken'][~here].sum() / max(o['taken'].sum(), 1e-9))))


def _kept(tray):
    """Road points inside the basin, the ones that get a depth."""
    s = tray['grid']['s'][..., 0]; k = tray['grid']['k']; x0, y0 = tray['box'][:2]; _, P = tray['road_points']; r, c = ((P[:, 1] - y0) // 2).astype(int), ((P[:, 0] - x0) // 2).astype(int); ok = (r >= 0) & (c >= 0) & (r < s.shape[0] * k) & (c < s.shape[1] * k); ok[ok] = np.isfinite(tray['ground_m'][r[ok], c[ok]]); return np.nonzero(ok)[0]


def _mended(tray, R, P):
    """Heights of road points with bridges back in place and steep street ends as they are (site/heights.py, made once for every road); nan for a point it does not hold."""
    from flood.site import heights as H, storm; A, B, _, h, _ = H.load(); n = H.of(tray['place']); at = dict(zip(storm.near(A[n], B[n]), h[n].tolist())); return np.array([at.get(k, np.nan) for k in storm.near(R, P)], float)


@piece('roads.deepest', needs=['place', 'level_m', 'grid', 'street_m', 'ground_m', 'box', 'road_points'], gives=['road_depth_m', 'point_depth_m'])
def deepest(tray, mended=False):
    """The deepest water over each road's own points. The road is where the lidar sees it, with bridges put back; points outside the basin do not count.
    mended: long bridges too, and no steep street end lifted (rules/sealed.md, faults 2 and 3)."""
    Zr = tray['street_m']; low = tray['grid']['s'][..., 0]; k = tray['grid']['k']; x0, y0 = tray['box'][:2]; R, P = (v[_kept(tray)] for v in tray['road_points']); r, c = ((P[:, 1] - y0) // 2).astype(int), ((P[:, 0] - x0) // 2).astype(int)
    e = Zr[r, c].astype(float); cut = np.nonzero(np.diff(R, prepend=-1) != 0)[0]
    for a, b in zip(cut, np.append(cut[1:], len(R))): e[a:b] = T.deck(e[a:b])
    if mended: m = _mended(tray, R, P); e = np.where(np.isfinite(m), m, e)
    d = np.maximum(tray['level_m'][r // k, c // k] - np.maximum(e, low[r // k, c // k]), 0); o = np.full(R.max(initial=0) + 1, np.nan); np.fmax.at(o, R, d); u = np.unique(R); return dict(road_depth_m=dict(zip(u.tolist(), o[u].tolist())), point_depth_m=(R, d))


@piece('crossings.free', needs=['grid'], gives=['crossings'])
def free(tray): return dict(crossings=np.zeros((0, 7)))


def opening(r, km2):
    """Area (m2) and height (m) of the opening at one crossing: as surveyed, or the usual one for the land above it (rules/culverts.md). None: a bridge, too big to matter; so is one on a river of more than 10 km2 that nobody measured."""
    w, h, n = r['span_m'], r['rise_m'], r['n_barrels'] or 1; bridge = r['shape'] == 'bridge' or r['nbi_id']
    if w and (h or not bridge): h = h or w; return n * w * h * {'circular': .785, 'elliptical': .785, 'pipe_arch': .85, 'arch_open': .85}.get(r['shape'], 1.), h
    if bridge or km2 > 10: return None
    a = .80 * max(km2, .02) ** .49; return a, (a / .785) ** .5


def carries(area, height, head):
    """m3/s through an opening when the water stands `head` m above its bed: an orifice when it is covered, a weir when it is not."""
    return .6 * area * np.sqrt(2 * 9.81 * (head - height / 2)) if head >= height else min(1.7 * area / height * head ** 1.5, .6 * area * np.sqrt(9.81 * height))


def second_records(C, x, y, near):
    """True for a crossing without a size that lies within `near` m of a mapped bridge: Boulder Drive over the North Nashua stood under 178 cm this way, on a dry bridge."""
    from scipy.spatial import cKDTree
    big = np.array([bool(r['nbi_id']) or r['shape'] == 'bridge' for r in C]); P = np.c_[x, y]
    if not near or not big.any(): return np.zeros(len(C), bool)
    return ~big & np.array([not r['span_m'] for r in C]) & (cKDTree(P[big]).query(P)[0] < near)


@piece('crossings.overtop', needs=['place', 'grid', 'box', 'street_m', 'ground_m', 'flow_m3s', 'road_points', 'road_depth_m', 'point_depth_m'], gives=['crossings', 'road_depth_m', 'point_depth_m'])
def overtop(tray, reach=25., along=60., mended=False, bridges=0.):
    """Where a brook goes under a road, the opening carries what it can with the water up to the road; the rest runs over the road, as over a wide low dam. Sizes: surveys (NAACC, towns), or the usual one for the land above.
    bridges: a crossing with no size of its own that lies this close (m) to a mapped bridge is a second record of that bridge, not a small culvert, and is passed over."""
    from pyproj import Transformer; from scipy.spatial import cKDTree
    J = json.loads((ROOT / 'docs/network/crossings_d1.json').read_text()); C = [dict(zip(J['columns'], r)) for r in J['rows']]; J2 = json.loads((ROOT / 'docs/network/crossings_all_v2.json').read_text()); more = {q['id']: q for q in (dict(zip(J2['columns'], r)) for r in J2['rows']) if q['span_m']}
    C = [r if r['span_m'] or r['id'] not in more else more[r['id']] for r in C]; x, y = Transformer.from_crs(4326, T.CRS, always_xy=True).transform([r['lon'] for r in C], [r['lat'] for r in C]); x0, y0, w, h = tray['box']; Z = tray['street_m']; low, on, _, _, _ = _squares(tray['grid']); D = tray['grid']['dx']; Q = tray['flow_m3s']; twin = second_records(C, x, y, bridges)
    land = np.where(on, D * D, 0.).astype('f8')
    for a, r, c in _entries(tray['place'], low, D, x0, y0)[0]: land[r, c] += places.km2(a) * 1e6
    A = T._downhill(np.where(on, low, np.nan).astype('f4'), land)[1].reshape(on.shape) / 1e6; R, P = tray['road_points']; Rw, d = tray['point_depth_m']; d = d.copy(); deep = dict(tray['road_depth_m']); out = []
    if not len(P): return dict(crossings=np.zeros((0, 7)), road_depth_m=deep, point_depth_m=(Rw, d))
    ok = np.isin(np.arange(len(R)), _kept(tray)); K = cKDTree(P); H = _mended(tray, R, P) if mended else None; row = np.full(len(R), -1); row[ok] = np.arange(ok.sum()); m = int(30 / 2); a_, b_ = np.mgrid[-m:m + 1, -m:m + 1]; ring = a_ ** 2 + b_ ** 2 <= m * m; ang = np.arctan2(a_, b_)
    for i, (cx, cy) in enumerate(zip(x, y)):
        if twin[i] or not (x0 + 40 < cx < x0 + w - 40 and y0 + 40 < cy < y0 + h - 40) or not on[int((cy - y0) // D), int((cx - x0) // D)]: continue
        near = K.query([cx, cy]); j = np.array(K.query_ball_point([cx, cy], along))
        if near[0] > reach: continue
        j = np.sort(j[R[j] == R[near[1]]]); r, c = ((P[j, 1] - y0) // 2).astype(int), ((P[j, 0] - x0) // 2).astype(int); in_ = (r >= 0) & (c >= 0) & (r < Z.shape[0]) & (c < Z.shape[1]); j, e = j[in_], T.deck(Z[r[in_], c[in_]].astype(float))
        if mended: e = np.where(np.isfinite(H[j]), H[j], e)
        if len(j) < 5 or not np.isfinite(e).all(): continue
        r, c = int((cy - y0) // 2), int((cx - x0) // 2); W = Z[r - m:r + m + 1, c - m:c + m + 1]; good = ring & np.isfinite(W); p = np.unravel_index(np.where(good, W, 9e9).argmin(), W.shape); far = good & (np.abs(np.angle(np.exp(1j * (ang - ang[p])))) > 2 * np.pi / 3) & (a_ ** 2 + b_ ** 2 >= 9)
        if not far.any(): continue
        q = np.unravel_index(np.where(far, W, 9e9).argmin(), W.shape); sq = [(int((r - m + v[0]) * 2 // D), int((c - m + v[1]) * 2 // D)) for v in (p, q)]; v = min(sq, key=lambda v: Q[v]); flow = Q[v]      # the smaller of both sides: a side brook that ends in a river beside the road is not the river
        n = np.s_[max(v[0] - 1, 0):v[0] + 2, max(v[1] - 1, 0):v[1] + 2]; like = (Q[n] >= flow / 2) & (Q[n] <= flow * 2); km2 = max(A[v], A[n][like].max(initial=0))      # the land above the square that carries this flow
        size = opening(C[i], max(km2, flow / 10))      # 10 m3/s from 1 km2 is 36 mm in an hour, all of it running off: less land than that was read in the wrong square
        if size is None: continue
        crest = e.min(); can = carries(*size, max(crest - max(W[p], W[q]), size[1] + .3))      # the pipe fits under the road, with 30 cm on top, also where the lidar shows no bed
        over = 0.
        if flow > can:
            lo, hi = 0., 5.
            for _ in range(30): over = (lo + hi) / 2; lo, hi = (over, hi) if 1.6 * 2 * (np.maximum(crest + over - e, 0) ** 1.5).sum() < flow - can else (lo, over)
            t = row[j] >= 0; d[row[j][t]] = np.maximum(d[row[j][t]], np.maximum(crest + over - e[t], 0)); s = int(R[near[1]]); deep[s] = max(deep.get(s, 0.), over)
        out.append((i, cx, cy, flow, can, over, R[near[1]]))
    return dict(crossings=np.array(out).reshape(-1, 7), road_depth_m=deep, point_depth_m=(Rw, d))


@piece('rank.depth', needs=['road_depth_m'], gives=['road_score'])
def depth(tray): return dict(road_score=tray['road_depth_m'])


@piece('rank.wet_length', needs=['road_depth_m', 'point_depth_m', 'crossings'], gives=['road_score'])
def wet_length(tray, over=.15, brook_m=60.):
    """Metres of road under more than `over` m of water (a point every 2 m); among equals, the deeper one first. Chosen in rules/squares.md.
    brook_m: a road whose brook runs over it by more than `over` counts as this many metres more, because that water is fast and closes the road (rules/culverts.md)."""
    r, d = tray['point_depth_m']; n = np.bincount(r[d > over], minlength=max(tray['road_depth_m'], default=-1) + 1) * 2.; c = tray['crossings']; n[np.unique(c[c[:, 5] > over, 6]).astype(int)] += brook_m; return dict(road_score={k: float(n[k]) + min(v, 9.) / 100 for k, v in tray['road_depth_m'].items()})


@piece('pipes.over_ground', needs=['grid', 'paved_mm', 'soil_mm', 'joined_share'], gives=['water_in_mm', 'street_pipes'])
def over_ground(tray):
    """No pipes at all: every drop starts where it fell."""
    _, on, flat, _, _ = _squares(tray['grid']); a = tray['joined_share']; w = np.zeros((len(tray['paved_mm']), on.size)); w[:, flat] = tray['paved_mm'] * a + tray['soil_mm'] * (1 - a); return dict(water_in_mm=w.reshape(len(w), *on.shape), street_pipes=(np.zeros((0, 4), int), np.zeros((len(w), 0))))
