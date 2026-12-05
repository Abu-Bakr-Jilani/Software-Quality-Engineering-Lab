from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://www.google.com")

driver.maximize_window()
time.sleep(3)

# Locate the header section
header = driver.find_element(By.ID, "gb")

# Capture header screenshot
header.screenshot("header_screenshot.png")

print("Header screenshot saved.")

driver.quit()

