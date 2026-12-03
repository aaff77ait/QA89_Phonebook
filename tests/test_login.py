from pages.login_page import LoginPage

VALID_EMAIL = "manuel@gmail.com"
VALID_PASSWORD = "Manuel12345$"
INVALID_EMAIL = "manuel.com"
INVALID_PASSWORD = "123"
UNREG_EMAIL = "manuel_boooba@gmail.com"
UNREG_PASSWORD = "Manuel12345$"

def test_login_success(driver):
    login_page = LoginPage(driver)

    login_page.open_login_form()
    login_page.fill_email_field(VALID_EMAIL)
    login_page.fill_password_field(VALID_PASSWORD)
    login_page.submit_login()
    # time.sleep(5)

    assert login_page.is_logged_in() is True

def test_login_failure_wrong_email(driver):
    login_page = LoginPage(driver)

    login_page.open_login_form()
    login_page.fill_email_field(INVALID_EMAIL)
    login_page.fill_password_field(VALID_PASSWORD)
    login_page.submit_login()

    # Browser ALERT is displayed
    # Создали метод в "QA89_Phonebook\pages\login_page.py"
    assert login_page.get_alert_text() == "Wrong email or password"
    login_page.accept_alert()

def test_login_failure_wrong_password(driver):
    login_page = LoginPage(driver)

    login_page.open_login_form()
    login_page.fill_email_field(VALID_EMAIL)
    login_page.fill_password_field(INVALID_PASSWORD)
    login_page.submit_login()

    # Browser ALERT is displayed
    # Создали метод в "QA89_Phonebook\pages\login_page.py"
    assert login_page.get_alert_text() == "Wrong email or password"
    login_page.accept_alert()


def test_login_failure_unregistered_user(driver):
    login_page = LoginPage(driver)

    login_page.open_login_form()
    login_page.fill_email_field(UNREG_EMAIL)
    login_page.fill_password_field(UNREG_PASSWORD)
    login_page.submit_login()

    # Browser ALERT is displayed
    # Создали метод в "QA89_Phonebook\pages\login_page.py"
    assert login_page.get_alert_text() == "Wrong email or password"
    login_page.accept_alert()