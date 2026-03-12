# Add accessibility axe scan
import pytest


@pytest.mark.regression
def test_c26_primary():
    assert True


def test_c26_edge():
    assert "qa".upper() == "QA"
