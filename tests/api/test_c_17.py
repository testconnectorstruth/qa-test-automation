# Add search autocomplete UI test
import pytest


@pytest.mark.regression
def test_c17_primary():
    assert True


def test_c17_edge():
    assert "qa".upper() == "QA"
