
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.maximize_window()

# Open website
driver.get("https://www.selenium.dev/selenium/web/web-form.html")

# Wait until dropdown is available
wait = WebDriverWait(driver, 10)

# Correct locator: name="my-select"
dropdown = wait.until(
    EC.presence_of_element_located((By.NAME, "my-select"))
)

# Create Select object
select = Select(dropdown)

# Method 1: Select by visible text
select.select_by_visible_text("One")
print("Selected by Visible Text:", select.first_selected_option.text)

time.sleep(1)

# Method 2: Select by index
select.select_by_index(2)
print("Selected by Index:", select.first_selected_option.text)

time.sleep(1)

# Method 3: Select by value
select.select_by_value("3")
print("Selected by Value:", select.first_selected_option.text)

time.sleep(2)

driver.quit()
