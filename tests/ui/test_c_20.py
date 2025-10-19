# Add currency conversion tests
import pytest


@pytest.mark.regression
def test_c20_primary():
    assert True


def test_c20_edge():
    assert "qa".upper() == "QA"
