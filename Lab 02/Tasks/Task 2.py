
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.saucedemo.com/")

# Method 1: Locate by ID
username1 = driver.find_element(By.ID, "user-name")
print("Username field found using ID")

# Method 2: Locate by NAME
username2 = driver.find_element(By.NAME, "user-name")
print("Username field found using NAME")

# Method 3: Locate by CSS Selector
username3 = driver.find_element(By.CSS_SELECTOR, "input#user-name")
print("Username field found using CSS Selector")

driver.quit()
