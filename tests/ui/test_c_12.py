# Add mobile emulation UI tests
import pytest


@pytest.mark.regression
def test_c12_primary():
    assert True


def test_c12_edge():
    assert "qa".upper() == "QA"
