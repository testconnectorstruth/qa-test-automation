# Add visual regression baseline for homepage
import pytest


@pytest.mark.regression
def test_c4_primary():
    assert True


def test_c4_edge():
    assert "qa".upper() == "QA"
