import json, pytest
from flood.checks import road_test as R


def table(old, long_): return {f'new model - {b}, {k}': v for b, v in (('old model', old), ('length', long_), ('length_traffic', long_)) for k in R.FAIR}


def test_the_verdict_follows_the_rule():
    assert R.judge(table(['', 8, 1, 15], ['', 9, 2, 16])) .startswith('By the rule: BETTER') and 'above both' in R.judge(table(['', 8, 1, 15], ['', 9, 2, 16]))
    assert "CAN'T TELL" in R.judge(table(['', 5, -2, 12], ['', 9, 2, 16])) and 'NOT above' in R.judge(table(['', 8, 1, 15], ['', -1, -9, 5])) and 'WORSE' in R.judge(table(['', -8, -15, -1], ['', 9, 2, 16]))


def test_a_missing_part_stops_the_score(tmp_path):
    f = tmp_path / 'whole_open'; f.mkdir(); (f / 'chain_0.npz').write_bytes(b'')
    with pytest.raises(SystemExit, match='missing'): R.whole(f)
