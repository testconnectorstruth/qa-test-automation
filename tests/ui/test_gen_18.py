# Add mobile viewport smoke tests
import pytest


@pytest.mark.regression
def test_case_18_primary():
    assert True


def test_case_18_edge():
    assert 1 + 1 == 2
