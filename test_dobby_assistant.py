# test_dobby_assistant.py
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Candidate locators we will try for the Dobby / chat assistant:
CANDIDATES = [
    (By.ID, "chatbot"),  # common id
    (By.CSS_SELECTOR, ".dobby, .dobby-assistant, .chatbot, .guvi-chat"),  # common classes
    (By.CSS_SELECTOR, "iframe[src*='chat']"),  # chatbot inside an iframe
    (By.XPATH,
     "//*[contains(@class,'chat') and contains(translate(., 'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'dobby')]"),
    (By.XPATH, "//*[contains(translate(@id,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'dobby')]"),
    (By.XPATH, "//div[contains(@aria-label,'chat') or contains(@aria-label,'Dobby') or contains(@role,'dialog')]"),
]


@pytest.fixture(scope="function")
def driver():
    service = Service(ChromeDriverManager().install())
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    # keep profile clean so we don't get an already-open chat session interfering
    options.add_argument("--disable-extensions")
    drv = webdriver.Chrome(service=service, options=options)
    yield drv
    drv.quit()


def find_chat_widget(wait, driver):
    """Try each candidate locator and return the first visible/clickable element or iframe."""
    for by, val in CANDIDATES:
        try:
            # If iframe candidate, return the iframe element (so caller can switch_to.frame if needed)
            if by == By.CSS_SELECTOR and "iframe" in val:
                iframe = wait.until(EC.presence_of_element_located((by, val)))
                if iframe.is_displayed():
                    return "iframe", iframe, (by, val)
                continue

            el = wait.until(EC.visibility_of_element_located((by, val)))
            if el and el.is_displayed():
                return "element", el, (by, val)
        except Exception:
            continue
    return None, None, None


def test_dobby_assistant_present(driver):
    driver.get("https://www.guvi.in/")
    wait = WebDriverWait(driver, 12)

    kind, node, used = find_chat_widget(wait, driver)
    if not node:
        # helpful debug: print first 8000 chars of page HTML so you can paste it here
        snippet = driver.page_source[:8000]
        print("\n--- PAGE SNIPPET (first 8k chars) ---\n")
        print(snippet)
        pytest.fail("Dobby/Chat widget not found by candidate locators. See printed snippet for inspection.")

    print(f"Found chat widget ({kind}) using locator: {used}")
    # If it's an iframe, verify switching works and there's some content
    if kind == "iframe":
        driver.switch_to.frame(node)
        # look for a known inside element (try several common ones)
        try:
            inner = wait.until(EC.presence_of_element_located((By.XPATH,
                                                               "//*[contains(@class,'widget') or contains(@id,'widget') or contains(translate(.,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'chat')]")))
            assert inner.is_displayed()
            print("✅ Dobby assistant iframe content visible")
        except Exception:
            # still consider found (iframe present) but fail the detailed check
            pytest.fail("Found chatbot iframe but could not find inner expected content inside it.")
        finally:
            driver.switch_to.default_content()
    else:
        # plain element was found and visible
        assert node.is_displayed()
        print("✅ Dobby assistant element is visible on the page")
