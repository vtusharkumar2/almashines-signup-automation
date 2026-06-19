import time

from pages.signup_page import SignupPage


def test_password_minimum_length_validation(driver):

    driver.get(
        "https://www.almashines.com/dtc/account?cid=1771"
    )

    signup_page = SignupPage(driver)

    unique_email = f"test{int(time.time())}@gmail.com"

    signup_page.enter_email(unique_email)
    signup_page.click_send()

    signup_page.enter_first_name("Tushar")
    signup_page.enter_last_name("Patel")

    signup_page.enter_password("123")
    signup_page.enter_retype_password("123")

    signup_page.click_signup()

    assert (
        signup_page.get_password_length_error()
        == "Min. 8 characters are required"
    )