class LoginPage:
    def __init__(self,page):
        self.page = page

    #Locators
    login_sso_button = "//span[text()='Login using SSO']"
    username_txt = "input[name='username']:visible"
    password_txt = "input[name='password']:visible"
    signin_btn = "input[name='signInSubmitButton'][value='Sign in']"

        #Methods
    def open_application(self, url):
        self.page.goto(url)

    def click_login_sso(self):
        self.page.locator(self.login_sso_button).click()
        self.page.wait_for_timeout(3000)

    def enter_username(self, username):
        self.page.locator(self.username_txt).first.fill(username)

    def enter_password(self, password):
        self.page.locator(self.password_txt).first.fill(password)

    def click_signin(self):
        self.page.locator(self.signin_btn).nth(1).click()
    
    def is_login_successful(self):
       heading = self.page.locator("//h2[text()='Demand Pursuits']")
       heading.wait_for(state="visible", timeout=10000)
       return heading.is_visible()
    
    def is_on_demand_pursuits_page(self):
        heading = self.page.locator("//h2[text()='Demand Pursuits']")
        return heading.text_content()=="Demand Pursuits"
        
    def verify_demand_pursuits_heading(self):
        return self.page.locator("//h2[text()='Demand Pursuits']").is_visible()
   