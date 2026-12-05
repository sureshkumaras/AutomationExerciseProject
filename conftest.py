# conftest.py
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

from config.config_reader import get_base_url

#=====================================================================================API testing
BASE_URL_AUTOMATION_EXERCISE = "https://automationexercise.com"

def pytest_addoption(parser):
    parser.addoption(
        "--browser_name", action="store", default="chrome", help="browser selection to run tests"
    )
    parser.addoption(
        "--environ_name", action="store", default="UAT", help="Environment: QA or UAT"
    )


@pytest.fixture(scope="function")
def base_url(request):
    environment =  request.config.getoption("--environ_name")
    return get_base_url(environment)

@pytest.fixture
def api(base_url):
    from api.api_client_rsa import APIClientRSA
    return APIClientRSA(base_url)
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
        service = Service(r"C:\Z_Python\PycharmProjects\AutomationExerciseProject\external_files\driver\chromedriver.exe")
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
# =======================================================================driver end
# ====================================================allure ScreenShot hook impl
import allure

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
