# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# import time
#
# # Step 1: Launch browser
# driver = webdriver.Chrome()
# driver.maximize_window()
#
# # Step 2: Open login page
# driver.get("https://your-portal-url.com/login")  # Replace with actual login URL
#
# # Step 3: Log in using valid credentials
# driver.find_element(By.ID, "username").send_keys("jagadeeshyesodha@gmail.com")
# driver.find_element(By.ID, "password").send_keys("Jiyahiya@24")  # Replace with actual ID and password
# driver.find_element(By.ID, "loginBtn").click()  # Replace with actual login button ID
#
# # Step 4: Wait for dashboard to load
# WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "dashboard")))  # Replace with actual dashboard ID
#
# # Step 5: Click Logout
# driver.find_element(By.ID, "logoutBtn").click()  # Replace with actual logout button ID
#
# # Step 6: Validate redirection to login/homepage
# WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "loginBtn")))  # Or homepage element
# print("Logout test passed: User redirected successfully.")
#
# time.sleep(3)
#
# # Step 7: Close browser
# driver.quit()





# test_logout.py
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

VALID_EMAIL = "jagadeeshyesodha@gmail.com"
VALID_PASSWORD = "Jiyahiya@24"

@pytest.fixture(scope="function")
def driver():
    service = Service(ChromeDriverManager().install())
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    drv = webdriver.Chrome(service=service, options=options)
    yield drv
    drv.quit()

def test_logout(driver, wait=None):
    driver.get("https://www.guvi.in/login")
    wait = WebDriverWait(driver, 12)

    # Login process
    email_input = wait.until(EC.visibility_of_element_located((By.ID,"email")))
    email_input.send_keys("jagadeeshyesodha@gmail.com")

    password_input = wait.until(EC.visibility_of_element_located((By.ID,"password")))
    password_input.send_keys("Jiyahiya@24")

    login_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Login')]")))
    login_button.click()

    # Wait until profile/dashboard is visible
    wait.until(EC.url_contains("/profile"))

    # Locate logout option (usually under profile dropdown menu)
    profile_icon = wait.until(EC.visibility_of_element_located((By.XPATH, "//div[@class='profile-icon']")))
    profile_icon.click()

    logout_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Logout']")))
    logout_button.click()

    wait.until(EC.url_contains("login"))

    # Verify user is redirected
    wait.until(lambda d: "login" in d.current_url or "guvi.in" in d.current_url)
    assert "login" in driver.current_url or "guvi.in" in driver.current_url

    print("Logout successful and user redirected.")























