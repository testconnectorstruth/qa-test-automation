# Add fixture for seeded test data cleanup
import pytest


@pytest.mark.regression
def test_case_12_primary():
    assert True


def test_case_12_edge():
    assert 1 + 1 == 2
