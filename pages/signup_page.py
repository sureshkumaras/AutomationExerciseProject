import time

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.support.select import Select
from selenium.webdriver.support import expected_conditions as EC

from pages.account_created_page import AccountCreatedPage
from pages.base_page import BasePage


class SignupPage(BasePage):

    #=============================================================================== #locators
    #select_mr_mrs
    radio_button_mr = (By.ID, "id_gender1")
    radio_button_mrs = (By.ID, "uniform-id_gender2")
    #verify_name_email_visible
    name_input = (By.ID, "name")
    email_input = (By.ID, "email")
    password_input = (By.ID, "password")
    #select_date_of_birth
    day_dropdown = (By.ID, "days")
    month_dropdown = (By.ID, "months")
    year_dropdown = (By.ID, "years")
    #checkbox
    checkbox_newsletter = (By.ID, "newsletter")
    checkbox_special_offers = (By.ID, "optin")
    #
    input_first_name = (By.ID, "first_name")
    input_last_name = (By.ID, "last_name")
    input_company_name = (By.ID, "company")
    input_address = (By.ID, "address1")
    input_country = (By.ID, "country")
    input_state = (By.ID, "state")
    input_city = (By.ID, "city")
    input_zipcode = (By.ID, "zipcode")
    input_mobile_number = (By.ID, "mobile_number")
    # Confirmation
    button_create_account = (By.XPATH, '//button[@data-qa="create-account"]')

    # =============================================================================== constructor
    # def __init__(self, driver: WebDriver):
    #     super().__init__(driver)
    #     self.driver = driver

    # ============================================================================== main method of all support methods
    def signup_with_all_new_details(self, user):
        self.select_mr_mrs(user["title"])
        self.verify_name_email_visible(user["name"], user["email"])
        self.fill_input_password(str(user["password"]))
        self.select_date_of_birth(str(user["days"]), str(user["months"]), str(user["years"]))
        self.click_checkbox_newsletter()
        self.click_checkbox_offer()
        self.fill_input_first_name(user["first_name"])
        self.fill_input_last_name(user["last_name"])
        self.fill_input_company(user["company"])
        self.fill_input_address(user["address"])
        self.select_country(user["country"])
        self.fill_input_state(user["state"])
        self.fill_input_city(user["city"])
        self.fill_input_zipcode(str(user["zipcode"]))
        self.fill_input_phone(str(user["mobile_number"]))
        self.click_create_account()
        # account_created_page = AccountCreatedPage()#self.driver)
        # return account_created_page
    #=============================================-----------------============= support methods for signup details
    def select_mr_mrs(self, title="mr"):
        if title.lower() == "mr":
            self.find_clickable_element(self.radio_button_mr).click()
        elif title.lower() == "mrs":
            self.find_clickable_element(self.radio_button_mrs).click()

    def verify_name_email_visible(self, name, email):
        name_field = self.find_visible_element(self.name_input)
        assert name == name_field.get_attribute("value")
        email_field = self.find_visible_element(self.email_input)
        assert email == email_field.get_attribute("value")

    def fill_input_password(self, password):
        self.find_visible_element(self.password_input).send_keys(password)

    def select_date_of_birth(self, day: str, month: str, year: str):
        """Selects Day, Month, and Year from the dropdowns using Selenium's Select class."""
        # 1. Handle Day Dropdown (e.g., select by value "22")
        day_element = self.find_clickable_element(self.day_dropdown)
        day_select = Select(day_element)
        day_select.select_by_value(day)
        # 2. Handle Month Dropdown (e.g., select by visible text "October")
        month_element = self.find_clickable_element(self.month_dropdown)
        month_select = Select(month_element)
        month_select.select_by_value(month)
        # 2. Handle Month Dropdown (e.g., select by visible text "October")
        year_element = self.find_clickable_element(self.year_dropdown)
        year_select = Select(year_element)
        year_select.select_by_value(year)

    def click_checkbox_newsletter(self):
        self.find_clickable_element(self.checkbox_newsletter).click()

    def click_checkbox_offer(self):
        self.find_clickable_element(self.checkbox_special_offers).click()

    def fill_input_first_name(self, first_name: str):
        input_first_name = self.find_visible_element(self.input_first_name)
        input_first_name.clear()
        input_first_name.send_keys(first_name)

    def fill_input_last_name(self, last_name: str):
        input_last_name = self.find_visible_element(self.input_last_name)
        input_last_name.clear()
        input_last_name.send_keys(last_name)

    def fill_input_company(self, company: str):
        input_company = self.find_visible_element(self.input_company_name)
        input_company.clear()
        input_company.send_keys(company)

    def fill_input_address(self, address: str):
        input_address = self.find_visible_element(self.input_address)
        input_address.clear()
        input_address.send_keys(address)

    def select_country(self, country):
        sel_country = Select(
            self.find_clickable_element(self.input_country)
        )
        sel_country.select_by_value(country)

    #------------------------------------------------------------------------
    def fill_input_state(self, state: str):
        input_state = self.find_visible_element(self.input_state)
        input_state.clear()
        input_state.send_keys(state)

    def fill_input_city(self, city: str):
        input_city = self.find_visible_element(self.input_city)
        input_city.clear()
        input_city.send_keys(city)

    def fill_input_zipcode(self, zipcode: str):
        input_zipcode = self.find_visible_element(self.input_zipcode)
        input_zipcode.clear()
        input_zipcode.send_keys(zipcode)

    def fill_input_phone(self, phone: str):
        input_phone = self.find_visible_element(self.input_mobile_number)
        input_phone.clear()
        input_phone.send_keys(phone)

    def click_create_account(self):
        self.find_clickable_element(self.button_create_account).click()