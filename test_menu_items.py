# test_menu_items.py
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

MENU_ITEMS = ["Courses", "LIVE Classes", "Practice"]

@pytest.fixture(scope="function")
def driver():
    service = Service(ChromeDriverManager().install())
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    drv = webdriver.Chrome(service=service, options=options)
    yield drv
    drv.quit()

def test_menu_items_visible(driver):
    driver.get("https://www.guvi.in/")
    wait = WebDriverWait(driver, 10)

    for item in MENU_ITEMS:
        try:
            menu_element = wait.until(
                EC.visibility_of_element_located((By.LINK_TEXT, item))
            )
            assert menu_element.is_displayed(), f"{item} not visible!"
            print(f"{item} menu item is visible")
        except Exception:
            # fallback: check by partial text
            try:
                menu_element = wait.until(
                    EC.visibility_of_element_located((By.PARTIAL_LINK_TEXT, item.split()[0]))
                )
                assert menu_element.is_displayed(), f"{item} not visible!"
                print(f"{item} menu item is visible (via partial match)")
            except Exception:
                pytest.fail(f"{item} menu item not found in header/nav bar")
