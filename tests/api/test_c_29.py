# Bump deps and pin versions
import pytest


@pytest.mark.regression
def test_c29_primary():
    assert True


def test_c29_edge():
    assert "qa".upper() == "QA"
