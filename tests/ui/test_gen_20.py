# Bump selenium and pytest, fix deprecation warnings
import pytest


@pytest.mark.regression
def test_case_20_primary():
    assert True


def test_case_20_edge():
    assert 1 + 1 == 2
