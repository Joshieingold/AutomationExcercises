from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select


class ExcerciseTwo:

    def __init__(self) -> None:
        self.TESTING_URL = "https://jpetstore.aspectran.com/"

    def invoke_browser(self):
        self.driver = webdriver.Firefox()
        self.driver.get(self.TESTING_URL)
        self.driver.maximize_window()

    def sign_in(self):
        self.driver.find_element(By.LINK_TEXT, "Sign In").click()
        self.driver.find_element(By.PARTIAL_LINK_TEXT, "Register").click()

    def register(self):
        field = self.driver.find_element(By.NAME, "username")
        field.send_keys("TheGuy")
        field = self.driver.find_element(By.NAME, "password")
        field.send_keys("IamTHEguy123")
        field = self.driver.find_element(By.NAME, "repeatedPassword")
        field.send_keys("IamTHEguy123")
        field = self.driver.find_element(By.NAME, "firstName")
        field.send_keys("The")
        field = self.driver.find_element(By.NAME, "lastName")
        field.send_keys("Guy")
        field = self.driver.find_element(By.NAME, "email")
        field.send_keys("YouKnowTheGuy@TheGuy.com")
        field = self.driver.find_element(By.NAME, "phone")
        field.send_keys("8 443 348 8999")  # Says the guy
        field = self.driver.find_element(By.NAME, "address1")
        field.send_keys("guy st")
        field = self.driver.find_element(By.NAME, "address2")
        field.send_keys("the place")
        field = self.driver.find_element(By.NAME, "city")
        field.send_keys("GuyLand")
        field = self.driver.find_element(By.NAME, "state")
        field.send_keys("The")
        field = self.driver.find_element(By.NAME, "zip")
        field.send_keys("THEGUY")
        field = self.driver.find_element(By.NAME, "country")
        field.send_keys("Canada")
        Select(self.driver.find_element(By.NAME, "languagePreference")).select_by_index(
            4
        )
        Select(
            self.driver.find_element(By.NAME, "favouriteCategoryId")
        ).select_by_value("BIRDS")
        self.driver.find_element(By.NAME, "listOption").click()
        self.driver.find_element(By.NAME, "bannerOption").click()
