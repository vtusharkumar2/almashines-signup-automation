import time

from pages.signup_page import SignupPage


def test_new_user_reaches_signup_form(driver):

    driver.get(
        "https://www.almashines.com/dtc/account?cid=1771"
    )

    signup_page = SignupPage(driver)

    unique_email = f"test{int(time.time())}@gmail.com"

    signup_page.enter_email(unique_email)
    signup_page.click_send()

    assert signup_page.is_user_details_form_displayed()