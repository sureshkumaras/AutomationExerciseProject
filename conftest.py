# conftest.py
import logging
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

from api.api_client_ae import APIClientAE
from config.config_reader import get_base_url
from utilities.excel_reader import read_excel_data
logger = logging.getLogger(__name__)
#=====================================================================================API testing

project_root = Path(__file__).resolve().parent

# Built-in pytest hook
@pytest.hookimpl
def pytest_addoption(parser):
    parser.addoption(
        "--browser_name", action="store", default="chrome", help="browser selection to run tests"
    )
    parser.addoption(
        "--api_environ_name", action="store", default="API_UAT", help="Environment: QA or UAT"
    )
    parser.addoption(
        "--ui_environ_name", action="store", default="UI_QA", help="Environment: QA or UAT"
    )

@pytest.fixture
def environment(request):
    return request.config.getoption("--ui_environ_name")

@pytest.fixture(scope="session")
def ui_base_url(request):
    environment =  request.config.getoption("--ui_environ_name")
    return get_base_url(environment)

@pytest.fixture(scope="session")
def api_base_url(request):
    environment =  request.config.getoption("--api_environ_name")
    return get_base_url(environment)

@pytest.fixture
def api_rsa(api_base_url):
    from api.api_client_rsa import APIClientRSA
    return APIClientRSA(api_base_url)
#=====================================================================================Excel file

#===================================================================================== driver variable
# driver = None //// driver = item.funcargs.get("browser_instance")
#===================================================================================== origin of driver
@pytest.fixture(scope="function")# autouse=False, because this fixture returns some value
def browser_instance(request) :
    driver = None
    browser_name = request.config.getoption("--browser_name")
    if browser_name == "chrome" :
        options = webdriver.ChromeOptions()
        # Disable password leak detection and password manager popups
        prefs = {
            "profile.password_manager_leak_detection": False,
            "profile.password_manager_enabled": False,
            "credentials_enable_service": False,
        }
        options.add_experimental_option("prefs", prefs)
        #------------------------------------------------------------headless mode
        options.add_argument("--headless=new")  # Enables headless mode
        options.add_argument("--window-size=1920,1080")  # Sets desktop viewport size in headless mode
        # ------------------------------------------------------------
        service = Service(rf"{project_root}\external_files\driver\chromedriver.exe")
        driver = webdriver.Chrome(options=options, service=service)
        #--------------------------------------------------------- add blocks
        driver.execute_cdp_cmd("Network.enable", {})
        driver.execute_cdp_cmd(
            "Network.setBlockedURLs",
            {
                "urls": [
                    "*doubleclick.net*",
                    "*googlesyndication.com*",
                    "*googletagservices.com*",
                    "*googleadservices.com*"
                ]
            }
        )
        # ==========================================

    elif browser_name == "edge" :
         driver = webdriver.Edge()
    elif browser_name == "firefox" :
        driver = webdriver.Firefox()
    else :
        raise ValueError("Browser {browser_name} is not supported!")

    driver.implicitly_wait(3)
    driver.maximize_window()
    # driver.get("https://www.automationexercise.com/")
    yield driver
    driver.close()
    driver.quit()
# ==================================================================driver end
# ==================================================================allure ScreenShot hook impl
import allure

# Built-in pytest hook
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("browser_instance")
        if driver is not None:
            screenshot = driver.get_screenshot_as_png()
            allure.attach(
                screenshot,
                name=f"{item.name}_Failure_Screenshot",
                attachment_type=allure.attachment_type.PNG
            )
# ====================================================allure ScreenShot hook impl end

# ====================================================dynamic parameterization start

# Built-in pytest hook
@pytest.hookimpl
def pytest_generate_tests(metafunc):

    marker = metafunc.definition.get_closest_marker("excel")

    if marker and "user" in metafunc.fixturenames:
        env = metafunc.config.getoption("--ui_environ_name")
        file_name = marker.args[0]

        excel_file = (
            project_root
            / "test_data"
            / "data_ui"
            / env
            / file_name
        )

        if not excel_file.exists():
            raise FileNotFoundError(f"Excel file not found: {excel_file}")

        users = read_excel_data(excel_file)

        metafunc.parametrize(
            "user",
            users,
            ids=[user["name"] for user in users]
        )
# ====================================================================dynamic parameterization end
@pytest.fixture
def api():
    return APIClientAE()
#====================================================================== # cleanup_registered_user
@pytest.fixture
def cleanup_registered_user(api, user):
    yield
    if user["account_created"] :
        response = api.delete(endpoint="/api/deleteAccount", data={"email" : user["email"], "password" : user["password"]})
        assert response.status_code == 200
        data = response.json()
        assert data["responseCode"] == 200
        assert data["message"] == "Account deleted!"
        logger.info("user Deleted through API -1")
#=====================================================================

import pytest
from uuid import uuid4


@pytest.fixture
def create_new_user_using_api(api, user, cleanup_registered_user):

    # Setup: Create user through API
    response = api.post(endpoint="/api/createAccount",
                        data={
                                "name": user["name"],
                                "email": user["email"],
                                "password": user["password"],
                                "title": user["title"],
                                "birth_day": user["birth_day"],
                                "birth_month": user["birth_month"],
                                "birth_year": user["birth_year"],
                                "firstname": user["firstname"],
                                "lastname": user["lastname"],
                                "company": user["company"],
                                "address1": user["address1"],
                                "address2": user["address2"],
                                "country": user["country"],
                                "zipcode": user["zipcode"],
                                "state": user["state"],
                                "city": user["city"],
                                "mobile_number": user["mobile_number"]
                            }
                        )

    logger.info(response.status_code)
    data = response.json()
    assert data["responseCode"] == 201
    assert data["message"] == "User created!"
    logger.info("user Created through API +1")

    yield

    # # Teardown: Delete user through API using --> cleanup_registered_user --> fixture

#==================================================================================