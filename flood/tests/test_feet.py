import numpy as np
from flood.site.heights import feet


def test_the_foot_of_the_wall_is_lifted_and_a_real_dip_is_not():
    f = np.full(60, 108.); f[20:30] = 105.4; f[19] = 106.2; f[30:32] = 107.; f[45:48] = 107.; h = f.copy(); h[20:30] = 107.9
    y = feet(f, h); assert (y[19:32] > 107.7).all() and (y[45:48] == 107).all() and (y[:19] == 108).all()
