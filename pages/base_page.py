from typing import Tuple, List

from selenium.common.exceptions import ElementClickInterceptedException, TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:

    wait_timeout = 5 # default wait timeout

    def __init__(self, driver):
        self.driver = driver

########################################################################
    def open(self, url):
        self.driver.get(url)
    #==================================================================================Dynamic wait for timeout
    def wait(self, timeout: int = None) -> WebDriverWait:
        """
        Basic setup for Explicit Waits
        :param timeout: max time(in seconds) to wait for condition
        :return: WebDriverWait
        """
        if timeout is None:
            timeout = self.wait_timeout
        return WebDriverWait(driver=self.driver, timeout=timeout)
    #========================================================================================
    def find_presence_of_element(self, locator: Tuple[str, str], timeout: int = None)  \
            -> WebElement:
        """
        Find element by its locator
        :param locator: (by, selector)
        :param timeout: max time (in seconds) to wait for condition
        :return: WebElement
        """
        return self.wait(timeout=timeout).until(
            EC.presence_of_element_located(locator)
        )
    # ========================================================================================
    def is_element_present(self, locator: Tuple[str, str], timeout: int = None) -> bool:
        """
        Check if element is present on a page
        :param locator: (by, selector)
        :param timeout: max time (in seconds) to wait for condition
        :return: bool
        """
        try:
            self.find_presence_of_element(locator=locator, timeout=timeout)
        except TimeoutException:
            return False
        return True

    # ========================================================================================
    def is_element_not_present(self, locator: Tuple[str, str], timeout: int = None) -> bool:
        """
        Check if element is not present on a page
        :param locator: (by, selector)
        :param timeout: max time (in seconds) to wait for condition
        :return: bool
        """
        try:
            self.find_presence_of_element(locator=locator, timeout=timeout)
        except TimeoutException:
            return True
        return False
    # ========================================================================================
    def find_presence_of_elements(self, locator: Tuple[str, str], timeout: int = None) \
            -> List[WebElement]:
        """
        FInd multiple elements by their locator
        :param locator: (by, selector)
        :param timeout: timeout: max time (in seconds) to wait for condition
        :return: List[WebElement]
        """
        return self.wait(timeout=timeout).until(
            EC.presence_of_all_elements_located(locator)
        )
    # ===================================================================================wait with element clickable
    def find_clickable_element(self, locator: Tuple[str, str], timeout: int = None) -> WebElement:
        """
        Find clickable element by its locator
        :param locator: (by, selector)
        :param timeout: max time (in seconds) to wait for condition
        :return: WebElement
        """
        return self.wait().until(EC.element_to_be_clickable(locator))
    # ===================================================================================
    def find_visible_element(self, locator: Tuple[str, str], timeout: int = None) -> WebElement:
        """
        Find visible element by its locator
        :param locator: (by, selector)
        :param timeout: max time (in seconds) to wait for condition
        :return: WebElement
        """
        return self.wait(timeout=timeout).until(
            EC.visibility_of_element_located(locator)
        )
    # ===================================================================================
    def find_alert(self, timeout: int = None):
        """
        Find
        :param timeout:
        :return:
        """
        return self.wait(timeout=timeout).until(
            EC.alert_is_present()
        )

    # ========================================================================================
    def is_alert_present(self, timeout: int = None):
        try:
            self.find_alert(timeout=timeout)
        except TimeoutException:
            return False
        return True
    # ===================================================================================
    def get_item_location(self, locator: Tuple[str, str], timeout: int = None) -> WebElement.location:
        """
        Get x, y coordinates of element
        :param locator: locator if the element
        :param timeout: timeout of search
        :return: dict
        """
        element = self.find_presence_of_element(locator=locator, timeout=timeout)
        return element.location
    # ===================================================================================
    # ===================================================================================
    # ===================================================================================
    # ===================================================================================
