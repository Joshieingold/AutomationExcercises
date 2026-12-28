from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.wait import WebDriverWait


class TestCase1:

    def __init__(self) -> None:
        self.TESTING_URL = "https://nbcc.ca/programs-courses/program-details?baseCurriculumId=f7fa60c2-abbf-491a-a6be-817a60f1e0bb"

    def run_test(self):
        try:
            print("Test Case 1:")
            self.driver = webdriver.Firefox()
            self.driver.get(self.TESTING_URL)
            WebDriverWait(self.driver, 5)
            assert "nbcc.ca" in self.driver.current_url
            print("PASS")
        except AssertionError as e:
            print(f"FAIL: {e}")
            raise e
        finally:
            self.driver.quit


class TestCase2:
    def __init__(self) -> None:
        self.TESTING_URL = "https://nbcc.ca/tuition-fees"

    def run_test(self):
        try:
            print("Test Case 2:")
            self.driver = webdriver.Firefox()
            self.driver.get(self.TESTING_URL)
            WebDriverWait(self.driver, 5)
            # Make sure we made it to NBCC
            assert "nbcc.ca" in self.driver.current_url
            # XPath to the fall term fees
            x_path = "/html/body/div/div[4]/div/div[2]/div[2]/div/div/div[1]/div[3]/div/div/table/tbody/tr[1]/td[2]"
            domestic_fall_student_fees = self.driver.find_element(By.XPATH, x_path).text
            expected_cost = "$1,745.00"
            assert domestic_fall_student_fees == expected_cost
            print("Tuition is correct")

        except AssertionError as e:
            print(f"Tuition error on site. Inform administration.")
        finally:
            self.driver.quit


class TestCase3:
    def __init__(self) -> None:
        self.TESTING_URL = "https://nbcc.ca/programs-courses/program-details?baseCurriculumId=f7fa60c2-abbf-491a-a6be-817a60f1e0bb"

    def run_test(self):
        try:
            print("Test Case 3:")
            self.driver = webdriver.Firefox()
            self.driver.get(self.TESTING_URL)
            WebDriverWait(self.driver, 5)
            # Make sure we made it to NBCC
            assert "nbcc.ca" in self.driver.current_url
            # XPath to the heading
            x_path = "/html/body/div/div[4]/div/div[2]/div[2]/div/div/div[1]/div[2]/h1"
            heading_name = self.driver.find_element(By.XPATH, x_path).tag_name
            expected_heading = "h1"
            assert heading_name == expected_heading
            print("Heading Tag is correct.")

        except AssertionError as e:
            print(f"Incorrect Heading Tag. Need Fix.")
        finally:
            self.driver.quit


class TestCase4:
    def __init__(self) -> None:
        self.TESTING_URL = "https://nbcc.ca/programs-courses/program-details?baseCurriculumId=f7fa60c2-abbf-491a-a6be-817a60f1e0bb"

    def run_test(self):
        try:
            print("Test Case 4:")
            self.driver = webdriver.Firefox()
            self.driver.get(self.TESTING_URL)
            wait = WebDriverWait(self.driver, 10)
            WebDriverWait(self.driver, 5)
            # Make sure we made it to NBCC
            assert "nbcc.ca" in self.driver.current_url

            # XPath to the base
            x_path = "/html/body/div/div[4]/div/div[2]/div[2]/div/div/div[1]/div[2]/div[9]/div[2]/div/section[27]"
            course_elem = self.driver.find_element(By.XPATH, x_path + "/label")
            # get the full title string
            course_full = course_elem.text
            course_code, course_title = course_full.split(" - ")
            # Click the element
            self.driver.execute_script(
                "arguments[0].scrollIntoView({block: 'center'});", course_elem
            )
            wait.until(EC.element_to_be_clickable(course_elem)).click()
            # Get the desc
            course_desc = wait.until(
                EC.visibility_of_element_located((By.XPATH, x_path + "/div/p"))
            ).text
            print(course_code)
            print(course_title)
            print(course_desc)
        except AssertionError as e:
            print(f"Fatal Error getting course.")
        finally:
            self.driver.quit
