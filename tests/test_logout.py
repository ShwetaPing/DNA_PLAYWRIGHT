from pages.login_page import LoginPage
from pages.logout_page import LogoutPage
from testdata.data import URL, USERNAME, PASSWORD

def test_logout(page):
    login = LoginPage(page)
    logout = LogoutPage(page)
#Login
    login.open_application(URL)
    login.click_login_sso()
    login.enter_username(USERNAME)
    login.enter_password(PASSWORD)
    login.click_signin()
#Logout
    logout.logout_from_application()
#Validation
    logout.verify_logout_successful()
    print("User logged out successfully")