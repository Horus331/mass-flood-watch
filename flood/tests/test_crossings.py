"""What an opening under a road carries (rules/culverts.md)."""
import numpy as np
from flood import water
from flood.pieces import steps


def test_opening_follows_the_culvert_tables():
    """Round pipes with a headwall, FHWA HDS-5 chart 1: 0.9 m with 1.8 m of water carries about 1.7 m3/s, 1.5 m with 2.25 m about 5. Within a third."""
    for d, head, want in ((.9, 1.8, 1.7), (1.5, 2.25, 5.0)): got = steps.carries(.785 * d * d, d, head); assert want / 1.33 < got < want * 1.33, (d, got)


def test_more_water_and_bigger_openings_carry_more():
    heads = np.linspace(.1, 4, 40); q = [steps.carries(.785, 1., h) for h in heads]; assert (np.diff(q) >= -1e-9).all(); assert steps.carries(2., 1., 2.) > steps.carries(1., 1., 2.)
    r = dict(span_m=None, rise_m=None, n_barrels=None, shape=None, nbi_id=None); assert steps.opening(r, 4.)[0] > steps.opening(r, 1.)[0]; assert steps.opening(dict(r, nbi_id='B1'), 50.) is None
    assert abs(steps.opening(dict(r, span_m=1., rise_m=1., n_barrels=2, shape='circular'), 1.)[0] - 1.57) < .01


def test_flow_handed_on_is_the_flow_put_in():
    """5 m3/s into the top of a straight brook: every square on the way hands on 5 m3/s once it runs evenly."""
    z = np.full((50, 600), 20.) - np.arange(600) * .01; z[21:24] -= 2; g = water.prepare(z, k=5, rough=.03); rain = np.zeros((4, 10, 120)); rain[:, 4, 2] = 5 * 3.6e6 / 100
    sink = np.zeros((10, 120), 'f4'); sink[:, -1] = 1e7; o = water.run(g, rain, 4, sink=sink, open_edge=False); q = o['flow_m3s'][:, 20:100].max(0); assert (abs(q - 5) < .3).all(), (q.min(), q.max())


def test_a_second_record_of_a_bridge_is_not_a_culvert():
    import numpy as np
    from flood.pieces.steps import second_records
    r = lambda span=None, nbi=None, shape=None: dict(span_m=span, nbi_id=nbi, shape=shape); C = [r(20., 'A1'), r(), r(1.2), r(), r(None, 'B2')]; x = np.array([0, 60, 60, 300, 1000.]); y = np.zeros(5)
    assert second_records(C, x, y, 100.).tolist() == [False, True, False, False, False]      # the unmeasured one beside the bridge only; a measured culvert there stays
    assert not second_records(C, x, y, 0.).any()      # off, as in every run so far
