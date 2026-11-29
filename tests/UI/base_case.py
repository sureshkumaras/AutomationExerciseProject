import pytest

from pages.account_created_page import AccountCreatedPage
from pages.account_delete_page import AccountDeletedPage
from pages.contact_us_page import ContactUSPage
from pages.header_page import Header
from pages.home_page import HomePage
from pages.login_signup_page import LoginSignupPage
from pages.signup_page import SignupPage
from pages.tests_cases_page import TestCasesPage


class BaseCase:

    driver = None
    account_created_page = None
    account_deleted_page = None
    header_page = None
    home_page = None
    login_signup_page = None
    signup_page = None
    contact_us_page = None
    test_cases_page = None

    @pytest.fixture(scope="function", autouse=True) # autouse=True , bcz this fixture returns nothing
    def setup(self, browser_instance):

        self.driver = browser_instance
        self.account_created_page = AccountCreatedPage(driver=self.driver)
        self.account_deleted_page = AccountDeletedPage(driver=self.driver)
        self.header_page = Header(driver=self.driver)
        self.home_page = HomePage(driver=self.driver)
        self.login_signup_page = LoginSignupPage(driver=self.driver)
        self.signup_page = SignupPage(driver=self.driver)
        self.contact_us_page = ContactUSPage(driver=self.driver)
        self.test_cases_page = TestCasesPage(driver=self.driver)
