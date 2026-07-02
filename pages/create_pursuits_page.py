class CreatePursuitPage:
    def __init__(self, page):
        self.page = page

    #Locators
    create_pursuit_icon = "button[aria-label*='Create Pursuit']"
    create_btn = "//span[text()='Create']"
    cancel_btn = "//span[text()='Cancel']"
    add_client_btn = "//span[text()='Add New Client']"
    save_btn = "//span[text()='Save']"
    success_msg = ""


    def click_create_pursuit_icon(self):
        self.page.locator(self.create_pursuit_btn).click()

    def click_create_btn(self):
        self.page.locator(self.create_btn).click()

    def validate_buttons(self):
        assert self.page.locator(self.cancel_btn).is_visible()
        assert self.page.locator(self.create_btn).is_visible()

    def click_cancel_btn(self):
        self.page.locator(self.cancel_btn).click()

    def click_add_client(self, client):
            self.page.locator(self.client_name).fill(client)
            self.page.locator(self.save_client_btn).click()

    def verify_success(self):
         assert self.page.locator(self.success_msg).is_visible()
            
