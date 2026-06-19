from pages.signup_page import SignupPage


def test_signup_page_loads(driver):

    driver.get(
        "https://www.almashines.com/dtc/account?cid=1771"
    )

    signup_page = SignupPage(driver)

    assert signup_page.is_signup_page_loaded()