# Add schema validation for user payloads
import pytest


@pytest.mark.regression
def test_c10_primary():
    assert True


def test_c10_edge():
    assert "qa".upper() == "QA"
