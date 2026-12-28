from selenium import webdriver
from selenium.webdriver.common.by import By


def RunAutomation():
    driver = webdriver.Firefox()

    # Make the window maximized
    driver.maximize_window()
    input()
    # Go to the page
    driver.get("https://adactinhotelapp.com/")
    input()
    # Get the window dimension
    window_size = driver.get_window_size()
    input()
    # Print the window dimensions
    print(window_size)
    input()
    # Set the window size to what I want
    driver.set_window_size(700, 700)
    input()
    # Set the expected values
    expected_title = "Adactin Group: Hotel Reservation System"
    expected_url = "https://adactinhotelapp.com/"
    # Set the actual values
    actual_title = driver.title
    actual_url = driver.current_url
    # Do the tests
    DoTestCase("Do Titles Match", expected_title, actual_title)
    input()
    DoTestCase("Do URLS Match", expected_url, actual_url)
    input()
    # Print the actuals
    print(actual_url)
    input()
    print(actual_title)
    input()
    # Closing up
    driver.quit()
    input()


def DoTestCase(testName, expected, actual):
    result = expected == actual
    pass_or_fail = "FAIL"
    if result:
        pass_or_fail = "PASS"
    print(f"{ testName }: {pass_or_fail}")


RunAutomation()
