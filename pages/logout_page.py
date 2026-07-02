from playwright.sync_api import Page, expect
class LogoutPage:
    def __init__(self, page:Page):
        self.page = page
#Locators
        self.profile = page.locator("//span[text()='hashedintestuser109LastN, hashedintestuser109FirstN']")

        self.logout = page.locator("//span[text()='Logout']")

        #Given locator for Login SSO CTA as after logout it navigating back to Login SSO page

        self.login_sso_btn = page.locator("//span[text()='Login using SSO']")

#CloseCookie popup
        self.cookie_accept_btn = page.locator("//button[contains(@class, 'onetrust-close-btn-handler')]")

    def close_cookie_popup_if_present(self):
          if self.cookie_accept_btn.is_visible():
                self.cookie_accept_btn.click()

#Click on Profile
    def logout_from_application(self):
            self.close_cookie_popup_if_present()
            
            self.profile.wait_for(state="visible", timeout=10000)
            self.profile.click()
            self.logout.wait_for(state="visible", timeout=10000)
            self.logout.click()
#Validation
    def verify_logout_successful(self):
            expect(self.login_sso_btn).to_be_visible()