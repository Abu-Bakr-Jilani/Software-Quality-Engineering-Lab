from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://demoqa.com/automation-practice-form")

time.sleep(6)

# Locate phone number field
phone = driver.find_element(By.ID, "userNumber")

# Enter alphabetical characters
phone.send_keys("ABCDEF")

time.sleep(6)

# Read entered value
entered_value = phone.get_attribute("value")

print("Entered Phone Number:", entered_value)

if entered_value == "":
    print("PASS: Alphabetical characters were rejected.")
else:
    print("Alphabetical characters were accepted by the field.")

time.sleep(6)
driver.quit()

