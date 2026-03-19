import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By

class TestCase(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Firefox()

    def tearDown(self):
        self.driver.close()

class InputTesting(TestCase):
    BLOG_URL = "https://web.usos.pwr.edu.pl/kontroler.php?_action=logowaniecas/index&callback=K7YyNrVS0s%2FOzyspys9JLdIryCiwj09MLsnMz7PNSy0v1k9JTUsszSlRsgYA9d63a0e0a5be511357f8b14bff4065bd71587414"
    INPUT_NAME = "username"
    CLEAR_BUTTON_NAME = "clear"

    def test_input_value(self):
        self.driver.get(self.BLOG_URL)

        try:
            login_box = self.driver.find_element(by=By.NAME, value=self.INPUT_NAME)
        except Exception:
            self.fail("Login input not found!")

        test_username = "test123"
        login_box.send_keys(test_username)
        inputValue = login_box.get_attribute("value")
        self.assertEqual(test_username, inputValue, "Username is invalid!")

        try:
            clear_button = self.driver.find_element(
                by=By.NAME, value=self.CLEAR_BUTTON_NAME
            )
        except Exception:
            self.fail("Clear button not found!")

        clear_button.click()

        value_after_clear = login_box.get_attribute("value")

        self.assertEqual(
            "",
            value_after_clear,
            "Login field is not empty after pressing clear!"
        )

if __name__ == "__main__":
    unittest.main()
