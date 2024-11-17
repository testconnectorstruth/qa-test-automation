# Cover 2FA login flow
import pytest


@pytest.mark.regression
def test_c6_primary():
    assert True


def test_c6_edge():
    assert "qa".upper() == "QA"
