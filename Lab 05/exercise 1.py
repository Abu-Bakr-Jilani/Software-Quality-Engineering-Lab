
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get("https://demoqa.com/dynamic-properties")

    wait = WebDriverWait(driver, 15)

    print("\n===== TASK 1: EXPLICIT WAIT =====")

    # Capture original color immediately after page loads
    color_button = wait.until(
        EC.presence_of_element_located((By.ID, "colorChange"))
    )

    original_color = color_button.value_of_css_property("color")

    print("Original color:", original_color)

    # --------------------------------
    # Button 1: Enable After 5 Seconds
    # --------------------------------

    print("\nWaiting for Enable After 5 Seconds button...")

    enable_button = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )

    enable_button.click()

    print("Enable After 5 Seconds button clicked successfully!")

    # --------------------------------
    # Button 2: Color Change
    # --------------------------------

    print("\nWaiting for Color Change button...")

    wait.until(
        lambda d: d.find_element(
            By.ID, "colorChange"
        ).value_of_css_property("color") != original_color
    )

    print("Color Change button changed its color successfully!")

    # --------------------------------
    # Button 3: Visible After 5 Seconds
    # --------------------------------

    print("\nWaiting for Visible After 5 Seconds button...")

    visible_button = wait.until(
        EC.element_to_be_clickable((By.ID, "visibleAfter"))
    )

    visible_button.click()

    print("Visible After 5 Seconds button clicked successfully!")

finally:
    time.sleep(3)
    driver.quit()
