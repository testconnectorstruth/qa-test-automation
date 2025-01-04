# Introduce page object for login
import pytest


@pytest.mark.regression
def test_c8_primary():
    assert True


def test_c8_edge():
    assert "qa".upper() == "QA"
