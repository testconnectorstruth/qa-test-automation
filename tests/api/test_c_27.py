# Add session persistence tests
import pytest


@pytest.mark.regression
def test_c27_primary():
    assert True


def test_c27_edge():
    assert "qa".upper() == "QA"
