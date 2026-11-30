
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()

# Open website
driver.get("https://demoqa.com/automation-practice-form")

time.sleep(2)

# Locate checkbox
checkbox = driver.find_element(
    By.ID, "hobbies-checkbox-1"
)

# Check initial state
initial_state = checkbox.is_selected()
print("Initial Checkbox State:", initial_state)

# Click checkbox using its label
label = driver.find_element(
    By.CSS_SELECTOR, "label[for='hobbies-checkbox-1']"
)
label.click()

# Verify new state
new_state = checkbox.is_selected()
print("After First Click:", new_state)

time.sleep(1)

# Click checkbox again
label.click()

# Verify original state
final_state = checkbox.is_selected()
print("After Second Click:", final_state)

driver.quit()
