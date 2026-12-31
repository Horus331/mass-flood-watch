from flood import places
from flood.pieces.steps import before


def test_land_behind_the_reservoir_gives_only_what_the_dam_lets_out():
    assert 5 <= before('010700040203', 'ev20261228w') <= 9      # rules/when.md: 3 m3/s measured at Clinton, and 54 km2 of land below the dam
    assert 30 <= before('010700040205', 'ev20261228w') <= 53     # the Nashua at Ayer, about 40 from the gauges around it


def test_free_rivers_keep_their_land():
    b = before('010900010604', 'ev20261228w') / places.km2('010900010604'); assert abs(b - .0701) < 1e-4
