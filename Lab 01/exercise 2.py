from selenium import webdriver

driver = webdriver.Chrome()

driver.get("https://www.google.com")
driver.get("https://www.wikipedia.org")
driver.get("https://www.youtube.com")

driver.back()
driver.back()

print("Title after Back:", driver.title)

driver.forward()

print("Title after Forward:", driver.title)

driver.quit()