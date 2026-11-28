
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()

# Open website
driver.get("https://demoqa.com/automation-practice-form")

time.sleep(2)

# Locate Male radio button
male = driver.find_element(By.ID, "gender-radio-1")

# Select Male
driver.find_element(
    By.CSS_SELECTOR, "label[for='gender-radio-1']"
).click()

# Verify Male selection
print("Male Selected:", male.is_selected())

time.sleep(1)

# Locate Female radio button
female = driver.find_element(By.ID, "gender-radio-2")

# Select Female
driver.find_element(
    By.CSS_SELECTOR, "label[for='gender-radio-2']"
).click()

# Verify both radio buttons
print("Male Selected After:", male.is_selected())
print("Female Selected After:", female.is_selected())

driver.quit()
