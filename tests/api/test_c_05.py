# Add locust load test scaffold
import pytest


@pytest.mark.regression
def test_c5_primary():
    assert True


def test_c5_edge():
    assert "qa".upper() == "QA"
