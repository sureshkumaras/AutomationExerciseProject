from selenium.webdriver.common.by import By
from pages.header_page import Header


class AccountDeletedPage(Header):

    account_delete_verify = (By.XPATH, '//h2[@data-qa="account-deleted"]')
    click_continue = (By.XPATH, '//a[@data-qa="continue-button"]')
    #==============================================================================
    def account_deleted_verify(self, user):
        self.verify_logged_in_username(user)
        self.click_delete_account()
        self.verify_account_deleted()
        self.click_button_continue()
    # =============================================================================
    def verify_account_deleted(self):
        print(self.find_visible_element(self.account_delete_verify).text)
        assert "ACCOUNT DELETED!" == self.find_visible_element(self.account_delete_verify).text
        print("===============" + "Account Deleted!")

    def click_button_continue(self):
        self.find_clickable_element(self.click_continue).click()

