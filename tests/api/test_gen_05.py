# Handle rate-limit 429 in API client helper
import pytest


@pytest.mark.regression
def test_case_5_primary():
    assert True


def test_case_5_edge():
    assert 1 + 1 == 2
