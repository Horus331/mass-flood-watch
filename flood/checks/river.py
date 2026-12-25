"""How model water is held against a river gauge. Everything here treats the river and the model the same way, hour for hour.

A storm after which the river does not rise is a river of 0 mm, and the model's water is still counted over the same hours: it is never a free point."""
import numpy as np
from scipy.signal import lfilter

SLOPE = .000546   # m3/s per km2 per hour: the rising line between river water that was there anyway and storm water (Hewlett and Hibbert 1967)


def hours(rain_starts, rain_ends, river_ends, n):
    """First and last hour to compare: from the hour before the rain to 24 h after it, or to the end of the river's rise if later."""
    return np.asarray(rain_starts) - 1, np.minimum(np.maximum(river_ends, np.asarray(rain_ends) + 25), n - 1)


def above_line(flow, km2):
    """Storm water in mm: hourly flow (m3/s) above a line that starts at the first hour's flow and rises by SLOPE."""
    return np.maximum(flow - flow[0] - SLOPE * km2 * np.arange(len(flow)), 0).sum() * 3.6 / km2


def as_river(runoff, keep):
    """Hourly runoff (mm) passed through one store that keeps `keep` of its water each hour, the river's own drain-down."""
    return lfilter([1 - keep], [1, -keep], runoff)


def ratios(model, river):
    """error (0 is exact), middle ratio, total ratio. 1 mm is added so that storms with no river water count without dividing by zero."""
    q = np.log((np.asarray(model) + 1) / (np.asarray(river) + 1)); return float(np.abs(q).mean()), float(np.exp(np.median(q))), float(np.sum(model) / max(np.sum(river), 1e-9))
