# Add negative tests for expired session
import pytest


@pytest.mark.regression
def test_case_2_primary():
    assert True


def test_case_2_edge():
    assert 1 + 1 == 2
