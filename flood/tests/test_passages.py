import numpy as np
from flood.site import passages as P
from flood.site.everywhere import squares


def test_a_cut_one_square_wide_stays_open():
    """A hollow behind a bank with a cut of 2 m: at 3 m the mean shuts the cut and water stands 1 m deep; kept open it runs off as on the fine ground, and no square goes below the level at which water leaves there."""
    Z = np.full((60, 90), 12., 'f4'); Z[20:40, 20:40] = 10; Z[30, 40:] = np.linspace(10, 9, 50); C = squares(Z, 3); deep = lambda G: float(np.nanmax(P.spill(G.astype('f4'))[0] - G)); assert deep(Z) < .05 and deep(C) > .6
    G, cut = P.keep(Z, C, 3); assert deep(G) <= .12 and (G <= C + 1e-6).all() and G.min() >= 8.99 and cut.sum() < 60 and (G == C)[~cut].all()


def test_a_gap_between_two_roofs_opens_a_wall():
    Z = np.full((60, 60), 10., 'f4'); Z[30:] = 11; Z[:, 0] = Z[0] = Z[:, -1] = 12; Z[28:30] = np.nan; Z[28:30, 31] = 10; Z[30:, 31] = np.linspace(10, 9, 30); C = squares(Z, 3); C[18:20] = np.nan; G, cut = P.keep(Z, C, 3); assert np.nanmax(P.spill(G.astype('f4'))[0][5:15, 5:30] - 10) < .12
