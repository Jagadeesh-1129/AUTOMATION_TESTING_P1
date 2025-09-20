# test_valid_login_debug.py
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

VALID_EMAIL = "jagadeeshyesodha@gmail.com"
VALID_PASSWORD = "Jiyahiya@24"


@pytest.fixture
def driver():
    service = Service(ChromeDriverManager().install())
    opts = webdriver.ChromeOptions()
    opts.add_argument("--start-maximized")
    # use fresh profile to avoid already-logged-in states
    opts.add_argument("--disable-extensions")
    drv = webdriver.Chrome(service=service, options=opts)
    yield drv
    drv.quit()


def find_clickable(wait, candidates):
    for by, val in candidates:
        try:
            el = wait.until(EC.element_to_be_clickable((by, val)))
            return el, (by, val)
        except Exception:
            continue
    return None, None


def test_valid_login_debug(driver):
    driver.get("https://www.guvi.in/login")
    wait = WebDriverWait(driver, 12)

    # first, confirm form inputs exist
    try:
        email_el = wait.until(EC.visibility_of_element_located((By.ID, "email")))
        pwd_el = wait.until(EC.visibility_of_element_located((By.ID, "password")))
    except Exception:
        # try alternative common names
        alt_attempt = driver.page_source[:4000]
        print("\n--- PAGE SNIPPET FOR INPUTS (first 4k chars) ---\n")
        print(alt_attempt)
        pytest.fail("Email/password inputs not found by ID 'email'/'password'. Paste snippet above if you need help.")

    email_el.clear()
    email_el.send_keys(VALID_EMAIL)
    pwd_el.clear()
    pwd_el.send_keys(VALID_PASSWORD)

    # candidate locators for the login/submit control (try several)
    candidates = [
        (By.XPATH,
         "//button[contains(translate(., 'jagadeeshyesodha@gmail.com','Jiyahiya@24'),'login')]"),
        (By.XPATH,
         "//input[@type='submit' and (contains(@value,'Login') or contains(translate(@value,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'login'))]"),
        (By.CSS_SELECTOR, "button[type='submit']"),
        (By.CSS_SELECTOR, "input[type='submit']"),
        (By.XPATH, "//button[contains(@class,'login') or contains(@id,'login')]"),
        (By.XPATH, "//button[contains(.,'Sign In') or contains(.,'Sign in')]"),
        (By.XPATH, "//button[contains(.,'Log in') or contains(.,'Log In')]"),
    ]

    submit_el, used = find_clickable(wait, candidates)
    if not submit_el:
        # helpful debug output
        print("\n--- PAGE SNIPPET (first 8k chars) ---\n")
        print(driver.page_source[:8000])
        pytest.fail(
            "Login submit/button not found by candidate locators. Paste the printed snippet or copy the exact element HTML in your next message.")

    print("Using locator:", used)
    submit_el.click()

    # wait for navigation to profile/dashboard
    wait.until(lambda
                   d: "/profile" in d.current_url or "/dashboard" in d.current_url or d.current_url != "https://www.guvi.in/login")
    assert "/profile" in driver.current_url or "/dashboard" in driver.current_url or "/home" in driver.current_url
