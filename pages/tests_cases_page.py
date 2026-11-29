from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class TestCasesPage(BasePage):

    #
    test_case_page_verify = (By.XPATH, '//div[@class="row"]/div/h2/b')

    def verify_in_test_cases_page(self) -> str:
        return self.find_visible_element(self.test_case_page_verify).text