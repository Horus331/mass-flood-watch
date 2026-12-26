import importlib, pkgutil
import pytest, flood

NAMES = [m.name for p in ('checks', 'jobs', 'pieces') for m in pkgutil.iter_modules([f'{flood.__path__[0]}/{p}'], f'flood.{p}.')]


@pytest.mark.parametrize('name', NAMES)
def test_every_file_opens(name): compile(open(importlib.util.find_spec(name).origin).read(), name, 'exec')
