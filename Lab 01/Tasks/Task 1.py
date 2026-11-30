from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.get("https://www.google.com")
time.sleep(2)
print("Title:", driver.title)
print("URL:", driver.current_url)

driver.get("https://www.wikipedia.org")
time.sleep(2)
print("Title:", driver.title)
print("URL:", driver.current_url)

driver.get("https://www.youtube.com")
time.sleep(2)
print("Title:", driver.title)
print("URL:", driver.current_url)

driver.back()
time.sleep(2)

driver.back()
time.sleep(2)
print("After Back:", driver.title)

driver.forward()
time.sleep(2)
print("After Forward:", driver.title)

driver.quit()