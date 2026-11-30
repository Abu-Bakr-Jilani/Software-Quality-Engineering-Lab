
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Launch Chrome browser
driver = webdriver.Chrome()
driver.maximize_window()

# Open DemoQA Alerts page
driver.get("https://demoqa.com/alerts")

wait = WebDriverWait(driver, 10)

# ---------------------------------
# Exercise 1: Simple Alert
# ---------------------------------

print("EXERCISE 1: SIMPLE ALERT")

# Click simple alert button
simple_button = wait.until(
    EC.element_to_be_clickable((By.ID, "alertButton"))
)
simple_button.click()

# Switch to alert
alert = wait.until(EC.alert_is_present())

# Read alert message
print("Alert Message:", alert.text)

# Accept alert
alert.accept()

print("Simple Alert Accepted Successfully")

time.sleep(1)


# ---------------------------------
# Exercise 2: Confirm Dialog
# ---------------------------------

print("\nEXERCISE 2: CONFIRM DIALOG")

# Click confirm button
confirm_button = wait.until(
    EC.element_to_be_clickable((By.ID, "confirmButton"))
)
confirm_button.click()

# Wait for confirmation dialog
confirm_alert = wait.until(EC.alert_is_present())

# Read confirmation message
print("Confirm Message:", confirm_alert.text)
time.sleep(2)

# Dismiss dialog (Click Cancel)
confirm_alert.dismiss()

# Capture result from webpage
confirm_result = wait.until(
    EC.visibility_of_element_located((By.ID, "confirmResult"))
)

print("Confirm Result:", confirm_result.text)

time.sleep(2)


# ---------------------------------
# Exercise 3: Prompt Dialog
# ---------------------------------

print("\nEXERCISE 3: PROMPT DIALOG")

# Click prompt button
prompt_button = wait.until(
    EC.element_to_be_clickable((By.ID, "promtButton"))
)
prompt_button.click()
time.sleep(9)

# Wait for prompt dialog
prompt_alert = wait.until(EC.alert_is_present())

# Enter name
name = "Abu Bakr"
prompt_alert.send_keys(name)

# Accept prompt
prompt_alert.accept()

# Verify response on webpage
prompt_result = wait.until(
    EC.visibility_of_element_located((By.ID, "promptResult"))
)

print("Prompt Response:", prompt_result.text)
time.sleep(2)

# Verify entered name
if name in prompt_result.text:
    print("Name Verified Successfully!")
else:
    print("Name Verification Failed!")

time.sleep(2)

# Close browser
driver.quit()