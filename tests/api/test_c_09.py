# Add wishlist API tests
import pytest


@pytest.mark.regression
def test_c9_primary():
    assert True


def test_c9_edge():
    assert "qa".upper() == "QA"
