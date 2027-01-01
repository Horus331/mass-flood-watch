import pytest
from flood import places as P

G = ['010900010602', '010900010603', '010900010604']


@pytest.fixture
def joined(): P.join([G]); yield; P.join([])


def test_joined_basins_are_one_piece_with_all_their_roads_and_land(joined):
    from shapely.geometry import shape
    g = shape(P.place(G[-1])[0]); assert g.geom_type == 'Polygon' and len(g.interiors) == 0
    assert P.above(G[-1]) == ['010900010601'] and P.order(['010900010701']) == ['010900010601', G[-1], '010900010701'] and P.order([G[0]]) == ['010900010601', G[-1]]
    k = P.km2('010900010701'); P.join([]); assert abs(P.km2('010900010701') - k) < .1 and P.order(['010900010701'])[1:4] == G


def test_apart_again_after(joined):
    n = len(P.touching(G[-1])); P.join([]); assert len(P.touching(G[-1])) < n and P.above(G[-1]) == G[:2]


def test_a_reader_of_joined_files_knows_the_join():
    """FLOOD_JOIN names the run's list: then a basin's points hold those of the basins joined with it, without any call."""
    import os, subprocess, sys
    q = "from flood import places; print(len(places.touching('010700050104')))"; n = [int(subprocess.run([sys.executable, '-c', q], env=os.environ | {'FLOOD_JOIN': v}, capture_output=True, text=True, check=True).stdout) for v in ('', 'site_dec28_next', 'site_c_dec28')]; assert n[0] == n[1] < n[2]
