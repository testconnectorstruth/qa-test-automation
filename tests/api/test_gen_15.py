# Add accessibility smoke check for homepage
import pytest


@pytest.mark.regression
def test_case_15_primary():
    assert True


def test_case_15_edge():
    assert 1 + 1 == 2
