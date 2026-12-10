from tests.UI.base_case import BaseCase

class TestCasePage(BaseCase):


    # -----------------------------------------------------------
    def test_check_in_test_cases_page(self, ui_base_url):
        self.home_page.open(ui_base_url)
        assert self.home_page.verify_in_home_page()
        self.header_page.click_test_cases()
        assert "TEST CASES" == self.test_cases_page.verify_in_test_cases_page()

