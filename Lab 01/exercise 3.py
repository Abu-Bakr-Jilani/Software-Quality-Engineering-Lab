from selenium import webdriver

driver = webdriver.Chrome()

driver.get("https://www.google.com")

before_refresh = driver.title

driver.refresh()

after_refresh = driver.title

print("Title before refresh:", before_refresh)
print("Title after refresh:", after_refresh)

if before_refresh == after_refresh:
    print("The title remained the same.")
else:
    print("The title changed.")

driver.quit()