import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
class AccountLockoutTest(unittest.TestCase):
    BASE_URL = "https://the-internet.herokuapp.com/login"
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.get(self.BASE_URL)
        self.wait = WebDriverWait(self.driver, 10)
    def test_account_lockout(self):
        for attempt in range(5):
            self.driver.get(self.BASE_URL)
            self.driver.find_element(
                By.ID, "username"
            ).send_keys("wronguser")
            self.driver.find_element(
                By.ID, "password"
            ).send_keys("wrongpassword")
            self.driver.find_element(
                By.CSS_SELECTOR, "button[type=submit]"
            ).click()
            error = self.wait.until(
                EC.visibility_of_element_located(
                    (By.ID, "flash")
                )
            )
            print(
                f"Attempt {attempt + 1}: {error.text}"
            )
        # Check account lockout message
        message = self.driver.find_element(
            By.ID, "flash"
        ).text.lower()
        self.assertIn("locked", message)
        print("Account Lockout Test: PASS")
    def tearDown(self):
        self.driver.quit()
if __name__ == "__main__":
    unittest.main(verbosity=2)


    