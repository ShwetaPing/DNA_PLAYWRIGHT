from pages.login_page import LoginPage
from testdata.data import URL, USERNAME, PASSWORD

def test_login(page):
    login = LoginPage(page)

    login.open_application(URL)
    login.click_login_sso()
    login.enter_username(USERNAME)
    login.enter_password(PASSWORD)
    login.click_signin()

    #validation
    assert login.is_login_successful(), "Login was not successful"
    print("Login is Successful !!")
    assert login.is_on_demand_pursuits_page(), "User is not on Demand Pursuits page"
    print("User is now on Demand Pursuit page !!")
    assert login.verify_demand_pursuits_heading(), "Demand Pursuit heading not displaying"
    print("Demand Pursuit heading is showing !!")
    