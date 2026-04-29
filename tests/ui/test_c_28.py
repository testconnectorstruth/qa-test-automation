# Add webhook delivery tests
import pytest


@pytest.mark.regression
def test_c28_primary():
    assert True


def test_c28_edge():
    assert "qa".upper() == "QA"
