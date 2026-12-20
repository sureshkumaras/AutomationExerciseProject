import pytest
from tests.UI.base_case import BaseCase
import logging
logger = logging.getLogger(__name__)

class TestRegisterExistingUser(BaseCase):
    # url = "https://www.automationexercise.com/"

    #-----------------------------------------------------------
    # PROJECT_ROOT = Path(__file__).resolve().parents[2]
    # EXCEL_FILE = PROJECT_ROOT/"test_data"/"data_ui"/"RegisterExistingUser.xlsx"
    # users = read_excel_data(EXCEL_FILE) # data reads from Excel and stores as List[Dict]
    # # ----------------------------------------------------------
    # @pytest.mark.parametrize("user", users, ids=[user["name"] for user in users])
    @pytest.mark.excel("RegisterExistingUser.xlsx")
    def test_register_existing_user(self, user, ui_base_url):
        logger.info("starting tc5")
        self.home_page.open(ui_base_url)
        self.home_page.verify_in_home_page()
        self.header_page.click_header_button_signup_login()
        assert "New User Signup!" == self.login_signup_page.verify_signup_visible()
        self.login_signup_page.signup_new_user(user)
        assert  "Email Address already exist!" == self.login_signup_page.verify_signup_error_message()
        logger.info("starting tc5")
