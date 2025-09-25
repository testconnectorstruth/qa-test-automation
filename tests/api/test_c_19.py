# Add flaky-test quarantine marker
import pytest


@pytest.mark.regression
def test_c19_primary():
    assert True


def test_c19_edge():
    assert "qa".upper() == "QA"
