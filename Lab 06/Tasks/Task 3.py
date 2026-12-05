import unittest
from selenium import webdriver
from datetime import datetime

class ScreenshotTest(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()

    def test_page_title(self):
        self.driver.get("https://www.google.com")

        # Check page title
        self.assertIn("Google", self.driver.title)

        # Intentional failure for testing
        self.assertIn("Facebook", self.driver.title)

    def tearDown(self):
        if self._outcome.result.failures or self._outcome.result.errors:

            # Generate current timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

            # Save screenshot with timestamp
            filename = f"failure_{timestamp}.png"

            self.driver.save_screenshot(filename)

            print("Failure screenshot saved:", filename)

        self.driver.quit()


if __name__ == "__main__":
    unittest.main()
