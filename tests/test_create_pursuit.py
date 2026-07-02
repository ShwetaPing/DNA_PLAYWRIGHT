from pages.create_pursuits_page import CreatePursuitPage

def test_create_pursuit(page):

    create = CreatePursuitPage(page)

#Validation 1
    create.click_create_pursuit()

#Validation 2
    create.click_create()

#Validation 3
    create.validate_buttons()

#Validation 4
    create.click_add_client()
    create.create_client("Auto Client")

#Validation 5
#Fill all pursuit field  & click create

#Validation 6
    create.verify_success()
