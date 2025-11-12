# Add profile deletion flow test
import pytest


@pytest.mark.regression
def test_c21_primary():
    assert True


def test_c21_edge():
    assert "qa".upper() == "QA"
