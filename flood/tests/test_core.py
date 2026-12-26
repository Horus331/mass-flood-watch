"""The core with toy pieces: it must check, remember, and change one thing at a time."""
import tempfile
from pathlib import Path
import numpy as np, yaml
from flood import core


def test_core():
    calls = []
    @core.piece('rain.toy', needs=['storm'], gives=['paved_mm'])
    def rain(tray, mm=10): calls.append('rain'); return {'paved_mm': np.full((2, 2, 2), float(mm))}
    @core.piece('ground.toy', needs=['paved_mm'], gives=['soil_mm'])
    def ground(tray, keep=.5): calls.append('ground'); return {'soil_mm': tray['paved_mm'] * keep}
    with tempfile.TemporaryDirectory() as d:
        d = Path(d); (d / 'base.yaml').write_text(yaml.dump(dict(pieces=dict(rain="toy", ground="toy")), sort_keys=False))
        (d / 'wet.yaml').write_text(yaml.dump(dict(base='base', change=dict(ground=dict(use='toy', keep=.9)))))
        a = core.run(core.settings(d / 'base.yaml'), 's1', d / 'c'); assert a['soil_mm'].max() == 5 and calls == ['rain', 'ground']
        core.run(core.settings(d / 'base.yaml'), 's1', d / 'c'); assert calls == ['rain', 'ground']                          # nothing twice
        b = core.run(core.settings(d / 'wet.yaml'), 's1', d / 'c'); assert b['soil_mm'].max() == 9 and calls == ['rain', 'ground', 'ground']
        (d / 'bad.yaml').write_text(yaml.dump(dict(base='base', change=dict(ground=dict(use='toy', keep=-1)))))
        try: core.run(core.settings(d / 'bad.yaml'), 's1'); raise AssertionError('negative water passed')
        except ValueError: pass
        (d / 'two.yaml').write_text(yaml.dump(dict(base='base', change=dict(ground='toy', rain='toy'))))
        try: core.settings(d / 'two.yaml'); raise AssertionError('two changes passed')
        except ValueError: pass
    for k in ('rain.toy', 'ground.toy'): core.PIECES.pop(k)


def test_what_does_not_depend_on_the_storm_is_worked_out_once():
    calls = []
    @core.piece('shape.toy', needs=['place'], gives=['ground_m'])
    def shape(tray): calls.append('shape'); return {'ground_m': np.zeros(3)}
    @core.piece('rain.toy', needs=['storm', 'ground_m'], gives=['paved_mm'])
    def rain(tray): calls.append(tray['storm']); return {'paved_mm': tray['ground_m'] + 1}
    conf = dict(pieces=dict(shape='toy', rain='toy')); keep = {}
    for s in ('a', 'b', 'a'): core.run(conf, s, keep, place='here')
    assert calls == ['shape', 'a', 'b', 'a'] and len(keep) == 1
    for k in ('rain.toy', 'shape.toy'): core.PIECES.pop(k)


if __name__ == '__main__': test_core(); print('ok core')


def test_every_experiment_names_pieces_that_exist():
    core.load_pieces()
    for f in (core.HERE / 'experiments').glob('*.yaml'):
        have = {'storm', 'place'}
        for slot, spec in core.settings(f)['pieces'].items(): p = core.PIECES[f"{slot}.{spec if isinstance(spec, str) else spec['use']}"]; assert set(p['needs']) <= have, (f.name, slot, set(p['needs']) - have); have |= set(p['gives'])
        assert 'road_score' in have


def test_basins_run_after_the_ones_above_them():
    from flood import places
    o = places.order(['010700040103']); assert o == ['010700040101', '010700040102', '010700040103'] or o.index('010700040103') == len(o) - 1 and set(places.above('010700040103')) <= set(o)


def test_wet_length_counts_metres_and_puts_the_deeper_road_first_among_equals():
    from flood.pieces import steps as S
    r = np.array([0, 0, 0, 1, 1, 2, 2]); d = np.array([.2, .3, .1, .5, 0, .2, .0]); v = S.wet_length(dict(point_depth_m=(r, d), road_depth_m={0: .3, 1: .5, 2: .2, 3: 0.}, crossings=np.array([[9, 0, 0, 5, 1, .1, 1], [9, 0, 0, 5, 1, .4, 3]])))['road_score']
    assert int(v.pop(3)) == 60; v[3] = 0      # a brook 40 cm over road 3; the one 10 cm over road 1 does not count
    assert int(v[0]) == 4 and int(v[1]) == int(v[2]) == 2 and v[0] > v[1] > v[2] > v[3] == 0
