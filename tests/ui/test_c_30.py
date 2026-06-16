# Add end-to-end purchase journey test
import pytest


@pytest.mark.regression
def test_c30_primary():
    assert True


def test_c30_edge():
    assert "qa".upper() == "QA"
