"""A chain goes on from the flow that another job has worked out."""
import numpy as np
import pytest
from flood import places
from flood.jobs.chain_run import handed_on


def test_basins_above_a_given_one_are_not_run_again(tmp_path):
    f = tmp_path / 'a.npz'; np.savez(f, **{'010900030102_x': np.arange(3.), '010900030104_x': np.ones(3), '010900030104_y': np.ones(3)}); order = places.order(['010900030105'])
    left = handed_on(order, ['x'], [f], tmp_path / 'out'); assert '010900030101' not in left and '010900030102' not in left and left[-1] == '010900030105'
    assert (np.load(tmp_path / 'out/010900030102_x.npz')['m3s'] == np.arange(3.)).all()
    assert handed_on(order, ['x', 'y'], [f], tmp_path / 'out')[:2] == order[:2]      # 0102 lacks the second storm, so it is run with all above it
    with pytest.raises(FileNotFoundError): handed_on(order, ['x'], [tmp_path / 'none.npz'], tmp_path / 'out')      # started too early: stop, do not run it all again
