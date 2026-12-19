import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
class LoginPageTests(unittest.TestCase):
    BASE_URL = 'https://the-internet.herokuapp.com/login'
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.get(self.BASE_URL)
        self.wait = WebDriverWait(self.driver, 10)
    def test_multiple_login_credentials(self):
        test_data = [
            ('tomsmith', 'SuperSecretPassword!', True),
            ('tomsmith', 'wrongpassword', False),
            ('wronguser', 'SuperSecretPassword!', False),
            ('wronguser', 'wrongpassword', False)
        ]
        for username, password, expected in test_data:
            with self.subTest(username=username):
                self.driver.get(self.BASE_URL)
                self.driver.find_element(
                    By.ID, 'username'
                ).send_keys(username)
                self.driver.find_element(
                    By.ID, 'password'
                ).send_keys(password)
                self.driver.find_element(
                    By.CSS_SELECTOR, 'button[type=submit]'
                ).click()
                message = self.wait.until(
                    EC.visibility_of_element_located(
                        (By.ID, 'flash')
                    )
                )
                if expected:
                    self.assertIn(
                        'You logged into',
                        message.text
                    )
                    print(f"{username}: Login Successful")
                else:
                    self.assertIn(
                        'invalid',
                        message.text.lower()
                    )
                    print(f"{username}: Login Rejected")
    def tearDown(self):
        self.driver.quit()
if __name__ == '__main__':
    unittest.main()




    