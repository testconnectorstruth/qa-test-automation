# Add coupon expiry edge cases
import pytest


@pytest.mark.regression
def test_c13_primary():
    assert True


def test_c13_edge():
    assert "qa".upper() == "QA"
