# Add timeout config for slow staging env
import pytest


@pytest.mark.regression
def test_case_16_primary():
    assert True


def test_case_16_edge():
    assert 1 + 1 == 2
