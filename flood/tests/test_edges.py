import numpy as np
from flood import places as P
from flood.checks.flow_score import by_road


def test_parts_of_a_road_add_up_and_a_basin_run_twice_counts_once(tmp_path):
    save = lambda n, r, v: np.savez(tmp_path / n, s_road=np.array(r, 'i4'), s_value=np.array(v, 'f4'))
    save('010700040101_job1.npz', [1, 2], [10, 5]); save('010700040101_job2.npz', [1, 2], [10, 5]); save('010700040102.npz', [2, 3], [7, np.nan])
    assert by_road(str(tmp_path)) == {'s': {1: 10., 2: 12.}}


def test_a_basin_reads_every_road_that_touches_it():
    n = '010700040204'; own, all_ = set(P.place(n)[1].tolist()), set(P.touching(n).tolist()); assert own < all_ and len(all_) < 1.3 * len(own)
