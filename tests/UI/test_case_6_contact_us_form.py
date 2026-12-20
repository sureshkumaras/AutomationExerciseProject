from tests.UI.base_case import BaseCase
import logging
logger = logging.getLogger(__name__)

class TestLogoutUser(BaseCase):

    # -----------------------------------------------------------
    def test_contact_us(self, ui_base_url, environment):
        logger.info("starting tc6")
        path = rf"C:\Z_Python\PycharmProjects\AutomationExerciseProject\test_data\data_ui\{environment}\UploadFile.txt"
        print(path)
        self.home_page.open(ui_base_url)
        assert self.home_page.verify_in_home_page()
        self.header_page.click_contact_us()
        assert "GET IN TOUCH" == self.contact_us_page.verify_in_contact_us_page()
        self.contact_us_page.fill_contact_us_form(
            "alien",
            "alien@gmail.com",
            "talking to alien",
            "Hi alien, How are you?",
            path
        )
        self.contact_us_page.click_submit()
        self.contact_us_page.accept_alert_ok()
        assert "Success! Your details have been submitted successfully." == self.contact_us_page.verify_success_message()
        assert self.contact_us_page.click_return_home_button()

        assert self.home_page.verify_in_home_page() ##############
        logger.info("ending tc6")
