from tests.UI.base_case import BaseCase

class TestLogoutUser(BaseCase):

    url = "https://www.automationexercise.com/"
    path = r"C:\Z_Python\PycharmProjects\AutomationExerciseProject\test_data\data_ui\UploadFile.txt"

    # -----------------------------------------------------------
    def test_contact_us(self):
        self.home_page.open(self.url)
        assert self.home_page.verify_in_home_page()
        self.header_page.click_contact_us()
        assert "GET IN TOUCH" == self.contact_us_page.verify_in_contact_us_page()
        self.contact_us_page.fill_contact_us_form(
            "alien",
            "alien@gmail.com",
            "talking to alien",
            "Hi alien, How are you?",
            self.path
        )
        self.contact_us_page.click_submit()
        self.contact_us_page.accept_alert_ok()
        assert "Success! Your details have been submitted successfully." == self.contact_us_page.verify_success_message()
        assert self.contact_us_page.click_return_home_button()

        assert self.home_page.verify_in_home_page() ##############

