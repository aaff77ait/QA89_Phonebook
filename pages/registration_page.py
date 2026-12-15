from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from pages.base_page import BasePage

class RegistrationPage(BasePage):
    REGISTRATION_NAV_LINK = (By.CSS_SELECTOR,"[href='/login']")
    EMAIL_INPUT = (By.CSS_SELECTOR,"input[name='email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR,"input[name='password']")
    REGISTRATION_BTN = (By.XPATH,"//button[text()='Registration']")
    SIGN_OUT_BTN = (By.XPATH,"//button[text()='Sign Out']")

    #def __init__(self, driver):
        #self.driver = driver

    def open_registration_form(self):
        #self.driver.find_element(*self.REGISTRATION_NAV_LINK).click()
        self.click(self.REGISTRATION_NAV_LINK)

    def fill_email(self,email):
        self.fill(self.EMAIL_INPUT,email)

    def fill_password(self,password):
       self.fill(self.PASSWORD_INPUT,password)

    def submit_registration(self):
        self.click(self.REGISTRATION_BTN)

    def is_register(self):
        try:
            WebDriverWait(self.driver, 5).until(
                expected_conditions.visibility_of_element_located(self.SIGN_OUT_BTN)
            )
            return True
        except TimeoutError:
            return False





