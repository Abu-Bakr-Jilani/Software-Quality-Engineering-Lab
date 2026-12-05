from selenium import webdriver
import time

driver = webdriver.Chrome()
driver.maximize_window()

websites = {
    "google": "https://www.google.com",
    "wikipedia": "https://www.wikipedia.org",
    "youtube": "https://www.youtube.com"
}

for name, url in websites.items():
    driver.get(url)
    time.sleep(3)

    driver.save_screenshot(f"{name}_screenshot.png")
    print(f"{name} screenshot saved.")

driver.quit()