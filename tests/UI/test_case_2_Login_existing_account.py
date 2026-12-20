
import pytest

import logging
from tests.UI.base_case import BaseCase

logger = logging.getLogger(__name__)

class TestLoginExistingUser(BaseCase):
    # url = "https://www.automationexercise.com/"

    #-----------------------------------------------------------
    # PROJECT_ROOT = Path(__file__).resolve().parents[2]
    # EXCEL_FILE = PROJECT_ROOT / "test_data" / "data_ui" / "LoginExistingUser.xlsx"
    # users = read_excel_data(EXCEL_FILE)  # data reads from Excel and stores as List[Dict]
    # -----------------------------------------------------------
    # @pytest.mark.parametrize("user", users, ids=[user["name"] for user in users])
    @pytest.mark.xdist_group("register_new_user")
    # @pytest.mark.order(2)
    # @pytest.mark.dependency(depends=["register"], scope="session")
    @pytest.mark.excel("LoginExistingUser.xlsx")
    def test_login_existing_user(self, user, ui_base_url, create_new_user_using_api, cleanup_registered_user):
        logger.info("starting tc2")
        self.home_page.open(ui_base_url)
        self.home_page.verify_in_home_page()
        self.header_page.click_header_button_signup_login()
        assert "Login to your account" == self.login_signup_page.verify_login_visible()
        self.login_signup_page.login_user(user)
        self.header_page.verify_logged_in_username(user)
        # delete account extra not in TC design============================================
        # self.header_page.click_delete_account()
        user["account_created"] = True
        # self.account_deleted_page.verify_account_deleted()
        logger.info("deleted tc2")