import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from utils.config import BASE_URL


@pytest.fixture
def driver():
    d = webdriver.Chrome()
    d.implicitly_wait(10)
    yield d
    d.quit()


def test_homepage_title(driver):
    driver.get(BASE_URL)
    assert "Example" in driver.title


def test_login_link_present(driver):
    driver.get(BASE_URL)
    assert driver.find_element(By.LINK_TEXT, "Sign in")
