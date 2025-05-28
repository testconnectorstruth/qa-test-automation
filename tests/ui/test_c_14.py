# Parallelize test runs with pytest-xdist
import pytest


@pytest.mark.regression
def test_c14_primary():
    assert True


def test_c14_edge():
    assert "qa".upper() == "QA"
