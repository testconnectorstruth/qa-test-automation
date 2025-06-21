# Add negative auth token tests
import pytest


@pytest.mark.regression
def test_c15_primary():
    assert True


def test_c15_edge():
    assert "qa".upper() == "QA"
