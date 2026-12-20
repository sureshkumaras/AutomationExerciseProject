from pathlib import Path

import pytest
import time

from tests.UI.base_case import BaseCase
from utilities.excel_reader import read_excel_data

import logging
logger = logging.getLogger(__name__)

class TestLoginInvalidAccount(BaseCase):


    # url = "https://www.automationexercise.com/"

    # PROJECT_ROOT = Path(__file__).resolve().parents[2]
    # EXCEL_FILE = PROJECT_ROOT/"test_data"/"data_ui"/"LoginInvalidUser.xlsx"
    # users = read_excel_data(EXCEL_FILE) # data reads from Excel and stores as List[Dict]
    # # -----------------------------------------------------------
    # @pytest.mark.parametrize("user", users, ids=[user["email"] for user in users])
    @pytest.mark.excel("LoginInvalidUser.xlsx")
    def test_login_invalid_user(self, user, ui_base_url):
        logger.info("starting tc3")
        self.home_page.open(ui_base_url)
        self.home_page.verify_in_home_page()
        self.header_page.click_header_button_signup_login()
        assert "Login to your account" == self.login_signup_page.verify_login_visible()
        self.login_signup_page.login_user(user)
        assert "Your email or password is incorrect!" == self.login_signup_page.verify_login_error_message()
        logger.info("ending tc3")
