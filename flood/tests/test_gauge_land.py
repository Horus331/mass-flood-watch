from flood import places


def test_the_ridge_lies_inside():
    import json; from shapely.geometry import shape
    g = shape(json.loads((places.ROOT / 'flood/data/usgs_basins.json').read_text())['01175670']['geometry']); assert shape(places.place('01175670')[0]).contains(g)
