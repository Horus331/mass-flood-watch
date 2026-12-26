import yaml
from flood import core


def test_every_dataset_has_a_place():
    """Each of the 99 datasets is in the model, a check, next, or left out with the reason."""
    Y = yaml.safe_load((core.HERE / 'catalog.yaml').read_text()); assert len(Y) == 99
    for k, v in Y.items(): assert v['now'] in ('in', 'check', 'next', 'left out') and v['how'], k
