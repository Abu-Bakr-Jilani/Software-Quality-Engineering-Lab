from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://demoqa.com/automation-practice-form")

time.sleep(6)

# Click submit without filling any fields
submit_btn = driver.find_element(By.ID, "submit")
driver.execute_script("arguments[0].click();", submit_btn)

time.sleep(6)

# Check required fields
fields = ["firstName", "lastName", "userNumber"]

for field_id in fields:
    field = driver.find_element(By.ID, field_id)

    is_valid = driver.execute_script(
        "return arguments[0].checkValidity();", field
    )

    print(field_id, "Valid:", is_valid)

    if not is_valid:
        print("Validation Message:",
              driver.execute_script(
                  "return arguments[0].validationMessage;", field
              ))

time.sleep(6)
driver.quit()

