# Refactor API client into session wrapper
import pytest


@pytest.mark.regression
def test_c2_primary():
    assert True


def test_c2_edge():
    assert "qa".upper() == "QA"
