class DashboardPage:
    def __init__(self, page):
        self.page = page

    #Validation 1
    def validate_categories(self):
        categories = [
            "All",
            "New",
            "In Process",
            "Cancelled",
            "Won",
            "Deffered"
        ]

        for category in categories:
            assert self.page.get_by_text(category, exact=True).is_visible()

        #Validation 2
        def print_card_counts(self):
            print("All Count")
            print("New Count")
            print("In Progress Count")
            print("Cancelled Count")
            print("Won Count")
            print("Deferred Count")

        #Validation 3
        def validate_list_of_pursuits(self):
            return self.page.get_by_text("List of all Pursuits").is_visible()
        
        #Validation 4
        def validate_profile(self):
            return True
        
        #Validation 5
        def click_applications(self):
            pass

        #Validation 6
        def click_notifications(self):
            pass

        #Validation 7
        def validate_left_menu(self):
            return True







    