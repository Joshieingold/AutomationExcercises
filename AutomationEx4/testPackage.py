from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.wait import WebDriverWait

CONSTANTS = {
    "VALID_FIRST_NAME": "John",
    "VALID_LAST_NAME": "Doe",
    "VALID_CREDIT_CARD": "4242424242424242",
    "INVALID_CREDIT_CARD_SHORT": "424242424242",
    "INVALID_CREDIT_CARD_NON_NUMERIC": "424242424242YOLO",
    "VALID_CREDIT_EXPIRY_MONTH": "July",
    "VALID_CREDIT_EXPIRY_YEAR": "2029",
    "VALID_CVV": "123",
    "INVALID_CVV_SHORT": "12",
    "VALID_CREDIT_CARD_TYPE": "VISA",
    "VALID_ADDRESS": "123 Real St",
    "INVALID_CREDIT_EXPIRY_YEAR": "2025",
    "INVALID_CREDIT_EXPIRY_MONTH": "January",
    "FIRST_NAME_EXPECTED": "Please Enter your First Name",
    "LAST_NAME_EXPECTED": "Please Enter your Last Name",
    "ADDRESS_NAME_EXPECTED": "Please Enter your Address",
    "CREDIT_CARD_EXPECTED": "Please Enter your 16 Digit Credit Card Number",
    "EXPIRY_EXPECTED_MONTH": "Please Select your Credit Card Expiry Month",
    "EXPIRY_EXPECTED_YEAR": "Please Select your Credit Card Expiry Year",
    "CVV_EXPECTED": "Please Enter your Credit Card CVV Number",
}


def do_start_proc(driver, dateOne, dateTwo):
    # LOGIN
    driver.get("https://adactinhotelapp.com/")
    driver.find_element(By.ID, "username").send_keys("joshieingold")
    driver.find_element(By.ID, "password").send_keys("teecee0707")
    driver.find_element(By.ID, "login").click()

    # SEARCH HOTEL
    Select(driver.find_element(By.ID, "location")).select_by_visible_text("Sydney")
    Select(driver.find_element(By.ID, "hotels")).select_by_visible_text("Hotel Creek")
    Select(driver.find_element(By.ID, "room_type")).select_by_visible_text("Standard")

    driver.find_element(By.ID, "datepick_in").clear()
    driver.find_element(By.ID, "datepick_in").send_keys(dateOne)

    driver.find_element(By.ID, "datepick_out").clear()
    driver.find_element(By.ID, "datepick_out").send_keys(dateTwo)

    Select(driver.find_element(By.ID, "adult_room")).select_by_visible_text("1 - One")
    Select(driver.find_element(By.ID, "child_room")).select_by_visible_text("0 - None")
    driver.find_element(By.ID, "Submit").click()

    # SELECT HOTEL
    driver.find_element(By.ID, "radiobutton_0").click()
    driver.find_element(By.ID, "continue").click()


# Test booking fails when billing address field is left blank
class BH0018:
    def __init__(self) -> None:
        self.DRIVER = webdriver.Firefox()
        start_date = "12/12/2026"
        end_date = "24/12/2026"
        do_start_proc(self.DRIVER, start_date, end_date)

    def run_test(self):
        try:
            originUrl = self.DRIVER.current_url
            self.DRIVER.find_element(By.ID, "first_name").clear()
            self.DRIVER.find_element(By.ID, "first_name").send_keys(
                CONSTANTS["VALID_FIRST_NAME"]
            )
            self.DRIVER.find_element(By.ID, "last_name").clear()
            self.DRIVER.find_element(By.ID, "last_name").send_keys(
                CONSTANTS["VALID_LAST_NAME"]
            )
            # MAKE SURE ITS EMPTY
            self.DRIVER.find_element(By.ID, "address").clear()
            #####################

            self.DRIVER.find_element(By.ID, "cc_num").clear()
            self.DRIVER.find_element(By.ID, "cc_num").send_keys(
                CONSTANTS["VALID_CREDIT_CARD"]
            )
            Select(self.DRIVER.find_element(By.ID, "cc_type")).select_by_visible_text(
                CONSTANTS["VALID_CREDIT_CARD_TYPE"]
            )
            Select(
                self.DRIVER.find_element(By.ID, "cc_exp_month")
            ).select_by_visible_text(CONSTANTS["VALID_CREDIT_EXPIRY_MONTH"])
            Select(
                self.DRIVER.find_element(By.ID, "cc_exp_year")
            ).select_by_visible_text(CONSTANTS["VALID_CREDIT_EXPIRY_YEAR"])
            self.DRIVER.find_element(By.ID, "cc_cvv").clear()
            self.DRIVER.find_element(By.ID, "cc_cvv").send_keys(CONSTANTS["VALID_CVV"])

            # Click Submit
            self.DRIVER.find_element(By.ID, "book_now").click()

            # Text should appear
            assert (
                self.DRIVER.find_element(By.ID, "address_span").text
                == CONSTANTS["ADDRESS_NAME_EXPECTED"]
            )
            # check url again
            assert self.DRIVER.find_element(By.ID, "process_span").text == ""
            assert self.DRIVER.current_url == originUrl
            print("BH0018 - PASS")
        except AssertionError as e:
            print("BH0018 - FAIL")
        finally:
            self.DRIVER.quit()


# Verify Booking Fails when Credit Card Field is left Blank.
class BH0019:
    def __init__(self) -> None:
        self.DRIVER = webdriver.Firefox()
        start_date = "12/12/2026"
        end_date = "24/12/2026"
        do_start_proc(self.DRIVER, start_date, end_date)

    def run_test(self):
        try:
            originUrl = self.DRIVER.current_url
            self.DRIVER.find_element(By.ID, "first_name").clear()
            self.DRIVER.find_element(By.ID, "first_name").send_keys(
                CONSTANTS["VALID_FIRST_NAME"]
            )
            self.DRIVER.find_element(By.ID, "last_name").clear()
            self.DRIVER.find_element(By.ID, "last_name").send_keys(
                CONSTANTS["VALID_LAST_NAME"]
            )
            self.DRIVER.find_element(By.ID, "address").clear()
            self.DRIVER.find_element(By.ID, "address").send_keys(
                CONSTANTS["VALID_ADDRESS"]
            )

            # MAKE SURE ITS EMPTY
            self.DRIVER.find_element(By.ID, "cc_num").clear()
            #####################
            Select(self.DRIVER.find_element(By.ID, "cc_type")).select_by_visible_text(
                CONSTANTS["VALID_CREDIT_CARD_TYPE"]
            )
            Select(
                self.DRIVER.find_element(By.ID, "cc_exp_month")
            ).select_by_visible_text(CONSTANTS["VALID_CREDIT_EXPIRY_MONTH"])
            Select(
                self.DRIVER.find_element(By.ID, "cc_exp_year")
            ).select_by_visible_text(CONSTANTS["VALID_CREDIT_EXPIRY_YEAR"])
            self.DRIVER.find_element(By.ID, "cc_cvv").clear()
            self.DRIVER.find_element(By.ID, "cc_cvv").send_keys(CONSTANTS["VALID_CVV"])

            # Click Submit
            self.DRIVER.find_element(By.ID, "book_now").click()
            assert (
                self.DRIVER.find_element(By.ID, "cc_num_span").text
                == CONSTANTS["CREDIT_CARD_EXPECTED"]
            )
            # check url again
            assert self.DRIVER.find_element(By.ID, "process_span").text == ""
            assert self.DRIVER.current_url == originUrl
            print("BH0019 - PASS")
        except AssertionError as e:
            print("BH0019 - FAIL")
        finally:
            self.DRIVER.quit()


# Verify Booking Fails when Credit Card type is not selected.
class BH0020:
    def __init__(self) -> None:
        start_date = "12/12/2026"
        end_date = "24/12/2026"
        self.DRIVER = webdriver.Firefox()
        do_start_proc(self.DRIVER, start_date, end_date)

    def run_test(self):
        try:
            originUrl = self.DRIVER.current_url
            self.DRIVER.find_element(By.ID, "first_name").clear()
            self.DRIVER.find_element(By.ID, "first_name").send_keys(
                CONSTANTS["VALID_FIRST_NAME"]
            )
            self.DRIVER.find_element(By.ID, "last_name").clear()
            self.DRIVER.find_element(By.ID, "last_name").send_keys(
                CONSTANTS["VALID_LAST_NAME"]
            )
            self.DRIVER.find_element(By.ID, "address").clear()
            self.DRIVER.find_element(By.ID, "address").send_keys(
                CONSTANTS["VALID_ADDRESS"]
            )

            self.DRIVER.find_element(By.ID, "cc_num").clear()
            self.DRIVER.find_element(By.ID, "cc_num").send_keys(
                CONSTANTS["VALID_CREDIT_CARD"]
            )
            # MAKE SURE ITS EMPTY
            # Select(self.DRIVER.find_element(By.ID, "cc_type")).select_by_visible_text(
            #     CONSTANTS["VALID_CREDIT_CARD_TYPE"]
            # )
            #####################
            Select(
                self.DRIVER.find_element(By.ID, "cc_exp_month")
            ).select_by_visible_text(CONSTANTS["VALID_CREDIT_EXPIRY_MONTH"])
            Select(
                self.DRIVER.find_element(By.ID, "cc_exp_year")
            ).select_by_visible_text(CONSTANTS["VALID_CREDIT_EXPIRY_YEAR"])
            self.DRIVER.find_element(By.ID, "cc_cvv").clear()
            self.DRIVER.find_element(By.ID, "cc_cvv").send_keys(CONSTANTS["VALID_CVV"])

            # Click Submit
            self.DRIVER.find_element(By.ID, "book_now").click()
            # check url again
            assert self.DRIVER.find_element(By.ID, "process_span").text == ""
            assert self.DRIVER.current_url == originUrl
            print("BH0020 - PASS")
        except AssertionError as e:
            print("BH0020 - FAIL")
        finally:
            self.DRIVER.quit()


# Verify Booking Fails When Expiry Month or Expiry Year Is Not Selected
class BH0021:
    def __init__(self) -> None:
        start_date = "12/12/2026"
        end_date = "24/12/2026"
        self.DRIVER = webdriver.Firefox()
        do_start_proc(self.DRIVER, start_date, end_date)

    def run_test(self):
        try:
            originUrl = self.DRIVER.current_url
            self.DRIVER.find_element(By.ID, "first_name").clear()
            self.DRIVER.find_element(By.ID, "first_name").send_keys(
                CONSTANTS["VALID_FIRST_NAME"]
            )
            self.DRIVER.find_element(By.ID, "last_name").clear()
            self.DRIVER.find_element(By.ID, "last_name").send_keys(
                CONSTANTS["VALID_LAST_NAME"]
            )
            self.DRIVER.find_element(By.ID, "address").clear()
            self.DRIVER.find_element(By.ID, "address").send_keys(
                CONSTANTS["VALID_ADDRESS"]
            )

            self.DRIVER.find_element(By.ID, "cc_num").clear()
            self.DRIVER.find_element(By.ID, "cc_num").send_keys(
                CONSTANTS["VALID_CREDIT_CARD"]
            )
            Select(self.DRIVER.find_element(By.ID, "cc_type")).select_by_visible_text(
                CONSTANTS["VALID_CREDIT_CARD_TYPE"]
            )
            # MAKE SURE ITS EMPTY
            # Select(
            #     self.DRIVER.find_element(By.ID, "cc_exp_month")
            # ).select_by_visible_text(CONSTANTS["VALID_CREDIT_EXPIRY_MONTH"])
            # Select(
            #     self.DRIVER.find_element(By.ID, "cc_exp_year")
            # ).select_by_visible_text(CONSTANTS["VALID_CREDIT_EXPIRY_YEAR"])
            #####################
            self.DRIVER.find_element(By.ID, "cc_cvv").clear()
            self.DRIVER.find_element(By.ID, "cc_cvv").send_keys(CONSTANTS["VALID_CVV"])

            # Click Submit
            self.DRIVER.find_element(By.ID, "book_now").click()
            assert (
                self.DRIVER.find_element(By.ID, "cc_expiry_span").text
                == CONSTANTS["EXPIRY_EXPECTED_MONTH"]
            )
            # check url again
            assert self.DRIVER.find_element(By.ID, "process_span").text == ""
            assert self.DRIVER.current_url == originUrl
            print("BH0021 - PASS")
        except AssertionError as e:
            print("BH0021 - FAIL")
        finally:
            self.DRIVER.quit()


# Verify Booking Fails When CVV Number Field Is Left Blank
class BH0022:
    def __init__(self) -> None:
        start_date = "12/12/2026"
        end_date = "24/12/2026"
        self.DRIVER = webdriver.Firefox()
        do_start_proc(self.DRIVER, start_date, end_date)

    def run_test(self):
        try:
            originUrl = self.DRIVER.current_url
            self.DRIVER.find_element(By.ID, "first_name").clear()
            self.DRIVER.find_element(By.ID, "first_name").send_keys(
                CONSTANTS["VALID_FIRST_NAME"]
            )
            self.DRIVER.find_element(By.ID, "last_name").clear()
            self.DRIVER.find_element(By.ID, "last_name").send_keys(
                CONSTANTS["VALID_LAST_NAME"]
            )
            self.DRIVER.find_element(By.ID, "address").clear()
            self.DRIVER.find_element(By.ID, "address").send_keys(
                CONSTANTS["VALID_ADDRESS"]
            )

            self.DRIVER.find_element(By.ID, "cc_num").clear()
            self.DRIVER.find_element(By.ID, "cc_num").send_keys(
                CONSTANTS["VALID_CREDIT_CARD"]
            )
            Select(self.DRIVER.find_element(By.ID, "cc_type")).select_by_visible_text(
                CONSTANTS["VALID_CREDIT_CARD_TYPE"]
            )
            Select(
                self.DRIVER.find_element(By.ID, "cc_exp_month")
            ).select_by_visible_text(CONSTANTS["VALID_CREDIT_EXPIRY_MONTH"])
            Select(
                self.DRIVER.find_element(By.ID, "cc_exp_year")
            ).select_by_visible_text(CONSTANTS["VALID_CREDIT_EXPIRY_YEAR"])
            # MAKE SURE ITS EMPTY
            self.DRIVER.find_element(By.ID, "cc_cvv").clear()
            # self.DRIVER.find_element(By.ID, "cc_cvv").send_keys(CONSTANTS["VALID_CVV"])
            #####################
            # Click Submit
            self.DRIVER.find_element(By.ID, "book_now").click()
            assert (
                self.DRIVER.find_element(By.ID, "cc_cvv_span").text
                == CONSTANTS["CVV_EXPECTED"]
            )
            # check url again
            assert self.DRIVER.find_element(By.ID, "process_span").text == ""
            assert self.DRIVER.current_url == originUrl
            print("BH0022 - PASS")
        except AssertionError as e:
            print("BH0022 - FAIL")
        finally:
            self.DRIVER.quit()


# Verify Booking Rejects Card With Expired Past Year
class BH0023:
    def __init__(self) -> None:
        start_date = "12/12/2026"
        end_date = "24/12/2026"
        self.DRIVER = webdriver.Firefox()
        do_start_proc(self.DRIVER, start_date, end_date)

    def run_test(self):
        try:
            originUrl = self.DRIVER.current_url
            self.DRIVER.find_element(By.ID, "first_name").clear()
            self.DRIVER.find_element(By.ID, "first_name").send_keys(
                CONSTANTS["VALID_FIRST_NAME"]
            )
            self.DRIVER.find_element(By.ID, "last_name").clear()
            self.DRIVER.find_element(By.ID, "last_name").send_keys(
                CONSTANTS["VALID_LAST_NAME"]
            )
            self.DRIVER.find_element(By.ID, "address").clear()
            self.DRIVER.find_element(By.ID, "address").send_keys(
                CONSTANTS["VALID_ADDRESS"]
            )

            self.DRIVER.find_element(By.ID, "cc_num").clear()
            self.DRIVER.find_element(By.ID, "cc_num").send_keys(
                CONSTANTS["VALID_CREDIT_CARD"]
            )
            Select(self.DRIVER.find_element(By.ID, "cc_type")).select_by_visible_text(
                CONSTANTS["VALID_CREDIT_CARD_TYPE"]
            )
            Select(
                self.DRIVER.find_element(By.ID, "cc_exp_month")
            ).select_by_visible_text(CONSTANTS["VALID_CREDIT_EXPIRY_MONTH"])
            Select(
                self.DRIVER.find_element(By.ID, "cc_exp_year")
            ).select_by_visible_text(CONSTANTS["INVALID_CREDIT_EXPIRY_YEAR"])

            self.DRIVER.find_element(By.ID, "cc_cvv").clear()
            self.DRIVER.find_element(By.ID, "cc_cvv").send_keys(CONSTANTS["VALID_CVV"])
            # Click Submit
            self.DRIVER.find_element(By.ID, "book_now").click()
            # Should not process anything!
            assert self.DRIVER.find_element(By.ID, "process_span").text == ""
            assert self.DRIVER.current_url == originUrl
            print("BH0023 - PASS")
        except AssertionError as e:
            print("BH0023 - FAIL")
        finally:
            self.DRIVER.quit()


# Verify Booking Rejects Card With Expired Month in Current Year
class BH0024:
    def __init__(self) -> None:
        start_date = "12/12/2026"
        end_date = "24/12/2026"
        self.DRIVER = webdriver.Firefox()
        do_start_proc(self.DRIVER, start_date, end_date)

    def run_test(self):
        try:
            originUrl = self.DRIVER.current_url
            self.DRIVER.find_element(By.ID, "first_name").clear()
            self.DRIVER.find_element(By.ID, "first_name").send_keys(
                CONSTANTS["VALID_FIRST_NAME"]
            )
            self.DRIVER.find_element(By.ID, "last_name").clear()
            self.DRIVER.find_element(By.ID, "last_name").send_keys(
                CONSTANTS["VALID_LAST_NAME"]
            )
            self.DRIVER.find_element(By.ID, "address").clear()
            self.DRIVER.find_element(By.ID, "address").send_keys(
                CONSTANTS["VALID_ADDRESS"]
            )

            self.DRIVER.find_element(By.ID, "cc_num").clear()
            self.DRIVER.find_element(By.ID, "cc_num").send_keys(
                CONSTANTS["VALID_CREDIT_CARD"]
            )
            Select(self.DRIVER.find_element(By.ID, "cc_type")).select_by_visible_text(
                CONSTANTS["VALID_CREDIT_CARD_TYPE"]
            )
            Select(
                self.DRIVER.find_element(By.ID, "cc_exp_month")
            ).select_by_visible_text(CONSTANTS["INVALID_CREDIT_EXPIRY_MONTH"])
            Select(
                self.DRIVER.find_element(By.ID, "cc_exp_year")
            ).select_by_visible_text("2026")

            self.DRIVER.find_element(By.ID, "cc_cvv").clear()
            self.DRIVER.find_element(By.ID, "cc_cvv").send_keys(CONSTANTS["VALID_CVV"])
            # Click Submit
            self.DRIVER.find_element(By.ID, "book_now").click()
            assert self.DRIVER.find_element(By.ID, "process_span").text == ""
            # check url again
            assert self.DRIVER.current_url == originUrl
            print("BH0024 - PASS")
        except AssertionError as e:
            print("BH0024 - FAIL")
        finally:
            self.DRIVER.quit()


# Verify Booking Rejects Credit Card Number Shorter Than 16 Digits
class BH0025:
    def __init__(self) -> None:
        start_date = "12/12/2026"
        end_date = "24/12/2026"
        self.DRIVER = webdriver.Firefox()
        do_start_proc(self.DRIVER, start_date, end_date)

    def run_test(self):
        try:
            originUrl = self.DRIVER.current_url
            self.DRIVER.find_element(By.ID, "first_name").clear()
            self.DRIVER.find_element(By.ID, "first_name").send_keys(
                CONSTANTS["VALID_FIRST_NAME"]
            )
            self.DRIVER.find_element(By.ID, "last_name").clear()
            self.DRIVER.find_element(By.ID, "last_name").send_keys(
                CONSTANTS["VALID_LAST_NAME"]
            )
            self.DRIVER.find_element(By.ID, "address").clear()
            self.DRIVER.find_element(By.ID, "address").send_keys(
                CONSTANTS["VALID_ADDRESS"]
            )

            self.DRIVER.find_element(By.ID, "cc_num").clear()
            self.DRIVER.find_element(By.ID, "cc_num").send_keys(
                CONSTANTS["INVALID_CREDIT_CARD_SHORT"]
            )
            Select(self.DRIVER.find_element(By.ID, "cc_type")).select_by_visible_text(
                CONSTANTS["VALID_CREDIT_CARD_TYPE"]
            )
            Select(
                self.DRIVER.find_element(By.ID, "cc_exp_month")
            ).select_by_visible_text(CONSTANTS["VALID_CREDIT_EXPIRY_MONTH"])
            Select(
                self.DRIVER.find_element(By.ID, "cc_exp_year")
            ).select_by_visible_text(CONSTANTS["VALID_CREDIT_EXPIRY_YEAR"])

            self.DRIVER.find_element(By.ID, "cc_cvv").clear()
            self.DRIVER.find_element(By.ID, "cc_cvv").send_keys(CONSTANTS["VALID_CVV"])
            # Click Submit
            self.DRIVER.find_element(By.ID, "book_now").click()
            assert self.DRIVER.find_element(By.ID, "process_span").text == ""
            # check url again
            assert self.DRIVER.current_url == originUrl
            print("BH0025 - PASS")
        except AssertionError as e:
            print("BH0025 - FAIL")
        finally:
            self.DRIVER.quit()


# Verify Booking Rejects Non-Numeric Characters in Credit Card Number Field
class BH0026:
    def __init__(self) -> None:
        start_date = "12/12/2026"
        end_date = "24/12/2026"
        self.DRIVER = webdriver.Firefox()
        do_start_proc(self.DRIVER, start_date, end_date)

    def run_test(self):
        try:
            originUrl = self.DRIVER.current_url
            self.DRIVER.find_element(By.ID, "first_name").clear()
            self.DRIVER.find_element(By.ID, "first_name").send_keys(
                CONSTANTS["VALID_FIRST_NAME"]
            )
            self.DRIVER.find_element(By.ID, "last_name").clear()
            self.DRIVER.find_element(By.ID, "last_name").send_keys(
                CONSTANTS["VALID_LAST_NAME"]
            )
            self.DRIVER.find_element(By.ID, "address").clear()
            self.DRIVER.find_element(By.ID, "address").send_keys(
                CONSTANTS["VALID_ADDRESS"]
            )

            self.DRIVER.find_element(By.ID, "cc_num").clear()
            self.DRIVER.find_element(By.ID, "cc_num").send_keys(
                CONSTANTS["INVALID_CREDIT_CARD_NON_NUMERIC"]
            )
            Select(self.DRIVER.find_element(By.ID, "cc_type")).select_by_visible_text(
                CONSTANTS["VALID_CREDIT_CARD_TYPE"]
            )
            Select(
                self.DRIVER.find_element(By.ID, "cc_exp_month")
            ).select_by_visible_text(CONSTANTS["VALID_CREDIT_EXPIRY_MONTH"])
            Select(
                self.DRIVER.find_element(By.ID, "cc_exp_year")
            ).select_by_visible_text(CONSTANTS["VALID_CREDIT_EXPIRY_YEAR"])

            self.DRIVER.find_element(By.ID, "cc_cvv").clear()
            self.DRIVER.find_element(By.ID, "cc_cvv").send_keys(CONSTANTS["VALID_CVV"])
            # Click Submit
            self.DRIVER.find_element(By.ID, "book_now").click()
            assert self.DRIVER.find_element(By.ID, "process_span").text == ""
            # check url again
            assert self.DRIVER.current_url == originUrl
            print("BH0026 - PASS")
        except AssertionError as e:
            print("BH0026 - FAIL")
        finally:
            self.DRIVER.quit()


# Verify Booking Rejects Invalid CVV Length
class BH0027:
    def __init__(self) -> None:
        self.TESTING_URL = ""
        self.DRIVER = webdriver.Firefox()
        do_start_proc(self.DRIVER, 1, 1)

    def run_test(self):
        try:
            originUrl = self.DRIVER.current_url
            self.DRIVER.find_element(By.ID, "first_name").clear()
            self.DRIVER.find_element(By.ID, "first_name").send_keys(
                CONSTANTS["VALID_FIRST_NAME"]
            )
            self.DRIVER.find_element(By.ID, "last_name").clear()
            self.DRIVER.find_element(By.ID, "last_name").send_keys(
                CONSTANTS["VALID_LAST_NAME"]
            )
            self.DRIVER.find_element(By.ID, "address").clear()
            self.DRIVER.find_element(By.ID, "address").send_keys(
                CONSTANTS["VALID_ADDRESS"]
            )

            self.DRIVER.find_element(By.ID, "cc_num").clear()
            self.DRIVER.find_element(By.ID, "cc_num").send_keys(
                CONSTANTS["INVALID_CREDIT_CARD_NON_NUMERIC"]
            )
            Select(self.DRIVER.find_element(By.ID, "cc_type")).select_by_visible_text(
                CONSTANTS["VALID_CREDIT_CARD_TYPE"]
            )
            Select(
                self.DRIVER.find_element(By.ID, "cc_exp_month")
            ).select_by_visible_text(CONSTANTS["VALID_CREDIT_EXPIRY_MONTH"])
            Select(
                self.DRIVER.find_element(By.ID, "cc_exp_year")
            ).select_by_visible_text(CONSTANTS["VALID_CREDIT_EXPIRY_YEAR"])

            self.DRIVER.find_element(By.ID, "cc_cvv").clear()
            self.DRIVER.find_element(By.ID, "cc_cvv").send_keys(
                CONSTANTS["INVALID_CVV_SHORT"]
            )
            # Click Submit
            self.DRIVER.find_element(By.ID, "book_now").click()
            assert self.DRIVER.find_element(By.ID, "process_span").text == ""
            # check url again
            assert self.DRIVER.current_url == originUrl
            print("BH0027 - PASS")
        except AssertionError as e:
            print("BH0027 - FAIL")
        finally:
            self.DRIVER.quit()
