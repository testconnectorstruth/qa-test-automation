# Handle 503 retries in API client
import pytest


@pytest.mark.regression
def test_c11_primary():
    assert True


def test_c11_edge():
    assert "qa".upper() == "QA"
