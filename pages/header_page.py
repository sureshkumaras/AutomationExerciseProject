from selenium.webdriver.common.by import By
from pages.base_page import BasePage



class Header(BasePage):

    #
    signup_login = (By.XPATH, "//a[@href='/login']")
    #
    logged_in_username = (By.XPATH, '//a/b')
    delete_account = (By.XPATH, '//a[@href="/delete_account"]')
    logout_account = (By.XPATH, '//a[@href="/logout"]')
    #
    contact_us = (By.XPATH, '//a[@href="/contact_us"]')
    #
    test_case = (By.XPATH, '(//a[@href="/test_cases"])[1]')

    # method to click Signup / Login locator
    def click_header_button_signup_login(self):
        from pages.login_signup_page import LoginSignupPage
        self.find_clickable_element(self.signup_login).click()
        # login_signup_page = LoginSignupPage()#self.driver)
        # return login_signup_page

    def verify_logged_in_username(self, user):
        assert user["name"] == self.find_visible_element(self.logged_in_username).text

    def click_delete_account(self) :
        self.find_clickable_element(self.delete_account).click()

    def click_logout_account(self) :
        self.find_clickable_element(self.logout_account).click()

    def click_contact_us(self):
        self.find_clickable_element(self.contact_us).click()

    def click_test_cases(self):
        self.find_clickable_element(self.test_case).click()