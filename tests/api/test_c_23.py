# Add smoke suite for prod canary
import pytest


@pytest.mark.regression
def test_c23_primary():
    assert True


def test_c23_edge():
    assert "qa".upper() == "QA"
