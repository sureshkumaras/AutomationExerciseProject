from tests.UI.base_case import BaseCase

class TestCasePage(BaseCase):

    url = "https://www.automationexercise.com/"

    # -----------------------------------------------------------
    def test_test_case_page(self):
        self.home_page.open(self.url)
        assert self.home_page.verify_in_home_page()
        self.header_page.click_test_cases()
        assert "TEST CASES" == self.test_cases_page.verify_in_test_cases_page()

