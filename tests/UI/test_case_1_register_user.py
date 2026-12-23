# test_case_1_register_user.py
import logging
import pytest
from pathlib import Path
from tests.UI.base_case import BaseCase
from utilities.excel_reader import read_excel_data



logger = logging.getLogger(__name__)

class TestRegistration(BaseCase):
    # url = "https://www.automationexercise.com/"

    #-----------------------------------------------------------
    # PROJECT_ROOT = Path(__file__).resolve().parents[2]
    # EXCEL_FILE = PROJECT_ROOT/"test_data"/"data_ui"/"qa"/"createuser.xlsx"
    # users = read_excel_data(EXCEL_FILE) # data reads from Excel and stores as List[Dict]
    # ----------------------------------------------------------
    # @pytest.mark.parametrize("user", users, ids=[user["name"] for user in users])
    @pytest.mark.xdist_group("register_new_user")
    # @pytest.mark.order(1)
    # @pytest.mark.dependency(name="register", scope="session")
    @pytest.mark.smoke
    @pytest.mark.excel("createuser.xlsx") #Dynamic parameterization
    def test_register_new_user_and_delete_account(self, user, ui_base_url, cleanup_registered_user):
        logger.info("starting tc1")
        self.home_page.open(ui_base_url)
        self.home_page.verify_in_home_page()
        self.header_page.click_header_button_signup_login()
        self.login_signup_page.signup_new_user(user)
        self.signup_page.signup_with_all_new_details(user)
        user["account_created"] = True
        assert self.account_created_page.is_account_created()
        self.account_created_page.click_button_continue()
        logger.info("ending tc1")

        # self.account_deleted_page.account_deleted_verify(user)--> done in teardown stage using API
