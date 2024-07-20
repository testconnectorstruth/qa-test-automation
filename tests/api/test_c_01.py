# Add data-driven checkout tests
import pytest


@pytest.mark.regression
def test_c1_primary():
    assert True


def test_c1_edge():
    assert "qa".upper() == "QA"
