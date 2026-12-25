"""One river gauge, some storms. ARG file: {"experiment": "...yaml", "jobs": [["gauge", ["storm", ...]], ...]} -> send/<gauge>.json"""
import json
from flood import core
from flood.checks import gauges


def main(arg, index, out):
    J = json.loads((core.HERE / arg).read_text()); g, storms = J['jobs'][index]; gauges.main(g, storms, J['experiment'], out + '/send')
