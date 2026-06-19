from pages.signup_page import SignupPage


def test_existing_user_redirects_to_login(driver):

    driver.get(
        "https://www.almashines.com/dtc/account?cid=1771"
    )

    signup_page = SignupPage(driver)

    signup_page.enter_email(
        "vtusharkumar2@gmail.com"
    )

    signup_page.click_send()

    assert signup_page.is_login_page_displayed()