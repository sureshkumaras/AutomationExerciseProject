import time

from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from pages.signup_page import SignupPage


class LoginSignupPage(BasePage) :

    #signup_new_user()
    signup_visible = (By.XPATH, '//div[@class="signup-form"]/h2')
    new_user_signup_name = (By.XPATH, "//input[@data-qa='signup-name']")
    new_user_signup_email = (By.XPATH, "//input[@data-qa='signup-email']")
    new_user_signup_button = (By.XPATH, "//button[@data-qa='signup-button']")
    error_message_signup = (By.XPATH, '//form[@action="/signup"]/p')
    # login
    login_visible = (By.XPATH, '//div[@class="login-form"]/h2')
    login_email = (By.XPATH, '//input[@data-qa="login-email"]')
    login_password = (By.XPATH, '//input[@data-qa="login-password"]')
    login_button = (By.XPATH, '//button[@data-qa="login-button"]')
    error_message_login = (By.XPATH, '//form[@action="/login"]/p')



    #method to sign(create new user account)
    def __init__(self, driver):
        super().__init__(driver)

    def signup_new_user(self, user): #, username, password):
        self.find_visible_element(self.new_user_signup_name).send_keys(user["name"])
        self.find_visible_element(self.new_user_signup_email).send_keys(user["email"])
        self.find_clickable_element(self.new_user_signup_button).click()

    def login_user(self, user):
        self.find_visible_element(self.login_email).send_keys(user["email"])
        self.find_visible_element(self.login_password).send_keys(user["password"])
        self.find_visible_element(self.login_button).click()

    def verify_login_visible(self) -> str:
        return self.find_visible_element(self.login_visible).text

    def verify_signup_visible(self) -> str:
        return self.find_visible_element(self.signup_visible).text

    def verify_login_error_message(self) -> str:
        return self.find_visible_element(self.error_message_login).text

    def verify_signup_error_message(self) -> str:
        return self.find_visible_element(self.error_message_signup).text



