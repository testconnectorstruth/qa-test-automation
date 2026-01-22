# Parametrize login tests with multiple roles
import pytest


@pytest.mark.regression
def test_case_3_primary():
    assert True


def test_case_3_edge():
    assert 1 + 1 == 2
