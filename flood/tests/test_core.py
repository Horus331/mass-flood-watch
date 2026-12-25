"""The core with toy pieces: it must check, remember, and change one thing at a time."""
import tempfile
from pathlib import Path
import numpy as np, yaml
from flood import core


def test_core():
    calls = []
    @core.piece('rain.toy', gives=['rain_mmh'])
    def rain(tray, mm=10): calls.append('rain'); return {'rain_mmh': np.full((2, 2, 2), float(mm))}
    @core.piece('ground.toy', needs=['rain_mmh'], gives=['runoff_mmh'])
    def ground(tray, keep=.5): calls.append('ground'); return {'runoff_mmh': tray['rain_mmh'] * keep}
    with tempfile.TemporaryDirectory() as d:
        d = Path(d); (d / 'base.yaml').write_text(yaml.dump(dict(pieces=dict(rain="toy", ground="toy")), sort_keys=False))
        (d / 'wet.yaml').write_text(yaml.dump(dict(base='base', change=dict(ground=dict(use='toy', keep=.9)))))
        a = core.run(core.settings(d / 'base.yaml'), 's1', d / 'c'); assert a['runoff_mmh'].max() == 5 and calls == ['rain', 'ground']
        core.run(core.settings(d / 'base.yaml'), 's1', d / 'c'); assert calls == ['rain', 'ground']                          # nothing twice
        b = core.run(core.settings(d / 'wet.yaml'), 's1', d / 'c'); assert b['runoff_mmh'].max() == 9 and calls == ['rain', 'ground', 'ground']
        (d / 'bad.yaml').write_text(yaml.dump(dict(base='base', change=dict(ground=dict(use='toy', keep=-1)))))
        try: core.run(core.settings(d / 'bad.yaml'), 's1'); raise AssertionError('negative water passed')
        except ValueError: pass
        (d / 'two.yaml').write_text(yaml.dump(dict(base='base', change=dict(ground='toy', rain='toy'))))
        try: core.settings(d / 'two.yaml'); raise AssertionError('two changes passed')
        except ValueError: pass
    for k in ('rain.toy', 'ground.toy'): core.PIECES.pop(k)


if __name__ == '__main__': test_core(); print('ok core')
