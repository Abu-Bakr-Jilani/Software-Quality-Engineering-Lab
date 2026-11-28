
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Open Chrome
driver = webdriver.Chrome()
driver.maximize_window()

# Open DemoQA website
driver.get("https://demoqa.com/dynamic-properties")

print("\n===== TASK 2: WAIT COMPARISON =====")

# --------------------------------
# Test 1: Implicit Wait
# --------------------------------

print("\nTesting Implicit Wait...")

driver.implicitly_wait(10)

start_time = time.time()

# Locate hidden button (already present in DOM)
button = driver.find_element(By.ID, "visibleAfter")

end_time = time.time()

implicit_time = end_time - start_time

print("Element located using Implicit Wait!")
print("Time taken:", round(implicit_time, 2), "seconds")


# --------------------------------
# Test 2: Explicit Wait
# --------------------------------

print("\nTesting Explicit Wait...")

# Disable Implicit Wait
driver.implicitly_wait(0)

# Refresh page to restart the button timer
driver.refresh()

start_time = time.time()

wait = WebDriverWait(driver, 10)

# Wait until button becomes visible
button = wait.until(
    EC.visibility_of_element_located(
        (By.ID, "visibleAfter")
    )
)

end_time = time.time()

explicit_time = end_time - start_time

print("Element became visible using Explicit Wait!")
print("Time taken:", round(explicit_time, 2), "seconds")


# --------------------------------
# Final Comparison
# --------------------------------

print("\n===== FINAL COMPARISON =====")

print("Implicit Wait:", round(implicit_time, 2), "seconds")
print("Explicit Wait:", round(explicit_time, 2), "seconds")

time.sleep(3)
driver.quit()
