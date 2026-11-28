from selenium.common import TimeoutException
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class HomePage(BasePage):

    homepage_verify = ( By.XPATH, '//div[@id="slider-carousel"]')

    def verify_in_home_page(self) -> bool:
        try :
            self.find_visible_element(self.homepage_verify)
        except TimeoutException:
            return False
        return True

