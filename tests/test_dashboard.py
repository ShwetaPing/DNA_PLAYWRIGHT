from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from testdata.data import URL, USERNAME, PASSWORD

def test_dashboard(page):
    login = LoginPage(page)
    dashboard = DashboardPage(page)

    login.open_application(URL)
    login.click_login_sso()
    login.enter_username(USERNAME)
    login.enter_password(PASSWORD)
    login.click_signin()
    
    page.wait_for_load_state("networkidle")
    dashboard.validate_categories()
    dashboard.print_card_counts()

    assert dashboard.validate_list_of_pursuits()
    assert dashboard.validate_profile()
    dashboard.click_applications()
    dashboard.click_notifications()
    assert dashboard.validate_left_menu()