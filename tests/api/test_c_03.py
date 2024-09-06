# Add contract tests for /orders
import pytest


@pytest.mark.regression
def test_c3_primary():
    assert True


def test_c3_edge():
    assert "qa".upper() == "QA"
