from selenium.webdriver.common.by import By

from pages.account_delete_page import AccountDeletedPage
from pages.base_page import BasePage



class AccountCreatedPage(BasePage):

    account_created_verify = (By.XPATH, '//h2[@data-qa="account-created"]')
    continue_button = (By.XPATH, '//a[@data-qa="continue-button"]')

    # def __init__(self, driver):
    #     super().__init__(driver)
    #     self.driver=driver

    def is_account_created(self)  -> bool:
        success = self.find_visible_element(self.account_created_verify).text
        print("==========="+success)
        return self.is_element_present(self.account_created_verify)

    def click_button_continue(self):
        self.find_clickable_element(self.continue_button).click()

