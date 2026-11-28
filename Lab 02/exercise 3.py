
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.selenium.dev/selenium/web/web-form.html")

text_inputs = driver.find_elements(
    By.CSS_SELECTOR, "input[type='text']"
)

print("Total text inputs:", len(text_inputs))

for element in text_inputs:
    print("Input name:", element.get_attribute("name"))

driver.quit()
