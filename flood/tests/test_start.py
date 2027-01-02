from flood import places
from flood.pieces.steps import before


def test_land_behind_the_reservoir_gives_only_what_the_dam_lets_out():
    assert 5 <= before('010700040203', 'ev20261228w') <= 9      # rules/when.md: 3 m3/s measured at Clinton, and 54 km2 of land below the dam
    assert 30 <= before('010700040205', 'ev20261228w') <= 53     # the Nashua at Ayer, about 40 from the gauges around it


def test_free_rivers_keep_their_land():
    b = before('010900010604', 'ev20261228w') / places.km2('010900010604'); assert abs(b - .0701) < 1e-4


def test_a_storm_without_a_known_release_stops_the_run():
    import pytest
    with pytest.raises(KeyError): before('010700040203', 'mar2010a')
    assert before('010900010604', 'mar2010a') > 0      # a river that does not come from the reservoir runs as ever


def test_the_release_is_in_cubic_metres_a_second():
    """Where the hourly gauge lacks a storm the day before is taken, and that file is per km2 (18 storms had a release 285 times too small, found by the hourly check)."""
    import json
    from flood import core
    J = json.loads((core.HERE / 'data/release.json').read_text()); D = json.loads((core.HERE / 'data/usgs_days.json').read_text()); day = lambda s: (D.get(s, {}).get('flow', {}).get(J['gauge']) or 0) * J['km2']
    assert [s for s, v in J['m3s'].items() if v < .05 and day(s) >= .05] == [] and abs(J['m3s']['ev20110908'] - day('ev20110908')) < .01
