"""Bridges that are missing from the ground: flood/site/heights.py"""
import numpy as np
from flood.site.heights import cuts


def test_a_brook_cut_through_a_street_is_bridged():
    e = np.r_[np.full(20, 10.), 9., 8., 7.5, np.full(8, 7.4), 8., 9., 10., np.full(20, 10.2)]; (a, b), = cuts(e)
    assert 17 <= a <= 20 and 32 <= b <= 35


def test_a_real_underpass_stays():      # 7 % down and up again
    e = 10 - np.minimum(.14 * np.minimum(np.arange(80), np.arange(80)[::-1]), 4.); assert cuts(e) == []


def test_a_road_that_only_falls_stays():
    assert cuts(np.r_[np.full(20, 10.), np.linspace(10, 4, 12), np.full(30, 4.)]) == []


def test_one_storm_file_closes_a_road_only_with_six_metres():
    from flood.site import storm as st
    d = np.array([[0, 40, 0, 0, 0], [10, 35, 32, 31, 0], [0, 45, 45, 0, 0]]); assert (st.over(d) >= 30).tolist() == [False, True, False]
