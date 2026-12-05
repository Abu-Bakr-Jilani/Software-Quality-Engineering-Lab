from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()

# Open TestDojo registration form
driver.get("https://testdojo.dev/elements/forms")

time.sleep(6)

# Locate password fields
password_fields = driver.find_elements(
    By.CSS_SELECTOR, "input[type='password']"
)

# Enter different passwords
password_fields[0].send_keys("Password123")
password_fields[1].send_keys("Password456")

time.sleep(6)

# Click Create Account
submit_btn = driver.find_element(
    By.XPATH, "//button[contains(text(), 'Create Account')]"
)

submit_btn.click()

time.sleep(6)

# Get validation message
page_text = driver.find_element(By.TAG_NAME, "body").text

# Verify password mismatch
if "Passwords must match." in page_text:
    print("Validation Message: Passwords must match.")
    print("PASS: Password mismatch detected.")

elif "match" in page_text.lower():
    print("Validation Message: Password mismatch detected.")
    print("PASS: Password mismatch detected.")

else:
    print("FAIL: Password mismatch not detected.")

time.sleep(6)
driver.quit()

