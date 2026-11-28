from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ContactUSPage(BasePage):

    #
    name = (By.XPATH, '//input[@name="name"]')
    email = (By.XPATH, '//input[@name="email"]')
    subject = (By.XPATH, '//input[@name="subject"]')
    message = (By.XPATH, '//textarea[@name="message"]')
    file_upload = (By.XPATH, '//input[@name="upload_file"]')
    submit = (By.XPATH, '//input[@name="submit"]')
    contact_us_page = (By.XPATH, '//div[@class="contact-form"]/h2')
    success_message = (By.XPATH, '//div[@class="contact-form"]/h2/following-sibling::div[1]')
    home_button     = (By.XPATH, '//div[@id="form-section"]/a')

    # ===========================================================================
    def verify_in_contact_us_page(self) -> str:
        return self.find_visible_element(self.contact_us_page).text
    # ===========================================================================
    def fill_contact_us_form(self, name, email, subject, message, path):
        self.enter_name(name)
        self.enter_email(email)
        self.enter_subject(subject)
        self.enter_message(message)
        self.upload_file(path)
    # ----------------------------------------------------------------------
    def enter_name(self, name):
        self.find_clickable_element(self.name).send_keys(name)

    def enter_email(self, email):
        self.find_clickable_element(self.email).send_keys(email)

    def enter_subject(self, subject):
        self.find_clickable_element(self.subject).send_keys(subject)

    def enter_message(self, message):
        self.find_clickable_element(self.message).send_keys(message)

    def upload_file(self, path):
        self.find_clickable_element(self.file_upload).send_keys(path)
    #===========================================================================
    def click_submit(self):
        self.find_clickable_element(self.submit).click()
    # ===========================================================================
    def accept_alert_ok(self):
        if self.is_alert_present():
            self.driver.switch_to.alert.accept()

    def verify_success_message(self)->str:
        return self.find_visible_element(self.success_message).text

    def click_return_home_button(self) ->bool :
        self.find_clickable_element(self.home_button).click()
        return True
