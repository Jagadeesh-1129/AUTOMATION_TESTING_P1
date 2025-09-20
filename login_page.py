from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://www.google.com/search?q=flowers&tbm=isch")

wait = WebDriverWait(driver, 10)
first_image = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "cC9Rib")))
first_image.click()

preview_image = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "cC9Rib")))

img_url = preview_image.get_attribute("src")
print("Image URL:", img_url)

time.sleep(5)

driver.quit()
