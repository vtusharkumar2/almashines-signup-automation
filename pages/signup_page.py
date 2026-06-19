from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class SignupPage:

    EMAIL_INPUT = (By.ID, "email")
    SEND_BUTTON = (By.ID, "emailBtn")

    FIRST_NAME_INPUT = (By.ID, "fname")
    LAST_NAME_INPUT = (By.ID, "lname")

    PASSWORD_INPUT = (By.ID, "password")
    RETYPE_PASSWORD_INPUT = (By.ID, "re-password")

    SIGNUP_BUTTON = (
        By.XPATH,
        "//span[contains(text(),'Sign Up')]"
    )

    EMAIL_VALIDATION_ERROR = (
        By.XPATH,
        "//span[contains(text(),'Please enter a valid E-mail Address')]"
    )
    LOGIN_PASSWORD_INPUT = (By.ID, "passwordLogin")

    PASSWORD_MISMATCH_ERROR = (By.XPATH,"//span[contains(text(),'Entered passwords')]")

    PASSWORD_LENGTH_ERROR = (By.XPATH,"//span[contains(text(),'Min. 8 characters')]")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def enter_email(self, email):
        email_box = self.wait.until(
            EC.visibility_of_element_located(self.EMAIL_INPUT)
        )
        email_box.clear()
        email_box.send_keys(email)

    def click_send(self):
        self.wait.until(
            EC.element_to_be_clickable(self.SEND_BUTTON)
        ).click()

    def enter_first_name(self, firstname):
        self.wait.until(
            EC.visibility_of_element_located(self.FIRST_NAME_INPUT)
        ).send_keys(firstname)

    def enter_last_name(self, lastname):
        self.wait.until(
            EC.visibility_of_element_located(self.LAST_NAME_INPUT)
        ).send_keys(lastname)

    def enter_password(self, password):
        self.wait.until(
            EC.visibility_of_element_located(self.PASSWORD_INPUT)
        ).send_keys(password)

    def enter_retype_password(self, password):
        self.wait.until(
            EC.visibility_of_element_located(self.RETYPE_PASSWORD_INPUT)
        ).send_keys(password)

    def click_signup(self):
        self.wait.until(
            EC.element_to_be_clickable(self.SIGNUP_BUTTON)
        ).click()

    def is_signup_page_loaded(self):
        email_visible = self.wait.until(
            EC.visibility_of_element_located(self.EMAIL_INPUT)
        ).is_displayed()

        send_visible = self.wait.until(
            EC.visibility_of_element_located(self.SEND_BUTTON)
        ).is_displayed()

        return email_visible and send_visible

    def is_user_details_form_displayed(self):
        first_name = self.wait.until(
            EC.visibility_of_element_located(self.FIRST_NAME_INPUT)
        )

        password = self.wait.until(
            EC.visibility_of_element_located(self.PASSWORD_INPUT)
        )

        return first_name.is_displayed() and password.is_displayed()

    def get_email_validation_message(self):
        return self.wait.until(EC.visibility_of_element_located(self.EMAIL_VALIDATION_ERROR)).text

    
    def is_login_page_displayed(self):
        return self.wait.until(EC.visibility_of_element_located(self.LOGIN_PASSWORD_INPUT)).is_displayed()

    def get_password_mismatch_message(self):
        return self.wait.until(EC.visibility_of_element_located(self.PASSWORD_MISMATCH_ERROR)).text


    def get_password_length_error(self):
        return self.wait.until(EC.visibility_of_element_located(self.PASSWORD_LENGTH_ERROR)).text